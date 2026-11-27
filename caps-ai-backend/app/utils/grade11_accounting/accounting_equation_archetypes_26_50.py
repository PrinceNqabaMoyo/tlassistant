"""Grade 11 Accounting: The Accounting Equation — Archetypes 26 to 50.

Covers:
- Credit Adjustments, Discounts & Bad Debts (26–30)
- Non-Cash Transactions, Year-End Adjustments & Financing (31–40)
- Master Equation Grid, Missing Figure Reconstruction & Comprehensive Audits (41–50)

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
# 26–30: CREDIT ADJUSTMENTS, DISCOUNTS & BAD DEBTS (A = O + L)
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


def arch_26(seed: int, **kw: Any) -> Dict[str, Any]:
    """26: Cash settlement discount allowed to debtor: Debtors Control (Asset -), Discount Allowed (Equity -)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    customer = pick(r, ["T. Sibiya", "P. Naidoo", "C. Meyer", "J. Van Rooyen"])
    debt = r.randint(10, 25) * 1000
    disc_rate = pick(r, [5, 10])
    disc_amt = debt * disc_rate // 100
    paid = debt - disc_amt

    q = (
        f"Debtor **{customer}** settled their debt of {rand_fmt(debt)} with **{biz}**. "
        f"The business received {rand_fmt(paid)} via EFT and granted a **settlement discount of {rand_fmt(disc_amt)}** ({disc_rate}%). "
        f"What is the specific effect of the **discount allowed** on the accounting equation elements ($A = O + L$)?"
    )
    correct = f"Assets decrease by {rand_fmt(disc_amt)} (Debtors Control); Owner's Equity decreases by {rand_fmt(disc_amt)} (Expense reduces profit); Liabilities: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(paid)}; Liabilities decrease by {rand_fmt(disc_amt)}; Equity: 0.",
        f"Assets increase by {rand_fmt(disc_amt)}; Owner's Equity increases by {rand_fmt(disc_amt)}; Liabilities: 0.",
        f"Assets: 0; Owner's Equity: 0; Liabilities decrease by {rand_fmt(disc_amt)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Settlement Discount Allowed ({customer})**\n\n"
        f"- Source Doc: Duplicate Receipt / Bank Statement\n"
        f"- Journal: Cash Receipts Journal (CRJ Discount column)\n"
        f"- Account Debited: Discount Allowed (Expense reduces Owner's Equity: -{rand_fmt(disc_amt)})\n"
        f"- Account Credited: Debtors Control (Asset decreases: -{rand_fmt(disc_amt)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (-{rand_fmt(disc_amt)}) = \\Delta O (-{rand_fmt(disc_amt)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Discount allowed is an expense to the business that clears the debtor's remaining balance.",
        f"Debtors Control decreases by {rand_fmt(disc_amt)} (Assets -); Discount Allowed decreases profit (Equity -).",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Discount allowed {rand_fmt(disc_amt)} to {customer}", "Receipt", "CRJ", "Discount Allowed", "Debtors Control", f"-{rand_fmt(disc_amt)}", f"-{rand_fmt(disc_amt)}", "0")
    return finish("26_settlement_discount_allowed_debtor_analysis", q, opts, ai, worked, h, d)


def arch_27(seed: int, **kw: Any) -> Dict[str, Any]:
    """27: Cash settlement discount received from creditor: Creditors Control (Liability -), Discount Received (Equity +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, ["Apex Ltd", "Coastal Wholesalers", "Highveld Suppliers"])
    debt = r.randint(20, 50) * 1000
    disc_rate = pick(r, [5, 10])
    disc_amt = debt * disc_rate // 100
    paid = debt - disc_amt

    q = (
        f"**{biz}** paid creditor **{supplier}** {rand_fmt(paid)} in settlement of an account of {rand_fmt(debt)}, "
        f"having been granted a **settlement discount of {rand_fmt(disc_amt)}**. "
        f"What is the specific effect of the **discount received** on the accounting equation?"
    )
    correct = f"Liabilities decrease by {rand_fmt(disc_amt)} (Creditors Control); Owner's Equity increases by {rand_fmt(disc_amt)} (Income expands profit); Assets: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(disc_amt)}; Liabilities decrease by {rand_fmt(disc_amt)}; Equity: 0.",
        f"Assets increase by {rand_fmt(disc_amt)}; Owner's Equity decreases by {rand_fmt(disc_amt)}; Liabilities: 0.",
        f"Liabilities increase by {rand_fmt(disc_amt)}; Owner's Equity increases by {rand_fmt(disc_amt)}; Assets: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Settlement Discount Received ({supplier})**\n\n"
        f"- Source Doc: Receipt / Remittance Advice\n"
        f"- Journal: Cash Payments Journal (CPJ Discount column)\n"
        f"- Account Debited: Creditors Control (Liability decreases: -{rand_fmt(disc_amt)})\n"
        f"- Account Credited: Discount Received (Income increases Owner's Equity: +{rand_fmt(disc_amt)})\n"
        f"- Assets: 0\n"
        f"- Equilibrium: $\\Delta A (0) = \\Delta O (+{rand_fmt(disc_amt)}) + \\Delta L (-{rand_fmt(disc_amt)})$."
    )
    h = make_hints(
        "Discount received reduces what we owe (Liabilities -) without paying extra cash, creating income (Equity +).",
        f"Liabilities: -{rand_fmt(disc_amt)}; Equity: +{rand_fmt(disc_amt)}; Assets: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Discount received {rand_fmt(disc_amt)} from {supplier}", "EFT Advice", "CPJ", "Creditors Control", "Discount Received", "0", f"+{rand_fmt(disc_amt)}", f"-{rand_fmt(disc_amt)}")
    return finish("27_settlement_discount_received_creditor_analysis", q, opts, ai, worked, h, d)


def arch_28(seed: int, **kw: Any) -> Dict[str, Any]:
    """28: Overdue interest charged to a debtor: Debtors Control (Asset +), Interest Income (Equity +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    customer = pick(r, ["B. Khumalo", "N. Sithole", "S. Botha", "M. Cele"])
    interest = r.randint(3, 12) * 250

    q = (
        f"**{biz}** charged **{rand_fmt(interest)} overdue interest** on the overdue account of debtor **{customer}**. "
        f"How is this transaction recorded in the subsidiary journals and the accounting equation?"
    )
    correct = f"Doc: Journal Voucher | Journal: GJ | Dr Debtors Control | Cr Interest Income | Assets: +{rand_fmt(interest)} | Equity: +{rand_fmt(interest)} | Liab: 0"
    wrongs = [
        f"Doc: Duplicate Invoice | Journal: DJ | Dr Interest Income | Cr Debtors Control | Assets: -{rand_fmt(interest)} | Equity: -{rand_fmt(interest)} | Liab: 0",
        f"Doc: Duplicate Receipt | Journal: CRJ | Dr Bank | Cr Interest Income | Assets: +{rand_fmt(interest)} | Equity: +{rand_fmt(interest)} | Liab: 0",
        f"Doc: Journal Voucher | Journal: GJ | Dr Debtors Control | Cr Creditors Control | Assets: +{rand_fmt(interest)} | Equity: 0 | Liab: +{rand_fmt(interest)}",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Overdue Interest Charged to Debtor ({customer})**\n\n"
        f"- Source Doc: Journal Voucher (JV) / Monthly Statement\n"
        f"- Subsidiary Journal: General Journal (GJ)\n"
        f"- Account Debited: Debtors Control (Asset increases: +{rand_fmt(interest)})\n"
        f"- Account Credited: Interest Income (Operating Income expands Equity: +{rand_fmt(interest)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (+{rand_fmt(interest)}) = \\Delta O (+{rand_fmt(interest)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Charging interest increases the amount the customer owes us (Asset +) and generates income (Equity +).",
        f"Assets: +{rand_fmt(interest)}; Equity: +{rand_fmt(interest)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Charged {rand_fmt(interest)} interest to {customer}", "JV", "GJ", "Debtors Control", "Interest Income", f"+{rand_fmt(interest)}", f"+{rand_fmt(interest)}", "0")
    return finish("28_overdue_interest_charged_to_debtor_analysis", q, opts, ai, worked, h, d)


def arch_29(seed: int, **kw: Any) -> Dict[str, Any]:
    """29: Overdue interest charged by a creditor: Creditors Control (Liability +), Interest Expense (Equity -)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, ["Apex Ltd", "Coastal Wholesalers", "Highveld Suppliers"])
    interest = r.randint(4, 15) * 250

    q = (
        f"Supplier **{supplier}** charged **{rand_fmt(interest)} interest** on the overdue account of **{biz}**. "
        "Check how each transaction affects Assets, Owner's Equity, and Liabilities (A = OE + L) and verify debit/credit sides."
    )
    correct = f"Doc: Statement / JV | Journal: GJ | Dr Interest Expense | Cr Creditors Control | Assets: 0 | Equity: -{rand_fmt(interest)} | Liabilities: +{rand_fmt(interest)}"
    wrongs = [
        f"Doc: EFT Advice | Journal: CPJ | Dr Creditors Control | Cr Bank | Assets: -{rand_fmt(interest)} | Equity: 0 | Liabilities: -{rand_fmt(interest)}",
        f"Doc: Debit Note | Journal: CAJ | Dr Creditors Control | Cr Interest Expense | Assets: 0 | Equity: +{rand_fmt(interest)} | Liabilities: -{rand_fmt(interest)}",
        f"Doc: Statement | Journal: GJ | Dr Creditors Control | Cr Interest Expense | Assets: 0 | Equity: +{rand_fmt(interest)} | Liabilities: +{rand_fmt(interest)}",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Interest Charged by Creditor ({supplier})**\n\n"
        f"- Source Doc: Monthly Statement of Account / Journal Voucher\n"
        f"- Subsidiary Journal: General Journal (GJ)\n"
        f"- Account Debited: Interest Expense (Financing expense reduces Equity: -{rand_fmt(interest)})\n"
        f"- Account Credited: Creditors Control (Liability increases: +{rand_fmt(interest)})\n"
        f"- Assets: 0\n"
        f"- Equilibrium: $\\Delta A (0) = \\Delta O (-{rand_fmt(interest)}) + \\Delta L (+{rand_fmt(interest)})$."
    )
    h = make_hints(
        "Being charged interest increases what we owe (Liabilities +) and is a financing expense (Equity -).",
        f"Assets: 0; Equity: -{rand_fmt(interest)}; Liabilities: +{rand_fmt(interest)}.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Creditor {supplier} charged {rand_fmt(interest)} interest", "Statement", "GJ", "Interest Expense", "Creditors Control", "0", f"-{rand_fmt(interest)}", f"+{rand_fmt(interest)}")
    return finish("29_overdue_interest_charged_by_creditor_analysis", q, opts, ai, worked, h, d)


def arch_30(seed: int, **kw: Any) -> Dict[str, Any]:
    """30: Writing off an irrecoverable debtor as a bad debt: Debtors Control (Asset -), Bad Debts (Equity -)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    customer = pick(r, ["J. Botha", "M. Sithole", "K. Van Wyk", "L. Dlamini"])
    amount = r.randint(3, 12) * 1000

    q = (
        f"The estate of debtor **{customer}** was declared insolvent. **{biz}** wrote off the outstanding balance of **{rand_fmt(amount)} as irrecoverable**. "
        f"How does this write-off affect the accounting equation?"
    )
    correct = f"Assets decrease by {rand_fmt(amount)} (Debtors Control); Owner's Equity decreases by {rand_fmt(amount)} (Bad Debts expense); Liabilities: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(amount)}; Liabilities decrease by {rand_fmt(amount)}; Equity: 0.",
        f"Assets increase by {rand_fmt(amount)}; Owner's Equity increases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Assets: 0; Owner's Equity decreases by {rand_fmt(amount)}; Liabilities increase by {rand_fmt(amount)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Writing Off Bad Debts ({customer})**\n\n"
        f"- Source Doc: Insolvency Notice / Journal Voucher (JV)\n"
        f"- Journal: General Journal (GJ)\n"
        f"- Account Debited: Bad Debts (Operating expense reduces Equity: -{rand_fmt(amount)})\n"
        f"- Account Credited: Debtors Control (Asset decreases: -{rand_fmt(amount)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (-{rand_fmt(amount)}) = \\Delta O (-{rand_fmt(amount)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "A bad debt reduces receivables (Asset -) and is recorded as an operating loss (Equity -).",
        f"Assets: -{rand_fmt(amount)}; Equity: -{rand_fmt(amount)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Wrote off bad debt of {customer} {rand_fmt(amount)}", "JV", "GJ", "Bad Debts", "Debtors Control", f"-{rand_fmt(amount)}", f"-{rand_fmt(amount)}", "0")
    return finish("30_writing_off_bad_debts_tabular_analysis", q, opts, ai, worked, h, d)


# =====================================================================
# 31–40: NON-CASH TRANSACTIONS, YEAR-END ADJUSTMENTS & FINANCING
# =====================================================================

def arch_31(seed: int, **kw: Any) -> Dict[str, Any]:
    """31: Owner drawings of trading stock at cost price: Drawings (Equity -), Trading Stock (Asset -)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(3, 9) * 1000

    q = (
        f"Partner S. Mokoena took merchandise costing **{rand_fmt(amount)}** from **{biz}** for personal domestic use. "
        f"Which entry correctly records this transaction in the accounting equation?"
    )
    correct = f"Doc: Journal Voucher | Journal: GJ | Dr Drawings | Cr Trading Stock | Assets: -{rand_fmt(amount)} | Equity: -{rand_fmt(amount)} | Liab: 0"
    wrongs = [
        f"Doc: Duplicate Invoice | Journal: DJ | Dr Debtors Control | Cr Sales | Assets: +{rand_fmt(amount)} | Equity: +{rand_fmt(amount)} | Liab: 0",
        f"Doc: Cash Slip | Journal: CPJ | Dr Drawings | Cr Bank | Assets: -{rand_fmt(amount)} | Equity: -{rand_fmt(amount)} | Liab: 0",
        f"Doc: Journal Voucher | Journal: GJ | Dr Trading Stock | Cr Drawings | Assets: +{rand_fmt(amount)} | Equity: +{rand_fmt(amount)} | Liab: 0",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Drawings of Trading Stock at Cost Price**\n\n"
        f"- Source Doc: Journal Voucher (JV)\n"
        f"- Subsidiary Journal: General Journal (GJ)\n"
        f"- Account Debited: Drawings (Owner's Equity decreases: -{rand_fmt(amount)})\n"
        f"- Account Credited: Trading Stock (Asset decreases: -{rand_fmt(amount)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (-{rand_fmt(amount)}) = \\Delta O (-{rand_fmt(amount)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Drawings are recorded at cost price, reducing stock (Asset -) and reducing equity (Equity -).",
        f"Debit Drawings; Credit Trading Stock. Assets: -{rand_fmt(amount)}; Equity: -{rand_fmt(amount)}.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Owner drew stock {rand_fmt(amount)}", "JV", "GJ", "Drawings", "Trading Stock", f"-{rand_fmt(amount)}", f"-{rand_fmt(amount)}", "0")
    return finish("31_owner_drawings_of_trading_stock_analysis", q, opts, ai, worked, h, d)


def arch_32(seed: int, **kw: Any) -> Dict[str, Any]:
    """32: Owner drawings of business equipment/assets: Drawings (Equity -), Equipment (Asset -)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(8, 20) * 1000

    q = (
        f"Partner L. Dlamini took office computer equipment with a carrying value of **{rand_fmt(amount)}** "
        f"from **{biz}** for personal home use. What is the effect on the accounting equation?"
    )
    correct = f"Assets decrease by {rand_fmt(amount)} (Equipment); Owner's Equity decreases by {rand_fmt(amount)} (Drawings); Liabilities: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(amount)}; Liabilities decrease by {rand_fmt(amount)}; Equity: 0.",
        f"Assets: 0 (Equipment swap); Owner's Equity: 0; Liabilities: 0.",
        f"Assets increase by {rand_fmt(amount)}; Owner's Equity increases by {rand_fmt(amount)}; Liabilities: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Drawings of Fixed Tangible Asset (Equipment)**\n\n"
        f"- Debit: Drawings (Equity decreases: -{rand_fmt(amount)})\n"
        f"- Credit: Equipment (Asset decreases: -{rand_fmt(amount)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (-{rand_fmt(amount)}) = \\Delta O (-{rand_fmt(amount)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Removing equipment reduces total assets, and taking assets for private use reduces equity.",
        f"Assets: -{rand_fmt(amount)}; Equity: -{rand_fmt(amount)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Owner drew equipment {rand_fmt(amount)}", "JV", "GJ", "Drawings", "Equipment", f"-{rand_fmt(amount)}", f"-{rand_fmt(amount)}", "0")
    return finish("32_owner_drawings_of_equipment_analysis", q, opts, ai, worked, h, d)


def arch_33(seed: int, **kw: Any) -> Dict[str, Any]:
    """33: Owner contributing personal vehicle as capital: Vehicles (Asset +), Capital (Equity +)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(12, 28) * 10000

    q = (
        f"Partner S. Mokoena contributed a personal delivery bakkie valued at **{rand_fmt(amount)}** "
        f"to **{biz}** as an additional capital contribution. "
        f"Which entry correctly records this non-cash capital contribution in the accounting equation?"
    )
    correct = f"Doc: JV / Reg Papers | Journal: GJ | Dr Vehicles | Cr Capital | Assets: +{rand_fmt(amount)} | Equity: +{rand_fmt(amount)} | Liab: 0"
    wrongs = [
        f"Doc: Cheque Counterfoil | Journal: CPJ | Dr Capital | Cr Vehicles | Assets: -{rand_fmt(amount)} | Equity: -{rand_fmt(amount)} | Liab: 0",
        f"Doc: Original Invoice | Journal: CJ | Dr Vehicles | Cr Creditors Control | Assets: +{rand_fmt(amount)} | Equity: 0 | Liab: +{rand_fmt(amount)}",
        f"Doc: Duplicate Receipt | Journal: CRJ | Dr Bank | Cr Capital | Assets: +{rand_fmt(amount)} | Equity: +{rand_fmt(amount)} | Liab: 0",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Non-Cash Capital Contribution (Vehicle)**\n\n"
        f"- Source Doc: Journal Voucher (JV) / Vehicle Registration Certificate\n"
        f"- Subsidiary Journal: General Journal (GJ)\n"
        f"- Account Debited: Vehicles (Asset increases: +{rand_fmt(amount)})\n"
        f"- Account Credited: Capital (Owner's Equity increases: +{rand_fmt(amount)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (+{rand_fmt(amount)}) = \\Delta O (+{rand_fmt(amount)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "A non-cash capital contribution adds an asset and expands capital in the General Journal.",
        f"Vehicles (Assets +{rand_fmt(amount)}); Capital (Equity +{rand_fmt(amount)}).",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Contributed vehicle {rand_fmt(amount)} as capital", "JV", "GJ", "Vehicles", "Capital", f"+{rand_fmt(amount)}", f"+{rand_fmt(amount)}", "0")
    return finish("33_owner_contributing_vehicle_as_capital_analysis", q, opts, ai, worked, h, d)


def arch_34(seed: int, **kw: Any) -> Dict[str, Any]:
    """34: Depreciation on tangible assets: Accumulated Depreciation (Asset -), Depreciation (Equity -)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(15, 45) * 1000

    q = (
        f"At year-end, **{biz}** recorded **{rand_fmt(amount)} depreciation** on vehicles. "
        f"What is the effect of this depreciation adjustment on the accounting equation elements ($A = O + L$)?"
    )
    correct = f"Assets decrease by {rand_fmt(amount)} (Accumulated Depreciation); Owner's Equity decreases by {rand_fmt(amount)} (Depreciation expense); Liabilities: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(amount)}; Liabilities decrease by {rand_fmt(amount)}; Equity: 0.",
        f"Assets decrease by {rand_fmt(amount)}; Owner's Equity increases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Assets: 0; Owner's Equity decreases by {rand_fmt(amount)}; Liabilities increase by {rand_fmt(amount)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Year-End Depreciation Adjustment**\n\n"
        f"- Source Doc: Journal Voucher (JV)\n"
        f"- Subsidiary Journal: General Journal (GJ)\n"
        f"- Account Debited: Depreciation (Operating expense reduces Equity: -{rand_fmt(amount)})\n"
        f"- Account Credited: Accumulated Depreciation on Vehicles (Negative asset contra account reduces net Assets: -{rand_fmt(amount)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (-{rand_fmt(amount)}) = \\Delta O (-{rand_fmt(amount)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Accumulated depreciation reduces total assets; depreciation is an expense that reduces equity.",
        f"Assets: -{rand_fmt(amount)}; Equity: -{rand_fmt(amount)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Depreciation {rand_fmt(amount)} on vehicles", "JV", "GJ", "Depreciation", "Accumulated Depreciation", f"-{rand_fmt(amount)}", f"-{rand_fmt(amount)}", "0")
    return finish("34_depreciation_on_tangible_assets_tabular_analysis", q, opts, ai, worked, h, d)


def arch_35(seed: int, **kw: Any) -> Dict[str, Any]:
    """35: Accrued expense (expense incurred but unpaid at year-end): Accrued Expenses (Liability +), Expense (Equity -)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    exp_name = pick(r, ["Audit Fees", "Telephone", "Electricity", "Interest on Loan"])
    amount = r.randint(3, 12) * 1000

    q = (
        f"At financial year-end, **{biz}** discovered that **{exp_name} of {rand_fmt(amount)}** had been incurred "
        f"but was not yet paid or recorded. "
        f"How does the year-end accrual adjustment affect the accounting equation?"
    )
    correct = f"Liabilities increase by {rand_fmt(amount)} (Accrued Expenses); Owner's Equity decreases by {rand_fmt(amount)} ({exp_name} expense); Assets: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(amount)} (Bank); Liabilities decrease by {rand_fmt(amount)}; Equity: 0.",
        f"Assets decrease by {rand_fmt(amount)}; Owner's Equity decreases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Liabilities decrease by {rand_fmt(amount)}; Owner's Equity increases by {rand_fmt(amount)}; Assets: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Year-End Accrued Expense Adjustment ({exp_name})**\n\n"
        f"- Matching Concept: Expenses incurred in the period must be matched against current revenue.\n"
        f"- Double Entry: Dr {exp_name} / Cr Accrued Expenses (Creditors for Salaries/Services)\n"
        f"- Equation Effect:\n"
        f"  * Assets: **0** (no cash paid yet)\n"
        f"  * Owner's Equity: **-{rand_fmt(amount)}** (expense reduces net profit)\n"
        f"  * Liabilities: **+{rand_fmt(amount)}** (Accrued Expenses is a current liability)\n"
        f"- Equilibrium: $\\Delta A (0) = \\Delta O (-{rand_fmt(amount)}) + \\Delta L (+{rand_fmt(amount)})$."
    )
    h = make_hints(
        "Accrued expenses are debts owed to suppliers or professionals at year-end.",
        f"Liabilities: +{rand_fmt(amount)}; Equity: -{rand_fmt(amount)}; Assets: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Accrued {exp_name} {rand_fmt(amount)}", "JV", "GJ", exp_name, "Accrued Expenses", "0", f"-{rand_fmt(amount)}", f"+{rand_fmt(amount)}")
    return finish("35_accrued_expense_year_end_adjustment_analysis", q, opts, ai, worked, h, d)


def arch_36(seed: int, **kw: Any) -> Dict[str, Any]:
    """36: Prepaid expense (expense paid in advance): Prepaid Expenses (Asset +), Expense (Equity +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    exp_name = pick(r, ["Insurance", "Rent Expense", "Advertising"])
    amount = r.randint(4, 15) * 1000

    q = (
        f"At year-end, **{biz}** established that **{exp_name} of {rand_fmt(amount)}** had been paid in advance "
        f"for the next financial year. "
        f"What is the effect of the reversing adjustment on the accounting equation?"
    )
    correct = f"Assets increase by {rand_fmt(amount)} (Prepaid Expenses); Owner's Equity increases by {rand_fmt(amount)} (Expense reduced); Liabilities: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(amount)}; Owner's Equity decreases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Liabilities increase by {rand_fmt(amount)}; Owner's Equity decreases by {rand_fmt(amount)}; Assets: 0.",
        f"Assets: 0; Owner's Equity: 0; Liabilities: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Prepaid Expense Adjustment ({exp_name})**\n\n"
        f"- Double Entry: Dr Prepaid Expenses / Cr {exp_name}\n"
        f"- Account Debited: Prepaid Expenses (Current Asset increases: +{rand_fmt(amount)})\n"
        f"- Account Credited: {exp_name} (Reduces expense, thereby increasing profit and Equity: +{rand_fmt(amount)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (+{rand_fmt(amount)}) = \\Delta O (+{rand_fmt(amount)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Prepaying an expense creates a current asset and removes the expense from current profit.",
        f"Assets: +{rand_fmt(amount)}; Equity: +{rand_fmt(amount)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Prepaid {exp_name} {rand_fmt(amount)}", "JV", "GJ", "Prepaid Expenses", exp_name, f"+{rand_fmt(amount)}", f"+{rand_fmt(amount)}", "0")
    return finish("36_prepaid_expense_year_end_adjustment_analysis", q, opts, ai, worked, h, d)


def arch_37(seed: int, **kw: Any) -> Dict[str, Any]:
    """37: Accrued income (income earned but uncollected): Accrued Income (Asset +), Income (Equity +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    inc_name = pick(r, ["Rent Income", "Commission Income", "Interest on Fixed Deposit"])
    amount = r.randint(3, 10) * 1000

    q = (
        f"At year-end, **{biz}** was entitled to **{inc_name} of {rand_fmt(amount)}** which had been earned "
        f"but not yet received from the third party. "
        "Check how each transaction affects Assets, Owner's Equity, and Liabilities (A = OE + L) and verify debit/credit sides."
    )
    correct = f"Debit Accrued Income / Credit {inc_name} | Assets: +{rand_fmt(amount)} | Owner's Equity: +{rand_fmt(amount)} | Liabilities: 0"
    wrongs = [
        f"Debit {inc_name} / Credit Accrued Income | Assets: -{rand_fmt(amount)} | Owner's Equity: -{rand_fmt(amount)} | Liabilities: 0",
        f"Debit Bank / Credit {inc_name} | Assets: +{rand_fmt(amount)} | Owner's Equity: +{rand_fmt(amount)} | Liabilities: 0",
        f"Debit Accrued Income / Credit Deferred Income | Assets: +{rand_fmt(amount)} | Owner's Equity: 0 | Liabilities: +{rand_fmt(amount)}",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Accrued Income Adjustment ({inc_name})**\n\n"
        f"- Double Entry: Dr Accrued Income / Cr {inc_name}\n"
        f"- Account Debited: Accrued Income (Current Asset increases: +{rand_fmt(amount)})\n"
        f"- Account Credited: {inc_name} (Operating income increases profit and Equity: +{rand_fmt(amount)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (+{rand_fmt(amount)}) = \\Delta O (+{rand_fmt(amount)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Accrued income is money owed to us for services already rendered. It is a current asset.",
        f"Assets: +{rand_fmt(amount)}; Equity: +{rand_fmt(amount)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Accrued {inc_name} {rand_fmt(amount)}", "JV", "GJ", "Accrued Income", inc_name, f"+{rand_fmt(amount)}", f"+{rand_fmt(amount)}", "0")
    return finish("37_accrued_income_year_end_adjustment_analysis", q, opts, ai, worked, h, d)


def arch_38(seed: int, **kw: Any) -> Dict[str, Any]:
    """38: Income received in advance (deferred revenue): Deferred Income (Liability +), Income (Equity -)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    inc_name = pick(r, ["Rent Income", "Commission Received"])
    amount = r.randint(4, 14) * 1000

    q = (
        f"**{biz}** received **{rand_fmt(amount)}** from a tenant representing rent for the first month of the following financial year. "
        f"How does the year-end adjustment for **income received in advance** affect the accounting equation?"
    )
    correct = f"Liabilities increase by {rand_fmt(amount)} (Income Received in Advance); Owner's Equity decreases by {rand_fmt(amount)} (Income reduced); Assets: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(amount)} (Bank); Owner's Equity decreases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Assets increase by {rand_fmt(amount)}; Liabilities increase by {rand_fmt(amount)}; Equity: 0.",
        f"Liabilities decrease by {rand_fmt(amount)}; Owner's Equity increases by {rand_fmt(amount)}; Assets: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Income Received in Advance Adjustment ({inc_name})**\n\n"
        f"- Double Entry: Dr {inc_name} / Cr Income Received in Advance (Deferred Revenue)\n"
        f"- Account Debited: {inc_name} (Reduces income in current period: -{rand_fmt(amount)} on Equity)\n"
        f"- Account Credited: Income Received in Advance (Current Liability increases: +{rand_fmt(amount)})\n"
        f"- Assets: 0\n"
        f"- Equilibrium: $\\Delta A (0) = \\Delta O (-{rand_fmt(amount)}) + \\Delta L (+{rand_fmt(amount)})$."
    )
    h = make_hints(
        "Money received before the service is provided creates an obligation (Liability +) and removes unearned profit.",
        f"Liabilities: +{rand_fmt(amount)}; Equity: -{rand_fmt(amount)}; Assets: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Income in advance {rand_fmt(amount)}", "JV", "GJ", inc_name, "Income Received in Advance", "0", f"-{rand_fmt(amount)}", f"+{rand_fmt(amount)}")
    return finish("38_income_received_in_advance_deferred_revenue_analysis", q, opts, ai, worked, h, d)


def arch_39(seed: int, **kw: Any) -> Dict[str, Any]:
    """39: Commercial bank loan acquired: Bank (Asset +), Mortgage Loan / Loan (Liability +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(25, 75) * 10000

    q = (
        f"**{biz}** negotiated a 10-year commercial mortgage loan of **{rand_fmt(amount)}** from Standard Bank. "
        f"The proceeds were paid directly into the business bank account. "
        f"What is the effect on the accounting equation?"
    )
    correct = f"Assets increase by {rand_fmt(amount)} (Bank); Liabilities increase by {rand_fmt(amount)} (Mortgage Loan); Owner's Equity: 0."
    wrongs = [
        f"Assets increase by {rand_fmt(amount)}; Owner's Equity increases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Assets: 0; Owner's Equity decreases by {rand_fmt(amount)}; Liabilities increase by {rand_fmt(amount)}.",
        f"Assets decrease by {rand_fmt(amount)}; Liabilities decrease by {rand_fmt(amount)}; Equity: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Acquiring Commercial Long-Term Loan**\n\n"
        f"- Source Doc: Loan Agreement / Bank Statement\n"
        f"- Subsidiary Journal: Cash Receipts Journal (CRJ)\n"
        f"- Debit: Bank (Asset increases: +{rand_fmt(amount)})\n"
        f"- Credit: Mortgage Loan / Long-Term Loan (Non-Current Liability increases: +{rand_fmt(amount)})\n"
        f"- Owner's Equity: 0\n"
        f"- Equilibrium: $\\Delta A (+{rand_fmt(amount)}) = \\Delta O (0) + \\Delta L (+{rand_fmt(amount)})$."
    )
    h = make_hints(
        "A loan puts cash into the bank (Assets +) and creates a debt (Liabilities +).",
        f"Assets: +{rand_fmt(amount)}; Liabilities: +{rand_fmt(amount)}; Equity: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Commercial loan received {rand_fmt(amount)}", "Loan Contract", "CRJ", "Bank", "Loan", f"+{rand_fmt(amount)}", "0", f"+{rand_fmt(amount)}")
    return finish("39_commercial_bank_loan_acquired_tabular_analysis", q, opts, ai, worked, h, d)


def arch_40(seed: int, **kw: Any) -> Dict[str, Any]:
    """40: Loan repayment: capital installment reduces Loan & Bank; interest reduces Equity & Bank."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    capital_inst = r.randint(15, 35) * 1000
    interest = r.randint(3, 9) * 1000
    total_paid = capital_inst + interest

    q = (
        f"**{biz}** paid a total monthly loan installment of **{rand_fmt(total_paid)}** via EFT: "
        f"**{rand_fmt(capital_inst)}** represented capital loan reduction and **{rand_fmt(interest)}** represented interest on loan. "
        f"What is the combined net impact on the accounting equation elements ($A = O + L$)?"
    )
    correct = f"Assets decrease by {rand_fmt(total_paid)} (Bank); Liabilities decrease by {rand_fmt(capital_inst)} (Loan); Owner's Equity decreases by {rand_fmt(interest)} (Interest Expense)."
    wrongs = [
        f"Assets decrease by {rand_fmt(total_paid)}; Liabilities decrease by {rand_fmt(total_paid)}; Owner's Equity: 0.",
        f"Assets decrease by {rand_fmt(total_paid)}; Owner's Equity decreases by {rand_fmt(total_paid)}; Liabilities: 0.",
        f"Assets decrease by {rand_fmt(capital_inst)}; Liabilities decrease by {rand_fmt(interest)}; Owner's Equity: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Compound Loan Installment Analysis**\n\n"
        + md_table(
            ["Installment Portion", "Account Affected", "Element", "Monetary Effect"],
            [
                ["Capital Repayment", "Loan", "Liabilities", f"-{rand_fmt(capital_inst)}"],
                ["Interest on Loan", "Interest Expense", "Owner's Equity", f"-{rand_fmt(interest)}"],
                ["Total Cash Outflow", "Bank", "Assets", f"-{rand_fmt(total_paid)}"],
            ],
        )
        + f"\n\nEquilibrium Check: $\\Delta A (-{rand_fmt(total_paid)}) = \\Delta O (-{rand_fmt(interest)}) + \\Delta L (-{rand_fmt(capital_inst)})$."
    )
    h = make_hints(
        "Capital reduces the liability, while interest is an expense that reduces equity. Bank pays both.",
        f"Assets: -{rand_fmt(total_paid)}; Liabilities: -{rand_fmt(capital_inst)}; Equity: -{rand_fmt(interest)}.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Loan repayment: capital {rand_fmt(capital_inst)} + interest {rand_fmt(interest)}", "EFT", "CPJ", "Loan / Interest Expense", "Bank", f"-{rand_fmt(total_paid)}", f"-{rand_fmt(interest)}", f"-{rand_fmt(capital_inst)}")
    return finish("40_compound_loan_repayment_capital_plus_interest_analysis", q, opts, ai, worked, h, d)


# =====================================================================
# 41–50: MASTER EQUATION GRID, MISSING FIGURES & INTERNAL CONTROL
# =====================================================================

def arch_41(seed: int, **kw: Any) -> Dict[str, Any]:
    """41: Trading stock deficit (shrinkage): Trading Stock (Asset -), Trading Stock Deficit (Equity -)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    deficit = r.randint(3, 12) * 1000

    q = (
        f"A physical stock count at **{biz}** revealed a **trading stock deficit (shrinkage) of {rand_fmt(deficit)}** "
        f"compared to the perpetual inventory records. "
        f"How does the year-end deficit adjustment affect the accounting equation?"
    )
    correct = f"Assets decrease by {rand_fmt(deficit)} (Trading Stock); Owner's Equity decreases by {rand_fmt(deficit)} (Trading Stock Deficit expense); Liabilities: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(deficit)}; Liabilities increase by {rand_fmt(deficit)}; Equity: 0.",
        f"Assets increase by {rand_fmt(deficit)}; Owner's Equity increases by {rand_fmt(deficit)}; Liabilities: 0.",
        f"Assets: 0; Owner's Equity decreases by {rand_fmt(deficit)}; Liabilities decrease by {rand_fmt(deficit)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Trading Stock Deficit Adjustment**\n\n"
        f"- Double Entry: Dr Trading Stock Deficit / Cr Trading Stock\n"
        f"- Debit: Trading Stock Deficit (Operating expense reduces Equity: -{rand_fmt(deficit)})\n"
        f"- Credit: Trading Stock (Asset decreases to actual count: -{rand_fmt(deficit)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (-{rand_fmt(deficit)}) = \\Delta O (-{rand_fmt(deficit)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Stock deficit lowers inventory on hand (Asset -) and is written off as an expense (Equity -).",
        f"Assets: -{rand_fmt(deficit)}; Equity: -{rand_fmt(deficit)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Stock deficit {rand_fmt(deficit)}", "JV", "GJ", "Trading Stock Deficit", "Trading Stock", f"-{rand_fmt(deficit)}", f"-{rand_fmt(deficit)}", "0")
    return finish("41_trading_stock_deficit_shrinkage_tabular_analysis", q, opts, ai, worked, h, d)


def arch_42(seed: int, **kw: Any) -> Dict[str, Any]:
    """42: Trading stock surplus: Trading Stock (Asset +), Trading Stock Surplus (Equity +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    surplus = r.randint(2, 8) * 1000

    q = (
        f"A physical inventory count at **{biz}** revealed a **trading stock surplus of {rand_fmt(surplus)}** "
        f"due to packing errors by suppliers. "
        f"What is the effect of this adjustment on the accounting equation?"
    )
    correct = f"Assets increase by {rand_fmt(surplus)} (Trading Stock); Owner's Equity increases by {rand_fmt(surplus)} (Trading Stock Surplus income); Liabilities: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(surplus)}; Owner's Equity decreases by {rand_fmt(surplus)}; Liabilities: 0.",
        f"Assets increase by {rand_fmt(surplus)}; Liabilities increase by {rand_fmt(surplus)}; Equity: 0.",
        f"Assets: 0; Owner's Equity: 0; Liabilities: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Trading Stock Surplus Adjustment**\n\n"
        f"- Double Entry: Dr Trading Stock / Cr Trading Stock Surplus\n"
        f"- Debit: Trading Stock (Asset increases to actual count: +{rand_fmt(surplus)})\n"
        f"- Credit: Trading Stock Surplus (Operating income expands Equity: +{rand_fmt(surplus)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (+{rand_fmt(surplus)}) = \\Delta O (+{rand_fmt(surplus)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Stock surplus increases physical inventory (Asset +) and generates other operating income (Equity +).",
        f"Assets: +{rand_fmt(surplus)}; Equity: +{rand_fmt(surplus)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Stock surplus {rand_fmt(surplus)}", "JV", "GJ", "Trading Stock", "Trading Stock Surplus", f"+{rand_fmt(surplus)}", f"+{rand_fmt(surplus)}", "0")
    return finish("42_trading_stock_surplus_tabular_analysis", q, opts, ai, worked, h, d)


def arch_43(seed: int, **kw: Any) -> Dict[str, Any]:
    """43: Bad debt recovered: Bank (Asset +), Bad Debts Recovered (Equity +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    customer = pick(r, ["T. Sibiya", "P. Naidoo", "C. Meyer", "J. Van Rooyen"])
    amount = r.randint(2, 8) * 1000

    q = (
        f"**{biz}** received **{rand_fmt(amount)} cash** from former debtor **{customer}**, "
        f"whose account had previously been written off as a bad debt in the prior financial year. "
        "Check how each transaction affects Assets, Owner's Equity, and Liabilities (A = OE + L) and verify debit/credit sides."
    )
    correct = f"Doc: Duplicate Receipt | Journal: CRJ | Dr Bank | Cr Bad Debts Recovered | Assets: +{rand_fmt(amount)} | Equity: +{rand_fmt(amount)} | Liab: 0"
    wrongs = [
        f"Doc: Duplicate Receipt | Journal: CRJ | Dr Bank | Cr Debtors Control | Assets: 0 | Equity: 0 | Liab: 0",
        f"Doc: Journal Voucher | Journal: GJ | Dr Bad Debts Recovered | Cr Bank | Assets: -{rand_fmt(amount)} | Equity: -{rand_fmt(amount)} | Liab: 0",
        f"Doc: Duplicate Receipt | Journal: CRJ | Dr Debtors Control | Cr Bad Debts Recovered | Assets: +{rand_fmt(amount)} | Equity: +{rand_fmt(amount)} | Liab: 0",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Bad Debts Recovered ({customer})**\n\n"
        f"- The customer's account in the Debtors Ledger was already closed to zero in a previous period.\n"
        f"- Cash received cannot be credited to Debtors Control (which would create an incorrect credit balance).\n"
        f"- Account Debited: Bank (Asset increases: +{rand_fmt(amount)})\n"
        f"- Account Credited: Bad Debts Recovered (Other operating income increases Equity: +{rand_fmt(amount)})\n"
        f"- Liabilities: 0."
    )
    h = make_hints(
        "Do NOT credit Debtors Control because the debtor has no active debit balance.",
        "Debit Bank (Asset +); Credit Bad Debts Recovered (Operating Income, Equity +).",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Bad debt recovered {rand_fmt(amount)} from {customer}", "Receipt", "CRJ", "Bank", "Bad Debts Recovered", f"+{rand_fmt(amount)}", f"+{rand_fmt(amount)}", "0")
    return finish("43_bad_debts_recovered_tabular_analysis", q, opts, ai, worked, h, d,
                  ["bad_debts_recovered_credited_to_debtors_control_confusion"])


def arch_44(seed: int, **kw: Any) -> Dict[str, Any]:
    """44: Consumable stores on hand at year-end: Consumable Stores on Hand (Asset +), Consumable Stores (Equity +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(2, 6) * 1000

    q = (
        f"At year-end, packing materials and office stationery (consumable stores) on hand at **{biz}** "
        f"amounted to **{rand_fmt(amount)}**. "
        f"What is the effect of the year-end adjustment on the accounting equation?"
    )
    correct = f"Assets increase by {rand_fmt(amount)} (Consumable Stores on Hand); Owner's Equity increases by {rand_fmt(amount)} (Expense reduced); Liabilities: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(amount)}; Owner's Equity decreases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Liabilities increase by {rand_fmt(amount)}; Owner's Equity decreases by {rand_fmt(amount)}; Assets: 0.",
        f"Assets: 0; Owner's Equity: 0; Liabilities: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Consumable Stores on Hand Adjustment**\n\n"
        f"- Double Entry: Dr Consumable Stores on Hand / Cr Consumable Stores (Expense)\n"
        f"- Debit: Consumable Stores on Hand (Current Asset increases: +{rand_fmt(amount)})\n"
        f"- Credit: Consumable Stores (Reduces operating expense, thereby increasing profit and Equity: +{rand_fmt(amount)})\n"
        f"- Liabilities: 0\n"
        f"- Equilibrium: $\\Delta A (+{rand_fmt(amount)}) = \\Delta O (+{rand_fmt(amount)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Unused consumable stores are assets at year-end, not expenses of the current year.",
        f"Assets: +{rand_fmt(amount)}; Equity: +{rand_fmt(amount)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Consumable stores on hand {rand_fmt(amount)}", "JV", "GJ", "Consumable Stores on Hand", "Consumable Stores", f"+{rand_fmt(amount)}", f"+{rand_fmt(amount)}", "0")
    return finish("44_consumable_stores_on_hand_year_end_analysis", q, opts, ai, worked, h, d)


def arch_45(seed: int, **kw: Any) -> Dict[str, Any]:
    """45: Bank overdraft transition: Favorable balance shifts to overdraft (Current Liability)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    start_bal = r.randint(15, 30) * 1000
    payment = start_bal + r.randint(10, 25) * 1000
    overdraft = payment - start_bal

    q = (
        f"**{biz}** started the month with a favorable bank balance of {rand_fmt(start_bal)} (Current Asset). "
        f"During the month, payments of {rand_fmt(payment)} were processed through the account, "
        f"leaving the bank account overdrawn by **{rand_fmt(overdraft)}**. "
        f"How must the final bank balance be classified and presented in the financial statements?"
    )
    correct = f"Current Liability (Bank Overdraft) of {rand_fmt(overdraft)} — credit balance in General Ledger."
    wrongs = [
        f"Current Asset of -{rand_fmt(overdraft)} under Cash and cash equivalents.",
        f"Non-Current Liability of {rand_fmt(overdraft)} under Long-Term Borrowings.",
        f"Direct deduction from Partner Capital of {rand_fmt(overdraft)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Bank Overdraft Classification**\n\n"
        f"- Opening Bank Balance: +{rand_fmt(start_bal)} (Current Asset)\n"
        f"- Payments Made: -{rand_fmt(payment)}\n"
        f"- Closing Bank Balance: -{rand_fmt(overdraft)} (**Credit Balance in Cash Book**)\n\n"
        f"Under South African curriculum and GAAP standards:\n"
        f"- An overdrawn bank account is an immediate obligation due to the commercial bank.\n"
        f"- It is disclosed on the face of the Balance Sheet under **Current Liabilities: Bank Overdraft**."
    )
    h = make_hints(
        "An overdrawn bank account means the business owes money to the bank on demand.",
        "It is classified as a Current Liability.",
        worked,
    )
    d = build_financial_elements_classification_wheel_svg(r)
    return finish("45_bank_overdraft_transition_and_classification", q, opts, ai, worked, h, d)


def arch_46(seed: int, **kw: Any) -> Dict[str, Any]:
    """46: Correction of errors: Same element posting (zero net effect) vs cross-element correction."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(8, 25) * 1000

    q = (
        f"A purchase of equipment for {rand_fmt(amount)} was incorrectly debited to Repairs & Maintenance "
        f"in the Cash Payments Journal of **{biz}**. "
        f"What is the effect on the accounting equation when this error is corrected via the General Journal?"
    )
    correct = f"Assets increase by {rand_fmt(amount)} (Equipment); Owner's Equity increases by {rand_fmt(amount)} (Repairs expense reversed); Liabilities: 0."
    wrongs = [
        f"Assets: 0 net effect; Owner's Equity: 0; Liabilities: 0.",
        f"Assets decrease by {rand_fmt(amount)}; Owner's Equity decreases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Assets increase by {rand_fmt(amount)}; Liabilities increase by {rand_fmt(amount)}; Equity: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Correction of Error: Capital vs Revenue Expenditure**\n\n"
        f"- Error: Repairs & Maintenance (Expense) was debited instead of Equipment (Asset).\n"
        f"- Correcting Entry (GJ): Dr Equipment / Cr Repairs & Maintenance\n"
        f"- Equation Effect:\n"
        f"  * Assets (Equipment): **+{rand_fmt(amount)}**\n"
        f"  * Owner's Equity (Repairs expense removed, profit increases): **+{rand_fmt(amount)}**\n"
        f"  * Liabilities: **0**\n"
        f"- Equilibrium: $\\Delta A (+{rand_fmt(amount)}) = \\Delta O (+{rand_fmt(amount)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Correcting the error adds an asset (Equipment) and removes an expense (raising profit and equity).",
        f"Assets: +{rand_fmt(amount)}; Equity: +{rand_fmt(amount)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Corrected equipment {rand_fmt(amount)} from repairs", "JV", "GJ", "Equipment", "Repairs & Maintenance", f"+{rand_fmt(amount)}", f"+{rand_fmt(amount)}", "0")
    return finish("46_correction_of_error_capital_vs_revenue_analysis", q, opts, ai, worked, h, d)


def arch_47(seed: int, **kw: Any) -> Dict[str, Any]:
    """47: Missing figure analysis in equation: Given delta A and delta L, calculate delta O (Net Profit)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    delta_a = r.randint(18, 45) * 10000
    delta_l = r.randint(5, 15) * 10000
    delta_o = delta_a - delta_l

    q = (
        f"During the financial year, the Total Assets of **{biz}** ({partners}) increased by **{rand_fmt(delta_a)}**, "
        f"while Total Liabilities increased by **{rand_fmt(delta_l)}**. "
        f"Assuming the partners made no additional capital contributions and no drawings during the year, "
        f"what was the **Net Profit** earned for the year?"
    )
    opts, ai = money_options(r, delta_o, [delta_a + delta_l, delta_a, delta_l + 25000])
    worked = (
        f"**Missing Figure Analysis: Net Profit from Equation Change**\n\n"
        f"- Basic Equation: $\\Delta Assets = \\Delta Owner's Equity + \\Delta Liabilities$\n"
        f"- Transposed: $\\Delta Owner's Equity = \\Delta Assets - \\Delta Liabilities$\n"
        f"- Calculation: {rand_fmt(delta_a)} - {rand_fmt(delta_l)} = **{rand_fmt(delta_o)}**\n\n"
        f"Because there were no capital contributions or drawings, the entire expansion in equity is due to **Net Profit = {rand_fmt(delta_o)}**."
    )
    h = make_hints(
        "Use the formula: Change in Equity = Change in Assets - Change in Liabilities.",
        f"Evaluate {rand_fmt(delta_a)} - {rand_fmt(delta_l)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_accounting_equation_scales_svg(r, delta_a, delta_o, delta_l, biz)
    return finish("47_missing_figure_net_profit_from_equation_change", q, opts, ai, worked, h, d)


def arch_48(seed: int, **kw: Any) -> Dict[str, Any]:
    """48: Multi-column tabular analysis for a bundle of 5 complex mixed transactions."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** recorded 5 transactions during the week:\n"
        f"1. Bought stock on credit: R40 000\n"
        f"2. Cash sales of stock: R30 000 (Cost R18 000)\n"
        f"3. Paid rent via EFT: R12 000\n"
        f"4. Paid creditor via EFT: R25 000\n"
        f"5. Partner drew cash: R5 000\n"
        f"Calculate the **net cumulative change in Total Assets** resulting from all 5 transactions."
    )
    # Txn 1: +40 000
    # Txn 2: +30 000 - 18 000 = +12 000
    # Txn 3: -12 000
    # Txn 4: -25 000
    # Txn 5: -5 000
    # Net: 40000 + 12000 - 12000 - 25000 - 5000 = +10 000
    net_a = 40000 + 12000 - 12000 - 25000 - 5000
    opts, ai = money_options(r, net_a, [net_a + 12000, 40000, net_a - 15000])

    worked = (
        f"**Cumulative Tabular Asset Impact**\n\n"
        + md_table(
            ["Transaction", "Assets Affected", "Monetary Change"],
            [
                ["1. Credit purchase of stock", "Trading Stock (+)", "+R40 000"],
                ["2. Cash sales (Cost R18 000)", "Bank (+R30 000) / Stock (-R18 000)", "+R12 000"],
                ["3. Paid rent via EFT", "Bank (-)", "-R12 000"],
                ["4. Paid creditor via EFT", "Bank (-)", "-R25 000"],
                ["5. Partner cash drawings", "Bank (-)", "-R5 000"],
                ["**Net Cumulative Change in Assets**", "", f"**+{rand_fmt(net_a)}**"],
            ],
        )
    )
    h = make_hints(
        "Trace each transaction's impact on assets (+ or -) and find the net sum.",
        "Evaluate +40 000 + 12 000 - 12 000 - 25 000 - 5 000 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, "Bundle of 5 mixed transactions", "Various", "Mixed", "Various Dr", "Various Cr", f"+{rand_fmt(net_a)}", "-R5 000", "+R15 000")
    return finish("48_multi_column_tabular_analysis_cumulative_bundle", q, opts, ai, worked, h, d)


def arch_49(seed: int, **kw: Any) -> Dict[str, Any]:
    """49: Accounting equation audit: Identifying violations of double-entry rules."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(15, 35) * 1000

    q = (
        f"A trainee bookkeeper at **{biz}** recorded a transaction as follows:\n"
        f"- Transaction: Settled creditor's account of {rand_fmt(amount)} via EFT.\n"
        f"- Bookkeeper's Entry: Debited Bank and Credited Creditors Control.\n"
        f"Identify the error and state the correct double-entry required."
    )
    correct = (
        f"Complete reversal: The bookkeeper should have **Debited Creditors Control** (reducing the liability) "
        f"and **Credited Bank** (reducing the cash asset)."
    )
    wrongs = [
        f"Omission: The bookkeeper should have debited Purchases and credited Sales for {rand_fmt(amount)}.",
        f"Clerical error: The amount should have been doubled to {rand_fmt(amount * 2)}.",
        f"Principle error: Creditors payments must always be posted to the Debtors Journal.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Audit of Bookkeeping Error (Reversal)**\n\n"
        f"- Incorrect Entry Made: Dr Bank {rand_fmt(amount)} / Cr Creditors Control {rand_fmt(amount)}\n"
        f"- Operational Consequence: Shows money entering the bank and debt increasing!\n"
        f"- **Correct Double Entry**: Dr Creditors Control {rand_fmt(amount)} / Cr Bank {rand_fmt(amount)}\n\n"
        f"To rectify the ledger, a General Journal entry of **{rand_fmt(amount * 2)}** is required to reverse the error and post the correct entry."
    )
    h = make_hints(
        "Did paying the creditor increase or decrease the bank? Did it increase or decrease the debt?",
        "Paying cash reduces bank (credit) and reduces debt (debit). The clerk reversed both sides.",
        worked,
    )
    d = build_financial_elements_classification_wheel_svg(r)
    return finish("49_accounting_equation_audit_identifying_reversal_errors", q, opts, ai, worked, h, d)


def arch_50(seed: int, **kw: Any) -> Dict[str, Any]:
    """50: Comprehensive Accounting Equation Master Case: Full equilibrium proof."""
    r = random.Random(seed)
    biz, partners, city = pick(r, BUSINESS_NAMES)
    open_a = 750000
    open_l = 250000
    open_o = 500000

    q = (
        f"**{biz}** ({city}) commenced the year with Total Assets {rand_fmt(open_a)} and Total Liabilities {rand_fmt(open_l)}. "
        f"During the year:\n"
        f"1. Net Profit earned: R140 000\n"
        f"2. Additional capital contributed in cash: R60 000\n"
        f"3. Partner drawings taken: R35 000\n"
        f"4. Commercial loan repaid (capital portion): R50 000\n"
        f"Calculate the **Closing Owner's Equity** and prove that $A = O + L$ balances."
    )
    closing_o = open_o + 140000 + 60000 - 35000  # 665 000
    closing_l = open_l - 50000  # 200 000
    closing_a = closing_o + closing_l  # 865 000

    opts, ai = money_options(r, closing_o, [
        closing_o + 35000,
        open_o + 140000,
        closing_o - 50000,
    ])

    worked = (
        f"**Comprehensive Master Case Proof ($A = O + L$)**\n\n"
        + md_table(
            ["Element", "Opening Balance", "Net Transactions for the Year", "Closing Balance"],
            [
                ["Owner's Equity (O)", rand_fmt(open_o), f"+R140 000 (Profit) +R60 000 (Capital) -R35 000 (Drawings)", f"**{rand_fmt(closing_o)}**"],
                ["Liabilities (L)", rand_fmt(open_l), "-R50 000 (Loan Repayment)", f"**{rand_fmt(closing_l)}**"],
                ["**Total Assets (A = O + L)**", rand_fmt(open_a), f"+R60 000 (Cap) +R140 000 (Profit) -R35 000 (Draw) -R50 000 (Loan)", f"**{rand_fmt(closing_a)}**"],
            ],
        )
        + f"\n\n**Equilibrium Proof**: Closing Assets ({rand_fmt(closing_a)}) = Closing Equity ({rand_fmt(closing_o)}) + Closing Liabilities ({rand_fmt(closing_l)})."
    )
    h = make_hints(
        "Closing Equity = Opening Equity + Profit + Capital - Drawings.",
        f"Evaluate {rand_fmt(open_o)} + R140 000 + R60 000 - R35 000 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_accounting_equation_scales_svg(r, closing_a, closing_o, closing_l, biz)
    return finish("50_comprehensive_accounting_equation_master_case", q, opts, ai, worked, h, d)


_FUNCS = [
    arch_26, arch_27, arch_28, arch_29, arch_30,
    arch_31, arch_32, arch_33, arch_34, arch_35,
    arch_36, arch_37, arch_38, arch_39, arch_40,
    arch_41, arch_42, arch_43, arch_44, arch_45,
    arch_46, arch_47, arch_48, arch_49, arch_50,
]

_KEYS = [
    "26_settlement_discount_allowed_debtor_analysis",
    "27_settlement_discount_received_creditor_analysis",
    "28_overdue_interest_charged_to_debtor_analysis",
    "29_overdue_interest_charged_by_creditor_analysis",
    "30_writing_off_bad_debts_tabular_analysis",
    "31_owner_drawings_of_trading_stock_analysis",
    "32_owner_drawings_of_equipment_analysis",
    "33_owner_contributing_vehicle_as_capital_analysis",
    "34_depreciation_on_tangible_assets_tabular_analysis",
    "35_accrued_expense_year_end_adjustment_analysis",
    "36_prepaid_expense_year_end_adjustment_analysis",
    "37_accrued_income_year_end_adjustment_analysis",
    "38_income_received_in_advance_deferred_revenue_analysis",
    "39_commercial_bank_loan_acquired_tabular_analysis",
    "40_compound_loan_repayment_capital_plus_interest_analysis",
    "41_trading_stock_deficit_shrinkage_tabular_analysis",
    "42_trading_stock_surplus_tabular_analysis",
    "43_bad_debts_recovered_tabular_analysis",
    "44_consumable_stores_on_hand_year_end_analysis",
    "45_bank_overdraft_transition_and_classification",
    "46_correction_of_error_capital_vs_revenue_analysis",
    "47_missing_figure_net_profit_from_equation_change",
    "48_multi_column_tabular_analysis_cumulative_bundle",
    "49_accounting_equation_audit_identifying_reversal_errors",
    "50_comprehensive_accounting_equation_master_case",
]

BUILDERS_26_50: Dict[str, Callable[..., Dict[str, Any]]] = dict(zip(_KEYS, _FUNCS))
SUBSKILLS_26_50: List[str] = list(_KEYS)

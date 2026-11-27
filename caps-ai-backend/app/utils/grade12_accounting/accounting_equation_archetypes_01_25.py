"""Grade 12 Accounting Term 1 Topic 4: The accounting equation.
Archetypes 01 through 25 (Pillars 1 & 2: Corporate Share Capital, Tax, Dividends, Fixed Assets & Borrowings).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.accounting_equation_common import (
    change_fmt,
    make_equation_question,
    num_fmt,
    rand_fmt,
)


def _b01_share_capital_issue(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    num_shares = rng.randint(2, 6) * 100_000
    price = rng.choice([5, 6, 7, 8])
    total_val = num_shares * price

    prompt = (
        f"Kagiso Technologies Ltd issued {num_fmt(num_shares)} new ordinary shares to the public at R{price} per share. "
        f"The full subscription amount of {rand_fmt(total_val)} was received via EFT and deposited directly into the company's bank account.\n\n"
        f"Refer to the accounting equation matrix diagram. Analyze the impact of this share issue on the accounting equation (A = O + L)."
    )
    correct = f"Assets: +{rand_fmt(total_val)} | Owners' Equity: +{rand_fmt(total_val)} | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(total_val)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(total_val)}",
        f"Assets: 0 | Owners' Equity: +{rand_fmt(total_val)} | Liabilities: -{rand_fmt(total_val)}",
        f"Assets: -{rand_fmt(total_val)} | Owners' Equity: +{rand_fmt(total_val)} | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Bank (Asset) increases by {rand_fmt(total_val)} (+{rand_fmt(total_val)}).",
        f"Credit Account: Ordinary Share Capital (Owners' Equity) increases by {rand_fmt(total_val)} (+{rand_fmt(total_val)}).",
        f"Liabilities: No change (0).",
        f"Equation Equilibrium: +{rand_fmt(total_val)} (A) = +{rand_fmt(total_val)} (O) + 0 (L).",
    ]
    hints = [
        "Money received into the bank account increases Assets.",
        "Issuing new shares increases Ordinary Share Capital in Owners' Equity.",
        f"Both Assets and Owners' Equity increase by {rand_fmt(total_val)}.",
    ]
    return make_equation_question(
        "01_share_capital_issue_cash_equity",
        "Issue of Ordinary Shares for Cash",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Issue of Ordinary Shares for Cash", total_val, total_val, 0),
        misconception_tags=["share_capital_liability_error", "bank_debit_asset_increase"],
    )


def _b02_share_issue_expenses(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    expense_amount = rng.randint(15, 45) * 1_000

    prompt = (
        f"In connection with a public share offering, Tshwane Energy Ltd paid underwriters and advertising consultants "
        f"{rand_fmt(expense_amount)} via electronic funds transfer (EFT).\n\n"
        f"Analyze the impact of paying these share issue expenses on the accounting equation (A = O + L)."
    )
    correct = f"Assets: -{rand_fmt(expense_amount)} | Owners' Equity: -{rand_fmt(expense_amount)} | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(expense_amount)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(expense_amount)}",
        f"Assets: +{rand_fmt(expense_amount)} | Owners' Equity: -{rand_fmt(expense_amount)} | Liabilities: 0",
        f"Assets: -{rand_fmt(expense_amount)} | Owners' Equity: +{rand_fmt(expense_amount)} | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Share Issue Expenses / Retained Income decreases Owners' Equity by {rand_fmt(expense_amount)} (-{rand_fmt(expense_amount)}).",
        f"Credit Account: Bank (Asset) decreases by {rand_fmt(expense_amount)} (-{rand_fmt(expense_amount)}).",
        f"Liabilities: No change (0).",
        f"Equation: -{rand_fmt(expense_amount)} (A) = -{rand_fmt(expense_amount)} (O) + 0 (L).",
    ]
    hints = [
        "Paying cash from the bank reduces Assets.",
        "Share issue expenses reduce Owners' Equity.",
        f"Both Assets and Equity decrease by {rand_fmt(expense_amount)}.",
    ]
    return make_equation_question(
        "02_share_issue_expenses_bank_equity",
        "Share Issue Expenses Payment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Payment of Share Issue Expenses", -expense_amount, -expense_amount, 0),
        misconception_tags=["share_issue_expenses_asset_error", "bank_credit_asset_reduction"],
    )


def _b03_share_buyback_average(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    num_shares = rng.randint(4, 9) * 10_000
    avg_price = rng.choice([5, 6, 7])
    cap_val = num_shares * avg_price

    prompt = (
        f"Durban Cold Storage Ltd repurchased {num_fmt(num_shares)} ordinary shares from a shareholder at the exact "
        f"weighted average issue price of R{avg_price} per share (total paid: {rand_fmt(cap_val)} via EFT).\n\n"
        f"Refer to the accounting equation analysis diagram. State the impact of this buy-back on the accounting equation."
    )
    correct = f"Assets: -{rand_fmt(cap_val)} | Owners' Equity: -{rand_fmt(cap_val)} | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(cap_val)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(cap_val)}",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(cap_val)} | Liabilities: +{rand_fmt(cap_val)}",
        f"Assets: +{rand_fmt(cap_val)} | Owners' Equity: -{rand_fmt(cap_val)} | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Ordinary Share Capital (Equity) decreases by {rand_fmt(cap_val)} (-{rand_fmt(cap_val)}).",
        f"Credit Account: Bank (Asset) decreases by {rand_fmt(cap_val)} (-{rand_fmt(cap_val)}).",
        f"Liabilities: No change (0).",
        f"Equilibrium: -{rand_fmt(cap_val)} (A) = -{rand_fmt(cap_val)} (O) + 0 (L).",
    ]
    hints = [
        "The EFT payment out of the bank reduces Bank (Assets).",
        "Repurchasing shares cancels share capital, reducing Owners' Equity.",
        f"Both Assets and Owners' Equity decrease by {rand_fmt(cap_val)}.",
    ]
    return make_equation_question(
        "03_share_buyback_average_price_capital_reduction",
        "Share Buy-Back at Average Issue Price",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Share Buy-Back at Average Price", -cap_val, -cap_val, 0),
        misconception_tags=["buyback_liability_reduction_error", "share_capital_reduction_debit"],
    )


def _b04_share_buyback_premium(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    num_shares = rng.randint(2, 5) * 10_000
    avg_price = 6
    repurchase_price = 9
    total_paid = num_shares * repurchase_price
    cap_portion = num_shares * avg_price
    premium_portion = num_shares * (repurchase_price - avg_price)

    prompt = (
        f"Witbank Coal Ltd repurchased {num_fmt(num_shares)} shares at R{repurchase_price} each (total {rand_fmt(total_paid)}). "
        f"The average issue price was R{avg_price} per share ({rand_fmt(cap_portion)} debited to Ordinary Share Capital and "
        f"{rand_fmt(premium_portion)} debited to Retained Income).\n\n"
        f"Analyze the overall net effect of this transaction on the accounting equation (A = O + L)."
    )
    correct = f"Assets: -{rand_fmt(total_paid)} | Owners' Equity: -{rand_fmt(total_paid)} | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(total_paid)} | Owners' Equity: -{rand_fmt(cap_portion)} | Liabilities: -{rand_fmt(premium_portion)}",
        f"Assets: -{rand_fmt(cap_portion)} | Owners' Equity: -{rand_fmt(total_paid)} | Liabilities: +{rand_fmt(premium_portion)}",
        f"Assets: -{rand_fmt(total_paid)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(total_paid)}",
    ]
    sol = [
        f"Bank (Asset) decreases by the total cash paid: -{rand_fmt(total_paid)}.",
        f"Ordinary Share Capital decreases by {rand_fmt(cap_portion)} AND Retained Income decreases by {rand_fmt(premium_portion)}.",
        f"Total Owners' Equity decrease = -{rand_fmt(cap_portion)} + (-{rand_fmt(premium_portion)}) = -{rand_fmt(total_paid)}.",
        f"Liabilities: No change (0).",
        f"Equation: -{rand_fmt(total_paid)} (A) = -{rand_fmt(total_paid)} (O) + 0 (L).",
    ]
    hints = [
        "Both Ordinary Share Capital and Retained Income are part of Owners' Equity.",
        "Total cash paid leaves the bank, reducing Assets by the full repurchase amount.",
        f"Both Assets and Owners' Equity decrease by the full {rand_fmt(total_paid)}.",
    ]
    return make_equation_question(
        "04_share_buyback_premium_retained_income_reduction",
        "Share Buy-Back with Premium on Retained Income",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Share Buy-Back Premium", -total_paid, -total_paid, 0),
        misconception_tags=["buyback_premium_liability_confusion", "equity_components_combined_effect"],
    )


def _b05_provisional_tax_first(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    tax_paid = rng.randint(40, 85) * 1_000

    prompt = (
        f"On 31 August 2024, Polokwane Logistics Ltd made its first provisional tax payment of {rand_fmt(tax_paid)} via EFT to SARS.\n\n"
        f"Assuming the company treats the SARS account as a current liability or current asset clearing account, "
        f"how does this payment affect the accounting equation?"
    )
    correct = f"Assets: -{rand_fmt(tax_paid)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(tax_paid)}"
    distractors = [
        f"Assets: -{rand_fmt(tax_paid)} | Owners' Equity: -{rand_fmt(tax_paid)} | Liabilities: 0",
        f"Assets: +{rand_fmt(tax_paid)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(tax_paid)}",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(tax_paid)} | Liabilities: +{rand_fmt(tax_paid)}",
    ]
    sol = [
        f"Debit Account: SARS (Income Tax) debited by {rand_fmt(tax_paid)} (reducing tax liability or creating an asset).",
        f"Credit Account: Bank (Asset) credited by {rand_fmt(tax_paid)} (Asset decreases by {rand_fmt(tax_paid)}).",
        f"Owners' Equity: No effect at the time of provisional payment (tax expense is only assessed at year-end).",
        f"Equation: -{rand_fmt(tax_paid)} (A) = 0 (O) + (-{rand_fmt(tax_paid)}) (L).",
    ]
    hints = [
        "Provisional tax payments reduce the Bank (Assets).",
        "Provisional payments debit the SARS account, reducing tax liabilities to SARS.",
        "Tax expense only affects Owners' Equity when the final assessment is recorded at year-end.",
    ]
    return make_equation_question(
        "05_provisional_tax_first_payment_bank_sars",
        "First Provisional Tax Payment to SARS",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Provisional Tax Payment", -tax_paid, 0, -tax_paid),
        misconception_tags=["provisional_tax_immediate_expense_error", "sars_account_nature"],
    )


def _b06_provisional_tax_second(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    tax_paid = rng.randint(45, 95) * 1_000

    prompt = (
        f"On 28 February 2024, Highveld Engineering Ltd paid its second provisional income tax payment of {rand_fmt(tax_paid)} "
        f"to the South African Revenue Service (SARS).\n\n"
        f"State the general ledger double entry and the corresponding impact on the accounting equation."
    )
    correct = f"Debit: SARS (Income Tax), Credit: Bank | Assets: -{rand_fmt(tax_paid)}, Liabilities: -{rand_fmt(tax_paid)}"
    distractors = [
        f"Debit: Income Tax Expense, Credit: Bank | Assets: -{rand_fmt(tax_paid)}, Owners' Equity: -{rand_fmt(tax_paid)}",
        f"Debit: Bank, Credit: SARS (Income Tax) | Assets: +{rand_fmt(tax_paid)}, Liabilities: +{rand_fmt(tax_paid)}",
        f"Debit: Retained Income, Credit: SARS | Owners' Equity: -{rand_fmt(tax_paid)}, Liabilities: +{rand_fmt(tax_paid)}",
    ]
    sol = [
        f"Debit Account: SARS (Income Tax) is debited to record payments on account.",
        f"Credit Account: Bank (Asset) is credited for money flowing out.",
        f"Impact: Assets decrease (-{rand_fmt(tax_paid)}) and Liabilities decrease (-{rand_fmt(tax_paid)}).",
    ]
    hints = [
        "Payment is made from Bank (Credit Bank).",
        "The provisional payment is debited to the SARS (Income Tax) account.",
        f"Assets and Liabilities both decrease by {rand_fmt(tax_paid)}.",
    ]
    return make_equation_question(
        "06_provisional_tax_second_payment_bank_sars",
        "Second Provisional Tax Payment Double Entry",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Second Provisional Tax Payment", -tax_paid, 0, -tax_paid),
        misconception_tags=["tax_expense_vs_provisional_payment", "sars_ledger_double_entry"],
    )


def _b07_final_income_tax_assessment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    assessed_tax = rng.randint(12, 30) * 10_000

    prompt = (
        f"At year-end 28 February 2024, the final corporate income tax assessment of Stellenbosch Cellars Ltd "
        f"was finalized at {rand_fmt(assessed_tax)} for the year.\n\n"
        f"Analyze the impact of recording this final income tax assessment on the accounting equation (A = O + L)."
    )
    correct = f"Assets: 0 | Owners' Equity: -{rand_fmt(assessed_tax)} | Liabilities: +{rand_fmt(assessed_tax)}"
    distractors = [
        f"Assets: -{rand_fmt(assessed_tax)} | Owners' Equity: -{rand_fmt(assessed_tax)} | Liabilities: 0",
        f"Assets: -{rand_fmt(assessed_tax)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(assessed_tax)}",
        f"Assets: 0 | Owners' Equity: +{rand_fmt(assessed_tax)} | Liabilities: -{rand_fmt(assessed_tax)}",
    ]
    sol = [
        f"Debit Account: Income Tax (Expense) increases, reducing Owners' Equity by {rand_fmt(assessed_tax)} (-{rand_fmt(assessed_tax)}).",
        f"Credit Account: SARS (Income Tax) credited for the liability owing: Liabilities increase by {rand_fmt(assessed_tax)} (+{rand_fmt(assessed_tax)}).",
        f"Assets: No immediate cash is transferred (0).",
        f"Equation: 0 (A) = -{rand_fmt(assessed_tax)} (O) + (+{rand_fmt(assessed_tax)}) (L).",
    ]
    hints = [
        "Income tax expense reduces net profit and therefore reduces Owners' Equity.",
        "The corresponding credit to the SARS account creates a liability.",
        "Assets are unaffected until the balance is paid.",
    ]
    return make_equation_question(
        "07_final_income_tax_assessment_expense_and_liability",
        "Income Tax Assessment Accounting Equation Impact",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Final Tax Assessment", 0, -assessed_tax, assessed_tax),
        misconception_tags=["tax_assessment_immediate_asset_reduction", "tax_liability_credit"],
    )


def _b08_interim_dividend_paid(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    div_amount = rng.randint(30, 80) * 1_000

    prompt = (
        f"On 31 August 2024, the directors of Nelspruit Fruit Ltd declared and immediately paid an interim dividend "
        f"of {rand_fmt(div_amount)} directly into shareholders' bank accounts.\n\n"
        f"What is the impact of this transaction on the accounting equation?"
    )
    correct = f"Assets: -{rand_fmt(div_amount)} | Owners' Equity: -{rand_fmt(div_amount)} | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(div_amount)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(div_amount)}",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(div_amount)} | Liabilities: +{rand_fmt(div_amount)}",
        f"Assets: -{rand_fmt(div_amount)} | Owners' Equity: +{rand_fmt(div_amount)} | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Dividends on Ordinary Shares / Retained Income reduces Owners' Equity (-{rand_fmt(div_amount)}).",
        f"Credit Account: Bank (Asset) reduces cash (-{rand_fmt(div_amount)}).",
        f"Liabilities: 0 (since it was paid immediately, no liability remains).",
        f"Equation: -{rand_fmt(div_amount)} (A) = -{rand_fmt(div_amount)} (O) + 0 (L).",
    ]
    hints = [
        "Payment directly from bank reduces Assets.",
        "Dividends reduce retained earnings in Owners' Equity.",
        f"Both Assets and Owners' Equity decrease by {rand_fmt(div_amount)}.",
    ]
    return make_equation_question(
        "08_interim_dividend_declared_and_paid",
        "Interim Dividend Declared and Paid",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Interim Dividend Paid", -div_amount, -div_amount, 0),
        misconception_tags=["interim_dividend_liability_retention_error", "bank_payment_equity_reduction"],
    )


def _b09_final_dividend_declared(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    final_div = rng.randint(50, 120) * 1_000

    prompt = (
        f"On 28 February 2024, the directors of Karoo Mutton Ltd declared a final dividend of {rand_fmt(final_div)}, "
        f"payable to registered shareholders on 25 March 2024.\n\n"
        f"Analyze the effect of declaring this final dividend on the accounting equation on 28 February 2024."
    )
    correct = f"Assets: 0 | Owners' Equity: -{rand_fmt(final_div)} | Liabilities: +{rand_fmt(final_div)}"
    distractors = [
        f"Assets: -{rand_fmt(final_div)} | Owners' Equity: -{rand_fmt(final_div)} | Liabilities: 0",
        f"Assets: -{rand_fmt(final_div)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(final_div)}",
        f"Assets: 0 | Owners' Equity: +{rand_fmt(final_div)} | Liabilities: -{rand_fmt(final_div)}",
    ]
    sol = [
        f"Debit Account: Dividends on Ordinary Shares reduces Retained Income in Owners' Equity (-{rand_fmt(final_div)}).",
        f"Credit Account: Shareholders for Dividends creates a Current Liability (+{rand_fmt(final_div)}).",
        f"Assets: 0 (cash has not yet been paid).",
        f"Equilibrium: 0 (A) = -{rand_fmt(final_div)} (O) + (+{rand_fmt(final_div)}) (L).",
    ]
    hints = [
        "A declared but unpaid dividend creates a current liability: Shareholders for Dividends.",
        "The dividend declaration reduces Retained Income in Owners' Equity.",
        "Assets do not change until payment is made next month.",
    ]
    return make_equation_question(
        "09_final_dividend_declared_unpaid_liability",
        "Final Dividend Declared at Year-End",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Final Dividend Declared", 0, -final_div, final_div),
        misconception_tags=["final_dividend_immediate_cash_outflow", "shareholders_for_dividends_liability"],
    )


def _b10_settlement_of_shareholders_dividends(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    settlement = rng.randint(40, 95) * 1_000

    prompt = (
        f"On 25 March 2024, Karoo Mutton Ltd paid the previously declared final dividend of {rand_fmt(settlement)} "
        f"to shareholders via bulk electronic funds transfer (EFT).\n\n"
        f"State the impact of settling the Shareholders for Dividends liability on the accounting equation."
    )
    correct = f"Assets: -{rand_fmt(settlement)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(settlement)}"
    distractors = [
        f"Assets: -{rand_fmt(settlement)} | Owners' Equity: -{rand_fmt(settlement)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(settlement)} | Liabilities: +{rand_fmt(settlement)}",
        f"Assets: +{rand_fmt(settlement)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(settlement)}",
    ]
    sol = [
        f"Debit Account: Shareholders for Dividends (Liability) decreases (-{rand_fmt(settlement)}).",
        f"Credit Account: Bank (Asset) decreases (-{rand_fmt(settlement)}).",
        f"Owners' Equity: 0 (Owners' equity was already reduced when the dividend was declared).",
        f"Equation: -{rand_fmt(settlement)} (A) = 0 (O) + (-{rand_fmt(settlement)}) (L).",
    ]
    hints = [
        "Paying off an existing liability reduces Liabilities and reduces Bank (Assets).",
        "Owners' Equity is unaffected now because it was already debited when the dividend was declared.",
        f"Both Assets and Liabilities decrease by {rand_fmt(settlement)}.",
    ]
    return make_equation_question(
        "10_settlement_of_shareholders_for_dividends",
        "Settlement of Shareholders for Dividends",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Settlement of Dividend Liability", -settlement, 0, -settlement),
        misconception_tags=["double_counting_dividend_in_equity", "liability_settlement_impact"],
    )


def _b11_directors_fees_accrual(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    fees = rng.randint(25, 65) * 1_000

    prompt = (
        f"At year-end 28 February 2024, directors' fees of {rand_fmt(fees)} for February were still owing to the directors "
        f"of Kimberley Holdings Ltd.\n\n"
        f"Analyze the effect of this accrued expense adjustment on the accounting equation."
    )
    correct = f"Assets: 0 | Owners' Equity: -{rand_fmt(fees)} | Liabilities: +{rand_fmt(fees)}"
    distractors = [
        f"Assets: -{rand_fmt(fees)} | Owners' Equity: -{rand_fmt(fees)} | Liabilities: 0",
        f"Assets: +{rand_fmt(fees)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(fees)}",
        f"Assets: 0 | Owners' Equity: +{rand_fmt(fees)} | Liabilities: -{rand_fmt(fees)}",
    ]
    sol = [
        f"Debit Account: Directors' Fees (Expense) increases, reducing Owners' Equity (-{rand_fmt(fees)}).",
        f"Credit Account: Accrued Expenses / Creditors (Liability) increases (+{rand_fmt(fees)}).",
        f"Assets: 0.",
        f"Equation: 0 (A) = -{rand_fmt(fees)} (O) + (+{rand_fmt(fees)}) (L).",
    ]
    hints = [
        "Unpaid expenses are recorded as Accrued Expenses (a Liability).",
        "The expense reduces net profit and therefore reduces Owners' Equity.",
        "Assets do not change.",
    ]
    return make_equation_question(
        "11_directors_fees_accrual_adjustment",
        "Directors' Fees Accrual Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Accrued Directors Fees", 0, -fees, fees),
        misconception_tags=["accrued_expense_asset_confusion", "directors_fees_liability_credit"],
    )


def _b12_audit_fees_provision(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    audit_fee = rng.randint(35, 75) * 1_000

    prompt = (
        f"The external auditors of Gauteng Minerals Ltd submitted a provisional invoice of {rand_fmt(audit_fee)} for the "
        f"completion of the statutory financial audit, unpaid at financial year-end.\n\n"
        f"State the double entry and impact on the accounting equation."
    )
    correct = f"Debit: Audit Fees, Credit: Accrued Expenses | Equity: -{rand_fmt(audit_fee)}, Liabilities: +{rand_fmt(audit_fee)}"
    distractors = [
        f"Debit: Accrued Expenses, Credit: Audit Fees | Equity: +{rand_fmt(audit_fee)}, Liabilities: -{rand_fmt(audit_fee)}",
        f"Debit: Audit Fees, Credit: Bank | Assets: -{rand_fmt(audit_fee)}, Equity: -{rand_fmt(audit_fee)}",
        f"Debit: Audit Fees, Credit: Creditors Control | Assets: +{rand_fmt(audit_fee)}, Liabilities: +{rand_fmt(audit_fee)}",
    ]
    sol = [
        f"Debit Account: Audit Fees (Expense) reduces Owners' Equity (-{rand_fmt(audit_fee)}).",
        f"Credit Account: Accrued Expenses (Current Liability) increases (+{rand_fmt(audit_fee)}).",
        f"Impact: Assets 0, Owners' Equity -{rand_fmt(audit_fee)}, Liabilities +{rand_fmt(audit_fee)}.",
    ]
    hints = [
        "Audit fees incurred must be debited to Audit Fees (Expense).",
        "Because it is unpaid, credit Accrued Expenses (Liability).",
        f"Equity decreases and Liabilities increase by {rand_fmt(audit_fee)}.",
    ]
    return make_equation_question(
        "12_audit_fees_provision_and_accrual",
        "Audit Fees Accrual Double Entry",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Accrued Audit Fees", 0, -audit_fee, audit_fee),
        misconception_tags=["audit_fees_prepayment_error", "accrued_audit_fee_credit"],
    )


def _b13_salaries_accrual(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    net_salaries = rng.randint(45, 90) * 1_000
    deductions = rng.randint(15, 30) * 1_000
    gross = net_salaries + deductions

    prompt = (
        f"On 28 February 2024, salaries for the month were processed but not yet paid to employees:\n"
        f"- Net salaries owing to employees: {rand_fmt(net_salaries)}\n"
        f"- Payroll deductions (PAYE, UIF, Medical Aid) owing to third parties: {rand_fmt(deductions)}\n\n"
        f"Total Gross Salaries expense: {rand_fmt(gross)}.\n\n"
        f"Analyze the overall effect on the accounting equation (A = O + L)."
    )
    correct = f"Assets: 0 | Owners' Equity: -{rand_fmt(gross)} | Liabilities: +{rand_fmt(gross)}"
    distractors = [
        f"Assets: -{rand_fmt(gross)} | Owners' Equity: -{rand_fmt(gross)} | Liabilities: 0",
        f"Assets: -{rand_fmt(net_salaries)} | Owners' Equity: -{rand_fmt(gross)} | Liabilities: +{rand_fmt(deductions)}",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(net_salaries)} | Liabilities: +{rand_fmt(net_salaries)}",
    ]
    sol = [
        f"Gross Salaries expense debited: reduces Owners' Equity by {rand_fmt(gross)} (-{rand_fmt(gross)}).",
        f"Creditors for Salaries ({rand_fmt(net_salaries)}) + SARS/Pension/UIF payables ({rand_fmt(deductions)}) increase Liabilities by {rand_fmt(gross)} (+{rand_fmt(gross)}).",
        f"Assets: 0 (cash has not yet been disbursed).",
        f"Equation: 0 (A) = -{rand_fmt(gross)} (O) + (+{rand_fmt(gross)}) (L).",
    ]
    hints = [
        "Gross salaries represents the full employment expense reducing Owners' Equity.",
        "Both net salaries and third-party deductions are liabilities until paid.",
        "Total liabilities increase by the full gross salaries amount.",
    ]
    return make_equation_question(
        "13_salaries_and_employer_contributions_accrual",
        "Salaries and Payroll Deductions Accrual",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Salaries Accrual", 0, -gross, gross),
        misconception_tags=["net_vs_gross_salaries_equity_error", "payroll_liabilities_aggregation"],
    )


def _b14_paye_uif_payment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    paye_amount = rng.randint(20, 55) * 1_000

    prompt = (
        f"On 7 March 2024, Pretoria Engineering Ltd paid {rand_fmt(paye_amount)} to SARS via eFiling representing "
        f"employee PAYE and UIF deductions withheld in February.\n\n"
        f"Analyze the effect of this statutory payment on the accounting equation."
    )
    correct = f"Assets: -{rand_fmt(paye_amount)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(paye_amount)}"
    distractors = [
        f"Assets: -{rand_fmt(paye_amount)} | Owners' Equity: -{rand_fmt(paye_amount)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(paye_amount)} | Liabilities: +{rand_fmt(paye_amount)}",
        f"Assets: +{rand_fmt(paye_amount)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(paye_amount)}",
    ]
    sol = [
        f"Debit Account: SARS (PAYE / UIF) liability decreases (-{rand_fmt(paye_amount)}).",
        f"Credit Account: Bank (Asset) decreases (-{rand_fmt(paye_amount)}).",
        f"Owners' Equity: 0 (the expense was already recognized in February when salaries were incurred).",
        f"Equation: -{rand_fmt(paye_amount)} (A) = 0 (O) + (-{rand_fmt(paye_amount)}) (L).",
    ]
    hints = [
        "Paying off payroll taxes reduces Bank (Assets).",
        "It settles an existing liability to SARS (reduces Liabilities).",
        "Owners' Equity is unaffected now because salaries expense was already debited earlier.",
    ]
    return make_equation_question(
        "14_sars_paye_uif_sdl_payment_settlement",
        "SARS Payroll Deductions Settlement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("PAYE Settlement", -paye_amount, 0, -paye_amount),
        misconception_tags=["payroll_tax_second_expense_error", "statutory_liability_payment"],
    )


def _b15_csi_donation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    donation = rng.randint(10, 40) * 1_000

    prompt = (
        f"Rustenburg Mines Ltd made a corporate social investment (CSI) donation of {rand_fmt(donation)} cash to a local "
        f"community youth clinic via electronic bank transfer.\n\n"
        f"What is the impact of this donation on the accounting equation?"
    )
    correct = f"Assets: -{rand_fmt(donation)} | Owners' Equity: -{rand_fmt(donation)} | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(donation)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(donation)}",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(donation)} | Liabilities: +{rand_fmt(donation)}",
        f"Assets: +{rand_fmt(donation)} | Owners' Equity: -{rand_fmt(donation)} | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Donations (Operating Expense) reduces Owners' Equity (-{rand_fmt(donation)}).",
        f"Credit Account: Bank (Asset) reduces cash (-{rand_fmt(donation)}).",
        f"Liabilities: No change (0).",
        f"Equation: -{rand_fmt(donation)} (A) = -{rand_fmt(donation)} (O) + 0 (L).",
    ]
    hints = [
        "Donations are an operating expense, reducing Owners' Equity.",
        "Cash leaving the bank reduces Assets.",
        f"Both Assets and Owners' Equity decrease by {rand_fmt(donation)}.",
    ]
    return make_equation_question(
        "15_corporate_social_responsibility_donation_cash",
        "Corporate Social Investment Donation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("CSI Donation", -donation, -donation, 0),
        misconception_tags=["donation_asset_misconception", "operating_expense_equity_debit"],
    )


def _b16_fixed_asset_purchase_cash(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.randint(25, 65) * 10_000

    prompt = (
        f"Zululand Freight Ltd purchased a new delivery truck for {rand_fmt(cost)} and paid immediately by bank EFT.\n\n"
        f"Analyze the effect of this transaction on the accounting equation."
    )
    correct = f"Assets: +{rand_fmt(cost)} and -{rand_fmt(cost)} (Net: 0) | Owners' Equity: 0 | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(cost)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(cost)}",
        f"Assets: -{rand_fmt(cost)} | Owners' Equity: -{rand_fmt(cost)} | Liabilities: 0",
        f"Assets: +{rand_fmt(cost)} | Owners' Equity: +{rand_fmt(cost)} | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Vehicles (Asset) increases (+{rand_fmt(cost)}).",
        f"Credit Account: Bank (Asset) decreases (-{rand_fmt(cost)}).",
        f"Net change in Assets = +{rand_fmt(cost)} - {rand_fmt(cost)} = 0.",
        f"Owners' Equity: 0 | Liabilities: 0.",
    ]
    hints = [
        "This is an asset-swap transaction.",
        "Vehicles increases, while Bank decreases by the identical amount.",
        "Total Assets, Owners' Equity, and Liabilities remain unchanged overall.",
    ]
    return make_equation_question(
        "16_fixed_asset_purchase_cash",
        "Fixed Asset Purchase for Cash (Asset Swap)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Asset Purchase for Cash", 0, 0, 0),
        misconception_tags=["asset_swap_equity_expense_error", "vehicles_debit_bank_credit"],
    )


def _b17_fixed_asset_purchase_credit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    equip_cost = rng.randint(15, 45) * 10_000

    prompt = (
        f"Cape Town Bakery Ltd bought specialized baking ovens costing {rand_fmt(equip_cost)} on credit from Bakery Equipment Suppliers.\n\n"
        f"Analyze the impact on the accounting equation (A = O + L)."
    )
    correct = f"Assets: +{rand_fmt(equip_cost)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(equip_cost)}"
    distractors = [
        f"Assets: +{rand_fmt(equip_cost)} | Owners' Equity: -{rand_fmt(equip_cost)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(equip_cost)} | Liabilities: +{rand_fmt(equip_cost)}",
        f"Assets: +{rand_fmt(equip_cost)} and -{rand_fmt(equip_cost)} (Net: 0) | Owners' Equity: 0 | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Equipment (Asset) increases (+{rand_fmt(equip_cost)}).",
        f"Credit Account: Creditors Control (Liability) increases (+{rand_fmt(equip_cost)}).",
        f"Owners' Equity: 0.",
        f"Equation: +{rand_fmt(equip_cost)} (A) = 0 (O) + (+{rand_fmt(equip_cost)}) (L).",
    ]
    hints = [
        "Equipment is an asset and increases.",
        "Purchasing on credit means a creditor is owed money, increasing Liabilities.",
        f"Both Assets and Liabilities increase by {rand_fmt(equip_cost)}.",
    ]
    return make_equation_question(
        "17_fixed_asset_purchase_credit",
        "Fixed Asset Purchase on Credit",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Credit Purchase of Equipment", equip_cost, 0, equip_cost),
        misconception_tags=["fixed_asset_credit_purchase_expense_error", "creditors_control_credit"],
    )


def _b18_land_extension_capitalised(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    extension_cost = rng.randint(30, 80) * 10_000

    prompt = (
        f"Bloemfontein Coldstores Ltd paid building contractor WBHO {rand_fmt(extension_cost)} via bank EFT to construct "
        f"an additional cold storage chamber on its existing property.\n\n"
        f"State the effect of capitalising this building improvement on the accounting equation."
    )
    correct = f"Assets: +{rand_fmt(extension_cost)} and -{rand_fmt(extension_cost)} (Net: 0) | Owners' Equity: 0 | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(extension_cost)} | Owners' Equity: -{rand_fmt(extension_cost)} | Liabilities: 0",
        f"Assets: +{rand_fmt(extension_cost)} | Owners' Equity: +{rand_fmt(extension_cost)} | Liabilities: 0",
        f"Assets: +{rand_fmt(extension_cost)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(extension_cost)}",
    ]
    sol = [
        f"Debit Account: Land and Buildings (Asset) increases by {rand_fmt(extension_cost)}.",
        f"Credit Account: Bank (Asset) decreases by {rand_fmt(extension_cost)}.",
        f"Net change in Assets = 0.",
        f"Owners' Equity and Liabilities are unaffected (0).",
    ]
    hints = [
        "Improvements that extend the capacity of a building are capital expenditure (debited to Land and Buildings).",
        "The EFT payment out of the bank reduces Bank (Asset).",
        "Total Assets exchange form, resulting in zero net change.",
    ]
    return make_equation_question(
        "18_land_and_buildings_capitalised_improvement",
        "Capitalised Building Extension Asset Swap",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Building Extension", 0, 0, 0),
        misconception_tags=["capital_expenditure_repairs_expense_error", "land_and_buildings_debit"],
    )


def _b19_depreciation_vehicles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    dep_amount = rng.randint(25, 75) * 1_000

    prompt = (
        f"Depreciation of {rand_fmt(dep_amount)} on delivery vehicles was calculated and brought into account at year-end.\n\n"
        f"Analyze the impact on the accounting equation."
    )
    correct = f"Assets: -{rand_fmt(dep_amount)} | Owners' Equity: -{rand_fmt(dep_amount)} | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(dep_amount)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(dep_amount)}",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(dep_amount)} | Liabilities: +{rand_fmt(dep_amount)}",
        f"Assets: +{rand_fmt(dep_amount)} | Owners' Equity: -{rand_fmt(dep_amount)} | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Depreciation (Operating Expense) reduces Owners' Equity (-{rand_fmt(dep_amount)}).",
        f"Credit Account: Accumulated Depreciation on Vehicles (Negative Asset) reduces carrying value of Assets (-{rand_fmt(dep_amount)}).",
        f"Liabilities: No change (0).",
        f"Equation: -{rand_fmt(dep_amount)} (A) = -{rand_fmt(dep_amount)} (O) + 0 (L).",
    ]
    hints = [
        "Depreciation is an operating expense, reducing Owners' Equity.",
        "Accumulated depreciation reduces the carrying value of fixed assets (reduces Assets).",
        f"Both Assets and Owners' Equity decrease by {rand_fmt(dep_amount)}.",
    ]
    return make_equation_question(
        "19_depreciation_vehicles_diminishing_balance",
        "Vehicle Depreciation Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Vehicle Depreciation", -dep_amount, -dep_amount, 0),
        misconception_tags=["accumulated_depreciation_liability_error", "carrying_value_asset_reduction"],
    )


def _b20_depreciation_equipment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    dep_amount = rng.randint(18, 55) * 1_000

    prompt = (
        f"Equipment depreciation for the year ended 30 June 2024 amounted to {rand_fmt(dep_amount)}.\n\n"
        f"State the double entry in the General Ledger and the impact on the accounting equation."
    )
    correct = f"Debit: Depreciation, Credit: Accumulated Depreciation on Equipment | Assets: -{rand_fmt(dep_amount)}, Equity: -{rand_fmt(dep_amount)}"
    distractors = [
        f"Debit: Equipment, Credit: Depreciation | Assets: +{rand_fmt(dep_amount)}, Equity: +{rand_fmt(dep_amount)}",
        f"Debit: Depreciation, Credit: Equipment | Assets: -{rand_fmt(dep_amount)}, Equity: 0",
        f"Debit: Accumulated Depreciation, Credit: Depreciation | Assets: +{rand_fmt(dep_amount)}, Equity: -{rand_fmt(dep_amount)}",
    ]
    sol = [
        f"Debit: Depreciation (Expense reduces Owners' Equity).",
        f"Credit: Accumulated Depreciation on Equipment (Contra-asset reduces total Assets).",
        f"Impact: Assets -{rand_fmt(dep_amount)}, Owners' Equity -{rand_fmt(dep_amount)}, Liabilities 0.",
    ]
    hints = [
        "Debit the nominal account Depreciation (expense).",
        "Credit the contra-asset account Accumulated Depreciation on Equipment.",
        f"Assets and Equity both decrease by {rand_fmt(dep_amount)}.",
    ]
    return make_equation_question(
        "20_depreciation_equipment_straight_line",
        "Equipment Depreciation Double Entry",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Equipment Depreciation", -dep_amount, -dep_amount, 0),
        misconception_tags=["contra_asset_misclassification", "depreciation_direct_asset_credit_error"],
    )


def _b21_asset_disposal_at_cv(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cv = rng.randint(40, 95) * 1_000

    prompt = (
        f"Paarl Transport Ltd sold an old trailer for {rand_fmt(cv)} cash, which was exactly equal to its carrying value "
        f"on the date of sale.\n\n"
        f"Analyze the effect of this disposal on the accounting equation."
    )
    correct = f"Assets: +{rand_fmt(cv)} and -{rand_fmt(cv)} (Net: 0) | Owners' Equity: 0 | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(cv)} | Owners' Equity: +{rand_fmt(cv)} | Liabilities: 0",
        f"Assets: -{rand_fmt(cv)} | Owners' Equity: -{rand_fmt(cv)} | Liabilities: 0",
        f"Assets: +{rand_fmt(cv)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(cv)}",
    ]
    sol = [
        f"Bank increases by {rand_fmt(cv)} (cash received: +{rand_fmt(cv)}).",
        f"Vehicles Carrying Value decreases by {rand_fmt(cv)} (asset derecognized: -{rand_fmt(cv)}).",
        f"Net change in Assets = 0.",
        f"No profit or loss arises because Selling Price = Carrying Value. Owners' Equity = 0.",
    ]
    hints = [
        "When an asset is sold at exact carrying value, no profit or loss on disposal occurs.",
        "Cash increases while fixed assets decrease by the same amount.",
        "Total Assets, Equity, and Liabilities remain unchanged overall.",
    ]
    return make_equation_question(
        "21_asset_disposal_at_carrying_value_cash",
        "Asset Disposal at Exact Carrying Value",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Disposal at Carrying Value", 0, 0, 0),
        misconception_tags=["disposal_selling_price_equity_profit_error", "asset_derecognition_balance"],
    )


def _b22_asset_disposal_at_profit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cv = rng.randint(50, 90) * 1_000
    profit = rng.randint(10, 30) * 1_000
    selling_price = cv + profit

    prompt = (
        f"George Milling Ltd sold a packaging machine with a carrying value of {rand_fmt(cv)} for {rand_fmt(selling_price)} cash.\n\n"
        f"Analyze the overall effect on the accounting equation (A = O + L)."
    )
    correct = f"Assets: +{rand_fmt(profit)} (Bank +{rand_fmt(selling_price)}, Equipment -{rand_fmt(cv)}) | Owners' Equity: +{rand_fmt(profit)} | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(selling_price)} | Owners' Equity: +{rand_fmt(selling_price)} | Liabilities: 0",
        f"Assets: +{rand_fmt(cv)} | Owners' Equity: +{rand_fmt(profit)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: +{rand_fmt(profit)} | Liabilities: -{rand_fmt(profit)}",
    ]
    sol = [
        f"Bank increases by selling price: +{rand_fmt(selling_price)}.",
        f"Equipment Carrying Value derecognized: -{rand_fmt(cv)}.",
        f"Net change in Assets = +{rand_fmt(selling_price)} - {rand_fmt(cv)} = +{rand_fmt(profit)}.",
        f"Profit on Disposal of Asset (Operating Income) increases Owners' Equity by {rand_fmt(profit)} (+{rand_fmt(profit)}).",
        f"Liabilities: 0.",
        f"Equation: +{rand_fmt(profit)} (A) = +{rand_fmt(profit)} (O) + 0 (L).",
    ]
    hints = [
        "Net Assets change is Cash received minus Carrying value given up = Profit.",
        "Profit on disposal increases Owners' Equity.",
        f"Both Net Assets and Owners' Equity increase by {rand_fmt(profit)}.",
    ]
    return make_equation_question(
        "22_asset_disposal_at_profit_cash",
        "Asset Disposal at Profit Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Disposal at Profit", profit, profit, 0),
        misconception_tags=["gross_proceeds_as_profit_error", "net_asset_gain_on_disposal"],
    )


def _b23_asset_disposal_at_loss(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cv = rng.randint(60, 110) * 1_000
    loss = rng.randint(12, 35) * 1_000
    selling_price = cv - loss

    prompt = (
        f"Drakensberg Hauliers Ltd sold a delivery vehicle with a carrying value of {rand_fmt(cv)} on credit to "
        f"Scrap Recyclers for {rand_fmt(selling_price)}.\n\n"
        f"Analyze the net effect of this transaction on the accounting equation."
    )
    correct = f"Assets: -{rand_fmt(loss)} (Debtors +{rand_fmt(selling_price)}, Vehicles -{rand_fmt(cv)}) | Owners' Equity: -{rand_fmt(loss)} | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(cv)} | Owners' Equity: -{rand_fmt(loss)} | Liabilities: +{rand_fmt(selling_price)}",
        f"Assets: -{rand_fmt(selling_price)} | Owners' Equity: -{rand_fmt(loss)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(loss)} | Liabilities: +{rand_fmt(loss)}",
    ]
    sol = [
        f"Other Debtors (Asset) increases by selling price: +{rand_fmt(selling_price)}.",
        f"Vehicles Carrying Value derecognized: -{rand_fmt(cv)}.",
        f"Net change in Assets = +{rand_fmt(selling_price)} - {rand_fmt(cv)} = -{rand_fmt(loss)}.",
        f"Loss on Disposal of Asset (Operating Expense) reduces Owners' Equity by {rand_fmt(loss)} (-{rand_fmt(loss)}).",
        f"Liabilities: 0.",
        f"Equation: -{rand_fmt(loss)} (A) = -{rand_fmt(loss)} (O) + 0 (L).",
    ]
    hints = [
        "The selling price is less than carrying value, creating a Loss on Disposal.",
        "Loss reduces Owners' Equity.",
        f"Net Assets and Owners' Equity both decrease by {rand_fmt(loss)}.",
    ]
    return make_equation_question(
        "23_asset_disposal_at_loss_credit",
        "Asset Disposal at Loss Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Disposal at Loss", -loss, -loss, 0),
        misconception_tags=["loss_on_disposal_liability_error", "net_asset_loss_on_disposal"],
    )


def _b24_trade_in_vehicle(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    old_cv = 80_000
    trade_in_val = 80_000  # Sold at CV for simplicity
    new_cost = 350_000
    credit_owing = new_cost - trade_in_val  # 270 000

    prompt = (
        f"East London Motors Ltd traded in an old delivery bakkie with a carrying value of {rand_fmt(old_cv)} "
        f"for an allowance of {rand_fmt(trade_in_val)} against the purchase of a new bakkie costing {rand_fmt(new_cost)}. "
        f"The remaining balance was financed on credit by McCarthy Finance.\n\n"
        f"Analyze the overall impact on the accounting equation (A = O + L)."
    )
    correct = f"Assets: +{rand_fmt(credit_owing)} (New +{rand_fmt(new_cost)}, Old -{rand_fmt(old_cv)}) | Owners' Equity: 0 | Liabilities: +{rand_fmt(credit_owing)}"
    distractors = [
        f"Assets: +{rand_fmt(new_cost)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(new_cost)}",
        f"Assets: +{rand_fmt(credit_owing)} | Owners' Equity: -{rand_fmt(trade_in_val)} | Liabilities: +{rand_fmt(new_cost)}",
        f"Assets: +{rand_fmt(new_cost)} | Owners' Equity: +{rand_fmt(trade_in_val)} | Liabilities: +{rand_fmt(credit_owing)}",
    ]
    sol = [
        f"Vehicles (New) debited: +{rand_fmt(new_cost)}.",
        f"Vehicles (Old carrying value) credited: -{rand_fmt(old_cv)}.",
        f"Net change in Assets = +{rand_fmt(new_cost)} - {rand_fmt(old_cv)} = +{rand_fmt(credit_owing)}.",
        f"Creditors / Financier (Liability) increases by balance owed: +{rand_fmt(credit_owing)}.",
        f"Owners' Equity: 0 (trade-in allowance equaled carrying value).",
        f"Equation: +{rand_fmt(credit_owing)} (A) = 0 (O) + (+{rand_fmt(credit_owing)}) (L).",
    ]
    hints = [
        "New vehicle increases assets; old vehicle given up decreases assets.",
        "The net increase in assets equals the financing liability created.",
        f"Assets and Liabilities both increase by {rand_fmt(credit_owing)}.",
    ]
    return make_equation_question(
        "24_trade_in_of_vehicle_new_asset_acquisition",
        "Vehicle Trade-In and Financing Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Vehicle Trade-In", credit_owing, 0, credit_owing),
        misconception_tags=["trade_in_allowance_equity_error", "net_asset_addition_on_trade_in"],
    )


def _b25_mortgage_loan_acquisition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    loan_val = rng.randint(15, 40) * 100_000

    prompt = (
        f"Absa Bank approved and paid a mortgage loan of {rand_fmt(loan_val)} into the corporate current account "
        f"of Newcastle Steel Ltd to finance property acquisitions.\n\n"
        f"State the effect on the accounting equation (A = O + L)."
    )
    correct = f"Assets: +{rand_fmt(loan_val)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(loan_val)}"
    distractors = [
        f"Assets: +{rand_fmt(loan_val)} | Owners' Equity: +{rand_fmt(loan_val)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(loan_val)} | Liabilities: +{rand_fmt(loan_val)}",
        f"Assets: -{rand_fmt(loan_val)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(loan_val)}",
    ]
    sol = [
        f"Debit Account: Bank (Asset) increases (+{rand_fmt(loan_val)}).",
        f"Credit Account: Mortgage Loan (Liability) increases (+{rand_fmt(loan_val)}).",
        f"Owners' Equity: 0.",
        f"Equation: +{rand_fmt(loan_val)} (A) = 0 (O) + (+{rand_fmt(loan_val)}) (L).",
    ]
    hints = [
        "Loan funds received increase Bank (Assets).",
        "Borrowing from the bank increases Liabilities.",
        f"Both Assets and Liabilities increase by {rand_fmt(loan_val)}.",
    ]
    return make_equation_question(
        "25_long_term_mortgage_loan_acquisition",
        "Long-Term Mortgage Loan Acquisition",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Mortgage Loan Acquisition", loan_val, 0, loan_val),
        misconception_tags=["loan_receipt_equity_revenue_error", "mortgage_loan_liability_credit"],
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_share_capital_issue_cash_equity": _b01_share_capital_issue,
    "02_share_issue_expenses_bank_equity": _b02_share_issue_expenses,
    "03_share_buyback_average_price_capital_reduction": _b03_share_buyback_average,
    "04_share_buyback_premium_retained_income_reduction": _b04_share_buyback_premium,
    "05_provisional_tax_first_payment_bank_sars": _b05_provisional_tax_first,
    "06_provisional_tax_second_payment_bank_sars": _b06_provisional_tax_second,
    "07_final_income_tax_assessment_expense_and_liability": _b07_final_income_tax_assessment,
    "08_interim_dividend_declared_and_paid": _b08_interim_dividend_paid,
    "09_final_dividend_declared_unpaid_liability": _b09_final_dividend_declared,
    "10_settlement_of_shareholders_for_dividends": _b10_settlement_of_shareholders_dividends,
    "11_directors_fees_accrual_adjustment": _b11_directors_fees_accrual,
    "12_audit_fees_provision_and_accrual": _b12_audit_fees_provision,
    "13_salaries_and_employer_contributions_accrual": _b13_salaries_accrual,
    "14_sars_paye_uif_sdl_payment_settlement": _b14_paye_uif_payment,
    "15_corporate_social_responsibility_donation_cash": _b15_csi_donation,
    "16_fixed_asset_purchase_cash": _b16_fixed_asset_purchase_cash,
    "17_fixed_asset_purchase_credit": _b17_fixed_asset_purchase_credit,
    "18_land_and_buildings_capitalised_improvement": _b18_land_extension_capitalised,
    "19_depreciation_vehicles_diminishing_balance": _b19_depreciation_vehicles,
    "20_depreciation_equipment_straight_line": _b20_depreciation_equipment,
    "21_asset_disposal_at_carrying_value_cash": _b21_asset_disposal_at_cv,
    "22_asset_disposal_at_profit_cash": _b22_asset_disposal_at_profit,
    "23_asset_disposal_at_loss_credit": _b23_asset_disposal_at_loss,
    "24_trade_in_of_vehicle_new_asset_acquisition": _b24_trade_in_vehicle,
    "25_long_term_mortgage_loan_acquisition": _b25_mortgage_loan_acquisition,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

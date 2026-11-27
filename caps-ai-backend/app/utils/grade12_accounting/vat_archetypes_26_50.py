"""Grade 12 Accounting Term 4 Topic 15: Value Added Tax (VAT).
Archetypes 26 through 50 (Pillars 3–6: Adjustments, Control Account Reconciliations, Error Corrections, Penalties, and Comprehensive Audit).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.vat_common import (
    make_vat_question,
    num_fmt,
    pct_fmt,
    rand_fmt,
)


def _b26_vat_creditors_allowances(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Damaged Electrical Cables", "Faulty Power Tools", "Substandard Office Chairs", "Defective Solar Inverters"]
    item = rng.choice(items)
    ret_incl = rng.choice([4_600, 6_900, 9_200, 11_500, 13_800])
    vat = int(round(ret_incl * (15 / 115)))
    ret_excl = ret_incl - vat

    prompt = (
        f"A vendor returned {item} with an inclusive value of {rand_fmt(ret_incl)} to a registered supplier and received a credit note "
        f"recorded in the Creditors Allowances Journal (CAJ). How does this purchase return affect the vendor's VAT position with SARS?"
    )
    correct = (
        f"Increases the net amount owed to SARS by {rand_fmt(vat)} (Credit VAT Output / Input adjustment {rand_fmt(vat)}, "
        f"Credit Trading Stock {rand_fmt(ret_excl)}, Debit Creditors Control {rand_fmt(ret_incl)})"
    )
    distractors = [
        f"Decreases the net amount owed to SARS by {rand_fmt(vat)} because returning goods reduces overall business activity",
        f"Has no effect on VAT because VAT was settled at the time of original purchase",
        f"Increases the net amount owed to SARS by {rand_fmt(int(round(ret_incl * 0.15)))} calculated without the 15/115 fraction",
    ]
    sol = [
        "1. When goods were originally purchased, Input VAT was claimed, reducing the debt to SARS.",
        "2. When goods are returned to suppliers, that Input VAT claim must be reversed.",
        f"3. VAT component = {rand_fmt(ret_incl)} × 15 ÷ 115 = {rand_fmt(vat)}.",
        f"4. Reversing Input VAT increases the net amount payable to SARS (credited in the VAT Control Account).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Returning goods reverses an earlier purchase on which Input VAT was claimed.",
        "Reversing an Input VAT claim increases the net tax owed to SARS.",
        "Use 15/115 on the credit note value.",
    ]
    return make_vat_question(
        "26_vat_output_adjustment_creditors_allowances_and_returns",
        "VAT Adjustment: Creditors Allowances & Returns (CAJ)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(vat, 0, vat),
    )


def _b27_vat_discount_allowed(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    disc_incl = rng.choice([2_300, 3_450, 4_600, 5_750, 6_900])
    vat = int(round(disc_incl * (15 / 115)))
    disc_excl = disc_incl - vat

    prompt = (
        f"A vendor allows an early settlement discount of {rand_fmt(disc_incl)} (including VAT) to a debtor for prompt payment within 30 days. "
        f"How is the VAT on this discount allowed treated in the General Ledger and what is its effect on the amount owed to SARS?"
    )
    correct = (
        f"Decreases VAT liability to SARS by {rand_fmt(vat)} ({rand_fmt(disc_incl)} × 15 ÷ 115); "
        f"Debit Discount Allowed {rand_fmt(disc_excl)}, Debit VAT Input / Output adjustment {rand_fmt(vat)}, Credit Debtors Control {rand_fmt(disc_incl)}"
    )
    distractors = [
        f"Increases VAT liability to SARS by {rand_fmt(vat)} because discounts are considered taxable supplier income",
        f"Decreases VAT liability by {rand_fmt(int(round(disc_incl * 0.15)))} calculated at 15% on the inclusive discount",
        f"Has no effect on VAT because settlement discounts are financial expenses outside the scope of VAT",
    ]
    sol = [
        "1. When the sale was originally recorded, Output VAT was calculated on the full invoice amount.",
        "2. Allowing an early settlement discount reduces the actual selling price received from the debtor.",
        f"3. VAT portion of discount = {rand_fmt(disc_incl)} × 15 ÷ 115 = {rand_fmt(vat)}.",
        f"4. The vendor is entitled to reduce its Output VAT liability by {rand_fmt(vat)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Discount allowed reduces the actual revenue collected from a debtor.",
        "Less revenue collected means less Output VAT must be paid to SARS.",
        "Calculate the tax reduction using 15/115 on the discount amount.",
    ]
    return make_vat_question(
        "27_vat_input_adjustment_discount_allowed_to_debtors",
        "VAT Adjustment: Discount Allowed to Debtors",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(0, vat, -vat),
    )


def _b28_vat_discount_received(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    disc_incl = rng.choice([3_450, 5_750, 8_050, 10_350, 13_800])
    vat = int(round(disc_incl * (15 / 115)))
    disc_excl = disc_incl - vat

    prompt = (
        f"A vendor receives an early settlement discount of {rand_fmt(disc_incl)} (including VAT) from a creditor for settling an account early. "
        f"How does this discount received affect the vendor's VAT liability to SARS?"
    )
    correct = (
        f"Increases the net amount owed to SARS by {rand_fmt(vat)} ({rand_fmt(disc_incl)} × 15 ÷ 115); "
        f"Debit Creditors Control {rand_fmt(disc_incl)}, Credit Discount Received {rand_fmt(disc_excl)}, Credit VAT Output / Input adjustment {rand_fmt(vat)}"
    )
    distractors = [
        f"Decreases the net amount owed to SARS by {rand_fmt(vat)} as a tax incentive for prompt settlement",
        f"Increases the net amount owed to SARS by {rand_fmt(int(round(disc_incl * 0.15)))} calculated without dividing by 115",
        f"Has no effect on VAT because supplier discounts are non-taxable financial windfalls",
    ]
    sol = [
        "1. When the purchase was originally recorded, Input VAT was claimed on the full invoice amount.",
        "2. Receiving a discount means the business paid less than the full invoice.",
        f"3. The vendor must reverse the excess Input VAT claimed: {rand_fmt(disc_incl)} × 15 ÷ 115 = {rand_fmt(vat)}.",
        f"4. This adjustment increases the net amount payable to SARS (credited in the VAT Control Account).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Discount received reduces what was paid for inventory/services.",
        "Excess Input VAT claimed on the original invoice must be paid back to SARS.",
        "Calculate the adjustment as 15/115 of the discount received.",
    ]
    return make_vat_question(
        "28_vat_output_adjustment_discount_received_from_creditors",
        "VAT Adjustment: Discount Received from Creditors",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(vat, 0, vat),
    )


def _b29_vat_bad_debts_written_off(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debt_incl = rng.choice([5_750, 8_050, 11_500, 13_800, 17_250])
    vat = int(round(debt_incl * (15 / 115)))
    debt_excl = debt_incl - vat

    prompt = (
        f"A debtor owing {rand_fmt(debt_incl)} has been declared bankrupt and the account is written off as irrecoverable in the General Journal. "
        f"How does writing off this bad debt affect the business's VAT position with SARS?"
    )
    correct = (
        f"Decreases VAT liability to SARS by {rand_fmt(vat)} (Input VAT relief under Section 22); "
        f"Debit Bad Debts {rand_fmt(debt_excl)}, Debit VAT Input {rand_fmt(vat)}, Credit Debtors Control {rand_fmt(debt_incl)}"
    )
    distractors = [
        f"Increases VAT liability to SARS by {rand_fmt(vat)} as a penalty for poor credit control",
        f"Has no effect on VAT because SARS does not accept responsibility for bad debts",
        f"Decreases VAT liability by {rand_fmt(int(round(debt_incl * 0.15)))} calculated without dividing by 115",
    ]
    sol = [
        "1. When the credit sale was originally made, Output VAT was declared and paid over to SARS.",
        "2. Under Section 22 of the VAT Act, when a debt becomes irrecoverable, the vendor is permitted to recover the VAT previously paid.",
        f"3. VAT recovery = {rand_fmt(debt_incl)} × 15 ÷ 115 = {rand_fmt(vat)}.",
        f"4. This is claimed as an Input VAT deduction, reducing the net tax owed to SARS.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Output VAT was already paid to SARS when the credit sale took place.",
        "Writing off an uncollectible debt allows the business to recover the VAT from SARS.",
        "Use the 15/115 fraction on the written-off inclusive debt balance.",
    ]
    return make_vat_question(
        "29_vat_input_recovery_on_bad_debts_written_off",
        "VAT Input Recovery on Bad Debts Written Off",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(0, vat, -vat),
    )


def _b30_valid_tax_invoice_requirements(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Under Section 20(4) of the Value-Added Tax Act, which of the following lists contains the mandatory statutory requirements "
        "for a full Tax Invoice exceeding R5 000 to be legally valid for Input VAT claims?"
    )
    correct = (
        "The words 'Tax Invoice' in a prominent place; name, address, and VAT registration number of both supplier and recipient; "
        "an individual serialized invoice number and date; an accurate description of goods/services; and the VAT amount or total inclusive statement"
    )
    distractors = [
        "A handwritten cash receipt signed by the store cashier showing only the date and the total amount paid",
        "A supplier delivery note accompanied by the driver's signature and vehicle license number, without any VAT registration number",
        "An email pro-forma quotation displaying estimated prices and the bank branch code of the supplier",
    ]
    sol = [
        "1. A valid tax invoice exceeding R5 000 must contain: (a) The words 'Tax Invoice', (b) Name, address, and VAT number of supplier, (c) Name, address, and VAT number of recipient, (d) Serial number and date, (e) Quantity and description of goods, (f) Price and VAT amount.",
        "2. Without these statutory details, SARS will disallow the Input VAT claim upon audit.",
        "3. Quotes, delivery notes, and pro-forma invoices are strictly unacceptable as proof of Input VAT.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "For invoices over R5 000, both supplier AND recipient VAT details are mandatory.",
        "The document must explicitly state 'Tax Invoice'.",
        "Pro-forma quotes and delivery notes do not qualify as tax invoices.",
    ]
    return make_vat_question(
        "30_valid_tax_invoice_statutory_requirements_under_vat_act",
        "Valid Tax Invoice Statutory Requirements Under VAT Act",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(100_000, 15_000, 115_000, "Valid Tax Invoice (>R5 000)"),
    )


def _b31_vat_control_account_structure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In the General Ledger, how is the VAT Control Account (or VAT Output and VAT Input accounts) structured, "
        "and what do the debit and credit sides signify?"
    )
    correct = (
        "Debit side records Input VAT (tax paid on purchases/expenses, debtor returns, bad debts written off, discount allowed); "
        "Credit side records Output VAT (tax collected on sales/services, drawings by owner, creditor returns, bad debts recovered, discount received)"
    )
    distractors = [
        "Debit side records Output VAT (amounts owed to SARS); Credit side records Input VAT (amounts claimable from SARS)",
        "Both Input and Output VAT are recorded only on the debit side, with credit reserved for bank payments",
        "Debit side records income earned from SARS; Credit side records operating expenses incurred on municipal rates",
    ]
    sol = [
        "1. The VAT Control Account centralizes all VAT transactions with SARS.",
        "2. Debits represent decreases in liability / increases in claims (Input VAT paid, allowances granted, bad debts relief).",
        "3. Credits represent increases in liability (Output VAT collected on sales, deemed supplies, discounts received).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Input VAT paid to suppliers is debited (asset/claim).",
        "Output VAT collected from customers is credited (liability/owed).",
        "The balance reflects the net settlement with SARS.",
    ]
    return make_vat_question(
        "31_vat_control_account_structure_and_posting_rules",
        "VAT Control Account Structure & Posting Rules",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(120_000, 95_000, 25_000),
    )


def _b32_calculating_net_vat_payable(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    output = rng.choice([85_000, 110_000, 135_000, 160_000])
    diff = rng.choice([22_000, 28_000, 35_000, 42_000])
    input_vat = output - diff

    prompt = (
        f"At the conclusion of a two-month tax period, a vendor's VAT records show Total Output VAT of {rand_fmt(output)} "
        f"and Total Allowable Input VAT of {rand_fmt(input_vat)}. Calculate the net VAT position and state its classification in the Balance Sheet."
    )
    correct = (
        f"Net VAT Payable to SARS of {rand_fmt(diff)}; classified as a Current Liability (Trade and other payables)"
    )
    distractors = [
        f"Net VAT Refundable from SARS of {rand_fmt(diff)}; classified as a Current Asset (Trade and other receivables)",
        f"Net VAT Payable to SARS of {rand_fmt(output + input_vat)}; classified as a Non-current Liability",
        f"Zero VAT payable because Input VAT cancels Output VAT automatically",
    ]
    sol = [
        f"1. Total Output VAT = {rand_fmt(output)} (liability owed to SARS).",
        f"2. Total Input VAT = {rand_fmt(input_vat)} (deduction claimable).",
        f"3. Net Settlement = Output VAT - Input VAT = {rand_fmt(output)} - {rand_fmt(input_vat)} = {rand_fmt(diff)}.",
        f"4. Since Output exceeds Input, the business owes SARS {rand_fmt(diff)} (Current Liability under Trade and Other Payables).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Output VAT is tax owed on sales; Input VAT is tax claimed on purchases.",
        "Output minus Input gives the net settlement.",
        "When Output > Input, the business owes money to SARS (Current Liability).",
    ]
    return make_vat_question(
        "32_calculating_net_vat_payable_to_sars_liability",
        "Calculating Net VAT Payable to SARS (Current Liability)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="recon",
        recon_vals=("May / June Tax Period", output, input_vat, diff),
    )


def _b33_calculating_net_vat_refundable(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    output = rng.choice([60_000, 75_000, 90_000])
    diff = rng.choice([25_000, 35_000, 45_000])
    input_vat = output + diff  # Input exceeds Output due to capital expansion or zero-rated exports

    prompt = (
        f"Following the purchase of heavy industrial machinery and significant zero-rated export sales, an enterprise records "
        f"Total Output VAT of {rand_fmt(output)} and Total Allowable Input VAT of {rand_fmt(input_vat)}. "
        f"Determine the net VAT settlement and its balance sheet classification."
    )
    correct = (
        f"Net Refund Due from SARS of {rand_fmt(diff)}; classified as a Current Asset (Trade and other receivables)"
    )
    distractors = [
        f"Net VAT Payable to SARS of {rand_fmt(diff)}; classified as a Current Liability (Trade and other payables)",
        f"The excess Input VAT of {rand_fmt(diff)} is forfeited and written off as an uncollectible loss",
        f"Net Refund Due from SARS of {rand_fmt(output + input_vat)}; classified as Non-current Asset",
    ]
    sol = [
        f"1. Total Input VAT = {rand_fmt(input_vat)} (deduction claimed).",
        f"2. Total Output VAT = {rand_fmt(output)} (tax owed).",
        f"3. Net Position = Input VAT - Output VAT = {rand_fmt(input_vat)} - {rand_fmt(output)} = {rand_fmt(diff)} refund.",
        f"4. SARS must pay this refund to the vendor's registered bank account (Current Asset under Trade and Other Receivables).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Input VAT exceeds Output VAT.",
        "The vendor has paid more tax on purchases than it collected on sales.",
        "SARS must refund the difference; it is an asset (receivable).",
    ]
    return make_vat_question(
        "33_calculating_net_vat_refundable_from_sars_asset",
        "Calculating Net VAT Refundable from SARS (Current Asset)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="recon",
        recon_vals=("July / August Tax Period", output, input_vat, -diff),
    )


def _b34_reconstructing_exclusive_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    excl = rng.choice([300_000, 400_000, 500_000, 600_000, 800_000])
    vat = int(round(excl * 0.15))

    prompt = (
        f"The Output VAT ledger account of a retailer reflects total VAT charged on standard-rated merchandise sales "
        f"of {rand_fmt(vat)} for the month. Calculate the total exclusive sales revenue figure that should be credited to the Sales account."
    )
    correct = rand_fmt(excl)
    distractors = [
        rand_fmt(int(round(vat * 1.15))),
        rand_fmt(int(round(vat / (15 / 115)))),
        rand_fmt(int(round(vat * 10))),
    ]
    sol = [
        f"1. Output VAT Amount = {rand_fmt(vat)} (represents 15% of exclusive sales).",
        f"2. Exclusive Sales Revenue Formula: Output VAT ÷ 0,15 (or Output VAT × 100 ÷ 15).",
        f"3. Calculation: {rand_fmt(vat)} ÷ 0,15 = {rand_fmt(excl)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "VAT Output represents 15% of the exclusive sales price.",
        "Divide the VAT Output amount by 0.15 (or multiply by 100/15).",
        "Exclusive sales represent 100%.",
    ]
    return make_vat_question(
        "34_reconstructing_missing_exclusive_sales_from_vat_output",
        "Reconstructing Missing Exclusive Sales from VAT Output",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(excl, vat, excl + vat, "Sales Revenue Reconstruction"),
    )


def _b35_reconstructing_inclusive_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    excl = rng.choice([200_000, 350_000, 500_000, 650_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"A vendor records total Output VAT of {rand_fmt(vat)} on standard-rated credit sales for the month. "
        f"Calculate the total inclusive amount debited to Debtors Control."
    )
    correct = rand_fmt(incl)
    distractors = [
        rand_fmt(excl),
        rand_fmt(int(round(vat * 1.15))),
        rand_fmt(int(round(vat * 115))),
    ]
    sol = [
        f"1. Output VAT = {rand_fmt(vat)} (represents 15%).",
        f"2. Debtors Control represents the total inclusive amount (115%).",
        f"3. Formula: Output VAT × 115 ÷ 15 = {rand_fmt(vat)} × 115 ÷ 15 = {rand_fmt(incl)}.",
        f"4. Alternatively: Exclusive Sales ({rand_fmt(excl)}) + VAT ({rand_fmt(vat)}) = {rand_fmt(incl)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Debtors owe the full inclusive price (115%).",
        "Multiply the VAT Output by 115 and divide by 15.",
        "The inclusive amount is always greater than the exclusive amount.",
    ]
    return make_vat_question(
        "35_reconstructing_missing_inclusive_sales_from_vat_output",
        "Reconstructing Missing Inclusive Sales from VAT Output",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(excl, vat, incl, "Debtors Control Inclusive Amount"),
    )


def _b36_reconstructing_purchases_from_input(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    excl = rng.choice([150_000, 250_000, 350_000, 450_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"The VAT Input account reflects total claimable tax of {rand_fmt(vat)} on inventory purchases from registered suppliers. "
        f"Calculate the total cost price of purchases (excluding VAT) that must be debited to Trading Stock."
    )
    correct = rand_fmt(excl)
    distractors = [
        rand_fmt(incl),
        rand_fmt(int(round(vat * 10))),
        rand_fmt(int(round(vat * (100 / 115)))),
    ]
    sol = [
        f"1. VAT Input = {rand_fmt(vat)} (represents 15% of purchase cost).",
        f"2. Exclusive Purchases Formula: VAT Input ÷ 0,15 = {rand_fmt(vat)} ÷ 0,15 = {rand_fmt(excl)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Input VAT represents 15% of the purchase price.",
        "Divide the Input VAT by 0.15 to find 100% of the cost.",
        "Trading stock is always debited at the exclusive cost.",
    ]
    return make_vat_question(
        "36_reconstructing_missing_purchases_from_vat_input",
        "Reconstructing Missing Purchases from VAT Input",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(excl, vat, incl, "Purchases Reconstruction"),
    )


def _b37_reconstructing_vat_input_from_net(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    output = rng.choice([120_000, 150_000, 180_000, 220_000])
    net_payable = rng.choice([35_000, 45_000, 55_000, 65_000])
    input_vat = output - net_payable

    prompt = (
        f"A vendor pays a net amount of {rand_fmt(net_payable)} to SARS on submission of its bi-monthly VAT 201 return. "
        f"Total Output VAT recorded on sales was {rand_fmt(output)}. Calculate the total allowable Input VAT claimed by the business."
    )
    correct = rand_fmt(input_vat)
    distractors = [
        rand_fmt(output + net_payable),
        rand_fmt(output),
        rand_fmt(net_payable),
    ]
    sol = [
        f"1. Net VAT Payable = Output VAT - Input VAT.",
        f"2. {rand_fmt(net_payable)} = {rand_fmt(output)} - Input VAT.",
        f"3. Input VAT = Output VAT - Net VAT Payable = {rand_fmt(output)} - {rand_fmt(net_payable)} = {rand_fmt(input_vat)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Net Payable = Output Tax minus Input Tax.",
        "Rearrange to solve for Input Tax: Output Tax minus Net Payable.",
        "Subtract the net payment from the total Output VAT.",
    ]
    return make_vat_question(
        "37_reconstructing_missing_vat_input_from_net_payable",
        "Reconstructing Missing VAT Input from Net Payable",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="recon",
        recon_vals=("Two-Month Period", output, input_vat, net_payable),
    )


def _b38_bi_monthly_tax_periods_and_due_dates(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Under the South African VAT system, what are the statutory submission and payment deadlines for vendors "
        "registered under bi-monthly tax period Category B (ending on the last day of June)?"
    )
    correct = (
        "Manual returns and payments are due by the 25th of July; electronic submissions and payments via SARS eFiling "
        "are due by the last business day of July"
    )
    distractors = [
        "All returns and payments must be completed within 24 hours of the end of the tax period",
        "Submissions are due by the end of December, with zero interest or penalties for the first six months",
        "Category B vendors only submit tax returns once every three years during the national census",
    ]
    sol = [
        "1. Bi-monthly tax periods cover two calendar months (Category A = odd months; Category B = even months).",
        "2. For a period ending 30 June (Category B), returns and payments must reach SARS by:",
        "   - 25th of the following month (25 July) for manual cheque/counter returns.",
        "   - Last business day of the following month (31 July) for electronic eFiling submissions.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Manual submissions are due on the 25th of the following month.",
        "SARS eFiling submissions are due on the last business day of the following month.",
        "Failing to meet these deadlines triggers automatic statutory penalties.",
    ]
    return make_vat_question(
        "38_bi_monthly_vat_201_tax_period_cycle_and_due_dates",
        "Bi-Monthly VAT 201 Tax Period Cycle & Due Dates",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="recon",
        recon_vals=("Category B (May/June)", 100_000, 75_000, 25_000),
    )


def _b39_late_submission_penalty_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    net_vat = rng.choice([40_000, 60_000, 80_000, 100_000, 120_000])
    penalty = int(round(net_vat * 0.10))

    prompt = (
        f"A vendor owed {rand_fmt(net_vat)} to SARS for the May/June tax period but failed to submit the VAT 201 return "
        f"or remit payment by the statutory deadline. Under the Tax Administration Act, calculate the mandatory late payment penalty imposed by SARS."
    )
    correct = (
        f"Penalty of {rand_fmt(penalty)} (10% of the unpaid tax amount)"
    )
    distractors = [
        f"Penalty of {rand_fmt(int(round(net_vat * 0.15)))} (15% statutory penalty)",
        f"Penalty of {rand_fmt(int(round(net_vat * 0.05)))} (5% preliminary penalty)",
        f"Penalty of R500 regardless of the tax amount",
    ]
    sol = [
        "1. Under Section 213 of the Tax Administration Act, a late payment of VAT attracts an immediate statutory penalty.",
        "2. The statutory penalty rate is 10% of the unpaid tax amount.",
        f"3. Calculation: {rand_fmt(net_vat)} × 10% = {rand_fmt(penalty)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "SARS imposes a standard 10% penalty on late VAT payments.",
        "Multiply the unpaid net VAT amount by 10%.",
        "Interest is also charged separately on top of this penalty.",
    ]
    return make_vat_question(
        "39_sars_late_submission_penalty_calculation_10_percent",
        "SARS Late Submission Penalty Calculation (10%)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(net_vat, 0, net_vat),
    )


def _b40_late_payment_interest_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    net_vat = rng.choice([50_000, 80_000, 100_000, 150_000])
    rate = 12  # 12% per annum prescribed rate
    months = rng.choice([1, 2, 3])
    interest = int(round(net_vat * (rate / 100) * (months / 12)))

    prompt = (
        f"A business defaulted on paying {rand_fmt(net_vat)} in VAT to SARS for {months} month(s) beyond the due date. "
        f"Assuming the prescribed annual interest rate is 12% per annum, calculate the interest charged by SARS on the overdue balance."
    )
    correct = (
        f"Interest charged: {rand_fmt(interest)} ({rand_fmt(net_vat)} × 12% × {months}/12)"
    )
    distractors = [
        f"Interest charged: {rand_fmt(int(round(net_vat * 0.12)))} (Full annual interest charged without pro-rating for months)",
        f"Interest charged: {rand_fmt(int(round(net_vat * 0.10)))} (Confusing interest with the 10% penalty)",
        f"Interest charged: R0 because SARS only levies penalties, not interest",
    ]
    sol = [
        f"1. Prescribed Interest Formula: Outstanding Tax × Annual Rate × (Months Overdue ÷ 12).",
        f"2. Calculation: {rand_fmt(net_vat)} × 12% × ({months} ÷ 12) = {rand_fmt(interest)}.",
        f"3. This interest is payable to SARS in addition to the 10% late payment penalty.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Interest is calculated on the unpaid tax using the prescribed annual rate.",
        "Pro-rate the annual interest for the number of months overdue.",
        "Formula: Tax × Rate% × (Months / 12).",
    ]
    return make_vat_question(
        "40_sars_late_payment_interest_calculation",
        "SARS Late Payment Interest Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(net_vat, 0, net_vat),
    )


def _b41_correcting_omitted_sales_invoice(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    excl = rng.choice([20_000, 30_000, 40_000, 50_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"During a pre-submission review, the bookkeeper discovers that a sales invoice of {rand_fmt(incl)} (including 15% VAT) "
        f"was accidentally omitted from the Debtors Journal. What correction must be made to the VAT Control Account and the net VAT liability?"
    )
    correct = (
        f"Credit VAT Control (Output VAT) with {rand_fmt(vat)}; increases the net amount payable to SARS by {rand_fmt(vat)}"
    )
    distractors = [
        f"Debit VAT Control (Input VAT) with {rand_fmt(vat)}; decreases the net amount payable to SARS by {rand_fmt(vat)}",
        f"Credit VAT Control with the full {rand_fmt(incl)}; increases net payable by {rand_fmt(incl)}",
        f"No correction is required until the customer settles the invoice in cash",
    ]
    sol = [
        f"1. Omitted credit sales invoice = {rand_fmt(incl)} (inclusive of 15% VAT).",
        f"2. Output VAT component = {rand_fmt(incl)} × 15 ÷ 115 = {rand_fmt(vat)}.",
        f"3. Sales were understated, so Output VAT was understated.",
        f"4. Correction: Credit VAT Control with {rand_fmt(vat)}, which increases the liability owed to SARS.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "An omitted sales invoice means sales were not recorded.",
        "Output VAT was under-declared.",
        "Crediting VAT Control increases the amount owed to SARS.",
    ]
    return make_vat_question(
        "41_correcting_error_omitted_sales_tax_invoice",
        "Correcting Error: Omitted Sales Tax Invoice",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(vat, 0, vat),
    )


def _b42_correcting_omitted_supplier_purchase(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    excl = rng.choice([30_000, 40_000, 50_000, 60_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"A valid supplier tax invoice for merchandise purchased on credit for {rand_fmt(incl)} (including VAT) was omitted "
        f"from the Creditors Journal. What is the impact of recording this correction on the net VAT payable to SARS?"
    )
    correct = (
        f"Debit VAT Control (Input VAT) with {rand_fmt(vat)}; decreases the net amount payable to SARS by {rand_fmt(vat)}"
    )
    distractors = [
        f"Credit VAT Control with {rand_fmt(vat)}; increases the net amount payable to SARS by {rand_fmt(vat)}",
        f"Debit VAT Control with the full {rand_fmt(incl)} including the exclusive cost",
        f"No effect because credit purchases cannot be claimed until paid in cash",
    ]
    sol = [
        f"1. Omitted purchase invoice = {rand_fmt(incl)} (inclusive of 15% VAT).",
        f"2. Claimable Input VAT = {rand_fmt(incl)} × 15 ÷ 115 = {rand_fmt(vat)}.",
        f"3. Under the invoice basis, Input VAT is claimed when the invoice is issued, not when paid.",
        f"4. Recording the invoice debits VAT Control (Input VAT), reducing the net liability owed to SARS by {rand_fmt(vat)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "An omitted purchase invoice means allowable Input VAT was not claimed.",
        "Claiming the Input VAT reduces the net tax owed to SARS.",
        "Debit VAT Control with 15/115 of the inclusive invoice amount.",
    ]
    return make_vat_question(
        "42_correcting_error_omitted_supplier_credit_purchase",
        "Correcting Error: Omitted Supplier Credit Purchase",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(0, vat, -vat),
    )


def _b43_correcting_ineligible_passenger_car(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    excl = rng.choice([250_000, 300_000, 350_000, 400_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"An accountant mistakenly debited {rand_fmt(vat)} to VAT Input when the company purchased a passenger sedan car for {rand_fmt(incl)}. "
        f"The internal auditor notes that Section 17(2) denies Input VAT on passenger motor cars. How must this error be corrected?"
    )
    correct = (
        f"Credit VAT Control {rand_fmt(vat)} and Debit Vehicles Asset {rand_fmt(vat)} "
        "(reverses the invalid claim and capitalizes the disallowed VAT into the vehicle asset cost; increases amount owed to SARS)"
    )
    distractors = [
        f"Debit VAT Control {rand_fmt(vat)} and Credit Bank {rand_fmt(vat)}",
        f"Write off {rand_fmt(vat)} as an administrative penalty to SARS without altering the Vehicles account",
        f"Leave the transaction as recorded because passenger cars used by employees are fully deductible",
    ]
    sol = [
        "1. Input VAT on passenger vehicles is strictly non-allowable under Section 17(2)(a).",
        f"2. The original entry incorrectly debited VAT Input with {rand_fmt(vat)}.",
        f"3. Correction: Credit VAT Control {rand_fmt(vat)} to cancel the invalid claim, and Debit Vehicles {rand_fmt(vat)} to capitalize the VAT as part of asset cost.",
        f"4. This correction increases the net VAT payable to SARS by {rand_fmt(vat)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Input VAT on passenger cars is not allowed by SARS.",
        "The incorrect debit to VAT Input must be credited to reverse it.",
        "The disallowed VAT is added to the historical cost of the vehicle.",
    ]
    return make_vat_question(
        "43_correcting_error_ineligible_input_vat_claimed_on_passenger_car",
        "Correcting Error: Ineligible Input VAT Claimed on Passenger Car",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(vat, 0, vat),
    )


def _b44_correcting_missing_tax_invoice(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    tot_claimed = rng.choice([15_000, 22_500, 30_000, 37_500])

    prompt = (
        f"A SARS tax audit reveals that a business claimed {rand_fmt(tot_claimed)} in Input VAT on purchases supported only by "
        f"pro-forma delivery quotes rather than valid tax invoices. How must this finding be resolved in the accounting records?"
    )
    correct = (
        f"Reverse the invalid Input VAT claim: Credit VAT Control {rand_fmt(tot_claimed)} and Debit Operating Expenses {rand_fmt(tot_claimed)}; "
        f"the vendor must pay {rand_fmt(tot_claimed)} back to SARS plus potential understatement penalties"
    )
    distractors = [
        f"Debit VAT Control {rand_fmt(tot_claimed)} and demand that SARS refund the amount immediately",
        "No adjustment is needed because delivery notes are accepted as legal equivalents to tax invoices",
        f"Credit Sales with {rand_fmt(tot_claimed)} to neutralize the tax effect",
    ]
    sol = [
        "1. Section 16(2) of the VAT Act strictly prohibits vendors from deducting Input VAT unless they possess a valid tax invoice at the time of filing.",
        f"2. Because the invoices were invalid, the {rand_fmt(tot_claimed)} deduction was unlawful.",
        f"3. Correction: Credit VAT Control with {rand_fmt(tot_claimed)} (increasing amount payable to SARS) and debit the relevant expense account.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Input VAT cannot be claimed without a valid Tax Invoice in hand.",
        "Invalid claims must be reversed by crediting the VAT Control Account.",
        "The disallowed tax is added back to business expenses.",
    ]
    return make_vat_question(
        "44_correcting_error_input_vat_claimed_without_valid_tax_invoice",
        "Correcting Error: Input VAT Claimed Without Valid Tax Invoice",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(tot_claimed, 0, tot_claimed),
    )


def _b45_impact_bad_debts_and_recoveries(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    bad_incl = rng.choice([11_500, 13_800, 17_250, 23_000])
    rec_incl = rng.choice([4_600, 6_900, 9_200])

    vat_bad = int(round(bad_incl * (15 / 115)))
    vat_rec = int(round(rec_incl * (15 / 115)))
    net_effect = vat_bad - vat_rec  # Net reduction in payable

    prompt = (
        f"During the tax period, a vendor wrote off bad debts of {rand_fmt(bad_incl)} (including VAT) and successfully recovered "
        f"bad debts previously written off of {rand_fmt(rec_incl)} (including VAT). "
        f"Calculate the net impact of these two transactions on the VAT amount payable to SARS."
    )
    correct = (
        f"Net decrease in VAT payable of {rand_fmt(net_effect)} "
        f"(Input relief of {rand_fmt(vat_bad)} minus Output recovery of {rand_fmt(vat_rec)})"
    )
    distractors = [
        f"Net increase in VAT payable of {rand_fmt(net_effect)}",
        f"Net decrease in VAT payable of {rand_fmt(vat_bad + vat_rec)}",
        f"Zero net impact because bad debts cancel out recoveries",
    ]
    sol = [
        f"1. Bad debts written off: {rand_fmt(bad_incl)} × 15 ÷ 115 = {rand_fmt(vat_bad)} (decreases VAT payable to SARS).",
        f"2. Bad debts recovered: {rand_fmt(rec_incl)} × 15 ÷ 115 = {rand_fmt(vat_rec)} (increases VAT payable to SARS).",
        f"3. Net Effect = {rand_fmt(vat_bad)} relief - {rand_fmt(vat_rec)} recovery = {rand_fmt(net_effect)} net decrease in liability to SARS.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Bad debts written off reduce VAT owed (Input relief).",
        "Bad debts recovered increase VAT owed (Output tax).",
        "Subtract the recovery tax from the write-off tax relief.",
    ]
    return make_vat_question(
        "45_impact_of_bad_debts_and_recoveries_on_net_vat_payable",
        "Impact of Bad Debts & Recoveries on Net VAT Payable",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(vat_rec, vat_bad, -net_effect),
    )


def _b46_tax_evasion_vs_tax_avoidance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In the context of South African Value-Added Tax administration and criminal law, what is the legal and ethical distinction "
        "between TAX AVOIDANCE and TAX EVASION?"
    )
    correct = (
        "Tax Avoidance involves legitimately structuring transactions within the legal framework to minimize tax liability; "
        "Tax Evasion is the illegal and fraudulent manipulation of records (such as suppressing cash sales or claiming fake invoices) "
        "to intentionally deceive SARS, attracting heavy criminal penalties and imprisonment"
    )
    distractors = [
        "Tax Avoidance is illegal and punishable by 20 years in prison; Tax Evasion is standard professional tax planning",
        "Both terms describe identical criminal activities that carry mandatory liquidation of the company",
        "Tax Evasion is legal for small businesses with turnover below R10 million, but illegal for public companies",
    ]
    sol = [
        "1. Tax Avoidance: Legal planning using statutory exemptions, zero-rating, and timing rules within the letter of the law.",
        "2. Tax Evasion: Criminal fraud involving dishonesty, forgery, suppression of sales, or fictitious claims.",
        "3. Evasion attracts understatement penalties up to 200% under the Tax Administration Act and criminal prosecution.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Avoidance is legal tax planning within the law.",
        "Evasion is illegal fraud and concealment.",
        "Evasion carries criminal prosecution and severe fines.",
    ]
    return make_vat_question(
        "46_tax_evasion_vs_tax_avoidance_in_vat_administration",
        "Tax Evasion vs Tax Avoidance in VAT Administration",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(100_000, 15_000, 115_000, "Tax Avoidance vs Tax Evasion"),
    )


def _b47_fraudulent_invoicing_schemes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A business is approached by a third party offering to supply fake tax invoices from non-existent 'ghost' companies "
        "to inflate Input VAT deductions and generate fraudulent cash refunds from SARS. "
        "What are the legal consequences of engaging in this fictitious invoicing scheme?"
    )
    correct = (
        "Severe criminal tax fraud: SARS eFiling algorithms cross-match supplier and buyer VAT numbers; perpetrators face "
        "reversal of all fraudulent claims, statutory understatement penalties of up to 200%, asset forfeiture, and criminal prosecution under the Tax Administration Act"
    )
    distractors = [
        "Legitimate tax saving: Third-party invoice syndicates are recognized by SARS as secondary wholesale intermediaries",
        "Minor civil dispute: The company will merely be asked to submit a written apology letter to the SARS commissioner",
        "Full immunity: As long as the business holds a paper invoice, SARS is legally prevented from questioning the supplier's existence",
    ]
    sol = [
        "1. Fictitious tax invoicing is a major criminal syndicate offense.",
        "2. SARS utilizes real-time electronic matching across vendor VAT numbers to instantly flag phantom invoices.",
        "3. Consequences: Understatement penalties up to 200%, personal liability for directors, criminal charges for fraud, and jail time.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "SARS cross-matches all registered VAT numbers automatically.",
        "Claiming fake invoices carries up to 200% penalties and criminal charges.",
        "Directors are personally liable for fraudulent tax evasion.",
    ]
    return make_vat_question(
        "47_fraudulent_input_vat_claims_and_fictitious_invoicing_schemes",
        "Fraudulent Input VAT Claims & Fictitious Invoicing Schemes",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(100_000, 15_000, 115_000, "Fraudulent Schemes (Disallowed)"),
    )


def _b48_internal_controls_vat_compliance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which set of internal control procedures provides the most effective safeguarding and compliance framework "
        "for a commercial vendor managing bi-monthly VAT reporting and SARS eFiling submissions?"
    )
    correct = (
        "Verifying supplier VAT registration numbers on the SARS eFiling portal, segregating duties between invoice processing "
        "and eFiling payment authorization, and conducting monthly reconciliations of the VAT Control Account to the general ledger and journals"
    )
    distractors = [
        "Allowing the accounts junior to file VAT returns and release bank payments without any manager review",
        "Discarding all supplier invoices after 30 days to protect customer data privacy",
        "Claiming Input VAT on all personal credit card statements of directors without requesting tax invoices",
    ]
    sol = [
        "1. Validation: Verify that every supplier claiming VAT is genuinely registered on the SARS eFiling registry.",
        "2. Segregation of Duties: The clerk capturing invoices must not be the person authorizing the tax return or releasing bank EFT payments.",
        "3. Reconciliation: Reconcile journals (CRJ, CPJ, DJ, CJ, DAJ, CAJ, GJ) to the VAT Control Account prior to submitting the VAT 201.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Supplier VAT registration numbers must be verified against SARS records.",
        "Separation of duties prevents fraudulent payments.",
        "Regular reconciliations ensure ledger accuracy before submission.",
    ]
    return make_vat_question(
        "48_internal_control_procedures_for_vat_compliance_and_efiling",
        "Internal Control Procedures for VAT Compliance & eFiling",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="recon",
        recon_vals=("Compliance Cycle", 150_000, 110_000, 40_000),
    )


def _b49_king_iv_ethical_tax_citizenship(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Under the King IV Code on Corporate Governance, how should the governing body (board of directors) "
        "approach tax strategy, VAT compliance, and corporate citizenship?"
    )
    correct = (
        "The board must oversee tax strategy as an integral component of ethical leadership and corporate citizenship, "
        "ensuring the business pays its fair share of statutory taxes, maintains open and honest relations with SARS, and avoids aggressive or deceitful tax schemes"
    )
    distractors = [
        "The board's exclusive duty is to exploit every loophole to pay R0 in tax, regardless of the legality or social impact",
        "Tax compliance is purely an operational matter that directors are legally prohibited from discussing in board meetings",
        "King IV recommends keeping two sets of financial statements: one for SARS and one for shareholders",
    ]
    sol = [
        "1. King IV Principle 1 requires the governing body to lead ethically and with integrity.",
        "2. Principle 3 establishes the organization as a responsible corporate citizen contributing to the socio-economic development of South Africa.",
        "3. Paying lawful taxes (including VAT and company tax) is essential to funding national public services and infrastructure.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "King IV governance stresses ethical leadership and good corporate citizenship.",
        "Taxes fund essential public infrastructure and social development.",
        "Boards must maintain transparency and avoid aggressive or deceitful tax schemes.",
    ]
    return make_vat_question(
        "49_king_iv_ethical_governance_and_corporate_tax_citizenship",
        "King IV Ethical Governance & Corporate Tax Citizenship",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(100_000, 15_000, 115_000, "King IV Ethical Citizenship"),
    )


def _b50_master_comprehensive_vat_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # Realistic full comprehensive schedule
    sales_cash_incl = 92_000  # VAT = 12 000
    sales_credit_incl = 69_000  # VAT = 9 000
    purch_cash_incl = 46_000  # VAT = 6 000
    purch_credit_incl = 57_500  # VAT = 7 500
    ret_debtors_incl = 5_750  # VAT = 750 (reduces Output)
    ret_creditors_incl = 6_900  # VAT = 900 (increases Output / reverses Input)
    drawings_stock_cost = 4_000  # VAT = 600 (Output at 15%)
    bad_debt_incl = 4_600  # VAT = 600 (Input relief)
    discount_allowed_incl = 2_300  # VAT = 300 (Input relief)
    discount_received_incl = 3_450  # VAT = 450 (increases Output)

    tot_output = 12_000 + 9_000 + 900 + 600 + 450  # 22 950
    tot_input = 6_000 + 7_500 + 750 + 600 + 300  # 15 150
    net_payable = tot_output - tot_input  # 7 800

    prompt = (
        "A comprehensive audit of Modiba Traders (a registered VAT vendor) for the May/June tax period reveals the following figures (VAT rate = 15%):\n"
        f"• Cash sales: {rand_fmt(sales_cash_incl)} (incl. VAT)\n"
        f"• Credit sales: {rand_fmt(sales_credit_incl)} (incl. VAT)\n"
        f"• Cash purchases of stock: {rand_fmt(purch_cash_incl)} (incl. VAT)\n"
        f"• Credit purchases of stock: {rand_fmt(purch_credit_incl)} (incl. VAT)\n"
        f"• Returns by customers (credit notes issued): {rand_fmt(ret_debtors_incl)} (incl. VAT)\n"
        f"• Returns to suppliers (credit notes received): {rand_fmt(ret_creditors_incl)} (incl. VAT)\n"
        f"• Drawings of stock by owner at cost: {rand_fmt(drawings_stock_cost)} (excl. VAT)\n"
        f"• Bad debts written off: {rand_fmt(bad_debt_incl)} (incl. VAT)\n"
        f"• Discount allowed to debtors: {rand_fmt(discount_allowed_incl)} (incl. VAT)\n"
        f"• Discount received from creditors: {rand_fmt(discount_received_incl)} (incl. VAT)\n"
        "Calculate the total Output VAT, total Input VAT, and the final net amount payable to or refundable from SARS."
    )
    correct = (
        f"Total Output VAT: {rand_fmt(tot_output)}; Total Input VAT: {rand_fmt(tot_input)}; "
        f"Net Amount Payable to SARS: {rand_fmt(net_payable)} (Current Liability)"
    )
    distractors = [
        f"Total Output VAT: {rand_fmt(tot_output + 1500)}; Total Input VAT: {rand_fmt(tot_input - 1500)}; Net Amount Payable: {rand_fmt(net_payable + 3000)}",
        f"Total Output VAT: {rand_fmt(tot_input)}; Total Input VAT: {rand_fmt(tot_output)}; Net Refund Due from SARS: {rand_fmt(net_payable)}",
        f"Total Output VAT: {rand_fmt(tot_output)}; Total Input VAT: {rand_fmt(tot_input)}; Net Amount Payable to SARS: R0",
    ]
    sol = [
        "1. Output Tax Items:",
        f"   - Cash sales: {rand_fmt(sales_cash_incl)} × 15/115 = R12 000",
        f"   - Credit sales: {rand_fmt(sales_credit_incl)} × 15/115 = R9 000",
        f"   - Returns to suppliers: {rand_fmt(ret_creditors_incl)} × 15/115 = R900",
        f"   - Drawings by owner: {rand_fmt(drawings_stock_cost)} × 15% = R600",
        f"   - Discount received: {rand_fmt(discount_received_incl)} × 15/115 = R450",
        f"   Total Output VAT = {rand_fmt(tot_output)}.",
        "2. Input Tax Items:",
        f"   - Cash purchases: {rand_fmt(purch_cash_incl)} × 15/115 = R6 000",
        f"   - Credit purchases: {rand_fmt(purch_credit_incl)} × 15/115 = R7 500",
        f"   - Returns by debtors: {rand_fmt(ret_debtors_incl)} × 15/115 = R750",
        f"   - Bad debts written off: {rand_fmt(bad_debt_incl)} × 15/115 = R600",
        f"   - Discount allowed: {rand_fmt(discount_allowed_incl)} × 15/115 = R300",
        f"   Total Input VAT = {rand_fmt(tot_input)}.",
        f"3. Net Settlement = Output VAT ({rand_fmt(tot_output)}) - Input VAT ({rand_fmt(tot_input)}) = {rand_fmt(net_payable)} payable to SARS.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Group transactions into Output VAT (tax owed to SARS) and Input VAT (tax deductible).",
        "Remember: Returns to suppliers and discount received increase tax owed (Output side).",
        "Returns by customers and discount allowed reduce tax owed (Input side).",
    ]
    return make_vat_question(
        "50_master_comprehensive_vat_reconciliation_and_audit_case",
        "Master Comprehensive VAT Reconciliation & Audit Case",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="recon",
        recon_vals=("May / June Comprehensive", tot_output, tot_input, net_payable),
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_vat_output_adjustment_creditors_allowances_and_returns": _b26_vat_creditors_allowances,
    "27_vat_input_adjustment_discount_allowed_to_debtors": _b27_vat_discount_allowed,
    "28_vat_output_adjustment_discount_received_from_creditors": _b28_vat_discount_received,
    "29_vat_input_recovery_on_bad_debts_written_off": _b29_vat_bad_debts_written_off,
    "30_valid_tax_invoice_statutory_requirements_under_vat_act": _b30_valid_tax_invoice_requirements,
    "31_vat_control_account_structure_and_posting_rules": _b31_vat_control_account_structure,
    "32_calculating_net_vat_payable_to_sars_liability": _b32_calculating_net_vat_payable,
    "33_calculating_net_vat_refundable_from_sars_asset": _b33_calculating_net_vat_refundable,
    "34_reconstructing_missing_exclusive_sales_from_vat_output": _b34_reconstructing_exclusive_sales,
    "35_reconstructing_missing_inclusive_sales_from_vat_output": _b35_reconstructing_inclusive_sales,
    "36_reconstructing_missing_purchases_from_vat_input": _b36_reconstructing_purchases_from_input,
    "37_reconstructing_missing_vat_input_from_net_payable": _b37_reconstructing_vat_input_from_net,
    "38_bi_monthly_vat_201_tax_period_cycle_and_due_dates": _b38_bi_monthly_tax_periods_and_due_dates,
    "39_sars_late_submission_penalty_calculation_10_percent": _b39_late_submission_penalty_calculation,
    "40_sars_late_payment_interest_calculation": _b40_late_payment_interest_calculation,
    "41_correcting_error_omitted_sales_tax_invoice": _b41_correcting_omitted_sales_invoice,
    "42_correcting_error_omitted_supplier_credit_purchase": _b42_correcting_omitted_supplier_purchase,
    "43_correcting_error_ineligible_input_vat_claimed_on_passenger_car": _b43_correcting_ineligible_passenger_car,
    "44_correcting_error_input_vat_claimed_without_valid_tax_invoice": _b44_correcting_missing_tax_invoice,
    "45_impact_of_bad_debts_and_recoveries_on_net_vat_payable": _b45_impact_bad_debts_and_recoveries,
    "46_tax_evasion_vs_tax_avoidance_in_vat_administration": _b46_tax_evasion_vs_tax_avoidance,
    "47_fraudulent_input_vat_claims_and_fictitious_invoicing_schemes": _b47_fraudulent_invoicing_schemes,
    "48_internal_control_procedures_for_vat_compliance_and_efiling": _b48_internal_controls_vat_compliance,
    "49_king_iv_ethical_governance_and_corporate_tax_citizenship": _b49_king_iv_ethical_tax_citizenship,
    "50_master_comprehensive_vat_reconciliation_and_audit_case": _b50_master_comprehensive_vat_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

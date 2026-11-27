"""Grade 10 Accounting: Valued Added Tax (VAT).
Archetypes 26 to 50.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 2/01. Valued Added Tax.md
(Via Afrika Grade 10 Accounting, Term 2 Topic 4).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.grade10_accounting.vat_common import (
    build_supplies_classification_triad_svg,
    build_vat_calculation_triangle_svg,
    build_vat_control_t_account_svg,
    build_vat_flow_cycle_svg,
    build_vat_scenario_context,
    format_rand,
)


def archetype_26_calculate_inclusive_amount_from_vat_amount(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    base_excl = rng.choice([3000, 5000, 8000, 10000, 15000, 20000])
    vat = int(base_excl * 0.15)
    incl = base_excl + vat

    question_text = (
        f"A SARS audit certificate confirms that the **VAT portion (15%)** charged on a commercial supply by {biz} "
        f"amounts to **{format_rand(vat)}**.\n\n"
        f"Calculate the **total inclusive amount (115%)** of the invoice issued to the client."
    )
    correct = f"{format_rand(incl)} (calculated as {format_rand(vat)} ÷ 15 × 115 [or {format_rand(vat)} ÷ 0,15 × 1,15] = {format_rand(incl)})."
    distractors = [
        f"{format_rand(int(round(vat * 1.15)))} (incorrectly multiplying the VAT amount directly by 1,15).",
        f"{format_rand(int(round(vat / 14 * 114)))} (calculated using the historical 14% rate ratio).",
        f"{format_rand(int(round(vat * 10)))} (incorrectly assuming VAT is 10%)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "26_calculate_inclusive_amount_from_vat_amount",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_calculation_triangle_svg(seed, "inclusive"),
        "table": {
            "columns": ["Component", "Ratio", "Calculation", "Amount"],
            "rows": [
                ["VAT Given", "15", "Given Amount", format_rand(vat)],
                ["Exclusive Base", "100", f"{format_rand(vat)} ÷ 0,15", format_rand(base_excl)],
                ["Inclusive Total", "115", "Apply 15/115 to extract VAT from a VAT-inclusive amount, or multiply VAT by 115/15 for the inclusive total.", format_rand(incl)]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies ratio 115/15 or calculates exclusive base then adds VAT", "marks": 1},
            {"criterion": f"Calculates inclusive amount correctly as {format_rand(incl)}", "marks": 1}
        ],
        "hints": [
            "If 15 parts equal the VAT amount, how much do 115 parts equal?",
            "Divide by 15 and multiply by 115 (or divide by 0,15 then multiply by 1,15).",
            "Apply 15/115 to extract VAT from a VAT-inclusive amount, or multiply VAT by 115/15 for the inclusive total."
        ],
        "misconception_tags": ["ratio_multiplication_trap", "inclusive_base_confusion"]
    }


def archetype_27_mixed_basket_checkout_calculation_standard_zero_exempt(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    white_bread = rng.choice([16, 18, 20])
    soda = rng.choice([18, 22, 24])
    brown_bread = rng.choice([13, 14, 15])
    milk = rng.choice([25, 28, 30])
    bus_ticket = rng.choice([20, 25, 30])

    std_excl = white_bread + soda
    vat_amt = round(std_excl * 0.15, 2)
    zero_exempt_total = brown_bread + milk + bus_ticket
    total_payable = round(std_excl + vat_amt + zero_exempt_total, 2)

    question_text = (
        f"A customer at {biz}'s general grocery store buys the following basket of items (all prices exclude VAT where applicable):\n"
        f"- White bread: {format_rand(white_bread)} (Standard-rated 15%)\n"
        f"- Soft drink: {format_rand(soda)} (Standard-rated 15%)\n"
        f"- Brown bread: {format_rand(brown_bread)} (Zero-rated 0%)\n"
        f"- Fresh milk: {format_rand(milk)} (Zero-rated 0%)\n"
        f"- Commuter bus ticket: {format_rand(bus_ticket)} (Exempt)\n\n"
        f"Calculate the **total VAT amount** and the **total cash payable** at the till point."
    )
    correct = (
        f"VAT = {format_rand(vat_amt)} (15% on standard items {format_rand(std_excl)} only); "
        f"Total Cash Payable = {format_rand(total_payable)}."
    )
    distractors = [
        f"VAT = {format_rand(round((std_excl + zero_exempt_total) * 0.15, 2))} (incorrectly charging 15% on zero-rated and exempt items); Total = {format_rand(round((std_excl + zero_exempt_total) * 1.15, 2))}.",
        f"VAT = {format_rand(round(std_excl * 0.14, 2))} (using outdated 14% rate); Total = {format_rand(round(std_excl * 1.14 + zero_exempt_total, 2))}.",
        f"VAT = R0,00 (incorrectly assuming all grocery retail store transactions are exempt); Total = {format_rand(std_excl + zero_exempt_total)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "27_mixed_basket_checkout_calculation_standard_zero_exempt",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_supplies_classification_triad_svg(seed, "Standard-rated"),
        "table": {
            "columns": ["Item Description", "Base Price", "VAT Status", "VAT (15%)", "Till Amount"],
            "rows": [
                ["White bread", format_rand(white_bread), "Standard-rated (15%)", format_rand(white_bread * 0.15), format_rand(white_bread * 1.15)],
                ["Soft drink", format_rand(soda), "Standard-rated (15%)", format_rand(soda * 0.15), format_rand(soda * 1.15)],
                ["Brown bread", format_rand(brown_bread), "Zero-rated (0%)", "R0,00", format_rand(brown_bread)],
                ["Fresh milk", format_rand(milk), "Zero-rated (0%)", "R0,00", format_rand(milk)],
                ["Commuter bus ticket", format_rand(bus_ticket), "Exempt supply", "R0,00", format_rand(bus_ticket)],
                ["TOTAL CHECKOUT", format_rand(std_excl + zero_exempt_total), "-", format_rand(vat_amt), format_rand(total_payable)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies standard-rated items ({format_rand(std_excl)}) and calculates 15% VAT ({format_rand(vat_amt)})", "marks": 1},
            {"criterion": f"Calculates total till payable correctly as {format_rand(total_payable)} excluding VAT on 0%/exempt items", "marks": 1}
        ],
        "hints": [
            "Do you charge VAT on brown bread, fresh milk, or bus tickets?",
            "No, only white bread and soft drinks are standard-rated (15%).",
            f"Calculate 15% on ({format_rand(white_bread)} + {format_rand(soda)}) = {format_rand(vat_amt)}, then add all items."
        ],
        "misconception_tags": ["taxing_zero_rated_items_slip", "mixed_basket_vat_misapplication"]
    }


def archetype_28_trade_discount_and_settlement_discount_effect_on_vat(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    catalog_price = rng.choice([10000, 15000, 20000, 25000])
    trade_disc_rate = 0.20  # 20% trade discount
    net_excl = int(catalog_price * (1 - trade_disc_rate))
    vat = int(net_excl * 0.15)
    invoice_incl = net_excl + vat

    question_text = (
        f"{biz} sells merchandise with a catalogue list price of **{format_rand(catalog_price)} (excluding VAT)** to a loyal customer. "
        f"{biz} grants an immediate **20% trade discount** on the invoice.\n\n"
        f"On what base amount is the 15% VAT calculated, and what is the final **invoice total (including VAT)**?"
    )
    correct = (
        f"VAT is calculated on the net selling price after trade discount ({format_rand(net_excl)}); "
        f"VAT (15%) = {format_rand(vat)}; Final Invoice Total = {format_rand(invoice_incl)}."
    )
    distractors = [
        f"VAT is calculated on the full catalog price ({format_rand(catalog_price)} = {format_rand(int(catalog_price * 0.15))}); Invoice Total = {format_rand(net_excl + int(catalog_price * 0.15))}.",
        f"Trade discount is deducted after VAT is calculated, resulting in an invoice total of {format_rand(int(catalog_price * 1.15 * 0.80))}.",
        f"VAT is not charged at all whenever trade discount is granted to a customer."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "28_trade_discount_and_settlement_discount_effect_on_vat",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_calculation_triangle_svg(seed, "inclusive"),
        "table": {
            "columns": ["Invoice Step", "Formula", "Calculation", "Amount"],
            "rows": [
                ["Catalogue List Price", "List Price", "Given", format_rand(catalog_price)],
                ["Less: 20% Trade Discount", "List × 20%", f"{format_rand(catalog_price)} × 0,20", f"-{format_rand(int(catalog_price * trade_disc_rate))}"],
                ["Net Selling Price (Base Excl)", "List - Trade Discount", f"{format_rand(catalog_price)} - {format_rand(int(catalog_price * trade_disc_rate))}", format_rand(net_excl)],
                ["Add: 15% VAT", "Net Excl × 15%", f"{format_rand(net_excl)} × 0,15", format_rand(vat)],
                ["Final Invoice Total (Incl VAT)", "Net Excl + VAT", f"{format_rand(net_excl)} + {format_rand(vat)}", format_rand(invoice_incl)]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies trade discount first to determine net taxable exclusive base", "marks": 1},
            {"criterion": f"Calculates VAT ({format_rand(vat)}) on net base and final invoice total ({format_rand(invoice_incl)})", "marks": 1}
        ],
        "hints": [
            "Is VAT calculated before or after subtracting the trade discount?",
            "Trade discount reduces the selling price immediately; VAT is charged only on the discounted net price.",
            f"Subtract 20% from {format_rand(catalog_price)} to get {format_rand(net_excl)}, then calculate 15% VAT."
        ],
        "misconception_tags": ["trade_discount_vat_order_confusion", "settlement_vs_trade_discount_error"]
    }


def archetype_29_markup_margin_and_vat_selling_price_calculations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    cost_price = rng.choice([2000, 3000, 4000, 5000, 6000])
    markup_percent = rng.choice([25, 50, 75, 100])
    sp_excl = int(cost_price * (1 + markup_percent / 100))
    vat = int(sp_excl * 0.15)
    sp_incl = sp_excl + vat

    question_text = (
        f"{biz} purchases inventory for **{format_rand(cost_price)} (excluding VAT)** and applies a **{markup_percent}% markup on cost**.\n\n"
        f"Calculate the **selling price excluding VAT** and the **final marked selling price including 15% VAT**."
    )
    correct = (
        f"Selling Price (Excl VAT) = {format_rand(sp_excl)} ({format_rand(cost_price)} + {markup_percent}% markup); "
        f"Selling Price (Incl 15% VAT) = {format_rand(sp_incl)} ({format_rand(sp_excl)} × 1,15)."
    )
    distractors = [
        f"Selling Price (Excl) = {format_rand(cost_price)}; Selling Price (Incl) = {format_rand(int(cost_price * 1.15))} (omitting markup entirely).",
        f"Selling Price (Excl) = {format_rand(sp_excl)}; Selling Price (Incl) = {format_rand(int(round(sp_excl * 1.14)))} (using outdated 14% rate).",
        f"Selling Price (Incl) = {format_rand(int(cost_price * (1 + (markup_percent + 15) / 100)))} (incorrectly adding percentage markup and VAT rate together)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "29_markup_margin_and_vat_selling_price_calculations",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_calculation_triangle_svg(seed, "inclusive"),
        "table": {
            "columns": ["Ladder Tier", "Formula", "Calculation", "Amount"],
            "rows": [
                ["1. Cost Price (Excl)", "Base Cost", "Given", format_rand(cost_price)],
                ["2. Profit Markup", f"Cost × {markup_percent}%", f"{format_rand(cost_price)} × {markup_percent / 100}", format_rand(sp_excl - cost_price)],
                ["3. Selling Price (Excl)", "Cost + Markup", f"{format_rand(cost_price)} + {format_rand(sp_excl - cost_price)}", format_rand(sp_excl)],
                ["4. Output VAT (15%)", "SP Excl × 15%", f"{format_rand(sp_excl)} × 0,15", format_rand(vat)],
                ["5. Marked Price (Incl)", "SP Excl + VAT", f"{format_rand(sp_excl)} × 1,15", format_rand(sp_incl)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates selling price excluding VAT correctly as {format_rand(sp_excl)}", "marks": 1},
            {"criterion": f"Calculates final selling price including VAT correctly as {format_rand(sp_incl)}", "marks": 1}
        ],
        "hints": [
            "What is the sequence: Cost -> Markup -> Selling Price Excl -> Add VAT -> Price Incl.",
            f"Add {markup_percent}% to {format_rand(cost_price)} to find {format_rand(sp_excl)}, then multiply by 1,15.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["markup_and_vat_addition_trap", "cost_price_vat_misapplication"]
    }


def archetype_30_identifying_and_correcting_arithmetic_vat_errors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    base_excl = rng.choice([4000, 6000, 8000, 10000, 12000])
    incl = int(round(base_excl * 1.15))
    correct_vat = incl - base_excl
    incorrect_vat = int(round(incl * 0.15))
    error_difference = incorrect_vat - correct_vat

    question_text = (
        f"A newly appointed clerk at {biz} receives a supplier tax invoice of **{format_rand(incl)} (including 15% VAT)**. "
        f"The clerk mistakenly calculates the VAT by multiplying the inclusive amount directly by 15% ({format_rand(incorrect_vat)}).\n\n"
        f"Identify the clerk's error, state the correct statutory calculation, and determine the monetary overstatement error."
    )
    correct = (
        f"The clerk used 15% instead of the statutory inclusive fraction 15/115. "
        f"Correct VAT = {format_rand(correct_vat)} ({format_rand(incl)} × 15/115); the VAT was overstated by {format_rand(error_difference)}."
    )
    distractors = [
        f"The clerk should have used 14% ({format_rand(int(round(incl * 0.14)))}), creating an error of {format_rand(incorrect_vat - int(round(incl * 0.14)))}.",
        f"The clerk made zero errors; multiplying any invoice by 15% is the prescribed method for all VAT returns.",
        f"The clerk should have divided by 15 ({format_rand(int(round(incl / 15)))}), creating an error of {format_rand(incorrect_vat - int(round(incl / 15)))}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "30_identifying_and_correcting_arithmetic_vat_errors",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_calculation_triangle_svg(seed, "vat"),
        "table": {
            "columns": ["Method", "Formula Applied", "Calculated VAT", "Variance / Audit Finding"],
            "rows": [
                ["Clerk's Error", "Incl × 15%", format_rand(incorrect_vat), f"Overstated by {format_rand(error_difference)}"],
                ["Statutory Correct", "Incl × 15 / 115", format_rand(correct_vat), "Compliant with VAT Act Section 1"],
                ["Net Exclusive Expense", "Incl - Correct VAT", format_rand(base_excl), "Correct base for General Ledger debit"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies incorrect use of 15% on inclusive amount and prescribes 15/115 fraction", "marks": 1},
            {"criterion": f"Calculates correct VAT ({format_rand(correct_vat)}) and overstatement error ({format_rand(error_difference)})", "marks": 1}
        ],
        "hints": [
            "Why is multiplying an inclusive total by 15% an error?",
            "Because the inclusive amount is 115%, so you must multiply by 15/115.",
            f"Correct VAT is {format_rand(correct_vat)}, and the error is {format_rand(error_difference)}."
        ],
        "misconception_tags": ["inclusive_direct_percentage_slip", "audit_error_identification_failure"]
    }


def archetype_31_vat_output_concept_liability_credit_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"During monthly journal posting at {biz}, the accounting trainee reviews the sales journals. "
        f"The supervisor explains the fundamental accounting nature of **VAT Output**.\n\n"
        f"What is **VAT Output**, and why is it credited in the General Ledger as a liability?"
    )
    correct = (
        "VAT Output is the 15% tax collected or charged by the business on taxable sales and services supplied to customers. "
        "It belongs to SARS (not the business) and represents a current liability owed to the government, hence it has a credit balance."
    )
    distractors = [
        "VAT Output is an operating income account that increases owner's equity and net operating profit on the Income Statement.",
        "VAT Output is a current asset account representing cash refunds owed by SARS for zero-rated export subsidies.",
        "VAT Output is an operating expense account debited whenever the enterprise pays registered trade suppliers for stock."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "31_vat_output_concept_liability_credit_balance",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Customers"),
        "table": {
            "columns": ["Feature", "Description", "Accounting Treatment"],
            "rows": [
                ["Source", "Cash Sales (CRJ), Credit Sales (DJ), CAJ returns", "Output VAT charged to customers"],
                ["Ownership of Funds", "Belongs to SARS (State revenue)", "Business is merely a collecting agent"],
                ["Balance Classification", "Current Liability (Credit)", "Increases on Credit side of VAT Control (B12)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines VAT Output as tax collected on taxable supplies sold to customers", "marks": 1},
            {"criterion": "Explains that it represents a liability owed to SARS with a credit balance", "marks": 1}
        ],
        "hints": [
            "Does money collected from customers for VAT belong to the business or SARS?",
            "It belongs to SARS, making it a liability that is credited.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["vat_output_income_myth", "output_tax_asset_confusion"]
    }


def archetype_32_vat_input_concept_receivable_debit_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} pays commercial suppliers for trading stock, delivery fuel, and office stationery. "
        f"The bookkeeper records the 15% tax portion as **VAT Input** in the subsidiary journals.\n\n"
        f"What is **VAT Input**, and why is it debited in the General Ledger?"
    )
    correct = (
        "VAT Input is the tax paid by the registered business on legitimate business purchases and operational expenses. "
        "It represents a claim or receivable from SARS that offsets the business's VAT liability, hence it is debited."
    )
    distractors = [
        "VAT Input is a statutory fine paid to the local municipality for operating commercial delivery vehicles and machinery.",
        "VAT Input is an operating income account credited whenever the registered business purchases trading stock on credit.",
        "VAT Input is a permanent owner's equity deduction reducing the sole proprietor's capital contribution account."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "32_vat_input_concept_receivable_debit_balance",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Suppliers"),
        "table": {
            "columns": ["Feature", "Description", "Accounting Treatment"],
            "rows": [
                ["Source", "Stock purchases (CPJ/CJ), Services, DAJ returns", "Input VAT paid to registered suppliers"],
                ["Nature of Claim", "Offset against Output VAT payable", "Receivable / reduction of liability to SARS"],
                ["Balance Classification", "Debit entry in General Ledger", "Debited to VAT Control (B12)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines VAT Input as tax paid on legitimate business purchases and expenses", "marks": 1},
            {"criterion": "Explains that it is debited as a receivable claim offsetting liability to SARS", "marks": 1}
        ],
        "hints": [
            "Can a registered business claim back the VAT it pays on its trading stock and expenses?",
            "Yes, that is called VAT Input, and it is debited to reduce what is owed to SARS.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["vat_input_expense_myth", "input_credit_balance_confusion"]
    }


def archetype_33_prohibited_input_vat_entertainment_expenses(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    party_cost = rng.choice([8000, 12000, 16000, 20000])
    party_vat = int(party_cost * 15 / 115)

    question_text = (
        f"{biz} hosts an annual staff year-end Christmas party and client banquet at a local restaurant. "
        f"The restaurant invoice totals **{format_rand(party_cost)} including 15% VAT ({format_rand(party_vat)})**.\n\n"
        f"May {biz} claim the {format_rand(party_vat)} as **Input VAT** from SARS on its next VAT 201 return?"
    )
    correct = (
        "NO. Section 17(2)(a) of the VAT Act strictly PROHIBITS claiming input VAT on entertainment expenses "
        "(including staff parties, customer restaurant meals, food, beverages, and hospitality), even if incurred for business purposes."
    )
    distractors = [
        "YES. All operating expenses incurred by a registered VAT vendor automatically qualify for full 100% input VAT deductions.",
        "YES, provided the restaurant is a registered VAT vendor and issues a valid tax invoice showing its VAT registration number.",
        "YES, provided the business donates any leftover food and beverages from the function to a registered local charity."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "33_prohibited_input_vat_entertainment_expenses",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Suppliers"),
        "table": {
            "columns": ["Expense Item", "Invoice Total", "Input VAT Claimable?", "Statutory Provision"],
            "rows": [
                ["Staff Year-End Banquet", format_rand(party_cost), "NO (R0,00 claimable)", "Section 17(2)(a) Entertainment denial"],
                ["Client Restaurant Lunches", "Various", "NO (R0,00 claimable)", "Entertainment restriction"],
                ["Staff Overnight Business Travel Meals", "Subsistence", "YES (Subject to statutory travel limits)", "Special business travel exemption"]
            ]
        },
        "marking_schema": [
            {"criterion": "States clearly that input VAT cannot be claimed on entertainment expenses", "marks": 1},
            {"criterion": "Cites statutory denial for staff parties, meals, beverages, and hospitality", "marks": 1}
        ],
        "hints": [
            "Does SARS allow businesses to claim back VAT on restaurant food, drinks, and staff parties?",
            "No, entertainment is specifically prohibited under the VAT Act.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["entertainment_input_vat_trap", "blanket_expense_deduction_myth"]
    }


def archetype_34_prohibited_input_vat_passenger_motor_vehicles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    car_price = rng.choice([345000, 460000, 575000])
    car_vat = int(car_price * 15 / 115)
    bakkie_price = rng.choice([287500, 322000, 402500])
    bakkie_vat = int(bakkie_price * 15 / 115)

    question_text = (
        f"{biz} purchases two vehicles on the same day for business use:\n"
        f"1. A luxury passenger sedan car for the manager for {format_rand(car_price)} (including {format_rand(car_vat)} VAT);\n"
        f"2. A single-cab delivery bakkie for merchandise deliveries for {format_rand(bakkie_price)} (including {format_rand(bakkie_vat)} VAT).\n\n"
        f"How much total **Input VAT** may {biz} legally claim from SARS across these two vehicle acquisitions?"
    )
    correct = (
        f"Only {format_rand(bakkie_vat)} (on the delivery bakkie). Input VAT on passenger motor vehicles is strictly prohibited "
        f"under Section 17(2)(c) of the VAT Act, whereas commercial delivery vehicles (single-cab bakkies) qualify for full input VAT deduction."
    )
    distractors = [
        f"{format_rand(car_vat + bakkie_vat)} (claiming input VAT on both vehicles because both are used for commercial enterprise).",
        f"{format_rand(car_vat)} (claiming on the luxury sedan but not on the delivery bakkie).",
        f"R0,00 (prohibiting all vehicle input tax claims in South Africa)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "34_prohibited_input_vat_passenger_motor_vehicles",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Suppliers"),
        "table": {
            "columns": ["Vehicle Type", "Primary Design", "Gross Price", "Input VAT Claimable?"],
            "rows": [
                ["Passenger Sedan / Station Wagon", "Conveyance of passengers", format_rand(car_price), "NO (Prohibited under Section 17(2)(c))"],
                ["Double-Cab Bakkie", "Passenger / goods hybrid", "Various", "NO (Classified as passenger motor car)"],
                ["Single-Cab Delivery Bakkie", "Carriage of freight / goods", format_rand(bakkie_price), f"YES ({format_rand(bakkie_vat)} claimable)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies passenger car input VAT denial under Section 17(2)(c)", "marks": 1},
            {"criterion": f"Allows input VAT only on commercial delivery bakkie ({format_rand(bakkie_vat)})", "marks": 1}
        ],
        "hints": [
            "Can a business claim input VAT on a passenger sedan car?",
            "No, passenger cars are prohibited, but single-cab delivery bakkies are allowed.",
            f"Only the VAT on the delivery bakkie ({format_rand(bakkie_vat)}) can be claimed."
        ],
        "misconception_tags": ["passenger_car_input_vat_error", "double_cab_vs_single_cab_confusion"]
    }


def archetype_35_prohibited_input_vat_club_memberships_recreation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    golf_sub = rng.choice([15000, 23000, 34500])
    saica_sub = rng.choice([11500, 13800, 17250])

    question_text = (
        f"{biz} pays two annual membership subscriptions via EFT from the business bank account:\n"
        f"1. {format_rand(golf_sub)} (incl VAT) for the owner's corporate country golf club membership;\n"
        f"2. {format_rand(saica_sub)} (incl VAT) for the head accountant's professional accounting body membership.\n\n"
        f"What is the statutory VAT treatment regarding claiming **Input VAT** on these two membership subscriptions?"
    )
    correct = (
        "Input VAT is strictly prohibited on the golf club membership (sporting/social/recreational club fees under Section 17(2)(b)), "
        "while input VAT may be legitimately claimed on the professional accounting body membership required for trade."
    )
    distractors = [
        "Input VAT can be claimed on both subscriptions because both are paid from the business bank account.",
        "Input VAT cannot be claimed on either subscription because all professional memberships are exempt from VAT.",
        "Input VAT can be claimed on the golf club fee but is prohibited on the professional accounting subscription."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "35_prohibited_input_vat_club_memberships_recreation",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Suppliers"),
        "table": {
            "columns": ["Subscription Nature", "Statutory Classification", "Input VAT Claimable?"],
            "rows": [
                ["Golf Club / Gym / Sports Club", "Social / Sporting / Recreation", "NO: Strictly prohibited by Section 17(2)(b)"],
                ["Professional Accounting Body (SAICA/SAIPA)", "Professional trade regulatory body", "YES: Fully claimable for business trade"],
                ["Chamber of Commerce", "Business networking association", "YES: Fully claimable"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies sporting/recreational club memberships as prohibited input tax", "marks": 1},
            {"criterion": "Allows input tax claim on professional trade bodies required for business operations", "marks": 1}
        ],
        "hints": [
            "Does SARS allow input VAT claims on golf club and gym memberships?",
            "No, recreational and sporting club fees are denied, but professional body fees are permitted.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["recreational_club_input_vat_slip", "professional_membership_confusion"]
    }


def archetype_36_legitimate_input_vat_commercial_vehicles_equipment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} is reviewing its monthly capital and operating expenditure to compile an input tax schedule. "
        f"Which of the following items represents a **legitimate, fully claimable Input VAT deduction** from SARS?"
    )
    correct = (
        "Commercial delivery trucks, forklift machinery, office computer equipment, commercial premises rental, and stationery."
    )
    distractors = [
        "A luxury double-cab bakkie for the owner's personal weekend camping trips.",
        "Staff year-end cocktail party catering and client restaurant dinners.",
        "Golf club and country club annual corporate subscriptions."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "36_legitimate_input_vat_commercial_vehicles_equipment",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Suppliers"),
        "table": {
            "columns": ["Category", "Eligible Commercial Items", "Input Tax Status"],
            "rows": [
                ["Capital Assets", "Delivery bakkies (single-cab), forklifts, computers, shelving", "Full 15% input deduction"],
                ["Operating Consumables", "Stationery, packaging materials, cleaning supplies", "Full 15% input deduction"],
                ["Commercial Services", "Business premises rent, auditing fees, commercial telecom", "Full 15% input deduction"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies commercial equipment, delivery trucks, rent, and computers as legitimate input VAT", "marks": 1},
            {"criterion": "Distinguishes permissible trade inputs from prohibited personal/entertainment items", "marks": 1}
        ],
        "hints": [
            "Which items are legitimate business tools used directly for commercial trade?",
            "Commercial trucks, computers, and office stationery are valid; luxury passenger cars and parties are prohibited.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["commercial_asset_vat_confusion", "input_claim_eligibility_bounds"]
    }


def archetype_37_vat_on_bad_debts_written_off_input_vat_relief(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    customer = ctx["customer"]
    debt_amt = rng.choice([2300, 3450, 4600, 5750, 6900])
    vat_relief = int(round(debt_amt * 15 / 115))
    net_bad_debt = debt_amt - vat_relief

    question_text = (
        f"A debtor, {customer}, is declared insolvent. {biz} writes off {customer}'s outstanding balance of "
        f"**{format_rand(debt_amt)} (including VAT)** as an irrecoverable bad debt in the General Journal.\n\n"
        f"How is the VAT on this bad debt treated, and how much **VAT relief (input tax)** can {biz} claim back from SARS?"
    )
    correct = (
        f"{biz} previously paid Output VAT on the original credit sale; under Section 22, it can now claim back "
        f"{format_rand(vat_relief)} ({format_rand(debt_amt)} × 15/115) as an Input VAT adjustment by debiting VAT Control."
    )
    distractors = [
        f"{biz} must pay an additional {format_rand(vat_relief)} penalty to SARS for failing to collect the cash.",
        f"{biz} can claim {format_rand(int(round(debt_amt * 0.15)))} by multiplying the inclusive balance directly by 15%.",
        f"Zero VAT relief is permitted because bad debts are treated as exempt private losses under tax law."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "37_vat_on_bad_debts_written_off_input_vat_relief",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_control_t_account_svg(seed, balance_label="Bad Debt Input Relief"),
        "table": {
            "columns": ["General Journal Account", "Debit", "Credit", "Explanation"],
            "rows": [
                ["Bad Debts (Expense)", format_rand(net_bad_debt), "", "Base debt written off to profit or loss"],
                ["VAT Control (Debit Input Relief)", format_rand(vat_relief), "", "Section 22 recovery of Output VAT previously remitted"],
                ["Debtors Control (Asset)", "", format_rand(debt_amt), f"Removes {customer}'s gross debt from asset ledger"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates VAT relief correctly as {format_rand(vat_relief)} using 15/115 fraction", "marks": 1},
            {"criterion": "Explains that VAT Control is debited to recover tax previously paid on credit sale", "marks": 1}
        ],
        "hints": [
            "Did the business already pay Output VAT when the credit sale was originally made?",
            "Yes, so when the customer defaults, the business can claim that VAT back by debiting VAT Control.",
            f"Calculate {format_rand(debt_amt)} × 15/115 = {format_rand(vat_relief)}."
        ],
        "misconception_tags": ["bad_debt_vat_forfeiture_myth", "bad_debt_inclusive_fraction_slip"]
    }


def archetype_38_vat_on_recovery_of_bad_debts_output_vat_liability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    customer = ctx["customer"]
    recovered_amt = rng.choice([2300, 3450, 4600, 5750])
    vat_output = int(round(recovered_amt * 15 / 115))
    net_income = recovered_amt - vat_output

    question_text = (
        f"A former debtor, {customer}, whose account was previously written off as a bad debt, unexpectedly pays "
        f"**{format_rand(recovered_amt)} cash** in full settlement of the debt.\n\n"
        f"What is the statutory VAT consequence of this recovery, and how is it recorded in the General Ledger?"
    )
    correct = (
        f"{biz} must account for **Output VAT of {format_rand(vat_output)}** ({format_rand(recovered_amt)} × 15/115) to SARS; "
        f"in the General Ledger, Bank is debited with {format_rand(recovered_amt)}, Bad Debts Recovered is credited with {format_rand(net_income)}, "
        f"and VAT Control is credited with {format_rand(vat_output)}."
    )
    distractors = [
        f"The full {format_rand(recovered_amt)} is tax-free windfall profit, with zero VAT liability owed to SARS.",
        f"{biz} must pay {format_rand(int(round(recovered_amt * 0.15)))} Input VAT to the debtor as a reward for honest repayment.",
        f"The payment is recorded as an exempt financial service with no posting to the VAT Control account."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "38_vat_on_recovery_of_bad_debts_output_vat_liability",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_control_t_account_svg(seed, balance_label="Bad Debt Recovery Output"),
        "table": {
            "columns": ["Account Involved", "Debit (Rands)", "Credit (Rands)", "Rationale"],
            "rows": [
                ["Bank (Asset)", format_rand(recovered_amt), "", "Gross cash collected deposited into bank account"],
                ["Bad Debts Recovered (Income)", "", format_rand(net_income), "Net recovery credited to income statement"],
                ["VAT Control (Liability)", "", format_rand(vat_output), "Output VAT liability payable to SARS"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies that recovery triggers Output VAT liability of {format_rand(vat_output)}", "marks": 1},
            {"criterion": "Explains General Ledger posting: Cr VAT Control, Cr Bad Debts Recovered, Dr Bank", "marks": 1}
        ],
        "hints": [
            "If you previously claimed VAT relief when writing off a bad debt, what happens when the debtor repays?",
            "You must pay that Output VAT back to SARS by crediting VAT Control.",
            f"Calculate {format_rand(recovered_amt)} × 15/115 = {format_rand(vat_output)} Output VAT."
        ],
        "misconception_tags": ["bad_debt_recovery_tax_free_myth", "output_vat_omission_on_recovery"]
    }


def archetype_39_vat_on_owner_drawings_of_trading_stock_output_vat(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    owner = ctx["owner"]
    stock_cost = rng.choice([2000, 3000, 4000, 5000, 6000])
    vat_output = int(stock_cost * 0.15)
    total_drawings = stock_cost + vat_output

    question_text = (
        f"{owner}, sole trader of {biz}, takes trading stock with a cost price of **{format_rand(stock_cost)} (excluding VAT)** "
        f"for personal family consumption at home.\n\n"
        f"Why must VAT be accounted for on this transaction, and what is the correct General Journal entry?"
    )
    correct = (
        f"Input VAT was claimed when the business originally purchased the stock; because the goods are diverted to private use, "
        f"{biz} must account for **Output VAT of {format_rand(vat_output)}** (15% on cost price). "
        f"Entry: Debit Drawings {format_rand(total_drawings)}, Credit Trading Stock {format_rand(stock_cost)}, Credit VAT Control {format_rand(vat_output)}."
    )
    distractors = [
        f"No VAT is charged because an owner cannot buy goods from their own business: Debit Drawings {format_rand(stock_cost)}, Credit Trading Stock {format_rand(stock_cost)}.",
        f"VAT Input of {format_rand(vat_output)} is claimed from SARS: Debit VAT Control {format_rand(vat_output)}, Credit Drawings {format_rand(vat_output)}.",
        f"VAT is calculated on retail selling price with a 200% penalty levied by the bookkeeper."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "39_vat_on_owner_drawings_of_trading_stock_output_vat",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_control_t_account_svg(seed, balance_label="Owner Drawings Adjustment"),
        "table": {
            "columns": ["General Journal Account", "Debit", "Credit", "Explanation"],
            "rows": [
                ["Drawings (Equity reduction)", format_rand(total_drawings), "", "Gross value taken by owner (Cost + 15% VAT)"],
                ["Trading Stock (Asset)", "", format_rand(stock_cost), "Removes cost of goods from inventory ledger"],
                ["VAT Control (Liability)", "", format_rand(vat_output), "Output VAT adjustment owed to SARS on private consumption"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies Output VAT adjustment of {format_rand(vat_output)} on stock drawings cost price", "marks": 1},
            {"criterion": "Formulates correct GJ entry: Dr Drawings, Cr Trading Stock, Cr VAT Control", "marks": 1}
        ],
        "hints": [
            "Since the business claimed input VAT when buying the stock, what must it pay when the owner takes it home?",
            "It must pay Output VAT at 15% on the cost price to reverse the tax benefit.",
            f"Debit Drawings {format_rand(total_drawings)}, Credit Stock {format_rand(stock_cost)}, Credit VAT Control {format_rand(vat_output)}."
        ],
        "misconception_tags": ["drawings_vat_exemption_myth", "drawings_vat_input_error"]
    }


def archetype_40_vat_treatment_of_cash_and_private_asset_drawings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    owner = ctx["owner"]
    cash_drawings = rng.choice([5000, 8000, 10000, 15000])

    question_text = (
        f"{owner}, owner of {biz}, withdraws **{format_rand(cash_drawings)} cash** from the business bank account "
        f"to pay for private household domestic expenses.\n\n"
        f"What is the correct statutory VAT treatment for **drawings of cash**?"
    )
    correct = (
        "There is ZERO VAT on cash drawings (money is a medium of exchange and is NOT a supply of goods or services); "
        f"the full amount is recorded as Debit Drawings {format_rand(cash_drawings)} and Credit Bank {format_rand(cash_drawings)}, with no entry in VAT Control."
    )
    distractors = [
        f"15% VAT ({format_rand(int(cash_drawings * 0.15))}) must be credited to VAT Control as cash Output VAT.",
        f"15/115 VAT ({format_rand(int(cash_drawings * 15 / 115))}) must be debited to VAT Control as cash Input relief.",
        f"Cash withdrawals by an owner incur a special 20% municipal surcharge payable to the city council."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "40_vat_treatment_of_cash_and_private_asset_drawings",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Business Vendor"),
        "table": {
            "columns": ["Drawings Type", "Asset Withdrawn", "VAT Treatment", "General Ledger Impact"],
            "rows": [
                ["Cash Drawings", "Money / Bank funds", "NO VAT (Money is non-taxable)", "Dr Drawings, Cr Bank (No VAT Control)"],
                ["Trading Stock Drawings", "Commercial merchandise", "15% Output VAT on Cost", "Dr Drawings, Cr Trading Stock, Cr VAT Control"],
                ["Equipment Drawings", "Fixed Capital Asset", "15% Output VAT on Market Value", "Dr Drawings, Cr Equipment, Cr VAT Control"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies that cash drawings have zero VAT implications", "marks": 1},
            {"criterion": "Explains that money is a medium of exchange and not a taxable supply", "marks": 1}
        ],
        "hints": [
            "Is cash money subject to VAT when withdrawn by an owner?",
            "No, money is not goods or services, so cash drawings have zero VAT.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["cash_drawings_vat_trap", "money_as_taxable_supply_error"]
    }


def archetype_41_recording_vat_in_cash_receipts_journal_crj(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    sales_excl = rng.choice([10000, 14000, 18000, 22000, 26000])
    vat_output = int(sales_excl * 0.15)
    bank_incl = sales_excl + vat_output

    question_text = (
        f"{biz} conducts daily cash trading. Total cash sales for the day amount to **{format_rand(sales_excl)} (excluding VAT)**.\n\n"
        f"How is this transaction analyzed and recorded across the columns of the **Cash Receipts Journal (CRJ)**?"
    )
    correct = (
        f"Bank column (Gross cash deposited) = {format_rand(bank_incl)}; "
        f"Sales column (Base revenue excluding VAT) = {format_rand(sales_excl)}; "
        f"VAT Output column = {format_rand(vat_output)}."
    )
    distractors = [
        f"Bank = {format_rand(sales_excl)}; Sales = {format_rand(sales_excl)}; VAT Output = R0,00.",
        f"Bank = {format_rand(sales_excl)}; Sales = {format_rand(bank_incl)}; VAT Output = {format_rand(vat_output)}.",
        f"Bank = {format_rand(bank_incl)}; Sales = {format_rand(bank_incl)}; VAT Input = {format_rand(vat_output)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "41_recording_vat_in_cash_receipts_journal_crj",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Customers"),
        "table": {
            "columns": ["CRJ Column", "Accounting Nature", "Amount (Rands)"],
            "rows": [
                ["Bank", "Gross asset inflow (Inclusive)", format_rand(bank_incl)],
                ["Sales", "Operating income (Exclusive)", format_rand(sales_excl)],
                ["VAT Output", "Current liability owed to SARS", format_rand(vat_output)],
                ["Cost of Sales", "Expense matching cost of goods", "Posted to inventory ledger"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Allocates gross inclusive amount ({format_rand(bank_incl)}) to Bank column", "marks": 1},
            {"criterion": f"Allocates exclusive base ({format_rand(sales_excl)}) to Sales and VAT ({format_rand(vat_output)}) to Output column", "marks": 1}
        ],
        "hints": [
            "In the CRJ, does Bank receive the inclusive or exclusive amount?",
            "Bank receives the total cash including VAT; Sales records the exclusive amount; VAT Output records the 15% tax.",
            f"Bank = {format_rand(bank_incl)}, Sales = {format_rand(sales_excl)}, VAT Output = {format_rand(vat_output)}."
        ],
        "misconception_tags": ["crj_vat_column_confusion", "sales_inclusive_recording_slip"]
    }


def archetype_42_recording_vat_in_cash_payments_journal_cpj(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    supplier = ctx["supplier"]
    stock_excl = rng.choice([8000, 12000, 16000, 20000])
    vat_input = int(stock_excl * 0.15)
    bank_incl = stock_excl + vat_input

    question_text = (
        f"{biz} pays {supplier} via EFT for trading stock costing **{format_rand(stock_excl)} excluding VAT**.\n\n"
        f"How is this payment recorded across the columns of the **Cash Payments Journal (CPJ)**?"
    )
    correct = (
        f"Bank column (Gross cash paid) = {format_rand(bank_incl)}; "
        f"Trading Stock column (Asset base excluding VAT) = {format_rand(stock_excl)}; "
        f"VAT Input column = {format_rand(vat_input)}."
    )
    distractors = [
        f"Bank = {format_rand(stock_excl)}; Trading Stock = {format_rand(stock_excl)}; VAT Input = R0,00.",
        f"Bank = {format_rand(bank_incl)}; Trading Stock = {format_rand(bank_incl)}; VAT Output = {format_rand(vat_input)}.",
        f"Bank = {format_rand(stock_excl)}; Trading Stock = {format_rand(bank_incl)}; VAT Input = {format_rand(vat_input)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "42_recording_vat_in_cash_payments_journal_cpj",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Suppliers"),
        "table": {
            "columns": ["CPJ Column", "Accounting Nature", "Amount (Rands)"],
            "rows": [
                ["Bank", "Gross asset outflow (Inclusive)", format_rand(bank_incl)],
                ["Trading Stock", "Asset acquisition cost (Exclusive)", format_rand(stock_excl)],
                ["VAT Input", "Claimable tax receivable from SARS", format_rand(vat_input)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Allocates gross payment ({format_rand(bank_incl)}) to Bank column", "marks": 1},
            {"criterion": f"Allocates exclusive base ({format_rand(stock_excl)}) to Trading Stock and tax ({format_rand(vat_input)}) to VAT Input column", "marks": 1}
        ],
        "hints": [
            "In the CPJ, what does Bank pay and what does Trading Stock record?",
            "Bank pays the full invoice total; Trading Stock is debited with the exclusive cost; VAT Input records the 15% claim.",
            f"Bank = {format_rand(bank_incl)}, Trading Stock = {format_rand(stock_excl)}, VAT Input = {format_rand(vat_input)}."
        ],
        "misconception_tags": ["cpj_vat_input_misplacement", "inventory_capitalizing_vat_slip"]
    }


def archetype_43_recording_vat_in_debtors_journal_dj(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    customer = ctx["customer"]
    sales_excl = rng.choice([6000, 8400, 10200, 14000])
    vat_output = int(sales_excl * 0.15)
    debtors_incl = sales_excl + vat_output

    question_text = (
        f"{biz} sells merchandise on credit to debtor {customer} for **{format_rand(sales_excl)} excluding VAT**.\n\n"
        f"How is this credit transaction entered in the **Debtors Journal (DJ)**?"
    )
    correct = (
        f"Debtors Control column (Gross debt owed) = {format_rand(debtors_incl)}; "
        f"Sales column (Base revenue) = {format_rand(sales_excl)}; "
        f"VAT Output column = {format_rand(vat_output)}."
    )
    distractors = [
        f"Debtors Control = {format_rand(sales_excl)}; Sales = {format_rand(sales_excl)}; VAT Output = R0,00.",
        f"Debtors Control = {format_rand(sales_excl)}; Sales = {format_rand(debtors_incl)}; VAT Input = {format_rand(vat_output)}.",
        f"Debtors Control = {format_rand(debtors_incl)}; Sales = {format_rand(debtors_incl)}; VAT Output = {format_rand(vat_output)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "43_recording_vat_in_debtors_journal_dj",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Customers"),
        "table": {
            "columns": ["Debtors Journal Column", "General Ledger Posting", "Amount"],
            "rows": [
                ["Debtors Control", "Debit Debtors Control (Inclusive)", format_rand(debtors_incl)],
                ["Sales", "Credit Sales (Exclusive)", format_rand(sales_excl)],
                ["VAT Output", "Credit VAT Control (Liability)", format_rand(vat_output)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Allocates gross receivable ({format_rand(debtors_incl)}) to Debtors Control", "marks": 1},
            {"criterion": f"Splits into Sales ({format_rand(sales_excl)}) and VAT Output ({format_rand(vat_output)})", "marks": 1}
        ],
        "hints": [
            "Does the customer owe the exclusive price or the inclusive price?",
            "The customer owes the full inclusive price, while Sales receives the exclusive price and VAT Output receives 15%.",
            f"Debtors Control = {format_rand(debtors_incl)}, Sales = {format_rand(sales_excl)}, VAT Output = {format_rand(vat_output)}."
        ],
        "misconception_tags": ["dj_debtor_balance_understatement", "vat_output_dj_omission"]
    }


def archetype_44_recording_vat_in_debtors_allowances_journal_daj(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    customer = ctx["customer"]
    returns_excl = rng.choice([800, 1200, 1600, 2000])
    vat_reversal = int(returns_excl * 0.15)
    credit_note_incl = returns_excl + vat_reversal

    question_text = (
        f"{biz} issues a credit note to debtor {customer} for damaged goods returned. "
        f"The original selling price of the returned goods was **{format_rand(returns_excl)} excluding VAT**.\n\n"
        f"How is this credit note recorded in the **Debtors Allowances Journal (DAJ)**?"
    )
    correct = (
        f"Debtors Control column = {format_rand(credit_note_incl)} (reducing the customer's debt); "
        f"Debtors Allowances column = {format_rand(returns_excl)} (base allowance); "
        f"VAT Output reduction (Input relief) column = {format_rand(vat_reversal)}."
    )
    distractors = [
        f"Debtors Control = {format_rand(returns_excl)}; Debtors Allowances = {format_rand(returns_excl)}; VAT = R0,00.",
        f"Debtors Control = {format_rand(credit_note_incl)}; Debtors Allowances = {format_rand(credit_note_incl)}; VAT = {format_rand(vat_reversal)}.",
        f"Debtors Control = {format_rand(returns_excl)}; Debtors Allowances = {format_rand(credit_note_incl)}; VAT Output = {format_rand(vat_reversal)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "44_recording_vat_in_debtors_allowances_journal_daj",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_control_t_account_svg(seed, balance_label="Debtors Allowances Relief"),
        "table": {
            "columns": ["DAJ Column", "General Ledger Posting", "Amount"],
            "rows": [
                ["Debtors Control", "Credit Debtors Control (Reduces asset)", format_rand(credit_note_incl)],
                ["Debtors Allowances", "Debit Debtors Allowances (Reduces revenue)", format_rand(returns_excl)],
                ["VAT Output Adjustment", "Debit VAT Control (Reduces liability to SARS)", format_rand(vat_reversal)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Reduces customer account by full credit note ({format_rand(credit_note_incl)})", "marks": 1},
            {"criterion": f"Allocates {format_rand(returns_excl)} to Debtors Allowances and {format_rand(vat_reversal)} to VAT adjustment", "marks": 1}
        ],
        "hints": [
            "When goods are returned, does the credit note include VAT?",
            "Yes, the credit note reverses both the sales price and the output VAT previously charged.",
            f"Debtors Control = {format_rand(credit_note_incl)}, Allowances = {format_rand(returns_excl)}, VAT = {format_rand(vat_reversal)}."
        ],
        "misconception_tags": ["daj_vat_omission_error", "credit_note_base_confusion"]
    }


def archetype_45_recording_vat_in_creditors_journal_cj(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    supplier = ctx["supplier"]
    purchases_excl = rng.choice([15000, 20000, 25000, 30000])
    vat_input = int(purchases_excl * 0.15)
    creditors_incl = purchases_excl + vat_input

    question_text = (
        f"{biz} purchases inventory on credit from {supplier} for **{format_rand(purchases_excl)} excluding VAT**.\n\n"
        f"How is this credit purchase recorded in the **Creditors Journal (CJ)**?"
    )
    correct = (
        f"Creditors Control column (Gross debt owed to supplier) = {format_rand(creditors_incl)}; "
        f"Trading Stock column (Asset base) = {format_rand(purchases_excl)}; "
        f"VAT Input column (Claimable from SARS) = {format_rand(vat_input)}."
    )
    distractors = [
        f"Creditors Control = {format_rand(purchases_excl)}; Trading Stock = {format_rand(purchases_excl)}; VAT Input = R0,00.",
        f"Creditors Control = {format_rand(creditors_incl)}; Trading Stock = {format_rand(creditors_incl)}; VAT Output = {format_rand(vat_input)}.",
        f"Creditors Control = {format_rand(purchases_excl)}; Trading Stock = {format_rand(creditors_incl)}; VAT Input = {format_rand(vat_input)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "45_recording_vat_in_creditors_journal_cj",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Suppliers"),
        "table": {
            "columns": ["CJ Column", "General Ledger Posting", "Amount"],
            "rows": [
                ["Creditors Control", "Credit Creditors Control (Liability)", format_rand(creditors_incl)],
                ["Trading Stock", "Debit Trading Stock (Asset base)", format_rand(purchases_excl)],
                ["VAT Input", "Debit VAT Control (Receivable)", format_rand(vat_input)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Allocates total invoice debt ({format_rand(creditors_incl)}) to Creditors Control", "marks": 1},
            {"criterion": f"Allocates {format_rand(purchases_excl)} to Trading Stock and {format_rand(vat_input)} to VAT Input", "marks": 1}
        ],
        "hints": [
            "How much do you owe the supplier: the exclusive or inclusive amount?",
            "You owe the full inclusive invoice; Trading Stock is debited with the base; VAT Input is debited with 15%.",
            f"Creditors Control = {format_rand(creditors_incl)}, Stock = {format_rand(purchases_excl)}, VAT Input = {format_rand(vat_input)}."
        ],
        "misconception_tags": ["cj_vat_allocation_slip", "supplier_liability_understatement"]
    }


def archetype_46_recording_vat_in_creditors_allowances_journal_caj(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    supplier = ctx["supplier"]
    returns_excl = rng.choice([1500, 2000, 3000, 4000])
    vat_reduction = int(returns_excl * 0.15)
    debit_note_incl = returns_excl + vat_reduction

    question_text = (
        f"{biz} returns defective stock costing **{format_rand(returns_excl)} excluding VAT** to supplier {supplier}. "
        f"A debit note is issued and recorded in the **Creditors Allowances Journal (CAJ)**.\n\n"
        f"How is this return recorded across the columns of the CAJ?"
    )
    correct = (
        f"Creditors Control = {format_rand(debit_note_incl)}; "
        f"Trading Stock = {format_rand(returns_excl)}; "
        f"VAT Input = {format_rand(vat_reduction)}."
    )
    distractors = [
        f"Creditors Control = {format_rand(returns_excl)}; Trading Stock = {format_rand(returns_excl)}; VAT = R0,00.",
        f"Creditors Control = {format_rand(debit_note_incl)}; Trading Stock = {format_rand(debit_note_incl)}; VAT = {format_rand(vat_reduction)}.",
        f"Creditors Control = {format_rand(returns_excl)}; Trading Stock = {format_rand(debit_note_incl)}; VAT Input = {format_rand(vat_reduction)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "46_recording_vat_in_creditors_allowances_journal_caj",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_control_t_account_svg(seed, balance_label="Creditors Allowances Adjustment"),
        "table": {
            "columns": ["CAJ Column", "General Ledger Posting", "Amount"],
            "rows": [
                ["Creditors Control", "Debit Creditors Control (Reduces liability)", format_rand(debit_note_incl)],
                ["Trading Stock", "Credit Trading Stock (Reduces asset)", format_rand(returns_excl)],
                ["VAT Input Adjustment", "Credit VAT Control (Reduces input claim from SARS)", format_rand(vat_reduction)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Allocates full debit note ({format_rand(debit_note_incl)}) to Creditors Control", "marks": 1},
            {"criterion": f"Allocates {format_rand(returns_excl)} to Trading Stock and {format_rand(vat_reduction)} to VAT adjustment", "marks": 1}
        ],
        "hints": [
            "When you return goods to a supplier, by how much does your debt decrease?",
            "It decreases by the full inclusive amount of the debit note.",
            f"Creditors Control = {format_rand(debit_note_incl)}, Stock = {format_rand(returns_excl)}, VAT = {format_rand(vat_reduction)}."
        ],
        "misconception_tags": ["caj_vat_reversal_slip", "supplier_debit_note_confusion"]
    }


def archetype_47_general_ledger_vat_control_account_postings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"At the end of the monthly accounting cycle, {biz} posts column totals from subsidiary journals "
        f"to the **VAT Control Account [B12]** in the General Ledger.\n\n"
        f"Which entries are correctly posted to the **Debit** and **Credit** sides of the VAT Control Account?"
    )
    correct = (
        "Debit side: Input VAT from CPJ (cash purchases/expenses), Input VAT from CJ (credit purchases), and Output VAT reduction from DAJ (customer returns); "
        "Credit side: Output VAT from CRJ (cash sales), Output VAT from DJ (credit sales), and Input VAT reduction from CAJ (supplier returns)."
    )
    distractors = [
        "Debit side: All cash and credit sales revenues from CRJ and DJ; Credit side: All trading stock purchases from CPJ and CJ.",
        "Debit side: Output VAT collected from CRJ and DJ plus CAJ adjustments; Credit side: Input VAT paid from CPJ and CJ plus DAJ adjustments.",
        "Debit side: Total owner cash drawings and petty cash floats; Credit side: Total bank interest received and discount allowed."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "47_general_ledger_vat_control_account_postings",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_control_t_account_svg(seed, balance_label="General Ledger Postings"),
        "table": {
            "columns": ["Debit Side (Dr)", "Posting Source", "Credit Side (Cr)", "Posting Source"],
            "rows": [
                ["Bank / CPJ", "Cash purchases & expenses (Input)", "Bank / CRJ", "Cash sales (Output)"],
                ["Creditors Control / CJ", "Credit purchases & expenses (Input)", "Debtors Control / DJ", "Credit sales (Output)"],
                ["Debtors Allowances / DAJ", "Customer returns (Output reversal)", "Creditors Allowances / CAJ", "Supplier returns (Input reversal)"],
                ["Bad Debts / GJ", "Bad debt tax relief", "Drawings / GJ", "Stock drawings tax adjustment"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies debit entries: CPJ, CJ, DAJ, bad debts relief", "marks": 1},
            {"criterion": "Identifies credit entries: CRJ, DJ, CAJ, stock drawings output", "marks": 1}
        ],
        "hints": [
            "Which side of VAT Control receives Input VAT (purchases), and which side receives Output VAT (sales)?",
            "Debit side receives Input VAT (CPJ, CJ) and customer returns (DAJ); Credit side receives Output VAT (CRJ, DJ) and supplier returns (CAJ).",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["vat_control_posting_inversion", "subsidiary_journal_posting_slip"]
    }


def archetype_48_calculating_net_balance_owed_to_or_refundable_by_sars(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    output_vat = rng.choice([36000, 48000, 54000, 62000, 75000])
    input_vat = rng.choice([22000, 28000, 34000, 41000, 49000])
    net_payable = output_vat - input_vat

    question_text = (
        f"At the close of a two-month tax period, {biz}'s General Ledger reflects total **Output VAT of {format_rand(output_vat)}** "
        f"and total **Input VAT of {format_rand(input_vat)}**.\n\n"
        f"What is the net VAT position, and how is it settled with SARS?"
    )
    correct = (
        f"{biz} has a **Credit balance of {format_rand(net_payable)} (Owed to SARS)** because Output VAT exceeds Input VAT; "
        f"this amount must be paid over to SARS via eFiling by the last business day of the month."
    )
    distractors = [
        f"{biz} has a Debit balance of {format_rand(net_payable)} (Refund from SARS), which SARS will pay into {biz}'s bank account.",
        f"{biz} owes {format_rand(output_vat + input_vat)} because all input and output taxes must be paid to SARS.",
        f"{biz} owes R0,00 because any enterprise with positive input VAT is completely exempt from settlement."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "48_calculating_net_balance_owed_to_or_refundable_by_sars",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_control_t_account_svg(seed, balance_label=f"Net Payable: {format_rand(net_payable)}"),
        "table": {
            "columns": ["Component", "General Ledger Balance", "Net Settlement Calculation"],
            "rows": [
                ["Total Output VAT (Sales)", format_rand(output_vat), "Credit total (Gross liability)"],
                ["Total Input VAT (Purchases)", format_rand(input_vat), "Debit total (Claimable deduction)"],
                ["NET POSITION", format_rand(net_payable), "Output - Input = Net liability payable to SARS"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates net balance correctly as {format_rand(net_payable)}", "marks": 1},
            {"criterion": "Identifies that Output > Input results in a credit balance payable to SARS", "marks": 1}
        ],
        "hints": [
            "If Output VAT (sales tax collected) is greater than Input VAT (tax paid on expenses), do you owe SARS or do they owe you?",
            "Output exceeds Input, meaning the business collected more tax than it paid: it owes the difference to SARS.",
            f"Subtract {format_rand(input_vat)} from {format_rand(output_vat)} = {format_rand(net_payable)} payable to SARS."
        ],
        "misconception_tags": ["vat_payable_vs_refund_confusion", "net_vat_calculation_error"]
    }


def archetype_49_settlement_of_vat_liability_to_sars_via_cpj_eft(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    settlement_amt = rng.choice([14500, 18200, 24600, 31800])

    question_text = (
        f"{biz} prepares an EFT payment of **{format_rand(settlement_amt)}** to clear its outstanding bi-monthly "
        f"VAT liability to the South African Revenue Service (SARS).\n\n"
        f"How is this payment recorded in the **Cash Payments Journal (CPJ)** and posted to the General Ledger?"
    )
    correct = (
        f"In the CPJ: Bank is credited with {format_rand(settlement_amt)}, and Sundry Accounts / VAT Control is debited with {format_rand(settlement_amt)}; "
        f"in the General Ledger: VAT Control [B12] is debited to clear the liability balance to zero, and Bank is credited."
    )
    distractors = [
        f"In the CPJ: Bank is debited with {format_rand(settlement_amt)}, and VAT Control [B12] is credited with {format_rand(settlement_amt)} as an income.",
        f"In the CPJ: recorded under the Trading Stock column as an operating cost of goods sold and debited to Cost of Sales.",
        f"In the CRJ: recorded as cash sales income received from SARS and credited to the Sales nominal account."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "49_settlement_of_vat_liability_to_sars_via_cpj_eft",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_control_t_account_svg(seed, balance_label="SARS Liability Settlement"),
        "table": {
            "columns": ["Accounting Record", "Account Debited", "Account Credited", "Amount"],
            "rows": [
                ["Cash Payments Journal", "VAT Control [B12]", "Bank", format_rand(settlement_amt)],
                ["General Ledger Impact", "Clears liability balance", "Reduces liquid cash asset", format_rand(settlement_amt)],
                ["Post-Settlement Balance", "VAT Control = R0,00", "Compliant tax clearance status", "R0,00"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies CPJ entry: Debit VAT Control, Credit Bank for {format_rand(settlement_amt)}", "marks": 1},
            {"criterion": "Explains that debiting VAT Control clears the credit liability to SARS to zero", "marks": 1}
        ],
        "hints": [
            "When you pay money out of your bank account to SARS, which journal is used and which account is debited?",
            "CPJ is used; Bank is credited (money leaves); VAT Control is debited to cancel the debt.",
            f"Debit VAT Control {format_rand(settlement_amt)}, Credit Bank {format_rand(settlement_amt)}."
        ],
        "misconception_tags": ["vat_payment_journal_confusion", "vat_settlement_debit_credit_inversion"]
    }


def archetype_50_comprehensive_vat_master_problem_and_vat201_reconciliation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    owner = ctx["owner"]

    crj_output = rng.choice([24000, 27000, 30000])
    dj_output = rng.choice([18000, 21000, 24000])
    drawings_output = rng.choice([600, 900, 1200])
    caj_output_adj = rng.choice([300, 450, 600])
    total_output = crj_output + dj_output + drawings_output + caj_output_adj

    cpj_input = rng.choice([14000, 16000, 18000])
    cj_input = rng.choice([12000, 14000, 16000])
    daj_input_adj = rng.choice([400, 600, 800])
    bad_debt_relief = rng.choice([300, 450, 600])
    total_input = cpj_input + cj_input + daj_input_adj + bad_debt_relief

    net_settlement = total_output - total_input

    question_text = (
        f"{biz} closes its books for the bi-monthly tax period. The trial balance and audit notes reflect:\n"
        f"- Output VAT on Cash Sales (CRJ): {format_rand(crj_output)}\n"
        f"- Output VAT on Credit Sales (DJ): {format_rand(dj_output)}\n"
        f"- Output VAT adjustment on owner stock drawings: {format_rand(drawings_output)}\n"
        f"- Input VAT reversal on returns to creditors (CAJ): {format_rand(caj_output_adj)}\n"
        f"- Input VAT on Cash Purchases & Expenses (CPJ): {format_rand(cpj_input)}\n"
        f"- Input VAT on Credit Purchases (CJ): {format_rand(cj_input)}\n"
        f"- Output VAT reduction on debtor allowances (DAJ): {format_rand(daj_input_adj)}\n"
        f"- Input VAT relief on bad debt written off: {format_rand(bad_debt_relief)}\n\n"
        f"Calculate the **Total Output VAT**, **Total Input VAT**, and the **final net amount payable to SARS**."
    )
    correct = (
        f"Total Output VAT = {format_rand(total_output)}; Total Input VAT = {format_rand(total_input)}; "
        f"Net Payable to SARS = {format_rand(net_settlement)} (Output {format_rand(total_output)} - Input {format_rand(total_input)})."
    )
    distractors = [
        f"Total Output = {format_rand(crj_output + dj_output)}; Total Input = {format_rand(cpj_input + cj_input)}; Net Payable = {format_rand((crj_output + dj_output) - (cpj_input + cj_input))} (omitting drawings, allowances, and bad debt adjustments).",
        f"Total Output = {format_rand(total_input)}; Total Input = {format_rand(total_output)}; Net Refund = {format_rand(net_settlement)} (inverting debit and credit totals).",
        f"Net Payable = {format_rand(total_output + total_input)} (adding output and input together)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "50_comprehensive_vat_master_problem_and_vat201_reconciliation",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_control_t_account_svg(seed, balance_label=f"Net Settlement: {format_rand(net_settlement)}"),
        "table": {
            "columns": ["VAT Component", "Transactions Included", "Total (Rands)"],
            "rows": [
                ["Gross Output VAT", f"CRJ ({format_rand(crj_output)}) + DJ ({format_rand(dj_output)}) + Drawings ({format_rand(drawings_output)}) + CAJ ({format_rand(caj_output_adj)})", format_rand(total_output)],
                ["Gross Input VAT", f"CPJ ({format_rand(cpj_input)}) + CJ ({format_rand(cj_input)}) + DAJ ({format_rand(daj_input_adj)}) + Bad Debts ({format_rand(bad_debt_relief)})", format_rand(total_input)],
                ["FINAL SETTLEMENT", f"Output ({format_rand(total_output)}) - Input ({format_rand(total_input)}) = Net liability owed to SARS", format_rand(net_settlement)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates Total Output VAT correctly as {format_rand(total_output)}", "marks": 1},
            {"criterion": f"Calculates Total Input VAT correctly as {format_rand(total_input)} and Net Payable as {format_rand(net_settlement)}", "marks": 1}
        ],
        "hints": [
            "Sum all Output credits (CRJ, DJ, drawings, CAJ) and all Input debits (CPJ, CJ, DAJ, bad debts).",
            f"Output = {format_rand(total_output)}, Input = {format_rand(total_input)}.",
            f"Subtract Input from Output to find the final net payment of {format_rand(net_settlement)} to SARS."
        ],
        "misconception_tags": ["comprehensive_reconciliation_omission", "master_vat_balancing_error"]
    }

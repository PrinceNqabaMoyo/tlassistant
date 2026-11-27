"""Grade 10 Accounting: Valued Added Tax (VAT).
Archetypes 01 to 25.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 2/01. Valued Added Tax.md
(Via Afrika Grade 10 Accounting, Term 2 Topic 4).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.grade10_accounting.vat_common import (
    build_supplies_classification_triad_svg,
    build_vat_calculation_triangle_svg,
    build_vat_flow_cycle_svg,
    build_vat_scenario_context,
    format_rand,
)


def archetype_01_what_is_vat_indirect_tax_vendor_agent(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} has registered as a VAT vendor with the South African Revenue Service (SARS). "
        f"During staff induction, the bookkeeper explains the operational nature of Value Added Tax.\n\n"
        f"Which statement correctly describes the nature of **Value Added Tax (VAT)** in South Africa?"
    )
    correct = (
        "VAT is an indirect, destination-based tax levied on the consumption of goods and services. "
        "Registered businesses act as collection agents for SARS, collecting VAT from buyers and paying over the net balance."
    )
    distractors = [
        "VAT is a direct tax deducted exclusively from employee monthly salaries and remitted to the Department of Labour.",
        "VAT is an optional donation paid by wealthy businesses to fund municipal infrastructure projects.",
        "VAT is a flat annual property levy assessed solely on the square meterage of commercial buildings."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "01_what_is_vat_indirect_tax_vendor_agent",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Business Vendor"),
        "table": {
            "columns": ["Tax Type", "Tax Base", "Role of Registered Business"],
            "rows": [
                ["Direct Tax (PAYE)", "Income earned by individuals", "Deducts tax from payroll on behalf of employee"],
                ["Indirect Tax (VAT)", "Consumption of goods & services", "Acts as an unpaid collecting agent for SARS"],
                ["Customs Duty", "Imported cross-border goods", "Pays import tariffs at the port of entry"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies VAT as indirect tax on consumption of goods and services", "marks": 1},
            {"criterion": "Explains the role of registered business as collection agent for SARS", "marks": 1}
        ],
        "hints": [
            "Does the business pay VAT out of its own profit, or collect it from customers?",
            "It is an indirect tax on spending/consumption where businesses collect on behalf of SARS.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["vat_direct_tax_confusion", "business_owns_vat_myth"]
    }


def archetype_02_standard_vat_rate_south_africa_15_percent(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} is configuring its computerized point-of-sale (POS) cash register system. "
        f"The system administrator must input the current statutory standard VAT rate for South African trade.\n\n"
        f"What is the statutory standard rate of **Value Added Tax (VAT)** in South Africa, and when did it become effective?"
    )
    correct = "15% (effective from 1 April 2018, having increased from the previous rate of 14%)."
    distractors = [
        "14% (the current standard rate set continuously since 1993).",
        "10% (the introductory standard rate applied to all commercial retail sales).",
        "20% (the rate aligned with the UK and European Union harmonized sales tax)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "02_standard_vat_rate_south_africa_15_percent",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Standard Rate"),
        "table": {
            "columns": ["Historical Period", "Statutory VAT Rate", "Statutory Authority"],
            "rows": [
                ["1991 – 1993", "10%", "Value-Added Tax Act No. 89 of 1991"],
                ["1993 – 31 March 2018", "14%", "Minister of Finance Budget amendment"],
                ["1 April 2018 – Present", "15%", "Rates and Monetary Amounts and Amendment of Revenue Laws Act"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies current standard rate of 15%", "marks": 1},
            {"criterion": "Notes the effective date of 1 April 2018 and increase from 14%", "marks": 1}
        ],
        "hints": [
            "What is the statutory percentage added to standard goods and services in South Africa today?",
            "The rate was increased from 14% to 15% on 1 April 2018.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["vat_historical_rate_confusion", "vat_flat_rate_unawareness"]
    }


def archetype_03_compulsory_registration_threshold_1_million(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    owner = ctx["owner"]
    turnover = rng.choice([1050000, 1200000, 1450000, 1800000])

    question_text = (
        f"{owner}, sole trader of {biz}, reviews the past 12 months of trading and notes total taxable turnover "
        f"has reached {format_rand(turnover)}. {owner} inquires whether registration with SARS is mandatory.\n\n"
        f"What is the statutory threshold for **compulsory (mandatory) VAT registration** under the South African Value-Added Tax Act?"
    )
    correct = (
        "Registration is compulsory if the total value of taxable supplies (turnover) has exceeded R1 000 000 in the past 12 consecutive months, "
        "or if there is a written contractual obligation that turnover will exceed R1 000 000 in the next 12 months."
    )
    distractors = [
        "Registration is compulsory if net profit after operating expenses exceeds R250 000 per financial year.",
        "Registration is compulsory as soon as a business hires more than 5 full-time employees, regardless of turnover.",
        "Registration is compulsory if total inventory stock on hand exceeds R500 000 at financial year-end."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "03_compulsory_registration_threshold_1_million",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Registered Vendor"),
        "table": {
            "columns": ["Registration Type", "Statutory Turnover Threshold", "Legal Obligation"],
            "rows": [
                ["Compulsory Registration", "Exceeds R1 000 000 in 12 months", "Mandatory; must register within 21 days"],
                ["Voluntary Registration", "Exceeds R50 000 in 12 months", "Optional; allows input VAT deduction"],
                ["Exempt from Registration", "Turnover below R50 000", "Cannot register or charge VAT to customers"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies R1 000 000 taxable supplies threshold for compulsory registration", "marks": 1},
            {"criterion": "Explains 12 consecutive months measurement period or written contractual expectation", "marks": 1}
        ],
        "hints": [
            "What turnover amount in rands triggers mandatory VAT registration in South Africa?",
            "It is exactly one million rand (R1 000 000) of taxable supplies over 12 months.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["vat_profit_vs_turnover_confusion", "compulsory_threshold_misunderstanding"]
    }


def archetype_04_voluntary_registration_threshold_50000(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    turnover = rng.choice([65000, 85000, 120000, 240000])

    question_text = (
        f"{biz} is a newly established local enterprise with annual sales of {format_rand(turnover)}. "
        f"The owner wants to know if the enterprise is eligible to register for VAT voluntarily.\n\n"
        f"What is the minimum statutory threshold for **voluntary VAT registration**, and what is the main commercial reason for doing so?"
    )
    correct = (
        "Minimum turnover must exceed R50 000 in a 12-month period; registering allows the business to claim back "
        "VAT Input paid on business purchases and equipment from SARS, and builds commercial credibility with corporate clients."
    )
    distractors = [
        "Minimum turnover must exceed R100 000; the main reason is to avoid submitting annual income tax returns to SARS.",
        "Minimum turnover must exceed R10 000; the main reason is to legally avoid paying municipal rates and electricity tariffs.",
        "There is no minimum threshold; any private citizen can register to claim VAT refunds on personal household groceries."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "04_voluntary_registration_threshold_50000",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "Vendor Value"),
        "table": {
            "columns": ["Feature", "Compulsory Registration", "Voluntary Registration"],
            "rows": [
                ["Turnover Criterion", "Total sales > R1 000 000", "Total sales > R50 000"],
                ["Discretion", "Mandatory by law", "Elective / Discretionary"],
                ["Key Advantage", "Statutory compliance", "Right to claim Input VAT on capital assets and operating stock"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies R50 000 threshold for voluntary registration", "marks": 1},
            {"criterion": "Explains benefit of claiming back input VAT on business purchases", "marks": 1}
        ],
        "hints": [
            "What is the minimum turnover required before SARS permits voluntary VAT registration?",
            "The threshold is R50 000 in taxable supplies over 12 months.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["voluntary_vat_threshold_error", "input_claim_eligibility_misconception"]
    }


def archetype_05_unregistered_business_charging_vat_illegality_penalties(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    owner = ctx["owner"]
    unregistered_turnover = rng.choice([250000, 320000, 410000])

    question_text = (
        f"{owner} runs {biz} with an annual turnover of {format_rand(unregistered_turnover)}. The enterprise is NOT registered "
        f"for VAT with SARS, but {owner} adds 15% VAT onto customer cash invoices and keeps the cash.\n\n"
        f"Why is {owner}'s conduct regarding charging VAT illegal and subject to severe statutory penalties?"
    )
    correct = (
        "It is a serious criminal offense for an unregistered entity to charge or collect VAT. Any VAT unlawfully collected "
        "must be paid over immediately to SARS, plus additional penalties of up to 200%, interest, and possible criminal imprisonment."
    )
    distractors = [
        f"It is completely legal as long as {owner} uses the collected VAT money to pay staff Christmas bonuses.",
        "It is only an administrative irregularity punishable by a minor R50 traffic-style fine from the local municipality.",
        "It is permissible provided the business donates 5% of the collected tax to a registered local soccer club."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "05_unregistered_business_charging_vat_illegality_penalties",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "SARS Settlement"),
        "table": {
            "columns": ["Action", "Legal Status", "Consequences Under VAT Act"],
            "rows": [
                ["Unregistered vendor charging VAT", "Illegal / Fraudulent", "Immediate forfeiture to SARS, 200% penalty, criminal prosecution"],
                ["Failing to issue valid tax invoice", "Statutory non-compliance", "Administrative penalties and disallowance of input claims"],
                ["Charging VAT without a VAT number", "Criminal misrepresentation", "Criminal conviction and disqualification of director/owner"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies that charging VAT without registration is criminal fraud", "marks": 1},
            {"criterion": "States obligation to pay funds to SARS plus penalties up to 200% and criminal sanction", "marks": 1}
        ],
        "hints": [
            "Can a business that is not registered with SARS charge VAT on its invoices?",
            "No, it is unlawful fraud to collect VAT without being an authorized SARS vendor.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["unregistered_vat_collection_myth", "vat_pocketing_confusion"]
    }


def archetype_06_tax_evasion_vs_tax_avoidance_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"During an accounting seminar attended by {biz}'s management team, the facilitator contrasts "
        f"**tax evasion** with **tax avoidance**.\n\n"
        f"Which statement correctly distinguishes between **tax evasion** and **tax avoidance**?"
    )
    correct = (
        "Tax evasion is the deliberate and illegal manipulation of accounts to pay less tax (e.g. concealing cash sales or claiming fake invoices), "
        "whereas tax avoidance is the legal arrangement of financial affairs within statutory provisions to minimize tax liability."
    )
    distractors = [
        "Tax evasion is legal optimization encouraged by SARS, whereas tax avoidance is a criminal act punishable by jail time.",
        "Both tax evasion and tax avoidance are strictly illegal criminal activities carrying identical 10-year prison sentences.",
        "Tax avoidance refers solely to individual employees, while tax evasion refers exclusively to registered companies."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "06_tax_evasion_vs_tax_avoidance_distinction",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "SARS Settlement"),
        "table": {
            "columns": ["Attribute", "Tax Evasion", "Tax Avoidance"],
            "rows": [
                ["Legality", "Illegal and fraudulent", "Legal and permissible within the law"],
                ["Methods", "Concealing cash sales, falsifying invoices, off-book trade", "Claiming lawful deductions, allowances, and tax credits"],
                ["Sanctions", "Fines, 200% penalties, criminal prosecution", "Full legal protection; accepted by SARS"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines tax evasion as illegal deliberate non-payment or fraudulent concealment", "marks": 1},
            {"criterion": "Defines tax avoidance as legal planning within tax law provisions", "marks": 1}
        ],
        "hints": [
            "Which one is illegal and fraudulent, and which one uses legal provisions to reduce tax?",
            "Evasion is breaking the law; avoidance is using the law legally.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["tax_evasion_avoidance_conflation", "tax_avoidance_illegality_myth"]
    }


def archetype_07_tax_periods_and_vat201_submission_deadlines(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    category = rng.choice(["Category A (two-month period ending in January, March, May, etc.)", "Category B (two-month period ending in February, April, June, etc.)"])

    question_text = (
        f"{biz} operates under {category}. The bookkeeper is preparing the VAT 201 return.\n\n"
        f"What are the statutory submission and payment deadlines for submitting the **VAT 201 return** to SARS?"
    )
    correct = (
        "By the 25th day of the month following the tax period for manual returns and payments, "
        "or by the last business day of that month when submitting and paying electronically via SARS eFiling."
    )
    distractors = [
        "By the 7th day of every calendar month for all registered vendors, matching the PAYE deadline.",
        "Within 6 months after the close of the enterprise's annual financial year.",
        "Whenever the enterprise's bank account has surplus positive cash balances available."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "07_tax_periods_and_vat201_submission_deadlines",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "SARS Settlement"),
        "table": {
            "columns": ["Submission Channel", "Statutory Deadline", "Applicable Form"],
            "rows": [
                ["Manual Submission & Payment", "25th day of month following tax period", "VAT 201 Return"],
                ["Electronic Submission (eFiling)", "Last business day of month following tax period", "SARS eFiling portal"],
                ["Category A & B Frequency", "Bi-monthly (every two months)", "Two calendar months combined"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies 25th of month for manual returns and last business day for eFiling", "marks": 1},
            {"criterion": "Notes the bi-monthly tax period context for Categories A and B", "marks": 1}
        ],
        "hints": [
            "What are the two standard cut-off dates: manual on paper vs online via eFiling?",
            "Manual is the 25th; electronic eFiling extends to the final business day of the month.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["vat_filing_deadline_confusion", "paye_vat_deadline_confusion"]
    }


def archetype_08_penalties_and_interest_for_late_vat_payment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    unpaid_vat = rng.choice([20000, 30000, 45000, 60000])
    penalty = int(unpaid_vat * 0.10)

    question_text = (
        f"{biz} had a net VAT liability of {format_rand(unpaid_vat)} due to SARS on 30 April. "
        f"Due to administrative neglect, the payment was only transferred to SARS three weeks late.\n\n"
        f"What statutory penalty is automatically levied by SARS for late payment of VAT, and what is the penalty amount for {biz}?"
    )
    correct = (
        f"SARS automatically levies an immediate 10% late-payment penalty on the outstanding VAT ({format_rand(penalty)}), "
        f"plus interest calculated at the prescribed statutory rate for each month or part of a month the amount remains unpaid."
    )
    distractors = [
        f"SARS levies a fixed 5% penalty ({format_rand(int(unpaid_vat * 0.05))}) with zero interest for first-time offenders.",
        f"SARS levies an immediate 50% penalty ({format_rand(int(unpaid_vat * 0.50))}) and immediately suspends all trading operations.",
        f"SARS levies zero penalty if the payment is made within 30 days of the due date."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "08_penalties_and_interest_for_late_vat_payment",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_flow_cycle_svg(seed, "SARS Settlement"),
        "table": {
            "columns": ["Charge Component", "Statutory Rate", f"Amount for {biz}"],
            "rows": [
                ["Net VAT Payable", "Principal Liability", format_rand(unpaid_vat)],
                ["Late Payment Penalty", "10% of Principal", format_rand(penalty)],
                ["Prescribed Interest", "Variable statutory rate per annum", "Calculated on daily compounding basis until cleared"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies automatic 10% statutory penalty for late VAT payment", "marks": 1},
            {"criterion": f"Calculates penalty correctly as 10% of unpaid VAT ({format_rand(penalty)}) plus interest", "marks": 1}
        ],
        "hints": [
            "What percentage does SARS charge as a penalty for paying your VAT return late?",
            "The automatic statutory penalty is 10% of the unpaid amount plus prescribed interest.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["vat_penalty_percentage_error", "grace_period_misconception"]
    }


def archetype_09_valid_tax_invoice_statutory_requirements_10_elements(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} purchases commercial office equipment from a vendor and wishes to claim the input VAT from SARS. "
        f"The internal auditor inspects the invoice to confirm it is a valid statutory tax invoice.\n\n"
        f"Which of the following contains the mandatory statutory requirements for a **valid Tax Invoice** under the South African VAT Act?"
    )
    correct = (
        "The words 'Tax Invoice' prominently displayed; name, address, and VAT registration number of supplier; "
        "name, address, and VAT registration number of recipient (for amounts > R5 000); individual serialized invoice number; "
        "date of issue; full description of goods/services; quantity; and VAT amount or statement that VAT at 15% is included."
    )
    distractors = [
        "A simple handwritten cash till receipt stating only the total Rand amount paid with no supplier VAT registration number, invoice serial number, or recipient business name.",
        "A photocopied warehouse delivery note signed by the freight truck driver showing only the gross total payable, date of delivery, and no 15% VAT rate indicated.",
        "An informal supplier price quotation stamped with 'Paid' showing estimated future wholesale prices, catalogue codes, and optional bulk delivery discounts."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "09_valid_tax_invoice_statutory_requirements_10_elements",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_calculation_triangle_svg(seed, "inclusive"),
        "table": {
            "columns": ["No.", "Statutory Requirement", "Purpose Under VAT Act"],
            "rows": [
                ["1", "Words 'Tax Invoice'", "Legal declaration of document status"],
                ["2-4", "Supplier Name, Address & VAT Number", "Identifies the registered tax collection vendor"],
                ["5-7", "Recipient Name, Address & VAT Number", "Mandatory for transactions > R5 000 to substantiate input deduction"],
                ["8-10", "Serialized Number, Date & VAT Breakdown", "Prevents duplicate input claims and confirms correct tax period"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies statutory details: 'Tax Invoice', supplier/buyer details, VAT number, serial number, date", "marks": 1},
            {"criterion": "Explains that input VAT cannot be claimed without a compliant tax invoice", "marks": 1}
        ],
        "hints": [
            "Can a business claim input VAT using a handwritten till slip with no VAT number?",
            "No, a valid tax invoice requires the words 'Tax Invoice', supplier and buyer details, VAT numbers, date, and tax breakdown.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["tax_invoice_loose_definition", "input_claim_without_invoice_myth"]
    }


def archetype_10_full_tax_invoice_vs_abridged_tax_invoice_thresholds(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"The bookkeeper at {biz} is sorting supplier invoices into those requiring full recipient details "
        f"and those permitted to be abridged tax invoices under SARS regulations.\n\n"
        f"What is the statutory monetary threshold distinguishing a **Full Tax Invoice** from an **Abridged Tax Invoice**?"
    )
    correct = (
        "Transactions exceeding R5 000 (including VAT) require a Full Tax Invoice containing the recipient's name, address, "
        "and VAT registration number. Transactions between R50 and R5 000 may be Abridged Tax Invoices (buyer details optional)."
    )
    distractors = [
        "Transactions exceeding R1 000 require a Full Tax Invoice, while any transaction under R1 000 requires no invoice.",
        "Transactions exceeding R10 000 require a Full Tax Invoice, while transactions below R10 000 require only cash register slips.",
        "Transactions exceeding R50 000 require a Full Tax Invoice, while all smaller amounts are completely exempt from invoice rules."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "10_full_tax_invoice_vs_abridged_tax_invoice_thresholds",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_calculation_triangle_svg(seed, "inclusive"),
        "table": {
            "columns": ["Invoice Category", "Value of Supply (Incl VAT)", "Mandatory Recipient Information"],
            "rows": [
                ["Till Slip / Receipt", "R0,01 to R50,00", "No recipient details required"],
                ["Abridged Tax Invoice", "R50,01 to R5 000,00", "Recipient details optional; supplier details mandatory"],
                ["Full Tax Invoice", "Exceeding R5 000,00", "Recipient name, address, and VAT registration number strictly mandatory"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies R5 000 threshold for mandatory Full Tax Invoice", "marks": 1},
            {"criterion": "Explains that transactions over R5 000 must include recipient name, address, and VAT number", "marks": 1}
        ],
        "hints": [
            "At what invoice total in rands must the customer's own name, address, and VAT number be printed on the invoice?",
            "The threshold is R5 000 including VAT.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["tax_invoice_threshold_error", "abridged_invoice_limits_confusion"]
    }


def archetype_11_three_categories_of_supplies_classification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} supplies a wide variety of merchandise and services. The accounting clerk must classify "
        f"transactions into the three distinct statutory VAT supply categories recognized by SARS.\n\n"
        f"Which table correctly summarizes the three categories of supplies under the South African Value-Added Tax Act?"
    )
    correct = (
        "1. Standard-rated supplies: 15% VAT charged, input VAT claimable; "
        "2. Zero-rated supplies: 0% VAT charged, input VAT claimable; "
        "3. Exempt supplies: No VAT charged, input VAT CANNOT be claimed."
    )
    distractors = [
        "1. Standard-rated: 15% VAT charged; 2. Zero-rated: 0% VAT charged with no input claimable; 3. Exempt: 15% VAT claimable.",
        "1. Standard-rated: 14% VAT; 2. Luxury-rated: 25% VAT; 3. Basic-rated: 5% VAT.",
        "1. Corporate supplies: 28% tax; 2. Individual supplies: 15% tax; 3. Municipal supplies: 0% tax."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "11_three_categories_of_supplies_classification",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_supplies_classification_triad_svg(seed, "Standard-rated"),
        "table": {
            "columns": ["Supply Category", "VAT Rate Charged", "Input VAT Deduction Allowed?"],
            "rows": [
                ["Standard-rated supplies", "15%", "Yes, legitimate input VAT on business purchases claimable"],
                ["Zero-rated supplies", "0%", "Yes, vendor may claim input VAT paid on production/supply costs"],
                ["Exempt supplies", "No VAT (0%)", "NO: input VAT paid on purchases CANNOT be claimed from SARS"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies standard-rated (15%), zero-rated (0%), and exempt categories", "marks": 1},
            {"criterion": "Highlights crucial distinction that exempt supplies do not allow input VAT claims", "marks": 1}
        ],
        "hints": [
            "What are the three categories: standard, zero-rated, and exempt?",
            "Remember that zero-rated vendors CAN claim input tax, but exempt vendors CANNOT claim input tax.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["zero_rated_vs_exempt_confusion", "input_claim_on_exempt_myth"]
    }


def archetype_12_zero_rated_basic_foodstuffs_identification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    items_pool = [
        ("Brown bread", "0% (Zero-rated)"),
        ("Maize meal", "0% (Zero-rated)"),
        ("Samp", "0% (Zero-rated)"),
        ("Dried beans", "0% (Zero-rated)"),
        ("Lentils", "0% (Zero-rated)"),
        ("Fresh milk", "0% (Zero-rated)"),
        ("White bread", "15% (Standard-rated)"),
        ("Canned soft drinks", "15% (Standard-rated)"),
        ("Potato chips / snacks", "15% (Standard-rated)"),
        ("Chocolate confectioneries", "15% (Standard-rated)")
    ]
    rng.shuffle(items_pool)
    sample_items = items_pool[:4]

    question_text = (
        f"A customer at {biz}'s retail supermarket purchases a grocery basket containing household essentials. "
        f"Which of the following items is legally classified as a **zero-rated basic foodstuff** in South Africa?"
    )
    correct = "Brown bread, maize meal, dried beans, fresh milk, and lentils."
    distractors = [
        "White bread, carbonated soft drinks, meat pies, and potato chips.",
        "Imported chocolates, roasted salted nuts, biscuits, and energy drinks.",
        "Restaurant takeaway meals, pre-packaged sandwiches, and fruit juices."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "12_zero_rated_basic_foodstuffs_identification",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_supplies_classification_triad_svg(seed, "Zero-Rated"),
        "table": {
            "columns": ["Sample Item", "Statutory Classification", "VAT Rate"],
            "rows": [[item, classification, "0%" if "Zero" in classification else "15%"] for item, classification in sample_items]
        },
        "marking_schema": [
            {"criterion": "Identifies statutory zero-rated basic foodstuffs (brown bread, maize meal, beans, milk)", "marks": 1},
            {"criterion": "Distinguishes zero-rated items from standard-rated prepared or processed foods", "marks": 1}
        ],
        "hints": [
            "Which bread is zero-rated: white bread or brown bread?",
            "Brown bread, maize meal, and fresh milk are zero-rated essentials; white bread and sodas are standard-rated.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["white_bread_zero_rate_error", "all_food_zero_rated_myth"]
    }


def archetype_13_rationale_for_zero_rating_basic_foodstuffs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"During a community consumer forum, a representative of {biz} is asked why certain basic goods "
        f"are zero-rated under the Value-Added Tax Act.\n\n"
        f"What is the primary socio-economic rationale for the South African government **zero-rating basic foodstuffs**?"
    )
    correct = (
        "To provide financial relief to lower-income households and vulnerable families by making staple nutritional foods "
        "more affordable, avoiding regressive taxation on daily survival necessities."
    )
    distractors = [
        "To punish commercial farmers by preventing them from charging market-related prices for their crops.",
        "To encourage citizens to buy only imported luxury foods from multinational supermarket chains.",
        "To eliminate all accounting record-keeping requirements for retail grocery businesses."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "13_rationale_for_zero_rating_basic_foodstuffs",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_supplies_classification_triad_svg(seed, "Zero-Rated"),
        "table": {
            "columns": ["Objective", "Target Group", "Economic Policy Mechanism"],
            "rows": [
                ["Poverty Alleviation", "Low-income and indigent households", "0% VAT on basic nutritional foodstuffs"],
                ["Cost-of-Living Protection", "Working-class families", "Prevents regressive tax burden on basic sustenance"],
                ["Nutritional Security", "Schoolchildren and vulnerable groups", "Maintains affordability of staple proteins and grains"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies objective of assisting poor and low-income households with affordable food", "marks": 1},
            {"criterion": "Explains protection against regressive tax burden on essential nutrition", "marks": 1}
        ],
        "hints": [
            "Why would the government remove tax from brown bread, maize meal, and milk?",
            "It helps lower-income families afford basic food and reduces hardship.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["zero_rating_rationale_confusion", "tax_regressivity_unawareness"]
    }


def archetype_14_zero_rated_non_food_items_paraffin_exports(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} engages in regional commerce and exports manufactured goods to neighboring SADC countries. "
        f"The dispatch clerk inquires how non-food items like **illuminating paraffin** and **merchandise exports** are treated for VAT.\n\n"
        f"How does the Value-Added Tax Act classify **illuminating paraffin** and **physical exports of goods**?"
    )
    correct = (
        "Both are zero-rated (0% VAT): illuminating paraffin to provide affordable domestic energy for non-electrified households, "
        "and physical exports to ensure South African products remain price-competitive in international global markets."
    )
    distractors = [
        "Both are exempt supplies, meaning no VAT is charged and no input VAT can be claimed on packaging.",
        "Both are standard-rated at 15% VAT because they are non-food industrial commodities.",
        "Illuminating paraffin is standard-rated (15%), while exports are subject to a special 25% foreign exchange surcharge."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "14_zero_rated_non_food_items_paraffin_exports",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_supplies_classification_triad_svg(seed, "Zero-Rated"),
        "table": {
            "columns": ["Non-Food Commodity", "Statutory VAT Rate", "Economic Rationale"],
            "rows": [
                ["Illuminating Paraffin", "0% (Zero-rated)", "Essential energy source for cooking/lighting in non-electrified homes"],
                ["Direct Export of Goods", "0% (Zero-rated)", "Destination-based principle; enhances international trade competitiveness"],
                ["International Freight Services", "0% (Zero-rated)", "Avoids double-taxation across international shipping corridors"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies illuminating paraffin and physical exports as zero-rated (0%)", "marks": 1},
            {"criterion": "Explains economic rationale for domestic energy relief and export competitiveness", "marks": 1}
        ],
        "hints": [
            "Are goods exported out of South Africa taxed at 15% or 0%?",
            "Exports and illuminating paraffin are zero-rated at 0%.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["export_vat_rate_confusion", "paraffin_taxability_misunderstanding"]
    }


def archetype_15_zero_rated_vs_standard_rated_white_vs_brown_bread(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    brown_cost = rng.choice([13, 14, 15, 16])
    white_cost = rng.choice([16, 17, 18, 19])

    question_text = (
        f"A customer at {biz}'s bakery department buys one loaf of brown bread for {format_rand(brown_cost)} "
        f"and one loaf of white bread for {format_rand(white_cost)} (excluding VAT).\n\n"
        f"Why is VAT charged on the white bread but NOT on the brown bread?"
    )
    correct = (
        f"Brown bread is specifically scheduled by SARS as a zero-rated staple food (0% VAT), "
        f"whereas white bread is classified as a standard-rated item subject to 15% VAT ({format_rand(white_cost * 0.15)})."
    )
    distractors = [
        "White bread is imported from Europe and therefore incurs custom tariffs, while brown bread is grown locally.",
        "Brown bread is an exempt item where no input tax can be claimed, while white bread is completely tax-free.",
        "Both types of bread carry 15% VAT, but bakeries absorb the tax on brown bread as a promotional discount."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "15_zero_rated_vs_standard_rated_white_vs_brown_bread",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_supplies_classification_triad_svg(seed, "Zero-Rated"),
        "table": {
            "columns": ["Bakery Item", "Base Price", "VAT Classification", "VAT Amount", "Final Price"],
            "rows": [
                ["Brown Bread Loaf", format_rand(brown_cost), "Zero-rated (0%)", "R0,00", format_rand(brown_cost)],
                ["White Bread Loaf", format_rand(white_cost), "Standard-rated (15%)", format_rand(white_cost * 0.15), format_rand(white_cost * 1.15)]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies brown bread as zero-rated (0%) and white bread as standard-rated (15%)", "marks": 1},
            {"criterion": "Notes that white bread incurs 15% VAT while brown bread incurs no VAT", "marks": 1}
        ],
        "hints": [
            "Which bread is specifically listed by SARS as zero-rated?",
            "Brown bread is 0%; white bread is 15%.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["bread_vat_conflation", "all_baked_goods_taxable_myth"]
    }


def archetype_16_exempt_supplies_definition_and_no_input_vat_rule(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"A trainee bookkeeper at {biz} asks why an enterprise providing exempt services cannot claim "
        f"input VAT on the goods and services it purchases.\n\n"
        f"What is the statutory rule regarding **exempt supplies** and the claiming of **Input VAT** from SARS?"
    )
    correct = (
        "Exempt supplies are not subject to VAT (no output VAT is charged to clients), and the business is legally "
        "PROHIBITED from claiming back any Input VAT paid on purchases or operational expenses incurred in making exempt supplies."
    )
    distractors = [
        "Exempt businesses charge 15% output VAT but are permitted to keep 100% of it without remitting to SARS.",
        "Exempt businesses charge 0% VAT and can claim double the standard input VAT as an economic subsidy.",
        "Exempt businesses can claim input VAT on entertainment and private motor vehicles without restriction."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "16_exempt_supplies_definition_and_no_input_vat_rule",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_supplies_classification_triad_svg(seed, "Exempt Supplies"),
        "table": {
            "columns": ["Feature", "Zero-Rated Supplies (0%)", "Exempt Supplies (No VAT)"],
            "rows": [
                ["Output VAT Charged", "0% (Zero)", "0% (No VAT charged)"],
                ["Taxable Supply Status", "Yes (Taxable supply at zero rate)", "No (Completely outside VAT net)"],
                ["Input VAT Claimable?", "YES: Fully claimable from SARS", "NO: Strictly prohibited from claiming input VAT"]
            ]
        },
        "marking_schema": [
            {"criterion": "Explains that no output VAT is charged on exempt supplies", "marks": 1},
            {"criterion": "Emphasizes strict statutory rule that input VAT cannot be claimed on exempt supplies", "marks": 1}
        ],
        "hints": [
            "Can a business making exempt supplies claim back input VAT on its costs?",
            "No, businesses making exempt supplies are legally barred from claiming input VAT.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["exempt_input_claim_myth", "zero_rated_vs_exempt_distinction_error"]
    }


def archetype_17_exempt_services_residential_rental_accommodation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    rent_amt = rng.choice([6500, 8000, 10500, 14000])

    question_text = (
        f"{biz} owns a residential suburban house leased to a private tenant for {format_rand(rent_amt)} per month, "
        f"as well as a commercial warehouse leased to an engineering firm for business operations.\n\n"
        f"How is the rental income on the **residential accommodation** treated for VAT purposes under South African law?"
    )
    correct = (
        "The rental of residential accommodation used as a private home is an exempt supply; "
        "no VAT may be added to the tenant's rent, and no input VAT may be claimed on maintenance of the private dwelling."
    )
    distractors = [
        "Residential rent is standard-rated at 15% VAT, which must be collected from the tenant and paid to SARS.",
        "Residential rent is zero-rated at 0% VAT, allowing the landlord to claim input VAT on all luxury furniture.",
        "Residential rent is only exempt if the monthly rent is less than R1 000; larger rents are taxed at 20%."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "17_exempt_services_residential_rental_accommodation",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_supplies_classification_triad_svg(seed, "Exempt Supplies"),
        "table": {
            "columns": ["Property Type", "Intended Use", "Statutory VAT Status"],
            "rows": [
                ["Residential House / Flat", "Private dwelling / home accommodation", "Exempt supply (No VAT charged, no input VAT)"],
                ["Commercial Warehouse / Office", "Trade, manufacturing, retail commerce", "Standard-rated supply (15% VAT charged & claimable)"],
                ["Commercial Hotel / Guest House", "Temporary tourist lodging (> R120 000/yr)", "Standard-rated commercial accommodation (15% / special rules)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies residential rental accommodation as an exempt supply", "marks": 1},
            {"criterion": "States no VAT is charged to tenant and no input VAT can be claimed on property maintenance", "marks": 1}
        ],
        "hints": [
            "Is renting out a private residential home subject to VAT?",
            "No, residential leasing is an exempt supply under the VAT Act.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["residential_rent_taxable_confusion", "commercial_vs_residential_property_error"]
    }


def archetype_18_exempt_services_public_road_rail_passenger_transport(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"Employees of {biz} commute to work using municipal passenger buses, commuter minibus taxis, and Metrorail trains. "
        f"At month-end, the company reimburses employees for their public transport commuter tickets.\n\n"
        f"Why is VAT NOT added to commuter fares for **public road and rail passenger transport** in South Africa?"
    )
    correct = (
        "Public road and rail passenger transport (commuter buses, minibus taxis, and passenger trains) is statutory exempt from VAT; "
        "operators do not charge VAT on fares, and they cannot claim input VAT on fuel or vehicle purchases."
    )
    distractors = [
        "Public passenger transport is standard-rated at 15%, but bus and taxi drivers illegally refuse to remit it to SARS.",
        "Transport of passengers is zero-rated at 0%, allowing taxi owners to claim refunds on personal luxury vehicles.",
        "Commuter transport is only exempt if the passenger holds a valid university student identity card."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "18_exempt_services_public_road_rail_passenger_transport",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_supplies_classification_triad_svg(seed, "Exempt Supplies"),
        "table": {
            "columns": ["Transport Mode", "Nature of Cargo", "Statutory VAT Status"],
            "rows": [
                ["Commuter Minibus Taxi / Train / Bus", "Fare-paying human passengers", "Exempt supply (No VAT charged)"],
                ["Commercial Freight / Delivery Courier", "Physical trade merchandise / cargo", "Standard-rated (15% VAT charged)"],
                ["International Flight / Cruise", "Cross-border passenger conveyance", "Zero-rated (0% VAT under international agreement)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies public road and rail passenger transport as an exempt supply", "marks": 1},
            {"criterion": "Distinguishes passenger transport (exempt) from freight/courier transport (standard-rated)", "marks": 1}
        ],
        "hints": [
            "Do taxi fares, commuter bus tickets, and train tickets have 15% VAT added to the passenger fare?",
            "No, passenger transport by road or rail is exempt from VAT.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["public_transport_vat_myth", "passenger_vs_freight_confusion"]
    }


def archetype_19_exempt_services_educational_institutions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    fee_amt = rng.choice([25000, 36000, 48000, 60000])

    question_text = (
        f"{biz} pays annual tuition fees of {format_rand(fee_amt)} for three apprentices enrolled in technical courses "
        f"at an accredited state Technical and Vocational Education and Training (TVET) college.\n\n"
        f"How are **educational tuition fees** treated for VAT under South African tax legislation?"
    )
    correct = (
        "Educational services provided by recognized schools, colleges, and universities are statutory exempt supplies; "
        "no VAT is charged on tuition fees, and educational institutions cannot claim input VAT on classroom operating costs."
    )
    distractors = [
        "Educational tuition is standard-rated at 15% VAT, which the college must invoice and collect from students.",
        "Educational tuition is zero-rated at 0% VAT, enabling colleges to claim input tax refunds on all computer equipment.",
        "Educational services are exempt only for primary schools; universities must charge 15% VAT on all degree courses."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "19_exempt_services_educational_institutions",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_supplies_classification_triad_svg(seed, "Exempt Supplies"),
        "table": {
            "columns": ["Institution / Activity", "Service Description", "Statutory VAT Classification"],
            "rows": [
                ["Public / Private Registered School", "Tuition fees and educational instruction", "Exempt supply (No VAT)"],
                ["Accredited TVET College / University", "Degree and vocational certification courses", "Exempt supply (No VAT)"],
                ["Commercial School Uniform Shop", "Sale of branded uniforms and stationary", "Standard-rated supply (15% VAT)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies educational services and tuition fees as statutory exempt supplies", "marks": 1},
            {"criterion": "Explains that no VAT is charged on tuition and colleges cannot claim input VAT on education", "marks": 1}
        ],
        "hints": [
            "Is VAT charged on school fees or university tuition fees in South Africa?",
            "No, educational services provided by accredited institutions are exempt from VAT.",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["education_vat_confusion", "school_fees_taxability_myth"]
    }


def archetype_20_exempt_services_and_non_supplies_financial_salaries(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    interest_amt = rng.choice([4500, 6800, 9200, 12500])
    wages_amt = rng.choice([45000, 58000, 72000, 95000])

    question_text = (
        f"At month-end, {biz} records {format_rand(interest_amt)} interest expense on a bank commercial loan "
        f"and {format_rand(wages_amt)} in monthly staff salaries and wages in its cash journals.\n\n"
        f"What is the statutory VAT status of **bank interest (financial services)** and **staff salaries and wages**?"
    )
    correct = (
        "Bank interest on loans is an exempt financial service (no VAT charged/claimed), while staff salaries and wages "
        "are non-supplies (outside the scope of VAT entirely, as employment remuneration is subject to PAYE, not VAT)."
    )
    distractors = [
        "Both bank interest and staff wages are standard-rated at 15% VAT and must be recorded in the VAT Control account.",
        "Bank interest is standard-rated (15%), while staff salaries are zero-rated (0%) allowing employees to claim input tax.",
        "Both items are zero-rated supplies subject to SARS VAT 201 declarations."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "20_exempt_services_and_non_supplies_financial_salaries",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_supplies_classification_triad_svg(seed, "Exempt Supplies"),
        "table": {
            "columns": ["Transaction", "Nature of Activity", "Statutory VAT Classification"],
            "rows": [
                ["Bank Loan Interest Paid", "Financial service (provision of credit)", "Exempt supply (No VAT)"],
                ["Bank Service Ledger Fees", "Administrative processing fee", "Standard-rated supply (15% VAT)"],
                ["Staff Salaries & Wages", "Remuneration for master-servant labor", "Non-supply (Outside the scope of VAT; PAYE applies)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies bank interest as an exempt financial service", "marks": 1},
            {"criterion": "Explains that salaries and wages are non-supplies outside the scope of VAT", "marks": 1}
        ],
        "hints": [
            "Is VAT charged on staff monthly salaries or bank interest charges?",
            "Interest is an exempt financial service; wages/salaries are completely outside the scope of VAT (non-supplies).",
            "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."
        ],
        "misconception_tags": ["salaries_vat_myth", "interest_taxability_error"]
    }


def archetype_21_calculate_vat_from_exclusive_amount_15_percent(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    excl = rng.choice([2000, 3600, 4800, 5200, 6400, 8000, 12000, 16000])
    vat = int(excl * 0.15)
    incl = excl + vat

    question_text = (
        f"{biz} sells commercial goods to a customer for **{format_rand(excl)} (excluding VAT)**.\n\n"
        f"Calculate the **VAT amount (15%)** to be added to the invoice."
    )
    correct = f"{format_rand(vat)} (calculated as {format_rand(excl)} × 15% = {format_rand(vat)})."
    distractors = [
        f"{format_rand(int(excl * 0.14))} (calculated using the outdated 14% rate).",
        f"{format_rand(int(excl * 15 / 115))} (incorrectly applying the inclusive fraction to an exclusive amount).",
        f"{format_rand(int(excl * 0.10))} (calculated using a 10% rate)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "21_calculate_vat_from_exclusive_amount_15_percent",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_calculation_triangle_svg(seed, "vat"),
        "table": {
            "columns": ["Component", "Formula / Percentage", "Amount (Rands)"],
            "rows": [
                ["Exclusive Amount (Base)", "100%", format_rand(excl)],
                ["VAT Amount", "15% (Excl × 0,15)", format_rand(vat)],
                ["Inclusive Invoice Total", "115% (Excl + VAT)", format_rand(incl)]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies 15% statutory formula to exclusive amount", "marks": 1},
            {"criterion": f"Calculates VAT amount correctly as {format_rand(vat)}", "marks": 1}
        ],
        "hints": [
            "What formula gives VAT from an exclusive amount?",
            "Exclusive amount × 15% (or × 0,15).",
            "Multiply the VAT-exclusive amount by 0,15 to find the 15% VAT."
        ],
        "misconception_tags": ["vat_fraction_reversal_error", "outdated_rate_miscalculation"]
    }


def archetype_22_calculate_inclusive_amount_from_exclusive_1_15(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    excl = rng.choice([1500, 2400, 3200, 4500, 6000, 7500, 9600])
    incl = int(round(excl * 1.15))
    vat = incl - excl

    question_text = (
        f"{biz} prices an item of trading stock at **{format_rand(excl)} excluding VAT**.\n\n"
        f"Calculate the **final selling price (including 15% VAT)** to be quoted to retail customers."
    )
    correct = f"{format_rand(incl)} (calculated as {format_rand(excl)} × 1,15 = {format_rand(incl)})."
    distractors = [
        f"{format_rand(int(round(excl * 1.14)))} (calculated using the historical 14% rate multiplier of 1,14).",
        f"{format_rand(excl + int(excl * 15 / 115))} (distorted by applying inclusive VAT fraction).",
        f"{format_rand(int(round(excl * 1.20)))} (calculated using an inflated 20% multiplier)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "22_calculate_inclusive_amount_from_exclusive_1_15",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_calculation_triangle_svg(seed, "inclusive"),
        "table": {
            "columns": ["Calculation Step", "Formula", "Result"],
            "rows": [
                ["Base Exclusive Price", "100%", format_rand(excl)],
                ["Add 15% VAT", "Excl × 0,15", format_rand(vat)],
                ["Final Inclusive Price", "Excl × 1,15", format_rand(incl)]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies 1,15 multiplier or adds 15% VAT to exclusive base", "marks": 1},
            {"criterion": f"Calculates inclusive amount correctly as {format_rand(incl)}", "marks": 1}
        ],
        "hints": [
            "To find the inclusive price directly from the exclusive price, what do you multiply by?",
            "Multiply by 1,15 (representing 100% + 15%).",
            f"{format_rand(excl)} × 1,15 = {format_rand(incl)}."
        ],
        "misconception_tags": ["inclusive_multiplier_error", "addition_arithmetic_slip"]
    }


def archetype_23_calculate_vat_from_inclusive_amount_15_over_115(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    base_excl = rng.choice([2000, 3000, 4600, 5000, 6800, 8400, 12000])
    incl = int(round(base_excl * 1.15))
    vat = incl - base_excl

    question_text = (
        f"{biz} receives a tax invoice for inventory stock showing a total price of **{format_rand(incl)} (including 15% VAT)**.\n\n"
        f"Calculate the **VAT amount** included in this figure using the standard statutory formula."
    )
    correct = f"{format_rand(vat)} (calculated as {format_rand(incl)} × 15 / 115 = {format_rand(vat)})."
    distractors = [
        f"{format_rand(int(round(incl * 0.15)))} (incorrectly multiplying the inclusive amount directly by 15%).",
        f"{format_rand(int(round(incl * 14 / 114)))} (calculated using the outdated 14/114 fraction).",
        f"{format_rand(int(round(incl * 0.10)))} (incorrectly applying a 10% rate)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "23_calculate_vat_from_inclusive_amount_15_over_115",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_calculation_triangle_svg(seed, "vat"),
        "table": {
            "columns": ["Metric", "Ratio / Proportion", "Monetary Value"],
            "rows": [
                ["Inclusive Total", "115", format_rand(incl)],
                ["VAT Portion", "15", format_rand(vat)],
                ["Exclusive Base", "100", format_rand(base_excl)]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies 15/115 fraction to inclusive total", "marks": 1},
            {"criterion": f"Calculates VAT amount correctly as {format_rand(vat)}", "marks": 1}
        ],
        "hints": [
            "When the price ALREADY includes VAT, do you multiply by 15% or by 15/115?",
            "You must multiply by 15 / 115 because the inclusive amount represents 115%.",
            "Apply 15/115 to extract VAT from a VAT-inclusive amount, or multiply VAT by 115/15 for the inclusive total."
        ],
        "misconception_tags": ["inclusive_direct_15_percent_trap", "fraction_inversion_error"]
    }


def archetype_24_calculate_exclusive_amount_from_inclusive_amount(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    excl = rng.choice([2500, 3800, 4200, 5600, 7200, 8800, 11400])
    incl = int(round(excl * 1.15))
    vat = incl - excl

    question_text = (
        f"{biz} purchases stationery for the office. The till slip reflects a final total of **{format_rand(incl)} including VAT**.\n\n"
        f"What is the **exclusive amount (base expense)** to be debited to the Stationery account in the General Ledger?"
    )
    correct = f"{format_rand(excl)} (calculated as {format_rand(incl)} ÷ 1,15 [or {format_rand(incl)} × 100 / 115] = {format_rand(excl)})."
    distractors = [
        f"{format_rand(incl - int(round(incl * 0.15)))} (distorted by subtracting 15% of the inclusive amount).",
        f"{format_rand(int(round(incl / 1.14)))} (calculated using the historical 1,14 divisor).",
        f"{format_rand(int(round(incl * 0.85)))} (incorrectly deducting 15% directly from the gross total)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "24_calculate_exclusive_amount_from_inclusive_amount",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_calculation_triangle_svg(seed, "exclusive"),
        "table": {
            "columns": ["Component", "Formula", "Amount"],
            "rows": [
                ["Gross Amount (Incl)", "115%", format_rand(incl)],
                ["VAT Input Claimable", "Incl × 15 / 115", format_rand(vat)],
                ["Net Expense (Excl)", "Incl ÷ 1,15", format_rand(excl)]
            ]
        },
        "marking_schema": [
            {"criterion": "Divides inclusive amount by 1,15 or multiplies by 100/115", "marks": 1},
            {"criterion": f"Calculates exclusive amount correctly as {format_rand(excl)}", "marks": 1}
        ],
        "hints": [
            "How do you remove VAT from an inclusive price to find the exclusive expense?",
            "Divide by 1,15 or multiply by 100 / 115.",
            f"{format_rand(incl)} ÷ 1,15 = {format_rand(excl)}."
        ],
        "misconception_tags": ["deduct_15_percent_error", "divisor_misidentification"]
    }


def archetype_25_calculate_exclusive_amount_from_vat_amount(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_vat_scenario_context(rng)
    biz = ctx["business"]
    excl = rng.choice([4000, 6000, 8000, 10000, 14000, 18000, 22000])
    vat = int(excl * 0.15)
    incl = excl + vat

    question_text = (
        f"During an internal audit of {biz}'s sales invoices, the auditor identifies that the **VAT amount is {format_rand(vat)}**.\n\n"
        f"Calculate the **exclusive sales amount (100%)** on which this VAT was charged."
    )
    correct = f"{format_rand(excl)} (calculated as {format_rand(vat)} ÷ 0,15 [or {format_rand(vat)} × 100 / 15] = {format_rand(excl)})."
    distractors = [
        f"{format_rand(int(round(vat / 0.14)))} (calculated using the historical 14% rate).",
        f"{format_rand(int(round(vat * 1.15)))} (multiplying the VAT amount by 1,15).",
        f"{format_rand(int(round(vat * 10)))} (incorrectly assuming VAT is 10%)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "25_calculate_exclusive_amount_from_vat_amount",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_vat_calculation_triangle_svg(seed, "exclusive"),
        "table": {
            "columns": ["Component", "Proportion", "Value"],
            "rows": [
                ["VAT Amount", "15%", format_rand(vat)],
                ["Exclusive Amount (Base)", "100% (VAT ÷ 0,15)", format_rand(excl)],
                ["Inclusive Total", "115% (Excl + VAT)", format_rand(incl)]
            ]
        },
        "marking_schema": [
            {"criterion": "Divides VAT amount by 0,15 or multiplies by 100/15", "marks": 1},
            {"criterion": f"Calculates exclusive amount correctly as {format_rand(excl)}", "marks": 1}
        ],
        "hints": [
            "If the VAT is 15%, how do you find the 100% base amount?",
            "Divide the VAT amount by 0,15 (or multiply by 100 / 15).",
            f"{format_rand(vat)} ÷ 0,15 = {format_rand(excl)}."
        ],
        "misconception_tags": ["reverse_vat_formula_error", "vat_percentage_inversion_slip"]
    }

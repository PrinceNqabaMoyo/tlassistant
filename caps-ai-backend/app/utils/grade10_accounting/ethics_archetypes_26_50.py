"""Grade 10 Accounting: Ethics.
Archetypes 26 to 50.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 2/01. Ethics.md
(Via Afrika Grade 10 Accounting, Term 2 Topic 1, Pages 1-358).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.grade10_accounting.ethics_common import (
    build_ethical_dilemma_resolution_svg,
    build_ethics_framework_svg,
    build_ethics_scenario_context,
    build_triple_bottom_line_svg,
    build_whistleblowing_escalation_svg,
    format_rand,
)


def archetype_26_ethical_leadership_characteristics_tone_at_the_top(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]

    question_text = (
        f"{owner} manages {biz}. The curriculum highlights that ethical behaviour in any enterprise depends fundamentally "
        f"on the **characteristics of good leadership** and the 'tone at the top'.\n\n"
        f"Which statement describes true ethical leadership in a commercial business?"
    )
    correct = (
        "Good leadership is visible when employees obey and support a leader because they respect the leader's integrity, "
        "moral consistency, and actions; an ethical leader leads by positive example and holds themselves to the highest standard."
    )
    distractors = [
        "Good leadership is demonstrated when a leader uses threats and physical intimidation to enforce obedience.",
        "An ethical leader ignores company rules because leaders are above the policies applicable to ordinary workers.",
        "Ethical leadership requires firing 10% of the lowest-performing workers every Friday."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "26_ethical_leadership_characteristics_tone_at_the_top",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Professionalism"),
        "table": {
            "columns": ["Leadership Trait", "Ethical Leader", "Unethical Leader"],
            "rows": [
                ["Moral Tone", "Models honesty, transparency, and fairness daily", "Demands compliance from staff while violating rules personally"],
                ["Accountability", "Takes full personal responsibility for failures", "Blames subordinates and conceals mistakes from owners/lenders"],
                ["Employee Engagement", "Earns voluntary respect and loyalty through integrity", "Rules through fear, threats, and favoritism"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines ethical leadership based on earned respect and moral integrity", "marks": 1},
            {"criterion": "Highlights leading by positive personal example ('people do what people see')", "marks": 1}
        ],
        "hints": [
            "Why do people follow a good leader? Because they respect what the leader says and does.",
            "Remember: 'People do what people see'. A leader must model ethical behavior.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["autocratic_leadership_confusion", "leadership_immunity_myth"]
    }


def archetype_27_exploitation_vs_fair_trade_supplier_terms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    supplier = ctx["supplier"]
    biz = ctx["business"]
    inv_amt = rng.choice([45000, 60000, 80000])

    question_text = (
        f"{biz} has strong commercial bargaining power over small supplier {supplier}. The financial manager proposes "
        f"unilaterally delaying payment of an approved {format_rand(inv_amt)} invoice from 30 days to 120 days, "
        f"knowing {supplier} cannot afford legal action.\n\n"
        f"How does responsible management evaluate this delayed payment tactic?"
    )
    correct = (
        "It is an unethical abuse of bargaining power that exploits a vulnerable supplier, threatening their cash flow "
        "and survival; fair trade ethics require honouring agreed commercial credit terms and paying suppliers promptly."
    )
    distractors = [
        "It is commendable financial management that maximizes cash float with zero moral consequences.",
        "It is required by the South African Companies Act to protect large retail businesses.",
        "It is an Error of Commission that should be posted to the Debtors Journal."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "27_exploitation_vs_fair_trade_supplier_terms",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_triple_bottom_line_svg(seed, "People"),
        "table": {
            "columns": ["Commercial Practice", "Ethical Character", "Supply Chain Consequence"],
            "rows": [
                ["Prompt Payment on Agreed Terms (30 days)", "Ethical Fair Trade", "Reliable supply chain, trust, negotiated cash discounts"],
                [f"Deliberate Delayed Payment (120 days)", "Unethical Exploitation", "Supplier insolvency, disrupted inventory supply, reputational ruin"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies deliberate payment delays as unethical exploitation of market power", "marks": 1},
            {"criterion": "Affirms obligation to honour agreed contractual credit terms with suppliers", "marks": 1}
        ],
        "hints": [
            "Is deliberately holding back payment from a small supplier to hoard cash ethical?",
            "No, it threatens their survival and violates fair trade principles.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["supplier_exploitation_normalized", "working_capital_hoarding_fallacy"]
    }


def archetype_28_consumer_protection_and_transparency_in_labeling(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} sells packaged food and consumer goods. A supervisor suggests covering up expired 'best before' dates "
        f"with new stickers showing future dates to avoid writing off damaged inventory as an expense.\n\n"
        f"Which ethical and legal standards are violated by tampering with product expiry labels?"
    )
    correct = (
        "It violates basic honesty, integrity, and consumer health safety; it constitutes criminal fraud and breaches "
        "the **Consumer Protection Act (CPA)**, which guarantees consumers the right to safe, truthfully labeled goods."
    )
    distractors = [
        "It complies with the Prudence Principle because it prevents the business from showing a trading loss.",
        "It is permitted as long as the discounted selling price is reduced by 5%.",
        "It is an accepted historical cost adjustment in retail supermarkets under South African law."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "28_consumer_protection_and_transparency_in_labeling",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Integrity"),
        "table": {
            "columns": ["Retail Action", "Legal Status in RSA", "Ethical Impact"],
            "rows": [
                ["Truthful Expiry Labeling & Stock Disposal", "Complies with Consumer Protection Act 68 of 2008", "Protects consumer health, upholds business integrity"],
                ["Re-labeling Expired Merchandise", "Illegal Criminal Fraud / CPA Violation", "Endangers public health, severe fines, criminal prosecution"]
            ]
        },
        "marking_schema": [
            {"criterion": "Condemns label tampering as fraud violating honesty and consumer safety", "marks": 1},
            {"criterion": "Cites the Consumer Protection Act (CPA) right to safe, truthful goods", "marks": 1}
        ],
        "hints": [
            "Is it legal to put a new date sticker over an expired food product? No, that is fraud.",
            "It endangers customers and violates the Consumer Protection Act.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["label_tampering_prudence_myth", "consumer_protection_ignorance"]
    }


def archetype_29_employee_rights_and_ethical_workplace_culture(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} is reviewing its human resources policies. In South African commercial accounting and business ethics, "
        f"workplace culture must comply with national labour legislation.\n\n"
        f"Which workplace practices represent full adherence to **Employee Rights** and ethical employment standards?"
    )
    correct = (
        "Enforcing non-discrimination (Employment Equity Act), paying statutory minimum wages and overtime (BCEA), "
        "providing fair disciplinary hearings (LRA), and maintaining a zero-tolerance policy against workplace harassment."
    )
    distractors = [
        "Preventing workers from joining trade unions by threatening immediate salary deductions.",
        "Firing any female employee who takes maternity leave to save on casual replacement wages.",
        "Requiring staff to sign waivers surrendering their constitutional rights before receiving pay."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "29_employee_rights_and_ethical_workplace_culture",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_triple_bottom_line_svg(seed, "People"),
        "table": {
            "columns": ["Labour Statute", "Core Worker Protection", "Ethical Dimension"],
            "rows": [
                ["Basic Conditions of Employment Act (BCEA)", "Maximum hours, overtime rates, paid leave", "Prevents sweatshop exploitation"],
                ["Employment Equity Act (EEA)", "Prohibition of unfair discrimination, pay equity", "Guarantees diversity and fairness"],
                ["Labour Relations Act (LRA)", "Fair dispute resolution, right to fair hearings", "Protects human dignity and job security"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies non-discrimination, fair wages, overtime, and fair hearings", "marks": 1},
            {"criterion": "Connects practices to South African labour legislation (BCEA, EEA, LRA)", "marks": 1}
        ],
        "hints": [
            "What laws protect workers in South Africa? BCEA, Employment Equity Act, and LRA.",
            "An ethical employer pays fair wages, provides paid leave, and forbids discrimination.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["labour_law_optional_myth", "employee_rights_denial"]
    }


def archetype_30_corporate_social_responsibility_csr_initiatives(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    owner = ctx["owner"]
    town = ctx["town"]
    biz = ctx["business"]
    donation = rng.choice([15000, 20000, 30000])

    question_text = (
        f"{biz} allocates {format_rand(donation)} from its annual profits to sponsor text books, sports equipment, "
        f"and feeding schemes at an underprivileged local primary school in {town}.\n\n"
        f"What is this business activity called, and what is its primary ethical motivation?"
    )
    correct = (
        "**Corporate Social Responsibility (CSR)**. The motivation is to contribute voluntarily to the sustainable development, "
        "welfare, and upliftment of the local community in which the business operates and earns its profit."
    )
    distractors = [
        "Tax Evasion; the donation is an illegal scheme to conceal trading stock from municipal inspectors.",
        "An Error of Principle that must be reversed by crediting the owner's personal Drawings account.",
        "A mandatory municipal fine imposed for operating without an accounting license."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "30_corporate_social_responsibility_csr_initiatives",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_triple_bottom_line_svg(seed, "People"),
        "table": {
            "columns": ["Initiative", "Beneficiary", "Primary Objective", "Accounting Treatment"],
            "rows": [
                ["School Textbook Sponsorship", f"Local Primary School in {town}", "Youth educational upliftment", f"Donations Expense ({format_rand(donation)})"],
                ["Feeding Scheme Support", "Underprivileged community members", "Poverty alleviation & nutrition", "Operating Expense in Income Statement"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Corporate Social Responsibility (CSR)", "marks": 1},
            {"criterion": "Explains voluntary community upliftment and sustainable social development", "marks": 1}
        ],
        "hints": [
            "What do we call it when a business gives back to the local community?",
            "Corporate Social Responsibility (CSR).",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["csr_as_tax_fraud_myth", "csr_waste_of_capital_fallacy"]
    }


def archetype_31_fictitious_expenses_fraud_diagnostic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    employee = ctx["employee"]
    biz = ctx["business"]
    fake_amt = rng.choice([4800, 6500, 8200])

    question_text = (
        f"An internal audit at {biz} discovers that sales representative {employee} submitted forged fuel receipts "
        f"and fabricated restaurant bills totaling {format_rand(fake_amt)} for reimbursement, pocketing the cash.\n\n"
        f"How is this conduct classified, and what ethical and legal repercussions apply?"
    )
    correct = (
        "This is **Fictitious Expense Fraud** (theft and falsification of source documents); it violates Integrity "
        "and constitutes criminal fraud leading to immediate disciplinary dismissal and criminal charges."
    )
    distractors = [
        "This is standard staff commission that should be credited to Trading Stock in the Creditors Journal.",
        "This is an acceptable tax avoidance technique permitted for all mobile retail sales staff.",
        "This is an Error of Omission that is resolved by increasing the selling price of merchandise."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "31_fictitious_expenses_fraud_diagnostic",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethical_dilemma_resolution_svg(seed, 4),
        "table": {
            "columns": ["Fraud Scheme", "Mechanism", "Impact on Accounts", "Corrective Action"],
            "rows": [
                [f"Fictitious Expense Claims", "Fabricated invoices & forged travel slips", f"Overstates Travel Expense by {format_rand(fake_amt)}, steals cash", "Disciplinary hearing, dismissal, police report (SAPS)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Classifies conduct as fictitious expense fraud / theft / forgery", "marks": 1},
            {"criterion": "Specifies disciplinary dismissal and potential criminal prosecution", "marks": 1}
        ],
        "hints": [
            "Is claiming reimbursement for fake restaurant and fuel slips stealing? Yes, it is fraud.",
            "It breaks the principle of Integrity and constitutes criminal theft.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["expense_padding_normalization", "fraud_as_perk_myth"]
    }


def archetype_32_inappropriate_drawings_unrecorded_cash_or_stock(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]
    cash_taken = rng.choice([5000, 7500, 10000])

    question_text = (
        f"{owner}, the sole proprietor of {biz}, regularly takes {format_rand(cash_taken)} cash directly from the till "
        f"for personal weekend entertainment without recording any transaction or issuing an EFT/receipt.\n\n"
        f"What accounting and ethical principle is violated, and how should this withdrawal be recorded?"
    )
    correct = (
        "Violates the **Business Entity Rule** and **Transparency**. The owner must debit the **Drawings** account "
        "and credit **Bank/Cash** for {format_rand(cash_taken)} to ensure business profits and personal living costs are not distorted."
    )
    distractors = [
        "Complies with accounting rules because sole proprietors own all the cash and never need to keep records.",
        "Violates Historical Cost; the cash must be debited to Land & Buildings.",
        "Violates Materiality; cash amounts under R50 000 should be ignored in sole trader accounting."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "32_inappropriate_drawings_unrecorded_cash_or_stock",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Integrity"),
        "table": {
            "columns": ["Unethical Practice", "Principles Violated", "Correct Accounting Entry"],
            "rows": [
                ["Unrecorded Cash Takings by Owner", "Business Entity Rule & Transparency", f"Debit Drawings (-OE) & Credit Cash Float/Bank (-A) with {format_rand(cash_taken)}"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies violation of Business Entity Rule and Transparency", "marks": 1},
            {"criterion": f"Specifies correct entry: Debit Drawings and Credit Bank/Cash with {format_rand(cash_taken)}", "marks": 1}
        ],
        "hints": [
            "Can a business owner take cash from the till without recording it? No, that violates the Business Entity rule.",
            "All personal withdrawals must be recorded in the Drawings account.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["owner_free_cash_myth", "unrecorded_drawings_fallacy"]
    }


def archetype_33_inventory_shrinkage_and_count_sheet_falsification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    manager = ctx["manager"]
    biz = ctx["business"]
    missing_stock = rng.choice([18000, 24000, 32000])

    question_text = (
        f"During year-end stocktaking at {biz}, physical stock counts show that {format_rand(missing_stock)} of high-value "
        f"merchandise is missing due to theft. Warehouse manager {manager} alters the stock sheets to match the book records.\n\n"
        f"Why is {manager}'s conduct unethical, and what is the proper accounting procedure for inventory deficit?"
    )
    correct = (
        "Falsifying count sheets is dishonest and conceals stock theft; the proper procedure is to report the true physical count, "
        f"record a **Trading Stock Deficit** expense of {format_rand(missing_stock)}, and credit Trading Stock to reflect real stock on hand."
    )
    distractors = [
        "Falsifying stock sheets is ethical because it protects the manager from being reprimanded by the owner.",
        "The missing stock should be added to the debtor accounts of random customers to recover the cash.",
        "The proper procedure is to write off the entire business as a total loss on the Balance Sheet."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "33_inventory_shrinkage_and_count_sheet_falsification",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Integrity"),
        "table": {
            "columns": ["Inventory Element", "Perpetual Ledger Record", "Physical Count", "Deficit Adjustment"],
            "rows": [
                ["Trading Inventory", "Recorded Book Value", f"Deficit: -{format_rand(missing_stock)}", f"Debit Trading Stock Deficit & Credit Stock with {format_rand(missing_stock)}"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies count sheet alteration as dishonest concealment of theft", "marks": 1},
            {"criterion": f"States proper procedure: debit Trading Stock Deficit expense with {format_rand(missing_stock)}", "marks": 1}
        ],
        "hints": [
            "Should stock sheets be changed to hide missing stock? No, that is falsification.",
            "The real stock on hand must be shown, and the shortage written off as Trading Stock Deficit.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["stock_sheet_falsification_myth", "shrinkage_concealment_error"]
    }


def archetype_34_overstating_asset_valuations_loan_inflation_diagnostic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]
    cost = rng.choice([300000, 450000, 600000])
    inflated = int(cost * 1.8)

    question_text = (
        f"{owner} applies for a substantial commercial mortgage loan from First National Bank for {biz}. To present an "
        f"artificially strong balance sheet, {owner} writes up older equipment from invoice cost of {format_rand(cost)} to {format_rand(inflated)}.\n\n"
        f"Which fundamental ethical and accounting rules are violated by this balance sheet inflation?"
    )
    correct = (
        "Violates **Integrity**, **Transparency**, and the **Historical Cost Principle**; it constitutes fraudulent "
        "misrepresentation designed to deceive credit analysts into granting a loan based on unsubstantiated asset figures."
    )
    distractors = [
        "Complies fully with GAAP because commercial borrowers are entitled to write up equipment to showroom prices.",
        "Violates the Business Entity Rule; the owner should have transferred the equipment to their spouse.",
        "Violates Materiality; equipment is too trivial to disclose on any bank loan application."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "34_overstating_asset_valuations_loan_inflation_diagnostic",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Integrity"),
        "table": {
            "columns": ["Asset Valuation Basis", "Historical Cost Rule", "Unethical Inflation Figure", "Bank Credit Finding"],
            "rows": [
                ["Commercial Equipment", format_rand(cost), format_rand(inflated), "Deceptive misrepresentation; loan rejected"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies violation of Integrity, Transparency, and Historical Cost", "marks": 1},
            {"criterion": "Classifies practice as fraudulent misrepresentation to deceive bank lenders", "marks": 1}
        ],
        "hints": [
            "Can you write up old equipment to a higher price to fool the bank?",
            "No, that violates the Historical Cost rule and constitutes fraudulent deception.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["asset_inflation_acceptable_myth", "bank_deception_normalization"]
    }


def archetype_35_understating_income_cash_skimming_tax_evasion(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]
    skimmed_amt = rng.choice([50000, 75000, 100000])

    question_text = (
        f"{owner} instructs the cashier at {biz} to put all cash received on Saturdays (totaling {format_rand(skimmed_amt)} "
        f"per quarter) directly into a private safe without ringing up the till or recording entries in the CRJ, avoiding VAT and tax.\n\n"
        f"How is this practice classified under South African commercial and criminal law?"
    )
    correct = (
        "This is **Cash Skimming and Criminal Tax Evasion**; concealing cash takings breaches Integrity, falsifies "
        "accounting records, and violates the Tax Administration Act, carrying severe SARS penalties, fines, and imprisonment."
    )
    distractors = [
        "This is lawful tax avoidance permitted for weekend trading hours under the South African Constitution.",
        "This is an acceptable form of owner salary that is exempt from bookkeeping records.",
        "This is a minor clerical transposition error that is resolved by debiting Petty Cash."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "35_understating_income_cash_skimming_tax_evasion",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Integrity"),
        "table": {
            "columns": ["Offence", "Mechanics", "Statutory Law Breached", "Legal Repercussions"],
            "rows": [
                [f"Cash Skimming ({format_rand(skimmed_amt)})", "Unrecorded till sales hidden in private safe", "Tax Administration Act 28 of 2011 & VAT Act", "200% understatement penalties, criminal prosecution, prison"]
            ]
        },
        "marking_schema": [
            {"criterion": "Classifies conduct as illegal cash skimming and criminal tax evasion", "marks": 1},
            {"criterion": "Identifies severe statutory repercussions (penalties, fines, and imprisonment)", "marks": 1}
        ],
        "hints": [
            "Is hiding cash sales from the tax man legal? Absolutely not.",
            "It is illegal tax evasion, carrying heavy penalties and potential jail time.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["tax_evasion_avoidance_confusion", "cash_skimming_victimless_myth"]
    }


def archetype_36_misclassifying_operating_expenses_as_assets(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    manager = ctx["manager"]
    biz = ctx["business"]
    repairs_cost = rng.choice([35000, 48000, 60000])

    question_text = (
        f"At financial year-end, {biz} incurs {format_rand(repairs_cost)} for routine vehicle servicing, oil changes, "
        f"and replacement of worn brake pads. Branch manager {manager} capitalizes this cost into the **Vehicles** asset account.\n\n"
        f"What is the fraudulent accounting impact of this misclassification, and why is it unethical?"
    )
    correct = (
        f"It artificially reduces operating expenses, thereby **overstating Net Profit** by {format_rand(repairs_cost)} "
        f"and **overstating Assets** on the Balance Sheet; it misleads lenders and owners regarding true operating profitability."
    )
    distractors = [
        "It has zero impact on profit because assets and expenses are identical concepts in accounting.",
        f"It understates Net Profit by {format_rand(repairs_cost)} and causes the business to pay double VAT to SARS.",
        "It complies with GAAP because brake pads last longer than 24 hours."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "36_misclassifying_operating_expenses_as_assets",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Integrity"),
        "table": {
            "columns": ["Expenditure", "Correct Accounting Treatment", "Fraudulent Treatment", "Financial Statement Distortion"],
            "rows": [
                [f"Vehicle Repairs ({format_rand(repairs_cost)})", "Debit Repairs Expense (Nominal Account)", "Debit Vehicles (Balance Sheet Asset)", f"Net Profit overstated by {format_rand(repairs_cost)}; Assets overstated"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies overstatement of Net Profit and Assets by {format_rand(repairs_cost)}", "marks": 1},
            {"criterion": "Explains deceit of stakeholders regarding true underlying operational costs", "marks": 1}
        ],
        "hints": [
            "If an expense is hidden inside an asset account, what happens to reported profit? It goes up artificially.",
            "Assets are also overstated on the Balance Sheet.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["capitalization_fraud_confusion", "repairs_asset_myth"]
    }


def archetype_37_premature_revenue_recognition_unearned_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    manager = ctx["manager"]
    biz = ctx["business"]
    unearned_amt = rng.choice([80000, 110000, 140000])

    question_text = (
        f"On 27 February (three days before financial year-end), sales manager {manager} at {biz} generates fictitious "
        f"sales invoices totaling {format_rand(unearned_amt)} for orders that will only be manufactured and delivered in April.\n\n"
        f"Which fundamental accounting principle is violated, and what is the unethical objective of this practice?"
    )
    correct = (
        "Violates the **Matching Principle** and **Integrity**; the unethical objective is **Premature Revenue Recognition** "
        f"to artificially inflate current-year turnover and net profit to trigger undeserved managerial performance bonuses."
    )
    distractors = [
        "Complies with the Prudence Principle because customers might pay cash in advance.",
        "Violates the Business Entity Rule; sales should have been recorded in the owner's personal savings account.",
        "Violates Historical Cost; invoices must be issued only at the original wholesale purchase price."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "37_premature_revenue_recognition_unearned_sales",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Integrity"),
        "table": {
            "columns": ["Financial Period", "Accounting Event", "Legitimate Treatment", "Fraudulent Treatment"],
            "rows": [
                ["Current Year (Ending Feb)", f"Unmanufactured Customer Orders ({format_rand(unearned_amt)})", "Record as Deferred Income / Liability", "Prematurely recorded as Sales revenue to inflate bonus"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies violation of Matching Principle and Integrity", "marks": 1},
            {"criterion": "Explains premature revenue recognition to fraudulently inflate profit and bonuses", "marks": 1}
        ],
        "hints": [
            "Can you record a sale before goods are delivered or earned? No (Matching Principle).",
            "Why would a manager do this right before year-end? To hit targets and get a bonus.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["revenue_recognition_timing_error", "bonus_driven_fraud"]
    }


def archetype_38_teeming_and_lading_lapping_cash_concealment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    employee = ctx["employee"]
    biz = ctx["business"]
    stolen_amt = rng.choice([6000, 8500, 11000])

    question_text = (
        f"At {biz}, accounts clerk {employee} steals {format_rand(stolen_amt)} received from Debtor A. To prevent Debtor A "
        f"from receiving an overdue reminder, {employee} uses subsequent cash received from Debtor B to credit Debtor A's account, "
        f"repeating the cycle continuously.\n\n"
        f"What is this classic accounting fraud scheme called, and what internal control failure permits it?"
    )
    correct = (
        "**Teeming and Lading (Lapping)**. It is permitted by a failure in **Segregation of Duties**, where the same "
        "individual has physical custody of cash receipts and also writes up the customer ledger accounts."
    )
    distractors = [
        "Double-entry bookkeeping; it is an approved technique for managing cash flow shortages.",
        "Error of Principle; it is resolved by converting both debtors into trade creditors.",
        "Imprest Petty Cash accounting; it is permitted under South African retail bylaws."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "38_teeming_and_lading_lapping_cash_concealment",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethical_dilemma_resolution_svg(seed, 4),
        "table": {
            "columns": ["Fraud Stage", "Action Taken by Perpetrator", "Accounting Concealment"],
            "rows": [
                ["Step 1", f"Steals {format_rand(stolen_amt)} cash paid by Debtor A", "Does not credit Debtor A's account immediately"],
                ["Step 2", f"Receives payment from Debtor B", "Credits Debtor A's account to conceal theft from Debtor A"],
                ["Step 3", "Receives payment from Debtor C", "Credits Debtor B's account; continuous roll-over (Lapping)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies fraud scheme as Teeming and Lading (Lapping)", "marks": 1},
            {"criterion": "Identifies root cause: lack of segregation of duties between cash and ledgers", "marks": 1}
        ],
        "hints": [
            "What do we call using money from Customer B to cover up money stolen from Customer A? Teeming and Lading (or Lapping).",
            "What control failure allows this? The same person collects cash and updates the debtors ledger.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["teeming_and_lading_ignorance", "segregation_of_duties_neglect"]
    }


def archetype_39_payroll_fraud_ghost_employees_and_timecard_padding(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    manager = ctx["manager"]
    biz = ctx["business"]
    ghost_pay = rng.choice([7500, 9200, 11500])

    question_text = (
        f"A forensic investigation at {biz} reveals that payroll supervisor {manager} kept a deceased former employee "
        f"on the monthly wage register, drawing an electronic net salary of {format_rand(ghost_pay)} into a private account.\n\n"
        f"What is this payroll fraud scheme called, and what preventative control must be implemented?"
    )
    correct = (
        "**Ghost Employee Fraud**. Preventative controls require independent HR verification of all staff appointments, "
        "regular physical headcount audits, and separating payroll calculation from electronic bank payment authorization."
    )
    distractors = [
        "Overtime Compensation; it is permitted to keep deceased staff on payroll for up to five years.",
        "A nominal accounting adjustment that is debited to UIF Creditors at month-end.",
        "An Error of Commission that is corrected by increasing the hourly rate of remaining workers."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "39_payroll_fraud_ghost_employees_and_timecard_padding",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethical_dilemma_resolution_svg(seed, 4),
        "table": {
            "columns": ["Fraud Scheme", "Mechanics", "Financial Damage", "Essential Preventative Control"],
            "rows": [
                ["Ghost Employee Fraud", f"Deceased/fictitious worker kept on payroll ({format_rand(ghost_pay)}/month)", "Direct cash theft, inflated Salaries expense", "Independent physical headcount audits & HR verification"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies fraud scheme as Ghost Employee Fraud", "marks": 1},
            {"criterion": "Specifies preventative controls: independent HR verification, physical counts, segregation of duties", "marks": 1}
        ],
        "hints": [
            "What do we call paying someone who doesn't exist or no longer works there? A Ghost Employee.",
            "How do you stop it? Perform unannounced physical headcounts and check bank account details.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["ghost_employee_ignorance", "payroll_internal_control_neglect"]
    }


def archetype_40_kickbacks_and_procurement_collusion_tender_fraud(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    employee = ctx["employee"]
    supplier = ctx["supplier"]
    biz = ctx["business"]
    kickback = rng.choice([15000, 20000, 30000])

    question_text = (
        f"{employee}, the purchasing clerk at {biz}, awards commercial contracts to {supplier} at inflated prices in exchange "
        f"for receiving an illicit cash payment of {format_rand(kickback)} directly into a private bank account every month.\n\n"
        f"What crime has been committed, and what South African legislation criminalizes this conduct?"
    )
    correct = (
        "This is **Procurement Corruption and Illegal Kickbacks**; it is criminalized under the **Prevention and Combating "
        "of Corrupt Activities Act (PRECCA)**, carrying severe criminal penalties including mandatory imprisonment."
    )
    distractors = [
        "This is legitimate commission revenue earned on vendor procurement and permitted under South African retail trade bylaws.",
        "This is a standard commercial trade discount that should be entered in the Debtors Allowances Journal at month-end.",
        "This is an informal thank-you tip from a supplier that is legally exempt from commercial and statutory oversight."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "40_kickbacks_and_procurement_collusion_tender_fraud",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethical_dilemma_resolution_svg(seed, 4),
        "table": {
            "columns": ["Corrupt Activity", "Secret Benefit", "Statutory Legislation Breached", "Criminal Liability"],
            "rows": [
                [f"Inflated Supply Contract to {supplier}", f"Illicit kickback of {format_rand(kickback)}/month", "PRECCA (Act 12 of 2004)", "Criminal prosecution of both employee and supplier"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies conduct as procurement corruption / illegal kickbacks / tender fraud", "marks": 1},
            {"criterion": "Cites the Prevention and Combating of Corrupt Activities Act (PRECCA)", "marks": 1}
        ],
        "hints": [
            "What do we call secret cash paid to a buyer in exchange for business contracts? A kickback or bribe.",
            "What law bans corruption in South Africa? PRECCA (Prevention and Combating of Corrupt Activities Act).",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["kickback_as_commission_myth", "precca_unawareness"]
    }


def archetype_41_whistleblowing_definition_and_protected_disclosures_act(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    employee = ctx["employee"]
    biz = ctx["business"]

    question_text = (
        f"{employee} discovers systemic, deliberate tax fraud at {biz} orchestrated by senior management. {employee} "
        f"considers reporting the crime to external authorities but fears immediate dismissal and blacklisting.\n\n"
        f"What is this act of disclosure called, and which South African statute provides legal protection to employees?"
    )
    correct = (
        "**Whistleblowing**. The **Protected Disclosures Act 26 of 2000 (PDA)** protects bona fide whistleblowers from "
        "occupational detriment (unfair dismissal, disciplinary action, demotion, harassment, or civil liability)."
    )
    distractors = [
        "Corporate Treason; the employee can be sued for breach of contract under the Consumer Protection Act.",
        "An Error of Principle; the employee is required to pay a R100 000 fine for speaking to authorities.",
        "Industrial Espionage; whistleblowers are legally prohibited from testifying in South African courts."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "41_whistleblowing_definition_and_protected_disclosures_act",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_whistleblowing_escalation_svg(seed, 3),
        "table": {
            "columns": ["Legal Concept", "Governing Statute", "Core Safeguard Provided"],
            "rows": [
                ["Whistleblowing", "Protected Disclosures Act 26 of 2000", "Shields employees from occupational detriment for reporting crime in good faith"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines reporting fraud as Whistleblowing", "marks": 1},
            {"criterion": "Cites the Protected Disclosures Act 26 of 2000 and protection from occupational detriment", "marks": 1}
        ],
        "hints": [
            "What do we call an employee who reports illegal wrongdoing inside their company? A Whistleblower.",
            "What South African law protects whistleblowers from being fired? Protected Disclosures Act (PDA).",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["whistleblowing_treason_myth", "protected_disclosures_ignorance"]
    }


def archetype_42_internal_reporting_mechanisms_ethics_hotlines(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"To encourage early detection of fraud and misconduct, {biz} establishes an **Internal Ethics Reporting System**.\n\n"
        f"Which components are essential to make an internal whistleblowing mechanism credible, safe, and effective for employees?"
    )
    correct = (
        "An independent, toll-free **anonymous ethics hotline**, clear escalation channels to the Audit Committee or Ombudsman, "
        "guaranteed confidentiality, strict anti-retaliation policies, and prompt, objective investigation of all reported cases."
    )
    distractors = [
        "Requiring whistleblowers to publicly announce allegations during staff meetings before filing a report.",
        "Recording employees' voice prints and phone numbers so management can confront them immediately.",
        "Charging employees a R500 processing fee before investigating any report of financial theft."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "42_internal_reporting_mechanisms_ethics_hotlines",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_whistleblowing_escalation_svg(seed, 1),
        "table": {
            "columns": ["Hotline Feature", "Operational Requirement", "Purpose"],
            "rows": [
                ["Anonymity", "Operated by independent external service provider", "Protects employee identity from workplace retaliation"],
                ["Multiple Channels", "Phone, secure web portal, dedicated email", "Accessible to all workforce tiers 24/7"],
                ["Investigation Protocol", "Independent forensic review reported to audit committee", "Ensures objective, impartial corrective action"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies independent, anonymous ethics hotlines and escalation to Audit Committee", "marks": 1},
            {"criterion": "Emphasizes confidentiality, anti-retaliation, and objective investigations", "marks": 1}
        ],
        "hints": [
            "Why do companies use an independent hotline managed by an outside firm?",
            "So workers can report fraud anonymously without fear of the boss finding out.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["hotline_traceability_fear", "internal_reporting_sham_myth"]
    }


def archetype_43_retaliation_risks_and_occupational_detriment_safeguards(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    employee = ctx["employee"]
    biz = ctx["business"]

    question_text = (
        f"After {employee} reports procurement bribery to the company ethics committee at {biz}, {employee}'s supervisor "
        f"demotes {employee}, cuts their overtime, and transfers them to a remote warehouse with zero duties.\n\n"
        f"What is this retaliatory action called in South African labour law, and what remedy does the law provide?"
    )
    correct = (
        f"This constitutes unlawful **Occupational Detriment** under the Protected Disclosures Act; {employee} has the right "
        "to approach the CCMA or Labour Court for urgent interdictory relief, full reinstatement, and substantial compensation."
    )
    distractors = [
        "This is lawful managerial prerogative; supervisors have absolute authority to punish disloyal subordinates.",
        "This is an accepted accounting adjustment that requires no legal intervention.",
        "The employee must pay damages to the supervisor for disrupting business harmony."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "43_retaliation_risks_and_occupational_detriment_safeguards",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_whistleblowing_escalation_svg(seed, 2),
        "table": {
            "columns": ["Retaliatory Action", "Legal Definition", "Statutory Remedy (PDA / CCMA)"],
            "rows": [
                ["Demotion & Overtime Cut", "Occupational Detriment", "Automatic unfair labour practice / Full compensation"],
                ["Threat of Dismissal", "Unlawful Retaliation", "Labour Court interdict protecting whistleblower"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies conduct as unlawful Occupational Detriment under the PDA", "marks": 1},
            {"criterion": "Specifies legal remedies: CCMA / Labour Court relief, reinstatement, and compensation", "marks": 1}
        ],
        "hints": [
            "What is it called when a boss punishes a whistleblower with demotion or pay cuts? Occupational Detriment.",
            "Can the employee go to the CCMA or Labour Court for protection and compensation? Yes.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["occupational_detriment_ignorance", "boss_retaliation_immunity_myth"]
    }


def archetype_44_statutory_compliance_precca_and_companies_act(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    manager = ctx["manager"]
    biz = ctx["business"]
    bribe_amt = rng.choice([120000, 150000, 200000])

    question_text = (
        f"{manager}, a senior manager at {biz}, discovers that a colleague corruptly accepted a {format_rand(bribe_amt)} "
        f"bribe from a supplier. Section 34 of the Prevention and Combating of Corrupt Activities Act (PRECCA) applies.\n\n"
        f"What is {manager}'s mandatory statutory legal obligation under Section 34 of PRECCA?"
    )
    correct = (
        "Any person in a position of authority who knows or ought reasonably to know of corruption involving "
        f"**R100 000 or more** has a **mandatory statutory duty to report** the offence to the police (DPCI/Hawks); failure to report is itself a criminal offence."
    )
    distractors = [
        "Keep the corrupt bribery information strictly secret inside the company to protect its commercial brand reputation.",
        "Demand a 10% confidential finder's fee from the supplier in exchange for overlooking the irregular tender award.",
        "Section 34 of PRECCA applies exclusively to national government cabinet ministers, not to private commercial business managers."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "44_statutory_compliance_precca_and_companies_act",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_whistleblowing_escalation_svg(seed, 3),
        "table": {
            "columns": ["Legislation", "Section / Threshold", "Legal Obligation", "Penalty for Failure to Report"],
            "rows": [
                ["PRECCA (Act 12 of 2004)", f"Section 34 (Threshold >= R100 000)", "Mandatory reporting to DPCI / Police", "Criminal conviction, fine, or imprisonment up to 10 years"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies mandatory duty to report corruption >= R100 000 to police/Hawks", "marks": 1},
            {"criterion": "States that failure by a manager to report corruption is itself a criminal offence", "marks": 1}
        ],
        "hints": [
            "In South Africa, if a manager knows about a bribe over R100 000, MUST they report it to the police?",
            "Yes, under Section 34 of PRECCA it is a criminal offence NOT to report it.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["precca_section_34_threshold_myth", "bribe_reporting_optional_error"]
    }


def archetype_45_tax_avoidance_vs_illegal_tax_evasion_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"The financial advisor of {biz} explains the critical legal and ethical boundary between **Tax Avoidance** "
        f"and **Tax Evasion** in South African business practice.\n\n"
        f"Which statement correctly contrasts legal **Tax Avoidance** with criminal **Tax Evasion**?"
    )
    correct = (
        "**Tax Avoidance** is lawfully structuring business affairs within the letter of the law to minimize tax (e.g. claiming legitimate capital allowances); "
        "**Tax Evasion** is illegal criminal fraud involving deliberate deceit, hiding income, or falsifying deductions to evade tax owed."
    )
    distractors = [
        "**Tax Avoidance** is illegal criminal fraud punishable by 20 years in prison; **Tax Evasion** is fully encouraged by SARS.",
        "Both **Tax Avoidance** and **Tax Evasion** are identical criminal offences under the South African Constitution and Tax Act.",
        "**Tax Evasion** applies exclusively to Value-Added Tax, while **Tax Avoidance** applies exclusively to municipal property rates."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "45_tax_avoidance_vs_illegal_tax_evasion_distinction",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Professionalism"),
        "table": {
            "columns": ["Tax Practice", "Legality", "Methodology", "Consequences"],
            "rows": [
                ["Tax Avoidance", "Legal (within law)", "Using statutory deductions, allowances, and incentives", "Lawful tax efficiency; permitted"],
                ["Tax Evasion", "Illegal (criminal)", "Falsifying records, cash skimming, fake invoices", "Criminal record, 200% penalties, prison"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines Tax Avoidance as lawful minimization within the framework of legislation", "marks": 1},
            {"criterion": "Defines Tax Evasion as illegal criminal deceit, concealment, and falsification", "marks": 1}
        ],
        "hints": [
            "Which one is legal: claiming allowances the tax law gives you? Tax Avoidance.",
            "Which one is a crime: hiding cash or lying on tax forms? Tax Evasion.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["tax_avoidance_evasion_synonym_myth", "evasion_as_cleverness_fallacy"]
    }


def archetype_46_environmental_liability_and_industrial_pollution_ethics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    town = ctx["town"]
    biz = ctx["business"]

    question_text = (
        f"{biz} operates a manufacturing plant in {town}. A toxic chemical spill occurs, contaminating the municipal "
        f"water supply. Management considers concealing the incident rather than incurring substantial remediation costs.\n\n"
        f"Under South African environmental law and the 'Polluter Pays' principle, what is the enterprise's ethical and legal duty?"
    )
    correct = (
        "Immediately report the spill to environmental authorities, warn affected communities, take urgent measures "
        "to contain the pollution, and bear the full financial cost of environmental remediation and clean-up."
    )
    distractors = [
        "Conceal the incident and blame local residents for contaminating their own drinking water.",
        "Wait five years until municipal authorities discover the source of the chemical contamination.",
        "Pay a private bribe to the local town clerk to classify the toxic chemical as healthy mineral water."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "46_environmental_liability_and_industrial_pollution_ethics",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_triple_bottom_line_svg(seed, "Planet"),
        "table": {
            "columns": ["Environmental Standard", "Legal Framework in RSA", "Ethical Obligation"],
            "rows": [
                ["Polluter Pays Principle", "National Environmental Management Act (NEMA)", "Responsible entity pays full rehabilitation costs"],
                ["Duty of Care", "Section 28 of NEMA", "Duty to prevent, cease, and remediate environmental harm"]
            ]
        },
        "marking_schema": [
            {"criterion": "States duty to report immediately, warn communities, and contain pollution", "marks": 1},
            {"criterion": "Applies the 'Polluter Pays' principle under NEMA requiring full remediation funding", "marks": 1}
        ],
        "hints": [
            "What does the 'Polluter Pays' principle mean?",
            "Whoever causes environmental damage must pay for cleaning it up.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["polluter_pays_ignorance", "environmental_concealment_fallacy"]
    }


def archetype_47_case_study_manager_pressured_to_conceal_cash_from_sars(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    owner = ctx["owner"]
    manager = ctx["manager"]
    biz = ctx["business"]
    cash_val = rng.choice([35000, 48000, 60000])

    question_text = (
        f"**Case Study:** {owner}, the sole proprietor of {biz}, hands {manager} an unrecorded cash takings bag "
        f"containing {format_rand(cash_val)} and states: 'Do not enter this in the CRJ or deposit it into the bank. "
        f"I need it tax-free for my holiday. If you value your job as manager, you will keep quiet.'\n\n"
        f"Applying the Ethical Dilemma Resolution Framework, what is {manager}'s professionally ethical response?"
    )
    correct = (
        "Politely and firmly refuse to participate in tax evasion, explain the severe criminal risks to the owner, "
        "insist on recording the cash legitimately (or as owner Drawings if taken), and document the incident to protect personal integrity."
    )
    distractors = [
        "Comply immediately with the owner's instruction, omit the cash from the CRJ, and take a 10% cash cut as personal hush money.",
        "Burn or shred the business accounting source documents to prevent SARS auditors from proving the cash takings were missing.",
        "Resign from the position silently without raising the compliance issue and advise the owner to conceal even more cash next week."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "47_case_study_manager_pressured_to_conceal_cash_from_sars",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethical_dilemma_resolution_svg(seed, 3),
        "table": {
            "columns": ["Resolution Step", "Practical Action in Case Study"],
            "rows": [
                ["1. Fact Gathering", f"Unrecorded cash of {format_rand(cash_val)} demanded for personal use without records"],
                ["2. Ethical Principles", "Integrity, Objectivity, Tax Administration Act compliance"],
                ["3. Evaluation", "Complying leads to criminal conspiracy; refusing upholds professional standards"],
                ["4. Action", "Firm refusal, proper recording in CRJ/Drawings, documentation of exchange"]
            ]
        },
        "marking_schema": [
            {"criterion": "Refuses to participate in unlawful tax evasion and explains criminal risks", "marks": 1},
            {"criterion": "Insists on proper accounting recording (CRJ/Drawings) and preserves audit documentation", "marks": 1}
        ],
        "hints": [
            "Can an employee agree to commit tax fraud just because the boss orders them to?",
            "No, an employee must refuse criminal acts and uphold integrity.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["fear_justifies_crime_fallacy", "case_study_passivity_myth"]
    }


def archetype_48_case_study_purchasing_officer_receiving_luxury_supplier_trips(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    employee = ctx["employee"]
    supplier = ctx["supplier"]
    biz = ctx["business"]

    question_text = (
        f"**Case Study:** The internal auditor at {biz} discovers that purchasing officer {employee} has been receiving "
        f"free luxury flights and five-star hotel stays from {supplier}. In exchange, {employee} has systematically "
        f"rejected lower-priced quotes from competing suppliers without valid technical reasons.\n\n"
        f"What are the direct financial and governance harms suffered by {biz} as a result of this corrupt arrangement?"
    )
    correct = (
        "The business suffers inflated procurement costs, lower profit margins, potential poor product quality, "
        "reputational damage, and compromised internal controls through commercial bribery."
    )
    distractors = [
        "The business benefits because employees travel in luxury at zero expense to the firm.",
        "There is no financial harm because all supplier prices are identical under South African law.",
        "The only harm is that the internal auditor did not receive a free flight."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "48_case_study_purchasing_officer_receiving_luxury_supplier_trips",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Objectivity"),
        "table": {
            "columns": ["Corrupt Activity", "Perpetrator Gain", "Direct Commercial Harm to Business"],
            "rows": [
                ["Procurement Bribery", "Luxury travel & hospitality", "Inflated purchase prices, compromised product quality, lost competitive edge"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies inflated procurement costs, reduced profit margins, and quality risks", "marks": 1},
            {"criterion": "Highlights governance harm, reputational damage, and breakdown of internal controls", "marks": 1}
        ],
        "hints": [
            "When a buyer takes bribes to pick an expensive supplier, what happens to the company's costs?",
            "Costs go up, profits go down, and product quality is compromised.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["bribery_victimless_myth", "hospitality_perk_confusion"]
    }


def archetype_49_case_study_warehouse_supervisor_colluding_with_drivers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]
    stolen_val = rng.choice([70000, 95000, 120000])

    question_text = (
        f"**Case Study:** At {biz}, a warehouse supervisor colludes with external delivery drivers to sign delivery notes "
        f"for 100 boxes of inventory while only 70 boxes are actually unloaded. Over six months, inventory worth "
        f"{format_rand(stolen_val)} is diverted and sold on the black market.\n\n"
        f"Which internal control procedure would immediately detect and stop this fraudulent collusion?"
    )
    correct = (
        "Independent physical inspection and recounting of delivered goods by an independent receiving clerk (segregated from "
        "the warehouse supervisor) before signing the Goods Received Note (GRN) and matching against purchase orders."
    )
    distractors = [
        "Eliminating all delivery notes and allowing drivers to unload whatever they wish without counting.",
        "Increasing the selling price of remaining stock by 30% to compensate for the theft.",
        "Asking the delivery drivers to grade their own honesty on a scale of 1 to 10."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "49_case_study_warehouse_supervisor_colluding_with_drivers",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethical_dilemma_resolution_svg(seed, 4),
        "table": {
            "columns": ["Collusion Scheme", "Vulnerability", "Remedial Internal Control"],
            "rows": [
                [f"Delivery note forgery ({format_rand(stolen_val)})", "Supervisor had sole authority to receive and verify", "Segregation of duties: independent receiving clerk blind count & GRN matching"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies independent recounting and inspection of deliveries by separate clerk", "marks": 1},
            {"criterion": "Emphasizes segregation of duties between custody and verification", "marks": 1}
        ],
        "hints": [
            "If the supervisor is stealing with the driver, who should count the goods coming off the truck?",
            "An independent receiving clerk who has nothing to do with the supervisor (segregation of duties).",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["single_person_custody_myth", "receiving_control_neglect"]
    }


def archetype_50_comprehensive_multi_stakeholder_ethical_dilemma_matrix(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"**Comprehensive Synthesis:** {biz} faces severe financial distress. Management considers three unethical "
        f"shortcuts: underpaying casual wages below the statutory minimum, dumping chemical wastewater illegally, "
        f"and concealing cash sales from SARS to artificially survive.\n\n"
        f"Analyzing the systemic impact across stakeholders, why does unethical conduct inevitably destroy long-term business viability?"
    )
    correct = (
        "Unethical conduct creates catastrophic legal liabilities (SARS penalties, NEMA environmental fines, CCMA labour awards), "
        "destroys commercial credit and banking trust, destroys brand reputation, and leads to criminal prosecution and commercial liquidation."
    )
    distractors = [
        "Unethical conduct is the most reliable strategy to build long-term multi-generational wealth in South Africa.",
        "Unethical shortcuts are harmless as long as the bookkeeper uses double-entry accounting.",
        "The only consequence is that the business owner has to work 30 minutes longer each day."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "50_comprehensive_multi_stakeholder_ethical_dilemma_matrix",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_triple_bottom_line_svg(seed, "Profit"),
        "table": {
            "columns": ["Stakeholder", "Short-Term Unethical Shortcut", "Long-Term Catastrophic Consequence"],
            "rows": [
                ["Employees", "Sub-minimum wages, zero safety gear", "CCMA claims, low morale, strikes, high staff turnover"],
                ["Environment / Community", "Illegal toxic waste dumping", "Hefty NEMA criminal fines, cleanup costs, loss of license"],
                ["Government / SARS", "Cash skimming, tax evasion", "200% penalties, asset seizures, criminal imprisonment"],
                ["Financial Institutions", "Inflated balance sheet valuations", "Loan recalls, frozen credit lines, forced bankruptcy"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies multi-stakeholder devastation: legal liabilities, penalties, and trust collapse", "marks": 1},
            {"criterion": "Explains inevitable commercial destruction through loss of reputation and liquidation", "marks": 1}
        ],
        "hints": [
            "Does cheating employees, the environment, and the tax man work in the long run?",
            "No, it leads to fines, lawsuits, loss of trust, and business closure.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["unethical_shortcuts_profitable_myth", "systemic_collapse_ignorance"]
    }

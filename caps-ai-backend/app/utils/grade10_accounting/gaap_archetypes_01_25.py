"""
Subskill Archetypes 01 to 25 for Grade 10 Accounting:
Topic: 'Accounting principles' (Term 1, Topic 3).

Covers:
  - 01–08: Accounting Policy & Regulatory Framework (Definition, Publicising in Notes, GAAP Standardization,
           Accounting Standards Board, IFRS / IFRS for SMEs, SAICA, Rules vs Principles, Inconsistency Penalties)
  - 09–16: Historical Cost Principle (Original Invoice Cost, Land & Buildings Non-Revaluation, Freight & Installation
           Capitalisation, Vehicles/Equipment Gross Cost, Stock at Cost, Loan Inflation Detection, Trade Discount, Carrying Value)
  - 17–25: Prudence (Conservatism) Principle & Materiality Intro (Definition, Stock Lower of Cost or NRV, Provision for
           Bad Debts, Writing Off Insolvent Debtors, Depreciation Allocation, Contingent Liabilities, Unearned Profit Diagnostic,
           Conservative vs Optimistic Balance Sheet Impact, Materiality Definition)
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.grade10_accounting.gaap_common import (
    build_business_entity_firewall_svg,
    build_gaap_framework_svg,
    build_historical_cost_timeline_svg,
    build_sole_trader_context,
    format_rand,
)


def archetype_01_accounting_policy_definition_and_consistency(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]
    town = ctx["town"]

    question_text = (
        f"{owner}, the sole proprietor of {biz} in {town}, observes that the business enters into repetitive "
        f"transactions each month, including calculating vehicle depreciation and valuing inventory.\n\n"
        f"Which statement correctly defines an **Accounting Policy** and explains why it is essential for {biz}?"
    )
    correct = (
        "An accounting policy is a predetermined set of decisions and rules governing how a business manages and records "
        "repetitive transactions to ensure consistent, comparable results across successive financial periods."
    )
    distractors = [
        "An accounting policy is an informal verbal recommendation given by suppliers that changes every time a purchase is made.",
        "An accounting policy is a government law prohibiting sole proprietors from making any profit during their first trading year.",
        "An accounting policy is a commercial banking contract allowing the owner to borrow unlimited funds without collateral."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "01_accounting_policy_definition_and_consistency",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Historical Cost"),
        "table": {
            "columns": ["Component", "Operational Role", "Primary Objective"],
            "rows": [
                ["Repetitive Transactions", "Purchases, sales, depreciation", "Requires systematic rules"],
                ["Accounting Policy", "Predetermined guidelines", "Ensures consistent measurement"],
                ["Financial Reporting", "Annual financial statements", "Facilitates reliable comparison"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines accounting policy as predetermined decisions/rules for repetitive transactions", "marks": 1},
            {"criterion": "Explains necessity of consistent application across periods for comparability", "marks": 1}
        ],
        "hints": [
            "What happens if a business acts differently every time the same transaction occurs?",
            "Accounting policy provides consistent rules for repetitive events.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["accounting_policy_ad_hoc_myth", "policy_vs_rule_confusion"]
    }


def archetype_02_publicising_accounting_policy_notes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    asset = rng.choice(["Vehicles (diminishing balance)", "Equipment (cost price method)", "Trading Stock (FIFO cost)"])

    question_text = (
        f"In compiling the annual Financial Statements for {biz}, the bookkeeper must disclose key operational choices "
        f"such as the depreciation method applied to {asset}.\n\n"
        f"Why is it mandatory for a business to **publicise** its accounting policies in the notes to the Financial Statements?"
    )
    correct = (
        "Because accounting policies represent specific management choices among acceptable alternatives, disclosing them in the "
        "notes informs financial statement users (lenders, SARS, investors) of the exact measurement basis applied, enabling meaningful comparison."
    )
    distractors = [
        "It is required solely to advertise the business's retail product prices and seasonal discounts in local newspapers.",
        "It is done to conceal trading losses from the South African Revenue Service (SARS) and avoid provisional tax assessments.",
        "It replaces the need to prepare an annual Balance Sheet or an Income Statement by summarizing all ledger balances in text."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "02_publicising_accounting_policy_notes",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Historical Cost"),
        "marking_schema": [
            {"criterion": "Explains accounting policies represent choices among acceptable alternatives", "marks": 1},
            {"criterion": "States disclosure in notes enables lenders, SARS, and owners to understand the measurement basis", "marks": 1}
        ],
        "hints": [
            "If two businesses calculate depreciation differently, how can an outside lender compare them?",
            "Notes to the financial statements explain the specific methods used.",
            "Review why publicising choices enables fair comparison."
        ],
        "misconception_tags": ["notes_are_optional_myth", "disclosure_purpose_error"]
    }


def archetype_03_gaap_definition_and_need_for_standardisation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)

    question_text = (
        f"Imagine a situation where every commercial enterprise developed its own unique grammar and vocabulary for reporting "
        f"income and assets.\n\n"
        f"What is **Generally Accepted Accounting Practice (GAAP)**, and why was this standardized framework established?"
    )
    correct = (
        "GAAP is a recognized framework of standardized principles, conventions, and rules for measuring and presenting "
        "financial events; it was established to eliminate communication chaos and provide a common language across the economic world."
    )
    distractors = [
        "GAAP is a computer software package that automatically transfers money into the owner's bank account.",
        "GAAP is a private agreement between two competing retailers to fix identical selling prices.",
        "GAAP is a municipal tax levied exclusively on businesses operating in urban centers."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "03_gaap_definition_and_need_for_standardisation",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Historical Cost"),
        "marking_schema": [
            {"criterion": "Defines GAAP as a framework of standardized principles, conventions, and rules", "marks": 1},
            {"criterion": "Explains standardisation eliminates chaos and enables universal business communication", "marks": 1}
        ],
        "hints": [
            "Think of GAAP like grammar rules for language.",
            "Without common rules, financial statements from different businesses could not be trusted or compared.",
            "Identify the option describing a standardized framework eliminating chaos."
        ],
        "misconception_tags": ["gaap_is_software_myth", "gaap_tax_confusion"]
    }


def archetype_04_accounting_standards_board_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"In South Africa, standard-setting authorities shape how financial information is prepared and presented.\n\n"
        f"What primary role does the **Accounting Standards Board (ASB)** fulfill in the ongoing development of accounting practice?"
    )
    correct = (
        "The Accounting Standards Board sets official accounting standards for financial reporting, aiming to limit the variety "
        "of available practices, eliminate unacceptable alternatives, and promote uniform application without imposing rigid inflexibility."
    )
    distractors = [
        "The Accounting Standards Board prints physical South African banknotes and mints coins.",
        "The Accounting Standards Board directly manages the daily cash register of all private sole traders.",
        "The Accounting Standards Board determines retail shelf prices for bread and milk across South Africa."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "04_accounting_standards_board_role",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Historical Cost"),
        "marking_schema": [
            {"criterion": "Identifies role in setting accounting standards to eliminate unacceptable alternatives", "marks": 1},
            {"criterion": "Explains promotion of general consistency without rigid uniformity", "marks": 1}
        ],
        "hints": [
            "Who determines which accounting practices are acceptable in South Africa?",
            "The ASB establishes standards to eliminate unacceptable accounting practices.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["asb_central_bank_confusion", "asb_price_fixing_myth"]
    }


def archetype_05_ifrs_and_ifrs_for_smes_transition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"Following democratic transition in 1994, South Africa integrated into global capital markets and harmonized its "
        f"financial standards with **International Financial Reporting Standards (IFRS)**.\n\n"
        f"Why is alignment with international standards (IFRS and IFRS for SMEs) beneficial for South African commerce?"
    )
    correct = (
        "It provides global comparability and credibility for South African financial reports, allowing foreign investors and "
        "international institutions to interpret local financial statements reliably while facilitating cross-border investment."
    )
    distractors = [
        "It completely exempts compliant South African businesses from paying corporate income tax or Value-Added Tax.",
        "It mandates that all domestic retail and wholesale sales inside South Africa must be invoiced in foreign currency.",
        "It abolishes the need for bookkeepers to keep original source documents, bank statements, or supplier receipts."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "05_ifrs_and_ifrs_for_smes_transition",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Historical Cost"),
        "marking_schema": [
            {"criterion": "Explains global comparability and transparency for foreign investors", "marks": 1},
            {"criterion": "Relates international alignment to cross-border capital access", "marks": 1}
        ],
        "hints": [
            "Why would an international investor in London or Tokyo want South African financial statements to follow IFRS?",
            "Global standards allow direct comparison across countries.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["ifrs_tax_exemption_myth", "ifrs_currency_confusion"]
    }


def archetype_06_saica_professional_body_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"The **South African Institute of Chartered Accountants (SAICA)** is the pre-eminent professional accountancy body in South Africa.\n\n"
        f"Which statement correctly identifies the core mission and statutory responsibility of SAICA?"
    )
    correct = (
        "SAICA is the professional body responsible for regulating, training, and developing the accounting profession in South Africa, "
        "issuing technical reporting guidance and enforcing strict ethical conduct among Chartered Accountants [CA(SA)]."
    )
    distractors = [
        "SAICA operates as a retail commercial bank providing unsecured personal loans and vehicle finance to consumers.",
        "SAICA is a specialized judicial criminal court that prosecutes municipal traffic and licensing violations.",
        "SAICA is a commercial advertising agency that markets retail consumer electronics and household appliances."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "06_saica_professional_body_role",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Historical Cost"),
        "marking_schema": [
            {"criterion": "Identifies SAICA as professional body for Chartered Accountants", "marks": 1},
            {"criterion": "Mentions training, professional ethics, and accounting standards leadership", "marks": 1}
        ],
        "hints": [
            "What professional body trains and develops Chartered Accountants in South Africa?",
            "SAICA governs the accountancy profession and upholds ethical standards.",
            "Look for the description of training, regulation, and ethical oversight."
        ],
        "misconception_tags": ["saica_bank_confusion", "saica_government_court_myth"]
    }


def archetype_07_rules_based_vs_principles_based_framework(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"Accounting regulatory frameworks generally adopt either a **principles-based** approach or a **rules-based** approach.\n\n"
        f"How does a **principles-based** framework (such as GAAP / IFRS) guide the accountant compared to a rigid rules-based system?"
    )
    correct = (
        "A principles-based framework establishes overarching conceptual objectives and ethical guidelines that require professional judgment "
        "to reflect the true economic substance of a transaction, rather than following a mechanical checklist of rigid rules."
    )
    distractors = [
        "A principles-based framework provides mathematical formulas that eliminate all need for human thought or ethical judgment.",
        "A principles-based framework allows the accountant to forge financial records whenever the business owes money.",
        "A principles-based framework requires every business in the country to charge identical prices for their products."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "07_rules_based_vs_principles_based_framework",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Historical Cost"),
        "marking_schema": [
            {"criterion": "Contrasts overarching conceptual principles with rigid mechanical rules", "marks": 1},
            {"criterion": "Emphasizes professional judgment and substance over form", "marks": 1}
        ],
        "hints": [
            "Does GAAP give a strict rule for every single scenario, or broader principles that guide judgment?",
            "Principles require understanding the economic substance of the event.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["mechanical_checklist_fallacy", "substance_over_form_ignorance"]
    }


def archetype_08_consequences_of_inconsistent_accounting_policies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"Suppose the accountant of {biz} alters the inventory valuation method from FIFO to Weighted Average in Year 1, "
        f"and then to market selling price in Year 2, without disclosing or justifying the changes in the notes.\n\n"
        f"What is the serious consequence of adopting **inconsistent accounting policies** across financial years?"
    )
    correct = (
        "Financial statements lose their comparability over time; profit figures become distorted and misleading, making it impossible "
        "for external lenders, tax authorities (SARS), or the owner to evaluate true operational performance reliably."
    )
    distractors = [
        "The business is automatically awarded an investment bonus by the Johannesburg Stock Exchange.",
        "The South African Police Service immediately shuts down the business and sells all merchandise at half price.",
        "The business's vehicles will physically cease to operate on public roads."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "08_consequences_of_inconsistent_accounting_policies",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Historical Cost"),
        "marking_schema": [
            {"criterion": "Identifies loss of financial statement comparability across periods", "marks": 1},
            {"criterion": "Explains distortion of reported profit and misleading impression to lenders and SARS", "marks": 1}
        ],
        "hints": [
            "If you change measurement methods every year, can you compare Year 1 profit to Year 2 profit?",
            "Inconsistency destroys the ability to evaluate real financial progress.",
            "Identify the option describing lost comparability and distorted profit."
        ],
        "misconception_tags": ["inconsistency_harmless_myth", "arbitrary_method_switching_error"]
    }


def archetype_09_historical_cost_rule_original_purchase_price(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    asset_name = rng.choice(["Delivery Van", "Office Equipment", "Computer System", "Heavy Duty Machinery"])
    inv_cost = rng.choice([80000, 120000, 150000, 240000, 350000])

    question_text = (
        f"{biz} acquired a {asset_name} for {format_rand(inv_cost)} (as stated on the supplier's official tax invoice). "
        f"Shortly after delivery, an independent valuator claims that due to market shortages, the asset could easily be sold for {format_rand(inv_cost * 1.3)}.\n\n"
        f"According to the **Historical Cost Principle**, at what value must this asset be recorded in the General Ledger and Balance Sheet?"
    )
    correct = (
        f"At {format_rand(inv_cost)} (original cost price). Under historical cost, assets are recorded at their actual acquisition price "
        f"supported by verifiable documentary proof, rather than subjective, fluctuating market estimates."
    )
    distractors = [
        f"At {format_rand(inv_cost * 1.3)} (market valuation), because financial statements must always reflect maximum possible cash sales.",
        f"At {format_rand(inv_cost * 0.5)}, because all assets must immediately be discounted by 50% for tax purposes.",
        f"At R0, because fixed assets are not considered real property until they are fully paid off."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "09_historical_cost_rule_original_purchase_price",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_historical_cost_timeline_svg(seed, inv_cost, int(inv_cost * 1.3)),
        "table": {
            "columns": ["Valuation Basis", "Amount", "GAAP Compliance Status"],
            "rows": [
                ["Invoice Acquisition Cost", format_rand(inv_cost), "Compliant (Historical Cost)"],
                ["Market Replacement Estimate", format_rand(inv_cost * 1.3), "Non-compliant (Subjective)"],
                ["Forced Liquidation Estimate", format_rand(inv_cost * 0.7), "Non-compliant (Not in liquidation)"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies correct historical cost: {format_rand(inv_cost)}", "marks": 1},
            {"criterion": "Explains historical cost is grounded in verifiable invoice evidence", "marks": 1}
        ],
        "hints": [
            "What did the business actually pay for the asset on the tax invoice?",
            "Historical cost means the actual purchase price paid, not estimated market value.",
            f"The asset must be recorded at {format_rand(inv_cost)}."
        ],
        "misconception_tags": ["market_value_on_balance_sheet_myth", "historical_cost_misunderstanding"]
    }


def archetype_10_land_and_buildings_revaluation_restriction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    owner = ctx["owner"]
    orig_cost = rng.choice([400000, 500000, 600000, 750000, 900000])
    current_val = int(orig_cost * 1.5)

    question_text = (
        f"Three years ago, {biz} bought Land and Buildings for {format_rand(orig_cost)}. A certified estate agent now estimates "
        f"the current market value at {format_rand(current_val)}. {owner} instructs the bookkeeper to enter {format_rand(current_val)} "
        f"on the Balance Sheet so the business appears more affluent.\n\n"
        f"Which GAAP principle does this instruction violate, and how must Land and Buildings be presented?"
    )
    correct = (
        f"Violates the **Historical Cost Principle**. Land and Buildings must remain recorded at the original purchase price of "
        f"{format_rand(orig_cost)} because market estimates fluctuate and do not represent verified historical transactions."
    )
    distractors = [
        f"Violates the Business Entity Rule. The property should be recorded at {format_rand(current_val)} in the owner's personal estate only.",
        f"Violates the Matching Principle. The property must be depreciated to R0 within 12 months.",
        f"Complies with GAAP perfectly. Owners are required to write up property values whenever municipal rates increase."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "10_land_and_buildings_revaluation_restriction",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_historical_cost_timeline_svg(seed, orig_cost, current_val),
        "marking_schema": [
            {"criterion": "Identifies violation of the Historical Cost principle", "marks": 1},
            {"criterion": f"States Land & Buildings must remain at original cost of {format_rand(orig_cost)}", "marks": 1}
        ],
        "hints": [
            "Can a sole trader simply write up property value on the balance sheet because prices rose?",
            "Under the Historical Cost principle, Land and Buildings remain at original cost price.",
            f"The correct value is the original cost of {format_rand(orig_cost)}."
        ],
        "misconception_tags": ["property_appreciation_writeup_error", "historical_cost_property_myth"]
    }


def archetype_11_capital_cost_elements_freight_and_installation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    base_price = rng.choice([60000, 80000, 100000, 120000])
    delivery_fee = rng.choice([2500, 3500, 4000, 5000])
    install_fee = rng.choice([3000, 4500, 5500, 6000])
    total_cost = base_price + delivery_fee + install_fee

    question_text = (
        f"{biz} purchased industrial equipment. The financial breakdown includes:\n"
        f"• Supplier purchase price: {format_rand(base_price)}\n"
        f"• Delivery & freight charges to business premises: {format_rand(delivery_fee)}\n"
        f"• Professional installation and calibration fee: {format_rand(install_fee)}\n\n"
        f"According to GAAP cost determination rules, what is the total **Historical Cost** of the Equipment to be capitalized?"
    )
    correct = (
        f"{format_rand(total_cost)}. All necessary costs incurred to bring an asset to its intended location and operational condition "
        f"(including delivery and installation) must be capitalized as part of the asset's historical cost."
    )
    distractors = [
        f"{format_rand(base_price)}. Delivery and installation must always be expensed immediately as ordinary operating expenses.",
        f"{format_rand(base_price + delivery_fee)}. Installation fees cannot be part of an asset under South African law.",
        f"{format_rand(delivery_fee + install_fee)}. Only the service fees are recorded; the machine itself is omitted."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "11_capital_cost_elements_freight_and_installation",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_historical_cost_timeline_svg(seed, total_cost, int(total_cost * 1.25)),
        "table": {
            "columns": ["Cost Component", "Amount", "Capitalised to Asset?"],
            "rows": [
                ["Invoice Purchase Price", format_rand(base_price), "Yes (Base Cost)"],
                ["Delivery / Freight Fee", format_rand(delivery_fee), "Yes (Brought to location)"],
                ["Installation & Calibration", format_rand(install_fee), "Yes (Ready for use)"],
                ["Total Historical Cost", format_rand(total_cost), "Capital Asset Total"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates total historical cost correctly: {format_rand(total_cost)}", "marks": 1},
            {"criterion": "Explains that all costs to bring asset to operating condition are capitalised", "marks": 1}
        ],
        "hints": [
            "Are delivery and installation required to make the machine ready for work?",
            "All expenditure to bring an asset to working condition is added to its historical cost.",
            f"Add {format_rand(base_price)} + {format_rand(delivery_fee)} + {format_rand(install_fee)} = {format_rand(total_cost)}."
        ],
        "misconception_tags": ["installation_expensed_error", "capital_vs_operating_confusion"]
    }


def archetype_12_vehicles_and_equipment_gross_cost_disclosure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    cost = rng.choice([200000, 250000, 300000, 400000])
    acc_depr = int(cost * rng.choice([0.2, 0.3, 0.4]))
    carrying_val = cost - acc_depr

    question_text = (
        f"In the Fixed Asset Note to the Balance Sheet of {biz}, Vehicles are reported showing:\n"
        f"• Cost Price: {format_rand(cost)}\n"
        f"• Accumulated Depreciation: ({format_rand(acc_depr)})\n"
        f"• Carrying Value (Book Value): {format_rand(carrying_val)}\n\n"
        f"Why does GAAP require the **gross cost price** ({format_rand(cost)}) to be disclosed separately alongside accumulated depreciation?"
    )
    correct = (
        "Preserves the historical cost benchmark so users can see the original capital investment committed by the business, while "
        "accumulated depreciation reveals the proportion of the asset's economic lifespan already consumed."
    )
    distractors = [
        "To allow the owner to reclaim the full cost price in cash from the commercial bank every month.",
        "To confuse tax inspectors so the business pays less Value Added Tax (VAT).",
        "Because carrying value is an illegal concept that cannot be published alone under company law."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "12_vehicles_and_equipment_gross_cost_disclosure",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_historical_cost_timeline_svg(seed, cost, cost + 50000),
        "marking_schema": [
            {"criterion": "Explains gross cost maintains historical cost transparency", "marks": 1},
            {"criterion": "Notes accumulated depreciation discloses asset wear and remaining lifespan", "marks": 1}
        ],
        "hints": [
            "Why not just write one net number on the balance sheet?",
            "Showing cost price and accumulated depreciation tells readers how old and worn the vehicles are.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["net_value_only_myth", "fixed_asset_note_confusion"]
    }


def archetype_13_trading_stock_valuation_at_cost_price(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    cost_price = rng.choice([40000, 60000, 75000, 90000])
    selling_price = int(cost_price * 1.5)

    question_text = (
        f"At financial year-end, {biz} counts unsold inventory on hand. The goods were purchased for {format_rand(cost_price)} "
        f"and have a marked retail selling price of {format_rand(selling_price)}.\n\n"
        f"At what amount should Trading Stock be recorded on the Balance Sheet, and why?"
    )
    correct = (
        f"At {format_rand(cost_price)} (cost price). According to the Historical Cost and Prudence principles, inventory is recorded at cost "
        f"until actually sold; recording at selling price ({format_rand(selling_price)}) would prematurely anticipate an unrealized profit of {format_rand(selling_price - cost_price)}."
    )
    distractors = [
        f"At {format_rand(selling_price)} (selling price), because inventory will definitely be bought by customers tomorrow.",
        f"At {format_rand(selling_price + cost_price)}, adding both cost and retail prices together to maximize owner's equity.",
        f"At R0, because unsold stock is regarded as a total loss until customers pay cash."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "13_trading_stock_valuation_at_cost_price",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_historical_cost_timeline_svg(seed, cost_price, selling_price),
        "marking_schema": [
            {"criterion": f"Valuates Trading Stock at cost price: {format_rand(cost_price)}", "marks": 1},
            {"criterion": "Explains recording at selling price anticipates unrealized profit violating GAAP", "marks": 1}
        ],
        "hints": [
            "Has the stock been sold yet?",
            "No, it is still on the shelves! You cannot take profit on unsold goods.",
            f"It must be recorded at cost price: {format_rand(cost_price)}."
        ],
        "misconception_tags": ["stock_at_selling_price_error", "unrealized_profit_anticipation"]
    }


def archetype_14_historical_cost_scenario_diagnostic_loan_inflation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]
    cost = rng.choice([300000, 450000, 600000])
    inflated = int(cost * 1.6)

    question_text = (
        f"{owner} wants to apply for a business loan from a commercial bank for {biz}. To present a stronger financial position, "
        f"{owner} writes up the Equipment account from its original invoice cost of {format_rand(cost)} to {format_rand(inflated)}.\n\n"
        f"Identify the GAAP principle violated, and explain why the bank's credit risk analysts will reject this balance sheet asset valuation."
    )
    correct = (
        f"Violates the **Historical Cost Principle**. The bank will reject the figure because {format_rand(inflated)} is an arbitrary, "
        f"unsubstantiated estimate lacking documentary transaction proof; assets must be reported at objective verifiable cost ({format_rand(cost)})."
    )
    distractors = [
        "Violates the Materiality Principle. The bank rejects it because equipment is too trivial to show on any balance sheet.",
        "Violates the Matching Principle. The bank rejects it because loans must only be requested in January.",
        "Complies with GAAP. Banks encourage borrowers to write up their equipment to current showroom prices."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "14_historical_cost_scenario_diagnostic_loan_inflation",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_historical_cost_timeline_svg(seed, cost, inflated),
        "marking_schema": [
            {"criterion": "Identifies violation of Historical Cost principle", "marks": 1},
            {"criterion": "Explains bank requires objective verifiable proof rather than subjective inflation", "marks": 1}
        ],
        "hints": [
            "Why can't an owner just invent higher asset values to get a loan?",
            "Assets must be supported by real invoices under historical cost.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["asset_inflation_justification_myth", "bank_verification_ignorance"]
    }


def archetype_15_trade_discount_vs_cash_discount_in_asset_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    list_price = rng.choice([50000, 80000, 100000])
    discount_pct = rng.choice([10, 15, 20])
    trade_disc = int(list_price * discount_pct / 100)
    net_cost = list_price - trade_disc

    question_text = (
        f"{biz} purchased machinery with a catalogue list price of {format_rand(list_price)}. The supplier granted a commercial "
        f"**trade discount** of {discount_pct}% ({format_rand(trade_disc)}) on the invoice.\n\n"
        f"According to historical cost conventions, at what value should the Machinery account be debited?"
    )
    correct = (
        f"At {format_rand(net_cost)} (the net invoice price paid after deducting the {format_rand(trade_disc)} trade discount)."
    )
    distractors = [
        f"At {format_rand(list_price)}, and the trade discount of {format_rand(trade_disc)} is credited as an operating income.",
        f"At {format_rand(trade_disc)}, recording only the discount amount as the asset.",
        f"At {format_rand(list_price + trade_disc)}, adding the discount back to the catalogue price."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "15_trade_discount_vs_cash_discount_in_asset_cost",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_historical_cost_timeline_svg(seed, net_cost, list_price),
        "marking_schema": [
            {"criterion": f"Determines net cost of {format_rand(net_cost)}", "marks": 1},
            {"criterion": "Explains trade discount is deducted immediately and never recorded in ledger accounts", "marks": 1}
        ],
        "hints": [
            "Does trade discount appear in ledger accounts? No!",
            "Trade discount reduces the purchase price directly on the invoice.",
            f"The net historical cost is {format_rand(list_price)} - {format_rand(trade_disc)} = {format_rand(net_cost)}."
        ],
        "misconception_tags": ["trade_discount_in_ledger_error", "catalogue_price_capitalisation"]
    }


def archetype_16_depreciation_and_carrying_value_relationship(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    cost = rng.choice([150000, 200000, 300000])
    acc_depr = int(cost * 0.25)
    carrying_val = cost - acc_depr

    question_text = (
        f"{biz} owns equipment with an original historical cost of {format_rand(cost)} and accumulated depreciation of {format_rand(acc_depr)}.\n\n"
        f"How does the concept of **Carrying Value** (Book Value = {format_rand(carrying_val)}) relate to the Historical Cost Principle?"
    )
    correct = (
        "Carrying value is NOT a market revaluation; it is the historical cost reduced by systematic depreciation to reflect the "
        "portion of the original cost that remains unexpired and available for future economic benefit."
    )
    distractors = [
        "Carrying value is the current price the owner could get if the equipment were pawned at a local pawn shop.",
        "Carrying value represents the cost of replacing the equipment with a brand-new upgraded model.",
        "Carrying value is an arbitrary figure made up by the bookkeeper to reduce income tax to zero."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "16_depreciation_and_carrying_value_relationship",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_historical_cost_timeline_svg(seed, cost, cost + 30000),
        "marking_schema": [
            {"criterion": "Defines carrying value as cost less accumulated depreciation", "marks": 1},
            {"criterion": "Clarifies carrying value is unexpired historical cost, not market value", "marks": 1}
        ],
        "hints": [
            "Does carrying value mean what you could sell the asset for today?",
            "No! Carrying value represents unexpired cost price.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["carrying_value_equals_market_value_myth", "depreciation_concept_error"]
    }


def archetype_17_prudence_rule_conservatism_under_uncertainty(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)

    question_text = (
        f"Accountants regularly face circumstances involving financial uncertainty regarding the future realization of assets or settlement of debts.\n\n"
        f"Which statement accurately states the core rule of the **Prudence (Conservatism) Principle**?"
    )
    correct = (
        "When faced with uncertainty, the accountant must be conservative: anticipate and provide for all possible future losses, "
        "but NEVER anticipate unrealized profits, choosing the valuation that has the least optimistic effect on owner's equity."
    )
    distractors = [
        "Always record the highest possible profit figure to keep investors and bank managers enthusiastic.",
        "Conceal all business debts from the financial statements until they are paid in full.",
        "Never record any expenses until the South African Revenue Service conducts a tax audit."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "17_prudence_rule_conservatism_under_uncertainty",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Prudence"),
        "marking_schema": [
            {"criterion": "States rule: anticipate losses, never anticipate unrealized profits", "marks": 1},
            {"criterion": "Explains choosing the value with least optimistic impact on equity", "marks": 1}
        ],
        "hints": [
            "What should an accountant do when uncertain: be optimistic or conservative?",
            "Prudence means being careful: anticipate potential losses, do not assume uncertain gains.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["prudence_profit_maximisation_myth", "conservatism_rule_reversal"]
    }


def archetype_18_trading_stock_lower_of_cost_or_net_realizable_value(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    cost = rng.choice([50000, 60000, 80000])
    nrv = int(cost * rng.choice([0.6, 0.7, 0.75]))
    loss = cost - nrv

    question_text = (
        f"At year-end, {biz} holds seasonal stock that originally cost {format_rand(cost)}. Due to water damage and changing fashion, "
        f"the realizable market recovery value (estimated selling price less selling costs) has dropped to {format_rand(nrv)}.\n\n"
        f"Applying the **Prudence Principle**, at what value should Trading Stock appear on the Balance Sheet, and what adjustment is required?"
    )
    correct = (
        f"At {format_rand(nrv)} (the lower of cost or net realizable value). The inventory is written down by {format_rand(loss)}, "
        f"recognizing an immediate trading loss in the current period to avoid overstating assets and profit."
    )
    distractors = [
        f"At {format_rand(cost)}, because the historical cost rule prohibits ever reducing the value of stock on hand.",
        f"At {format_rand(cost + nrv)}, adding both values together to compensate for the damaged goods.",
        f"At R0, because damaged inventory cannot legally be counted on a balance sheet."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "18_trading_stock_lower_of_cost_or_net_realizable_value",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Prudence"),
        "table": {
            "columns": ["Valuation Measure", "Amount", "Prudent Decision"],
            "rows": [
                ["Historical Cost Price", format_rand(cost), "Higher than recoverable value"],
                ["Net Realisable Value (NRV)", format_rand(nrv), "Lower value (Selected)"],
                ["Trading Stock Write-Down", format_rand(loss), "Expensed as loss in current year"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies valuation at lower of cost or NRV: {format_rand(nrv)}", "marks": 1},
            {"criterion": f"Notes write-down of {format_rand(loss)} recognized immediately under Prudence", "marks": 1}
        ],
        "hints": [
            "Rule: Lower of Cost or Net Realizable Value (NRV).",
            f"Cost is {format_rand(cost)}; NRV is {format_rand(nrv)}. Which is lower?",
            f"The stock must be written down to {format_rand(nrv)}."
        ],
        "misconception_tags": ["nrv_ignored_error", "stock_writedown_reversal"]
    }


def archetype_19_provision_for_bad_debts_allowance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    debtors_total = rng.choice([60000, 80000, 100000, 120000])
    prov_pct = rng.choice([4, 5, 6])
    prov_amount = int(debtors_total * prov_pct / 100)
    net_debtors = debtors_total - prov_amount

    question_text = (
        f"At year-end, {biz} has total Debtors Control of {format_rand(debtors_total)}. Past experience shows that approximately "
        f"{prov_pct}% of credit customers fail to pay. The accountant creates a **Provision for Bad Debts** of {format_rand(prov_amount)}.\n\n"
        f"How does this adjustment demonstrate the **Prudence Principle**?"
    )
    correct = (
        f"It anticipates future credit losses and reports debtors at their realistic net recoverable value ({format_rand(net_debtors)}), "
        f"preventing assets and current-year profit from being overstated by debts that will likely prove uncollectible."
    )
    distractors = [
        "It cancels all credit agreements and sends debtors to prison immediately.",
        "It increases the owner's capital account by the amount of money debtors still owe.",
        "It violates GAAP because businesses are not permitted to anticipate any customer defaults."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "19_provision_for_bad_debts_allowance",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Prudence"),
        "marking_schema": [
            {"criterion": "Explains provision anticipates expected credit losses", "marks": 1},
            {"criterion": f"Shows Debtors presented at realistic net realizable value ({format_rand(net_debtors)})", "marks": 1}
        ],
        "hints": [
            "Do all debtors always pay 100% of their debts?",
            "Prudence requires estimating and providing for potential defaults before they occur.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["provision_is_cash_myth", "debtors_overstatement_fallacy"]
    }


def archetype_20_writing_off_irrecoverable_bad_debts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    debtor_name = f"{rng.choice(['P. Sithole', 'K. Naidoo', 'M. Botha', 'T. Khumalo'])}"
    debt_amt = rng.choice([2400, 3500, 4800, 6000])

    question_text = (
        f"{debtor_name}, a credit customer owing {format_rand(debt_amt)} to {biz}, is declared legally insolvent with zero assets. "
        f"The bookkeeper writes off the entire account as a **Bad Debt**.\n\n"
        f"Which GAAP principle dictates that an irrecoverable debt must be written off immediately as an expense?"
    )
    correct = (
        "The **Prudence Principle**. Once a debt is known to be irrecoverable, retaining it as an asset on the balance sheet would "
        "mislead users by presenting a worthless claim as real value; it must be expensed to show an accurate, conservative financial position."
    )
    distractors = [
        "The Historical Cost Principle, because the customer must continue paying until the invoice is 100 years old.",
        "The Going Concern Principle, because the debtor's business will continue trading in the afterlife.",
        "The Materiality Principle, because bad debts below R10 000 are not allowed to be expensed."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "20_writing_off_irrecoverable_bad_debts",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Prudence"),
        "marking_schema": [
            {"criterion": "Identifies the Prudence Principle", "marks": 1},
            {"criterion": "Explains retaining irrecoverable debt as an asset overstates wealth", "marks": 1}
        ],
        "hints": [
            "If a debtor is bankrupt, can they pay? No.",
            "Carrying a worthless claim as an asset is dishonest and non-conservative.",
            "Writing it off immediately complies with Prudence."
        ],
        "misconception_tags": ["carrying_worthless_assets_error", "bad_debts_classification_confusion"]
    }


def archetype_21_depreciation_as_prudent_wear_allocation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    asset = rng.choice(["Delivery Truck", "Computer Network", "Factory Machinery"])

    question_text = (
        f"{biz} utilizes a {asset} to generate commercial revenue. Over time, the asset experiences physical wear and tear "
        f"and technological obsolescence.\n\n"
        f"How does the systematic recognition of **Depreciation** reflect the Prudence Principle?"
    )
    correct = (
        "Prudence requires that the decline in an asset's economic service potential be recognized as an operating expense over its useful life, "
        "preventing the asset from being carried on the balance sheet at its full original cost after it has deteriorated."
    )
    distractors = [
        "Depreciation sets aside physical banknotes in a locked safe inside the business premises to fund future asset purchases.",
        "Depreciation increases the market resale value of business vehicles above their original showroom purchase price.",
        "Depreciation is an arbitrary statutory fine imposed by municipal traffic departments for commercial speeding offences."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "21_depreciation_as_prudent_wear_allocation",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Prudence"),
        "marking_schema": [
            {"criterion": "Explains depreciation allocates asset wear as an expense", "marks": 1},
            {"criterion": "Notes prudence prevents carrying worn assets at full original cost", "marks": 1}
        ],
        "hints": [
            "Does a delivery truck stay worth brand new cost after 5 years of driving?",
            "Depreciation writes down the value conservatively as it wears out.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["depreciation_is_cash_reserve_myth", "wear_and_tear_ignorance"]
    }


def archetype_22_contingent_liabilities_note_disclosure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    claim_amount = rng.choice([150000, 250000, 350000, 500000])

    question_text = (
        f"A former customer has instituted a legal claim of {format_rand(claim_amount)} against {biz} alleging breach of contract. "
        f"The business's legal counsel advises that the outcome is uncertain and could go either way.\n\n"
        f"How should this **contingent liability** be treated in the Financial Statements under the Prudence Principle?"
    )
    correct = (
        "Disclose the nature and estimated financial effect of the lawsuit in the notes to the Financial Statements; prudence requires "
        "alerting financial statement users to potential future liabilities without prematurely creating an actual debt in ledger accounts before judgment."
    )
    distractors = [
        f"Pay {format_rand(claim_amount)} immediately to the court before the trial begins and expense it as an advertising cost.",
        "Conceal the pending lawsuit entirely from the notes so that commercial bank managers and trade suppliers do not worry.",
        "Record the full lawsuit claim as operating income because pending court cases generate free business publicity."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "22_contingent_liabilities_note_disclosure",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Prudence"),
        "marking_schema": [
            {"criterion": "Identifies disclosure in the notes to the Financial Statements", "marks": 1},
            {"criterion": "Explains prudence requires alerting users to potential liabilities without premature ledger entry", "marks": 1}
        ],
        "hints": [
            "If a lawsuit is ongoing and uncertain, can you ignore it completely?",
            "No, readers of financial statements need to know about possible risks.",
            "It is disclosed in the notes as a contingent liability."
        ],
        "misconception_tags": ["contingent_liability_concealment_error", "premature_ledger_expense_myth"]
    }


def archetype_23_prudence_scenario_diagnostic_unearned_profit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]
    contract_val = rng.choice([80000, 120000, 160000])
    expected_profit = int(contract_val * 0.35)

    question_text = (
        f"On 25 February (three days before financial year-end), {owner} signs a major sales contract worth {format_rand(contract_val)} "
        f"for {biz}. Goods will only be manufactured and delivered in April. {owner} records the expected profit of {format_rand(expected_profit)} "
        f"in the current year's Income Statement.\n\n"
        f"Identify the GAAP principle violated, and explain the error in {owner}'s accounting treatment."
    )
    correct = (
        f"Violates the **Prudence Principle** (and Matching). Profit cannot be recognized until goods are delivered and earned; "
        f"recording {format_rand(expected_profit)} prematurely anticipates an unrealized profit on a transaction not yet performed."
    )
    distractors = [
        "Violates the Business Entity Rule. The contract must be recorded in the owner's personal bank account instead.",
        "Violates the Going Concern Principle. Contracts signed in February mean the business must close permanently.",
        "Complies with GAAP. Signing a sales contract constitutes immediate cash profit under South African commercial law."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "23_prudence_scenario_diagnostic_unearned_profit",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Prudence"),
        "marking_schema": [
            {"criterion": "Identifies violation of Prudence Principle", "marks": 1},
            {"criterion": "Explains profit cannot be recognized until goods are delivered and earned", "marks": 1}
        ],
        "hints": [
            "Have the goods been delivered to the customer yet?",
            "No, delivery happens in April (next financial year)!",
            "You cannot anticipate profit before performing the contract (Prudence)."
        ],
        "misconception_tags": ["unrealized_profit_booking_error", "revenue_recognition_fallacy"]
    }


def archetype_24_prudence_vs_optimism_balance_sheet_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"Two bookkeepers debate how to finalize the Financial Statements of {biz}. Bookkeeper A advocates aggressive optimism "
        f"(ignoring doubtful debts, keeping damaged stock at cost price). Bookkeeper B insists on applying the Prudence Principle.\n\n"
        f"What is the ultimate impact on **Net Profit** and **Owner's Equity** if Bookkeeper A's aggressive policy is adopted?"
    )
    correct = (
        "Both Net Profit and Owner's Equity will be artificially overstated and distorted; the balance sheet will convey a false impression "
        "of wealth by including overvalued assets and hiding probable losses, exposing the business to insolvency."
    )
    distractors = [
        "Both Net Profit and Owner's Equity will be reduced to zero immediately, automatically dissolving the business.",
        "There will be zero effect on reported financial figures because double-entry balance sheets are self-correcting.",
        "Owner's Equity will be reclassified as a negative current liability owed directly to the commercial bank."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "24_prudence_vs_optimism_balance_sheet_impact",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Prudence"),
        "marking_schema": [
            {"criterion": "Explains aggressive optimism overstates net profit and owner's equity", "marks": 1},
            {"criterion": "Notes balance sheet shows inflated assets exposing business to insolvency", "marks": 1}
        ],
        "hints": [
            "If you ignore losses and keep damaged goods at high prices, does profit look too high or too low?",
            "Profit and Equity will be artificially overstated.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["optimism_leads_to_accuracy_myth", "equity_overstatement_consequences"]
    }


def archetype_25_materiality_concept_definition_and_threshold(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)

    question_text = (
        f"Financial statements cannot realistically document every microscopic financial detail without becoming cluttered and incomprehensible.\n\n"
        f"Which statement correctly defines the **Materiality Principle** in accounting?"
    )
    correct = (
        "An item or event is material if its omission, misstatement, or separate presentation could influence the economic decisions "
        "made by users of the financial statements; important items must be disclosed separately, while trivial items may be combined or expensed."
    )
    distractors = [
        "Materiality means that all assets must be made out of physical raw materials such as steel, wood, or brick.",
        "Materiality requires that every item costing more than R1 must have its own dedicated page in the balance sheet.",
        "Materiality allows owners to hide significant losses as long as they are paid in paper cash."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "25_materiality_concept_definition_and_threshold",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Materiality"),
        "marking_schema": [
            {"criterion": "Defines materiality based on influencing economic decisions of users", "marks": 1},
            {"criterion": "States significant items shown separately while trivial items combined or expensed", "marks": 1}
        ],
        "hints": [
            "Does materiality mean physical materials like wood or fabric? No!",
            "Materiality means 'significant enough to influence a user's decision'.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["materiality_physical_substance_myth", "trivial_detail_obsession"]
    }

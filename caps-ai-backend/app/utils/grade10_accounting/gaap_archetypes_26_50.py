"""
Subskill Archetypes 26 to 50 for Grade 10 Accounting:
Topic: 'Accounting principles' (Term 1, Topic 3).

Covers:
  - 26–32: Materiality Principle Applications (Expensing Low-Value Durable Equipment, Sundry Expenses Grouping,
           Rounding Off Conventions, Quantitative vs Qualitative Materiality, Separate Disclosure of Interest,
           Practical Turnover Thresholds, Negligible Year-End Omissions)
  - 33–40: Business Entity Rule (Definition & Separation, Owner Personal Expenses Debited to Drawings,
           Capital Contributions of Personal Assets, Dedicated Bank Account Requirement, Stock Drawings at Cost,
           Home Repairs Misallocation Diagnostic, Legal vs Accounting Entity, Net Profit Distortion)
  - 41–45: Going Concern Principle (Definition & 12-Month Horizon, Justification for Carrying Value vs Breakup Value,
           Prepayment Deferrals, Red Flags & Disclosure, Liquidation vs Going Concern Valuation)
  - 46–50: Matching Principle & Multi-Principle Synthesis (Definition & Period Matching, Accrued Expenses Adjustment,
           Prepaid Expenses Adjustment, Accrued Income & Deferred Revenue, Comprehensive Multi-Principle Synthesis Matrix)
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.grade10_accounting.gaap_common import (
    build_business_entity_firewall_svg,
    build_gaap_framework_svg,
    build_historical_cost_timeline_svg,
    build_matching_period_timeline_svg,
    build_sole_trader_context,
    format_rand,
)


def archetype_26_expensing_low_value_durable_equipment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    item = rng.choice(["heavy-duty stapler", "hole puncher", "wastepaper basket", "desk calculator"])
    price = rng.choice([85, 120, 150, 195, 250])

    question_text = (
        f"{biz} purchased a {item} for {format_rand(price)}. Although the item will physically last for five years, "
        f"the bookkeeper records the entire {format_rand(price)} as Consumable Stores / Stationery expense rather than capitalizing "
        f"it as an Equipment fixed asset with a 5-year depreciation schedule.\n\n"
        f"Which GAAP principle justifies this practical treatment, and why?"
    )
    correct = (
        f"The **Materiality Principle**. The monetary value of {format_rand(price)} is so trivial that the time and clerical cost "
        f"of tracking annual depreciation over five years far outweighs any benefit to decision-makers, and expensing it does not distort financial statements."
    )
    distractors = [
        "The Historical Cost Principle, which prohibits buying any equipment under R1 000.",
        "The Going Concern Principle, which assumes all stationery items disintegrate within 24 hours.",
        "The Business Entity Rule, which requires the owner to pay for all office staplers from personal pocket money."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "26_expensing_low_value_durable_equipment",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Materiality"),
        "table": {
            "columns": ["Accounting Method", "Ledger Treatment", "Justification under GAAP"],
            "rows": [
                ["Capitalise as Fixed Asset", "Debit Equipment, calculate 5-yr depr", "Impractical (Excessive clerical cost)"],
                ["Expense as Consumables", f"Debit Consumable Stores {format_rand(price)}", "Compliant (Materiality principle)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies the Materiality Principle", "marks": 1},
            {"criterion": "Explains clerical cost of tracking trivial item outweighs any decision-making benefit", "marks": 1}
        ],
        "hints": [
            "Does it make sense to track a R120 stapler across 5 years of depreciation?",
            "Trivial items are expensed immediately to avoid bookkeeping clutter.",
            "This practical rule is the Materiality Principle."
        ],
        "misconception_tags": ["fixed_asset_clerical_obsession", "materiality_threshold_error"]
    }


def archetype_27_sundry_general_expenses_grouping(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    item1 = rng.choice(["office tea and coffee", "cleaning supplies", "postage stamps"])
    item2 = rng.choice(["key duplication", "staff newspapers", "parking receipts"])
    cost1 = rng.choice([150, 220, 310])
    cost2 = rng.choice([80, 140, 190])
    total_sundry = cost1 + cost2

    question_text = (
        f"During the year, {biz} incurred small incidental expenses:\n"
        f"• {item1.capitalize()}: {format_rand(cost1)}\n"
        f"• {item2.capitalize()}: {format_rand(cost2)}\n\n"
        f"Instead of creating separate ledger accounts for each item, the bookkeeper combines them into a single "
        f"**Sundry Expenses** account totaling {format_rand(total_sundry)} on the Income Statement.\n\n"
        f"Which GAAP principle supports grouping minor, related operational costs together?"
    )
    correct = (
        "The **Materiality Principle**. Minor expenses that are not individually significant to financial statement users "
        "should be grouped under a general heading (Sundry Expenses) to keep reports concise, legible, and focused on material figures."
    )
    distractors = [
        "The Prudence Principle, because grouping minor operating expenses conceals cash outflows from competing retail firms.",
        "The Historical Cost Principle, which requires all tea, coffee, and parking expenses to be recorded at 1950 prices.",
        "The Matching Principle, because sundry consumable items can only be purchased and recorded on the last day of the month."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "27_sundry_general_expenses_grouping",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Materiality"),
        "marking_schema": [
            {"criterion": "Identifies the Materiality Principle", "marks": 1},
            {"criterion": "Explains grouping minor items maintains clarity without losing decision-relevant detail", "marks": 1}
        ],
        "hints": [
            "Why combine small items like tea and parking under Sundry Expenses?",
            "It prevents financial statements from having hundreds of tiny, distracting lines.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["separate_account_for_every_penny_myth", "sundry_expenses_fraud_myth"]
    }


def archetype_28_rounding_off_in_financial_statements(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    exact_profit = rng.choice([482914.37, 615782.84, 829411.19])
    rounded_profit = round(exact_profit)

    question_text = (
        f"The audited financial records of {biz} calculate an exact Net Profit of {format_rand(exact_profit)}. In the published "
        f"Financial Statements presented to the commercial bank, the net profit total is rounded off to the nearest Rand as {format_rand(rounded_profit)}.\n\n"
        f"Which GAAP principle justifies omitting cents from published financial statements?"
    )
    correct = (
        "The **Materiality Principle**. Cents represent an insignificant fraction of a large trading balance; omitting them does not "
        "change or distort the decisions of lenders or owners, while improving the clarity and visual readability of statements."
    )
    distractors = [
        "The Historical Cost Principle, which prohibits recording decimal cents in published commercial financial statements.",
        "The Business Entity Rule, which requires all leftover cents to be transferred directly to the owner's personal bank account.",
        "The Going Concern Principle, which forbids writing decimal points in South African commercial accounting ledgers."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "28_rounding_off_in_financial_statements",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Materiality"),
        "marking_schema": [
            {"criterion": "Identifies the Materiality Principle", "marks": 1},
            {"criterion": "Explains cents do not alter economic decisions and rounding improves clarity", "marks": 1}
        ],
        "hints": [
            "Does a bank manager care about 37 cents when looking at a R480 000 profit?",
            "No, cents are immaterial to the decision.",
            "Rounding off to the nearest Rand is justified by Materiality."
        ],
        "misconception_tags": ["cents_omission_fraud_myth", "rounding_off_concept_error"]
    }


def archetype_29_quantitative_vs_qualitative_materiality(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    fraud_amt = rng.choice([1200, 1500, 1800, 2500])

    question_text = (
        f"An internal audit of {biz} (annual turnover: R8 000 000) discovers that the senior financial manager intentionally forged "
        f"fictitious petty cash vouchers to embezzle {format_rand(fraud_amt)}. The manager argues the amount is 'immaterial' because "
        f"it represents less than 0,02% of total turnover and should be ignored.\n\n"
        f"Why is the manager's defence flawed under the **Qualitative Materiality** doctrine?"
    )
    correct = (
        "Materiality has both quantitative (monetary size) and qualitative (nature of the event) dimensions; intentional theft and fraud "
        "by management is ALWAYS material regardless of the small Rand value because it indicates a breakdown of internal control and fiduciary integrity."
    )
    distractors = [
        "The manager is correct: intentional petty cash fraud under R10 000 is legally classified as an ordinary employee fringe benefit.",
        "The manager is correct: small embezzlement amounts are automatically written off under the Going Concern principle at year-end.",
        "The manager's defence is flawed only because corporate petty cash fraud must be reported in US dollars instead of South African Rands."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "29_quantitative_vs_qualitative_materiality",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Materiality"),
        "marking_schema": [
            {"criterion": "Distinguishes quantitative vs qualitative materiality", "marks": 1},
            {"criterion": "Explains management fraud is always material regardless of size due to governance implications", "marks": 1}
        ],
        "hints": [
            "Can a manager steal money and say 'it is just a tiny amount, so it is immaterial'?",
            "No! Fraud speaks to the honesty of the managers (qualitative materiality).",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["pure_percentage_materiality_myth", "qualitative_materiality_blindspot"]
    }


def archetype_30_separate_disclosure_of_interest_expense(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    interest_amt = rng.choice([18000, 24000, 36000, 48000])

    question_text = (
        f"In drafting the Income Statement for {biz}, the bookkeeper considers combining the **Interest Expense** of {format_rand(interest_amt)} "
        f"(paid on a bank loan and bank overdraft) into General Operating Expenses.\n\n"
        f"Why does GAAP insist on the **separate disclosure** of financing costs (Interest Expense) on the face of the Income Statement?"
    )
    correct = (
        "Financing costs are material to decision-making: separate disclosure allows owners and creditors to assess how heavily the business "
        "is burdened by debt and whether operating profits are sufficient to cover ongoing financing obligations."
    )
    distractors = [
        "Because commercial banks require interest expense to be highlighted separately to alert tax authorities.",
        "Because interest expense on borrowed funds is not a real cash outflow and cannot be subtracted from gross income.",
        "To conceal the contractual interest rate from the commercial bank that issued the long-term mortgage loan."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "30_separate_disclosure_of_interest_expense",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Materiality"),
        "marking_schema": [
            {"criterion": "Explains separate disclosure enables assessment of business debt burden", "marks": 1},
            {"criterion": "Notes operating profit must be distinguished from financing costs under Materiality", "marks": 1}
        ],
        "hints": [
            "Why must interest on borrowed money be shown separately from rent and salaries?",
            "Lenders need to see if the business can afford its loan interest.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["interest_in_operating_expenses_error", "financing_cost_disclosure_myth"]
    }


def archetype_31_materiality_sole_trader_practical_threshold(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    turnover = rng.choice([500000, 1000000, 2000000])
    threshold = int(turnover * 0.005)

    question_text = (
        f"A sole trader with annual turnover of {format_rand(turnover)} sets a general materiality threshold at roughly 0,5% ({format_rand(threshold)}).\n\n"
        f"How does the size (turnover and asset base) of an enterprise determine what is considered **material**?"
    )
    correct = (
        "Materiality is relative to the scale of the enterprise: an expenditure of R1 000 may be highly material to a micro-spaza shop, "
        "whereas the exact same R1 000 is completely immaterial to a multinational corporation with billions in revenue."
    )
    distractors = [
        "Materiality is a fixed statutory amount of R500 that applies identically to every enterprise on Earth.",
        "Sole traders are prohibited from using materiality thresholds; only public companies may round figures.",
        "Materiality depends exclusively on the age of the bookkeeper who records the transactions."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "31_materiality_sole_trader_practical_threshold",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Materiality"),
        "marking_schema": [
            {"criterion": "Explains materiality is relative to the size and scale of the business", "marks": 1},
            {"criterion": "Contrasts impact of same Rand amount on small business vs large corporation", "marks": 1}
        ],
        "hints": [
            "Is R500 a big deal to a small corner store? Yes! Is it a big deal to a giant chain? No!",
            "Materiality is relative to the size of the business.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["fixed_universal_threshold_myth", "absolute_vs_relative_materiality"]
    }


def archetype_32_materiality_omission_of_trivial_year_end_adjustments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    trivial_owing = rng.choice([15, 25, 40])

    question_text = (
        f"On the last day of the financial year, the bookkeeper of {biz} notices that water consumption for the final afternoon "
        f"amounting to approximately {format_rand(trivial_owing)} has not been billed by the municipality.\n\n"
        f"Under the **Materiality Principle**, how should the bookkeeper treat this trivial unbilled amount?"
    )
    correct = (
        f"The bookkeeper may omit the year-end adjusting entry for {format_rand(trivial_owing)} because the amount is too insignificant "
        f"to affect the reported net profit or the economic decisions of users; it will simply be recorded as an expense when the municipal bill arrives."
    )
    distractors = [
        f"The bookkeeper must halt all business operations and hire an external forensic accountant to audit the {format_rand(trivial_owing)} variance.",
        f"The bookkeeper must record the {format_rand(trivial_owing)} as an emergency owner's equity capital contribution.",
        f"The bookkeeper must deduct {format_rand(trivial_owing * 1000)} as a punitive compliance fine against owner's equity."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "32_materiality_omission_of_trivial_year_end_adjustments",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Materiality"),
        "marking_schema": [
            {"criterion": "Identifies that trivial adjustment may be omitted under Materiality", "marks": 1},
            {"criterion": "Notes omission does not distort profit and expense recorded upon receipt of invoice", "marks": 1}
        ],
        "hints": [
            "Does a R25 unbilled water estimate change anyone's decision on a balance sheet?",
            "No, it is completely trivial.",
            "Materiality permits omitting such negligible year-end adjustments."
        ],
        "misconception_tags": ["trivial_adjustment_mandate_myth", "pragmatic_materiality_blindspot"]
    }


def archetype_33_business_entity_rule_definition_and_separation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]

    question_text = (
        f"In accounting, a sole proprietorship such as {biz} is treated as an independent economic unit distinct from its owner, {owner}.\n\n"
        f"Which statement correctly defines the **Business Entity Rule**?"
    )
    correct = (
        "The financial affairs and transactions of the business must be kept strictly separate from the personal financial affairs of the owner; "
        "no private transactions, assets, or liabilities of the owner may be recorded as business activities."
    )
    distractors = [
        "The owner is legally entitled to treat all cash inside the business cash register as personal spending money without any ledger record.",
        "The business and the owner must share an identical personal bank account to reduce banking fees.",
        "The business is considered a government department funded by taxpayer subsidies."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "33_business_entity_rule_definition_and_separation",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_business_entity_firewall_svg(seed, owner, biz),
        "marking_schema": [
            {"criterion": "Defines business entity rule as strict separation of business and owner finances", "marks": 1},
            {"criterion": "Prohibits recording personal expenses/assets as business activities", "marks": 1}
        ],
        "hints": [
            "Are the owner and the business the same in the accounting books?",
            "No! The business is its own entity.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["commingling_funds_fallacy", "owner_business_identity_myth"]
    }


def archetype_34_owner_personal_expenses_debited_to_drawings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]
    expense_desc = rng.choice(["private household groceries", "children's private school fees", "personal home DSTV subscription"])
    amount = rng.choice([2500, 3800, 4500, 6200])

    question_text = (
        f"{owner} pays {format_rand(amount)} for {expense_desc} by drawing a cheque / EFT from the business bank account of {biz}.\n\n"
        f"According to the **Business Entity Rule**, which account must be debited in the General Ledger of {biz}?"
    )
    correct = (
        f"Debit **Drawings** ({format_rand(amount)}). Personal expenditures paid from business funds represent a reduction in owner's equity "
        f"(Drawings), and must NEVER be debited to business operating expense accounts."
    )
    distractors = [
        f"Debit General Expenses ({format_rand(amount)}), because any payment made by the owner counts as a business operating cost.",
        f"Debit Bank ({format_rand(amount)}), because cash was removed from the premises.",
        f"Debit Creditors Control ({format_rand(amount)}), treating the family as a business supplier."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "34_owner_personal_expenses_debited_to_drawings",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_business_entity_firewall_svg(seed, owner, biz),
        "table": {
            "columns": ["Transaction Detail", "Account Debited", "Account Credited", "Equity Impact"],
            "rows": [
                [f"Personal expense paid: {format_rand(amount)}", "Drawings", "Bank", "Decreases Owner's Equity"],
                ["Incorrect alternative", "Operating Expense", "Bank", "Distorts Business Net Profit"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies account debited as Drawings", "marks": 1},
            {"criterion": "Explains personal expenses reduce owner's equity and are not business expenses", "marks": 1}
        ],
        "hints": [
            "Are school fees or family groceries an expense of running the business?",
            "No! When an owner takes money for personal use, it is Drawings.",
            "Debit Drawings, credit Bank."
        ],
        "misconception_tags": ["drawings_as_operating_expense_error", "personal_expense_misallocation"]
    }


def archetype_35_owner_personal_assets_contributed_as_capital(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]
    asset = rng.choice(["personal delivery bakkie", "personal computer workstation", "specialised toolset"])
    val = rng.choice([60000, 85000, 110000, 140000])

    question_text = (
        f"{owner} decides to transfer a {asset} worth {format_rand(val)} from personal private possession into {biz} "
        f"for permanent use in business operations.\n\n"
        f"How should this transaction be recorded in the General Ledger of {biz} under the Business Entity Rule?"
    )
    correct = (
        f"Debit the relevant Asset account (Vehicles / Equipment) with {format_rand(val)} and credit **Capital** with {format_rand(val)}. "
        f"This recognizes the acquisition of a new business asset while recording the owner's increased capital investment in the entity."
    )
    distractors = [
        f"Debit Bank with {format_rand(val)} and credit Sales with {format_rand(val)} as an ordinary cash sale.",
        f"Credit Drawings with {format_rand(val)} and debit Salaries with {format_rand(val)}.",
        "Make zero entry because an owner cannot transfer personal property to their own sole proprietorship."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "35_owner_personal_assets_contributed_as_capital",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_business_entity_firewall_svg(seed, owner, biz),
        "marking_schema": [
            {"criterion": f"Debits Asset account ({format_rand(val)}) and credits Capital ({format_rand(val)})", "marks": 1},
            {"criterion": "Explains capital contribution increases owner's equity in the business entity", "marks": 1}
        ],
        "hints": [
            "The business gets a new asset, and the owner contributed it.",
            "Asset increases (Debit); Capital increases (Credit).",
            "Debit Asset, credit Capital."
        ],
        "misconception_tags": ["capital_contribution_as_sales_myth", "non_cash_capital_error"]
    }


def archetype_36_dedicated_business_bank_account_requirement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]

    question_text = (
        f"{owner} opens {biz} and asks the accountant whether it is acceptable to deposit all business customer cash into "
        f"a personal family savings bank account to avoid monthly commercial bank charges.\n\n"
        f"How should the accountant advise {owner} regarding the **Business Entity Rule** and bank accounts?"
    )
    correct = (
        "The business MUST operate a separate, dedicated business current bank account; commingling personal and business funds "
        "violates the Business Entity Rule, destroys audit trails, creates tax confusion with SARS, and makes accurate financial reporting impossible."
    )
    distractors = [
        "The accountant should approve the idea because avoiding bank fees is the primary objective of GAAP.",
        "The accountant should advise depositing all money into the bookkeeper's personal account instead.",
        "Sole traders are legally prohibited from having bank accounts and must conduct all business in gold coins."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "36_dedicated_business_bank_account_requirement",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_business_entity_firewall_svg(seed, owner, biz),
        "marking_schema": [
            {"criterion": "States business must maintain a separate dedicated bank account", "marks": 1},
            {"criterion": "Explains commingling funds destroys audit trail and violates Business Entity rule", "marks": 1}
        ],
        "hints": [
            "Can you mix personal grocery money with business customer receipts in one account?",
            "No! Separate bank accounts are essential for the Business Entity rule.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["commingling_bank_accounts_myth", "banking_convenience_over_gaap"]
    }


def archetype_37_owner_drawings_of_trading_stock_at_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]
    item = rng.choice(["laptop computer", "television set", "lumber and cement", "clothing merchandise"])
    cost_price = rng.choice([3000, 4500, 6000, 8000])
    selling_price = int(cost_price * 1.5)

    question_text = (
        f"{owner} takes a {item} from the inventory of {biz} for private personal home use. "
        f"The merchandise had a cost price of {format_rand(cost_price)} and a retail marked selling price of {format_rand(selling_price)}.\n\n"
        f"At what amount should this transaction be recorded in the accounting records, and which accounts are affected?"
    )
    correct = (
        f"At {format_rand(cost_price)} (cost price): Debit **Drawings** {format_rand(cost_price)} and credit **Trading Stock** {format_rand(cost_price)}. "
        f"The business cannot make a profit from its own owner; stock taken for personal use is valued strictly at what the business paid for it."
    )
    distractors = [
        f"At {format_rand(selling_price)}: Debit Bank {format_rand(selling_price)} and credit Sales {format_rand(selling_price)} as a cash sale.",
        f"At {format_rand(selling_price - cost_price)}: Debit Drawings with only the markup profit.",
        "Make zero entry because an owner owns all merchandise and can take items freely without accounting records."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "37_owner_drawings_of_trading_stock_at_cost",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_business_entity_firewall_svg(seed, owner, biz),
        "table": {
            "columns": ["Transaction", "Valuation", "Account Debited", "Account Credited"],
            "rows": [
                [f"Stock taken by owner: {item}", format_rand(cost_price), "Drawings", "Trading Stock"],
                ["Incorrect retail entry", format_rand(selling_price), "Drawings", "Sales (Generates fake profit)"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Values stock drawings at cost price: {format_rand(cost_price)}", "marks": 1},
            {"criterion": "Debits Drawings and credits Trading Stock (business cannot profit from owner)", "marks": 1}
        ],
        "hints": [
            "Can a business make a profit by selling goods to its own owner?",
            "No! A business cannot profit from itself.",
            f"Record at cost price: Debit Drawings {format_rand(cost_price)}, Credit Trading Stock {format_rand(cost_price)}."
        ],
        "misconception_tags": ["stock_drawings_at_selling_price_error", "profit_from_owner_myth"]
    }


def archetype_38_business_entity_scenario_diagnostic_home_repairs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]
    repair_cost = rng.choice([8000, 12000, 15000, 20000])

    question_text = (
        f"{owner} hired a contractor to repair the roof of the owner's private residence at a cost of {format_rand(repair_cost)}. "
        f"{owner} paid the contractor using a business cheque from {biz} and told the bookkeeper to debit **Repairs and Maintenance** expense.\n\n"
        f"Identify the GAAP principle violated, and explain the correction required in the accounting records."
    )
    correct = (
        f"Violates the **Business Entity Rule**. The payment is a personal expense, not a business maintenance cost; the bookkeeper must "
        f"correct the error by debiting **Drawings** ({format_rand(repair_cost)}) and crediting **Repairs and Maintenance** ({format_rand(repair_cost)})."
    )
    distractors = [
        "Violates the Materiality Principle. Roof repairs must be debited to Land and Buildings as a permanent fixture.",
        "Violates the Going Concern Principle. Private home repairs cause the business to be liquidated immediately.",
        "Complies with GAAP because anything that keeps the owner comfortable is considered a direct business operating expense."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "38_business_entity_scenario_diagnostic_home_repairs",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_business_entity_firewall_svg(seed, owner, biz),
        "marking_schema": [
            {"criterion": "Identifies violation of the Business Entity Rule", "marks": 1},
            {"criterion": "States correction: Debit Drawings, Credit Repairs & Maintenance", "marks": 1}
        ],
        "hints": [
            "Was the roof on the shop or on the owner's private house?",
            "It was on the owner's private house! That is a personal expense.",
            "It must be debited to Drawings, not business Repairs."
        ],
        "misconception_tags": ["private_expenses_as_business_deductions_myth", "journal_correction_error"]
    }


def archetype_39_legal_vs_accounting_entity_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]

    question_text = (
        f"In commercial law and financial practice, the relationship between a sole proprietor and the business involves an important legal distinction.\n\n"
        f"Which statement correctly contrasts the **legal status** and the **accounting status** of a sole proprietorship such as {biz}?"
    )
    correct = (
        "Legally, a sole proprietorship is NOT a separate legal person (the owner has unlimited personal liability for all business debts); "
        "however, for ACCOUNTING purposes under GAAP, the business IS treated as a completely separate entity from the owner."
    )
    distractors = [
        "Legally, a sole proprietorship is a public company traded on the stock exchange, but for accounting it is a charity.",
        "Legally and in accounting, the owner and business are 100% identical with zero distinction of any kind.",
        "Legally, a sole trader can never be sued in court, but for accounting the owner must pay criminal fines."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "39_legal_vs_accounting_entity_distinction",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_business_entity_firewall_svg(seed, owner, biz),
        "marking_schema": [
            {"criterion": "Explains sole trader is not a separate legal person (unlimited liability)", "marks": 1},
            {"criterion": "Clarifies that for accounting under GAAP the business is an independent entity", "marks": 1}
        ],
        "hints": [
            "If a sole trader goes bankrupt, can creditors take the owner's personal car? Yes (unlimited liability).",
            "Yet in accounting, we keep the books completely separate.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["limited_liability_sole_trader_myth", "legal_vs_accounting_entity_confusion"]
    }


def archetype_40_business_entity_impact_on_net_profit_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]
    personal_drawings = rng.choice([30000, 45000, 60000])

    question_text = (
        f"Suppose {owner} withdraws {format_rand(personal_drawings)} cash for personal family living expenses during the year, "
        f"and the bookkeeper erroneously enters this as a business operating expense ('Management Salary') in the Income Statement.\n\n"
        f"What is the serious consequence of this error on the calculated **Net Profit** of {biz}?"
    )
    correct = (
        f"Net Profit will be artificially understated by {format_rand(personal_drawings)}. The business appears less profitable than "
        f"it truly is, misleading commercial lenders and understating the real trading return generated by the enterprise."
    )
    distractors = [
        f"Net Profit will be artificially overstated by {format_rand(personal_drawings)}, causing the business to look like a gold mine.",
        "There is zero effect on Net Profit because Drawings and Salaries are identical accounting concepts.",
        "Owner's Equity will be doubled automatically to cancel out the mistake."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "40_business_entity_impact_on_net_profit_calculation",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_business_entity_firewall_svg(seed, owner, biz),
        "marking_schema": [
            {"criterion": f"Identifies that Net Profit is understated by {format_rand(personal_drawings)}", "marks": 1},
            {"criterion": "Explains sole trader drawings are equity distributions, not deductible salaries", "marks": 1}
        ],
        "hints": [
            "Can an owner pay themselves a salary as a business operating expense in a sole proprietorship?",
            "No! Any money taken by the owner is Drawings.",
            "Putting Drawings as an expense makes expenses too high and Net Profit too low."
        ],
        "misconception_tags": ["owner_salary_deduction_error", "drawings_impact_on_profit_confusion"]
    }


def archetype_41_going_concern_assumption_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"Financial statements are prepared under an underlying assumption regarding the future lifespan of the enterprise.\n\n"
        f"Which statement correctly defines the **Going Concern Principle**?"
    )
    correct = (
        "The assumption that the business entity will continue operating normally for the foreseeable future (at least 12 months) "
        "without the intention or necessity of liquidation, forced closure, or curtailing the scale of operations."
    )
    distractors = [
        "The assumption that the business will be sold at public auction on the last day of every calendar month.",
        "The assumption that all business assets must be converted into physical cash within 48 hours.",
        "The assumption that only companies owned by the state are permitted to continue trading."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "41_going_concern_assumption_definition",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Going Concern"),
        "marking_schema": [
            {"criterion": "Defines Going Concern as assumption of indefinite continued operations (at least 12 months)", "marks": 1},
            {"criterion": "Notes absence of intention or necessity to liquidate or curtail operations", "marks": 1}
        ],
        "hints": [
            "Do we assume a business will close tomorrow when writing its balance sheet?",
            "No! We assume it will keep going into the future.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["going_concern_infinite_guarantee_myth", "liquidation_default_assumption"]
    }


def archetype_42_justification_for_non_current_asset_carrying_value(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    asset = rng.choice(["Specialised Bakery Oven", "Custom Delivery Truck", "Factory Assembly Plant"])
    cost = rng.choice([200000, 300000, 450000])
    breakup_val = int(cost * 0.25)

    question_text = (
        f"{biz} owns a {asset} carried on the Balance Sheet at cost less accumulated depreciation ({format_rand(cost)}). "
        f"If the business were forced to liquidate and sell the machine at a forced scrap auction tomorrow, it would fetch only {format_rand(breakup_val)}.\n\n"
        f"Which GAAP principle justifies presenting the asset at its unexpired carrying value rather than forced breakup liquidation value?"
    )
    correct = (
        f"The **Going Concern Principle**. Because the business intends to continue operating, assets will be utilized to generate revenue "
        f"over their useful lifespans rather than sold in a fire sale; therefore, reporting liquidation value ({format_rand(breakup_val)}) is unnecessary and misleading."
    )
    distractors = [
        "The Materiality Principle, because factory machinery and vehicles are too small to concern commercial creditors.",
        "The Business Entity Rule, because forced liquidation scrap auctions may only be attended by the owner's family.",
        "The Historical Cost Principle, which dictates that factory machines never lose value even during forced bankruptcy."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "42_justification_for_non_current_asset_carrying_value",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Going Concern"),
        "marking_schema": [
            {"criterion": "Identifies the Going Concern Principle", "marks": 1},
            {"criterion": "Explains assets are used to generate ongoing revenue rather than sold at scrap liquidation value", "marks": 1}
        ],
        "hints": [
            "Are we selling off the business equipment for scrap tomorrow?",
            "No, the business will keep using the oven to bake bread and earn income.",
            "The Going Concern principle justifies carrying value instead of liquidation scrap value."
        ],
        "misconception_tags": ["liquidation_pricing_on_balance_sheet_error", "going_concern_asset_rationale"]
    }


def archetype_43_deferral_of_prepayments_under_going_concern(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    prepaid_rent = rng.choice([15000, 20000, 25000])

    question_text = (
        f"{biz} pays {format_rand(prepaid_rent)} in February for warehouse rent covering March and April of the next financial year. "
        f"The bookkeeper defers this amount as a **Prepaid Expense** (Current Asset) on the Balance Sheet.\n\n"
        f"How does the **Going Concern Principle** provide the theoretical justification for carrying prepaid expenses into future periods?"
    )
    correct = (
        "It assumes the business will survive into March and April to receive the economic benefits of the pre-rented warehouse space; "
        "if the business were facing immediate liquidation, prepayments might be forfeit or unrecoverable."
    )
    distractors = [
        "It legally forces the commercial landlord to refund all prepaid rent immediately with 50% penalty interest.",
        "It converts the leased warehouse premises into permanent fixed property owned by the company's bookkeeper.",
        "It exempts the operating business from paying municipal electricity, rates, or water charges permanently."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "43_deferral_of_prepayments_under_going_concern",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_matching_period_timeline_svg(seed, "February"),
        "marking_schema": [
            {"criterion": "Relates prepayment deferral to assumption of continued existence into next period", "marks": 1},
            {"criterion": "Explains economic benefit will be consumed in the future financial year", "marks": 1}
        ],
        "hints": [
            "Why can you list rent paid in advance as a valuable asset?",
            "Because you assume the business will be open next month to use the building!",
            "This relies directly on the Going Concern assumption."
        ],
        "misconception_tags": ["prepayment_loss_assumption", "going_concern_accruals_link"]
    }


def archetype_44_going_concern_doubt_red_flags_and_disclosure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    losses = rng.choice([250000, 400000, 550000])

    question_text = (
        f"{biz} suffers cumulative trading losses of {format_rand(losses)}, has a large negative bank overdraft, and is unable to pay "
        f"suppliers. Several major creditors have threatened legal liquidation proceedings.\n\n"
        f"When severe **doubt exists regarding going concern status**, what is the accountant required to do in the Financial Statements?"
    )
    correct = (
        "Disclose the going concern uncertainty prominently in the notes to the Financial Statements; if liquidation is imminent, "
        "the financial statements must abandon the going concern basis and re-value all assets and liabilities on a forced liquidation basis."
    )
    distractors = [
        "Conceal all cumulative trading losses and forge a bank confirmation showing R1 000 000 in personal cash reserves.",
        "Close the business premises quietly at midnight and destroy all accounting computers and paper source documents.",
        "Triple all retail selling prices on trading stock to eliminate the operating loss on paper before year-end."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "44_going_concern_doubt_red_flags_and_disclosure",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Going Concern"),
        "marking_schema": [
            {"criterion": "Identifies mandatory disclosure of going concern doubt in notes", "marks": 1},
            {"criterion": "Explains switch to liquidation basis if closure is imminent", "marks": 1}
        ],
        "hints": [
            "If a business is on the verge of bankruptcy, can the accountant pretend nothing is wrong?",
            "No, GAAP requires disclosure of going concern doubts in the notes.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["concealment_of_insolvency_myth", "going_concern_disclosure_mandate"]
    }


def archetype_45_going_concern_vs_liquidation_basis_comparison(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"Financial statements can be drafted under either an ordinary **Going Concern basis** or a **Liquidation (Breakup) basis**.\n\n"
        f"Which table correctly contrasts the measurement rules of these two opposing reporting frameworks?"
    )
    correct = (
        "Going Concern: Assets valued at historical cost less accumulated depreciation; prepayments deferred. "
        "Liquidation Basis: Assets written down to net expected forced-sale auction cash values; immediate recognition of liquidation closure costs."
    )
    distractors = [
        "Going Concern: All assets written down to zero immediately. Liquidation Basis: Assets written up by 500% to pay creditors.",
        "Going Concern: Applies only to businesses owned by foreign banks. Liquidation Basis: Applies to all solvent businesses.",
        "Going Concern and Liquidation Basis use 100% identical rules with no differences."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "45_going_concern_vs_liquidation_basis_comparison",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, "Going Concern"),
        "table": {
            "columns": ["Financial Statement Element", "Going Concern Basis", "Liquidation (Breakup) Basis"],
            "rows": [
                ["Fixed Assets", "Historical cost less acc. depreciation", "Net realizable auction/breakup value"],
                ["Prepaid Expenses", "Deferred as Current Assets", "Written off if unrecoverable"],
                ["Liabilities", "Recorded at contractual face value", "Include early termination & legal penalties"]
            ]
        },
        "marking_schema": [
            {"criterion": "Accurately contrasts going concern (cost less depr) with liquidation (forced cash value)", "marks": 2}
        ],
        "hints": [
            "Under going concern, we use cost less depreciation.",
            "Under liquidation, assets are slashed to forced auction cash values.",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["liquidation_vs_going_concern_confusion", "breakup_value_misconception"]
    }


def archetype_46_matching_principle_definition_revenue_and_expenses(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)

    question_text = (
        f"Calculating an authentic Net Profit for a specific 12-month financial year is the core objective of the Income Statement.\n\n"
        f"Which statement correctly defines the **Matching Principle**?"
    )
    correct = (
        "Expenses incurred to generate revenue must be brought into account and matched with that revenue in the SAME financial period, "
        "irrespective of when the physical cash was received or paid."
    )
    distractors = [
        "Every expense must match the exact numerical rand amount of an asset.",
        "The business must match its retail prices to whatever competitors are charging.",
        "Expenses can only be recorded when the commercial bank statement arrives in the post."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "46_matching_principle_definition_revenue_and_expenses",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_matching_period_timeline_svg(seed, "February"),
        "marking_schema": [
            {"criterion": "Defines matching as pairing expenses incurred with revenue generated in same period", "marks": 1},
            {"criterion": "Emphasizes recognition occurs irrespective of when cash is paid or received", "marks": 1}
        ],
        "hints": [
            "If you buy goods and sell them this year, in which year must the expense be recorded?",
            "In the same year the sales happened!",
            "Match the accounting treatment to the governing GAAP principle (prudence, matching, materiality, historical cost, going concern)."
        ],
        "misconception_tags": ["cash_basis_fallacy", "matching_equals_competitor_matching_myth"]
    }


def archetype_47_accrued_expenses_year_end_matching(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    monthly_rent = rng.choice([4000, 5000, 6000, 7500])
    paid_months = 11
    paid_amount = monthly_rent * paid_months
    total_year_expense = monthly_rent * 12
    owing_amount = monthly_rent

    question_text = (
        f"{biz} rents operating premises at {format_rand(monthly_rent)} per month. During the financial year, only 11 months' rent "
        f"was paid, totaling {format_rand(paid_amount)}. One month's rent ({format_rand(owing_amount)}) remains unpaid at year-end.\n\n"
        f"Applying the **Matching Principle**, what amount must be reported in the Income Statement as Rent Expense, and how is the unpaid month treated?"
    )
    correct = (
        f"Income Statement Rent Expense: {format_rand(total_year_expense)} (12 months × {format_rand(monthly_rent)}). "
        f"The unpaid {format_rand(owing_amount)} must be matched to the current year by adding it to the expense and recording it as "
        f"an **Accrued Expense** (Current Liability) on the Balance Sheet."
    )
    distractors = [
        f"Income Statement Rent Expense: {format_rand(paid_amount)}. Only the cash actually paid can ever appear on an Income Statement.",
        f"Income Statement Rent Expense: {format_rand(owing_amount)}. Only the unpaid portion is counted as an expense.",
        f"Income Statement Rent Expense: R0, because failure to pay 12 months cancels the lease contract."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "47_accrued_expenses_year_end_matching",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_matching_period_timeline_svg(seed, "February"),
        "table": {
            "columns": ["Component", "Calculation", "Reporting Location"],
            "rows": [
                ["Cash Paid (11 months)", format_rand(paid_amount), "Cash Payments Journal"],
                ["Accrued Rent (1 month owing)", format_rand(owing_amount), "Balance Sheet: Current Liability (Creditors)"],
                ["Total Rent Expense (12 months)", format_rand(total_year_expense), "Income Statement: Operating Expense"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates full 12-month expense: {format_rand(total_year_expense)}", "marks": 1},
            {"criterion": f"Recognizes {format_rand(owing_amount)} as Accrued Expense (Current Liability)", "marks": 1}
        ],
        "hints": [
            "How many months are in an accounting year? 12 months!",
            "Even if we only paid 11 months, we USED the premises for 12 months.",
            f"The full 12 months ({format_rand(total_year_expense)}) must be matched to the current year."
        ],
        "misconception_tags": ["cash_paid_equals_expense_myth", "accrued_expense_omission_error"]
    }


def archetype_48_prepaid_expenses_year_end_matching(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    monthly_ins = rng.choice([1500, 2000, 2500])
    months_paid = 14
    total_paid = monthly_ins * months_paid
    prepaid_months = 2
    prepaid_amount = monthly_ins * prepaid_months
    current_year_expense = monthly_ins * 12

    question_text = (
        f"{biz} paid {format_rand(total_paid)} for commercial insurance covering 14 months (including 2 months into the next financial year).\n\n"
        f"According to the **Matching Principle**, what is the true Insurance Expense for the current 12-month financial year, "
        f"and how is the advance payment of {format_rand(prepaid_amount)} presented?"
    )
    correct = (
        f"Insurance Expense on Income Statement: {format_rand(current_year_expense)} (12 months × {format_rand(monthly_ins)}). "
        f"The advance payment of {format_rand(prepaid_amount)} is subtracted from insurance and presented as a **Prepaid Expense** "
        f"(Current Asset) on the Balance Sheet because it belongs to the next financial period."
    )
    distractors = [
        f"Insurance Expense on Income Statement: {format_rand(total_paid)}, because whatever cash was paid must be expensed in full.",
        f"Insurance Expense on Income Statement: {format_rand(prepaid_amount)}, recording only the advance portion.",
        "Insurance Expense: R0, because insurance is an optional luxury that GAAP does not recognise."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "48_prepaid_expenses_year_end_matching",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_matching_period_timeline_svg(seed, "February"),
        "table": {
            "columns": ["Component", "Calculation", "Reporting Location"],
            "rows": [
                ["Total Cash Paid (14 months)", format_rand(total_paid), "Cash Payments Journal"],
                ["Less: Prepaid Insurance (2 months)", f"({format_rand(prepaid_amount)})", "Balance Sheet: Current Asset (Debtors)"],
                ["Net Insurance Expense (12 months)", format_rand(current_year_expense), "Income Statement: Operating Expense"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates true 12-month expense: {format_rand(current_year_expense)}", "marks": 1},
            {"criterion": f"Treats {format_rand(prepaid_amount)} as Prepaid Expense (Current Asset)", "marks": 1}
        ],
        "hints": [
            "We paid for 14 months, but the current financial year is only 12 months.",
            f"The extra 2 months ({format_rand(prepaid_amount)}) belongs to NEXT year.",
            f"Subtract it from expenses: {format_rand(total_paid)} - {format_rand(prepaid_amount)} = {format_rand(current_year_expense)}."
        ],
        "misconception_tags": ["prepayment_not_subtracted_error", "prepaid_as_liability_confusion"]
    }


def archetype_49_accrued_income_and_deferred_revenue(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    monthly_rent_inc = rng.choice([3000, 4000, 5000])
    received_months = 13
    total_received = monthly_rent_inc * received_months
    advance_amount = monthly_rent_inc
    earned_amount = monthly_rent_inc * 12

    question_text = (
        f"{biz} rents an unused storeroom to a tenant for {format_rand(monthly_rent_inc)} per month. During the year, the tenant "
        f"paid for 13 months, totaling {format_rand(total_received)}. The thirteenth month ({format_rand(advance_amount)}) covers "
        f"the first month of the following financial year.\n\n"
        f"Applying the **Matching Principle**, what amount should be recognized as Rent Income, and how is the extra month recorded?"
    )
    correct = (
        f"Rent Income on Income Statement: {format_rand(earned_amount)} (12 months × {format_rand(monthly_rent_inc)}). "
        f"The {format_rand(advance_amount)} is **Income Received in Advance** (Current Liability) on the Balance Sheet, because the business "
        f"has not yet earned it and has an ongoing obligation to provide storage space next year."
    )
    distractors = [
        f"Rent Income on Income Statement: {format_rand(total_received)}, because all cash entering the bank account is immediate profit.",
        f"Rent Income on Income Statement: {format_rand(advance_amount)}, recording only the thirteenth month.",
        "Rent Income: R0, because subletting rooms is forbidden under GAAP."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "49_accrued_income_and_deferred_revenue",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_matching_period_timeline_svg(seed, "February"),
        "marking_schema": [
            {"criterion": f"Recognizes earned rent income of {format_rand(earned_amount)} (12 months)", "marks": 1},
            {"criterion": f"Records {format_rand(advance_amount)} as Income Received in Advance (Current Liability)", "marks": 1}
        ],
        "hints": [
            "We received cash for 13 months, but only earned 12 months this year.",
            "The 13th month is unearned: Income Received in Advance (Current Liability).",
            f"Income Statement shows 12 months: {format_rand(earned_amount)}."
        ],
        "misconception_tags": ["cash_received_equals_income_myth", "deferred_revenue_as_asset_error"]
    }


def archetype_50_gaap_comprehensive_scenario_multi_principle_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]

    scenarios = [
        ("Land bought for R500 000 is re-valued to R750 000 by an estate agent, but entered on Balance Sheet at R500 000.", "Historical Cost Principle"),
        ("A debtor owing R4 000 is declared insolvent; the bookkeeper writes off the debt immediately.", "Prudence Principle"),
        ("A box of ballpoint pens costing R85 is expensed as stationery rather than capitalized as a 3-year asset.", "Materiality Principle"),
        ("The owner buys family groceries using the business bank card and debits the Drawings account.", "Business Entity Rule"),
        ("The business records 12 months' rent expense even though only 11 months were paid before year-end.", "Matching Principle"),
        ("Vehicles are reported at cost less accumulated depreciation rather than forced scrap auction prices.", "Going Concern Principle"),
    ]
    selected_scenarios = rng.sample(scenarios, 4)
    target_idx = rng.randint(0, 3)
    target_event, target_principle = selected_scenarios[target_idx]

    question_text = (
        f"Consider the following accounting events recorded in the books of {biz} owned by {owner}:\n"
        f"1. {selected_scenarios[0][0]}\n"
        f"2. {selected_scenarios[1][0]}\n"
        f"3. {selected_scenarios[2][0]}\n"
        f"4. {selected_scenarios[3][0]}\n\n"
        f"Which GAAP principle specifically governs and justifies **Event {target_idx + 1}** ('{target_event[:50]}...')?"
    )
    correct = f"Event {target_idx + 1} is governed by the **{target_principle}**."
    other_principles = [p for _, p in scenarios if p != target_principle]
    distractors = [f"Event {target_idx + 1} is governed by the **{p}**." for p in rng.sample(other_principles, 3)]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "50_gaap_comprehensive_scenario_multi_principle_synthesis",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_gaap_framework_svg(seed, target_principle.replace(" Principle", "").replace(" Rule", "")),
        "table": {
            "columns": ["Event Number", "Transaction Scenario", "Governing GAAP Principle"],
            "rows": [
                [f"Event {i+1}", s[0][:60] + "...", s[1]] for i, s in enumerate(selected_scenarios)
            ]
        },
        "marking_schema": [
            {"criterion": f"Correctly pairs Event {target_idx + 1} with {target_principle}", "marks": 2}
        ],
        "hints": [
            f"Read Event {target_idx + 1} carefully.",
            "Is it about original cost price, being conservative, small items, owner separation, staying open, or matching 12 months?",
            f"The matching GAAP rule is {target_principle}."
        ],
        "misconception_tags": ["principle_matching_confusion", "gaap_synthesis_error"]
    }

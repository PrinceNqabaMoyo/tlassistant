"""Grade 10 Accounting: Financial Accounting of a Sole Trader.
Archetypes 01 to 25.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 1/01. Financial accounting of a sole trader.md
(Pages 35-115, Via Afrika Grade 10 Accounting).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.grade10_accounting.sole_trader_common import (
    build_accounting_cycle_wheel_svg,
    build_dead_clic_svg,
    build_ledger_t_account_svg,
    build_sole_trader_context,
    format_rand,
)


def archetype_01_forms_of_ownership_characteristics_comparison(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]

    question_text = (
        f"{owner} plans to establish {biz} as a sole proprietorship. Before commencing operations, {owner} evaluates "
        f"how a sole trader differs fundamentally from a partnership and a registered company regarding capital, liability, "
        f"and operational control.\n\n"
        f"Which statement correctly describes the legal and structural characteristics of a **Sole Proprietor**?"
    )
    correct = (
        "The sole proprietor contributes all personal capital, exercises full operational control, retains all net profits, "
        "and carries unlimited personal liability for all business debts, with no separate legal continuity if the owner dies."
    )
    distractors = [
        "A sole proprietor must register with 2 to 20 partners and is protected by limited liability against all commercial debts.",
        "A sole proprietor sells public voting shares on the Johannesburg Stock Exchange and distributes profits as tax-exempt dividends.",
        "A sole proprietor is legally prohibited from employing staff or opening a commercial business bank account."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "01_forms_of_ownership_characteristics_comparison",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 1),
        "table": {
            "columns": ["Ownership Form", "Number of Owners", "Liability Status", "Capital Source"],
            "rows": [
                ["Sole Proprietor", "1 owner", "Unlimited personal liability", "Owner savings / personal loans"],
                ["Partnership", "2 to 20 partners", "Joint and several unlimited liability", "Partners' capital contributions"],
                ["Company", "1 to unlimited shareholders", "Limited to share investment", "Public or private share capital"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies sole proprietor ownership, full control, and unlimited liability", "marks": 1},
            {"criterion": "Contrasts capital limitation and lack of perpetual succession with companies", "marks": 1}
        ],
        "hints": [
            "How many people own a sole proprietorship? Exactly one!",
            "If the business cannot pay its debts, can creditors seize the owner's personal house and car? Yes (unlimited liability).",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["sole_trader_limited_liability_myth", "sole_trader_company_confusion"]
    }


def archetype_02_service_business_vs_retailing_business_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} is reviewing its primary business model. In South African commercial accounting, businesses are broadly "
        f"categorized into service undertakings and retailing enterprises.\n\n"
        f"Which statement correctly contrasts a **Service Business** with a **Retailing Business** in terms of inventory and income?"
    )
    correct = (
        "A service business renders professional or skilled activities earning Fee Income without purchasing goods for resale, "
        "whereas a retailing business purchases Trading Stock at cost price, adds a profit markup, and sells merchandise to earn Sales revenue."
    )
    distractors = [
        "A service business buys finished goods in bulk and resells them, whereas a retailing business never holds inventory.",
        "A retailing business earns only commission fees and has no Cost of Sales account in its General Ledger.",
        "Both service and retailing businesses must maintain identical Trading Stock accounts and calculate Cost of Sales on every fee."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "02_service_business_vs_retailing_business_distinction",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 1),
        "table": {
            "columns": ["Business Type", "Primary Revenue Account", "Inventory Account", "Cost of Sales Recorded?"],
            "rows": [
                ["Service Business", "Fee Income / Commission", "Consumable Stores only", "No"],
                ["Retailing Business", "Sales", "Trading Stock (at cost)", "Yes (on every sale)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Fee Income as service revenue without resale stock", "marks": 1},
            {"criterion": "Identifies Trading Stock, markup, and Sales/Cost of Sales for retailing businesses", "marks": 1}
        ],
        "hints": [
            "Does a plumber or doctor sell inventory off a shelf? No, they earn Fee Income.",
            "Does a supermarket sell trading stock with a markup? Yes, generating Sales and Cost of Sales.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["service_business_trading_stock_myth", "cost_of_sales_in_service_error"]
    }


def archetype_03_accounting_timeframes_financial_year_and_horizons(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    start_year = rng.choice([2024, 2025, 2026])

    question_text = (
        f"{biz} operates on an accounting period from 1 March {start_year} to 28 February {start_year + 1}. "
        f"The bookkeeper is classifying assets, liabilities, and transactions according to curriculum timeframe conventions.\n\n"
        f"Which classification correctly matches the timeframe definitions in South African sole trader accounting?"
    )
    correct = (
        f"The current financial year runs for 12 months (1 March {start_year} – 28 February {start_year + 1}); short-term refers "
        f"to transactions settling within the next 12 months, and long-term refers to periods extending beyond 12 months."
    )
    distractors = [
        f"The financial period must strictly match the calendar year (1 January to 31 December) under South African municipal bylaws.",
        "Short-term refers exclusively to transactions completed within 24 hours, and long-term means anything lasting over one week.",
        "All accounting periods in South Africa must run for exactly 36 months before a Trial Balance can be drawn up."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "03_accounting_timeframes_financial_year_and_horizons",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 6),
        "table": {
            "columns": ["Timeframe Concept", "Duration", "Application to Sole Trader"],
            "rows": [
                ["Accounting Period", "12 consecutive months", "Annual reporting cycle for Income Statement and Balance Sheet"],
                ["Short-Term Horizon", "<= 12 months after year-end", "Current Assets (Stock, Debtors) and Current Liabilities (Creditors)"],
                ["Long-Term Horizon", "> 12 months after year-end", "Non-Current Assets (Fixed Assets) and Non-Current Liabilities (Loans)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines financial period as 12 consecutive months", "marks": 1},
            {"criterion": "Distinguishes short-term (<= 12 months) from long-term (> 12 months)", "marks": 1}
        ],
        "hints": [
            "How many months make up a standard accounting period? 12 months.",
            "What divides current (short-term) from non-current (long-term)? The 12-month boundary.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["calendar_year_mandatory_myth", "arbitrary_timeframe_confusion"]
    }


def archetype_04_accounting_cycle_sequence_and_stages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"The accounting clerk at {biz} is reviewing the complete, systematic flow of financial data from initial commercial "
        f"activity to final annual reports.\n\n"
        f"What is the correct chronological sequence of stages in the **Accounting Cycle**?"
    )
    correct = (
        "1. Transaction occurs → 2. Source Document issued → 3. Subsidiary Journals entered → "
        "4. General Ledger posted → 5. Trial Balance extracted → 6. Year-End Adjustments → 7. Financial Statements drafted."
    )
    distractors = [
        "1. Financial Statements drafted → 2. Transaction occurs → 3. Trial Balance extracted → 4. General Ledger posted.",
        "1. Source Document issued → 2. Trial Balance extracted → 3. Subsidiary Journals entered → 4. Transaction occurs.",
        "1. General Ledger posted → 2. Subsidiary Journals entered → 3. Source Document issued → 4. Adjustments."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "04_accounting_cycle_sequence_and_stages",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 3),
        "table": {
            "columns": ["Sequence", "Stage Name", "Primary Accounting Instrument"],
            "rows": [
                ["Step 1 & 2", "Transaction & Source Document", "Receipts, Invoices, Cheque Counterfoils, Vouchers"],
                ["Step 3", "Subsidiary Journals", "CRJ, CPJ, DJ, DAJ, CJ, CAJ, PCJ"],
                ["Step 4 & 5", "Ledgers & Trial Balance", "General Ledger, Debtors/Creditors Ledgers, Trial Balance"],
                ["Step 6 & 7", "Adjustments & Financial Statements", "Depreciation, accruals, Income Statement, Balance Sheet"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies correct sequence: Transaction -> Source Doc -> Journal -> Ledger -> Trial Balance -> Statements", "marks": 2}
        ],
        "hints": [
            "Can you write in a journal before a source document is issued? No.",
            "Can you draw up a Trial Balance before posting to the General Ledger? No.",
            "Follow the chronological path: Transaction -> Source Doc -> Journal -> Ledger -> Trial Balance -> Statements."
        ],
        "misconception_tags": ["cycle_inversion_error", "trial_balance_before_ledger_myth"]
    }


def archetype_05_tangible_fixed_assets_acquisition_and_historical_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    base_price = rng.choice([40000, 60000, 80000, 95000])
    delivery = rng.choice([2500, 3200, 4000])
    install = rng.choice([3500, 4800, 5000])
    total_cost = base_price + delivery + install

    question_text = (
        f"{biz} acquired specialised equipment for business use. The supplier invoices include:\n"
        f"• Machine purchase price: {format_rand(base_price)}\n"
        f"• Transportation & delivery to premises: {format_rand(delivery)}\n"
        f"• Professional installation and electrical connection: {format_rand(install)}\n\n"
        f"What is the total amount to be recorded in the **Equipment** account under the Historical Cost rule?"
    )
    correct = (
        f"{format_rand(total_cost)}. Under GAAP historical cost principles, all necessary expenditures incurred to transport, "
        f"install, and prepare a fixed asset for its intended operational use must be capitalized into the asset account."
    )
    distractors = [
        f"{format_rand(base_price)}. Delivery and installation must be expensed immediately as ordinary operating expenses.",
        f"{format_rand(base_price + delivery)}. Installation charges cannot be added to tangible asset accounts in South Africa.",
        f"{format_rand(delivery + install)}. Only the ancillary charges are entered; the machine is omitted until fully paid."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "05_tangible_fixed_assets_acquisition_and_historical_cost",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Assets"),
        "table": {
            "columns": ["Cost Component", "Amount", "Accounting Treatment"],
            "rows": [
                ["Supplier Purchase Price", format_rand(base_price), "Capitalized into Equipment"],
                ["Delivery / Freight", format_rand(delivery), "Capitalized into Equipment"],
                ["Installation & Connection", format_rand(install), "Capitalized into Equipment"],
                ["Total Historical Cost", format_rand(total_cost), "Balance Sheet Non-Current Asset Value"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates total historical cost {format_rand(total_cost)}", "marks": 1},
            {"criterion": "Justifies capitalization of delivery and installation charges", "marks": 1}
        ],
        "hints": [
            "Are delivery and installation required to make the machine work? Yes.",
            "All costs required to bring an asset to working condition are added to its cost price.",
            f"Add {format_rand(base_price)} + {format_rand(delivery)} + {format_rand(install)} = {format_rand(total_cost)}."
        ],
        "misconception_tags": ["installation_expensed_error", "historical_cost_invoice_only_myth"]
    }


def archetype_06_financial_assets_fixed_deposit_and_interest_classification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    principal = rng.choice([50000, 75000, 100000, 120000])
    rate = rng.choice([8, 9, 10, 12])
    interest = int(principal * rate / 100)

    question_text = (
        f"{biz} invested {format_rand(principal)} surplus cash in a 24-month Fixed Deposit at Nedbank earning {rate}% per annum. "
        f"At the end of the first year, Nedbank credits {format_rand(interest)} interest.\n\n"
        f"How should the **Fixed Deposit** and the **Interest on Fixed Deposit** be classified in the financial records?"
    )
    correct = (
        f"Fixed Deposit ({format_rand(principal)}) is a **Financial Asset (Non-Current Asset)** on the Balance Sheet; "
        f"Interest on Fixed Deposit ({format_rand(interest)}) is an **Operating Income** credited to the Income Statement."
    )
    distractors = [
        f"Both Fixed Deposit ({format_rand(principal)}) and Interest ({format_rand(interest)}) are current liabilities.",
        f"Fixed Deposit is an expense in the CPJ, and the interest received is deducted from Owner's Capital.",
        f"Fixed Deposit is trading stock, while interest on fixed deposit is treated as drawings by the owner."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "06_financial_assets_fixed_deposit_and_interest_classification",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Assets"),
        "table": {
            "columns": ["Financial Item", "Amount", "Classification", "Financial Statement Location"],
            "rows": [
                ["Fixed Deposit: Nedbank", format_rand(principal), "Financial Asset (Non-Current Asset)", "Balance Sheet (Assets)"],
                ["Interest on Fixed Deposit", format_rand(interest), "Nominal Account (Income)", "Income Statement (Operating Income)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Classifies Fixed Deposit as Financial / Non-Current Asset", "marks": 1},
            {"criterion": "Classifies Interest on Fixed Deposit as Operating Income", "marks": 1}
        ],
        "hints": [
            "Is the invested principal money belonging to the business that will return later? Yes, an Asset.",
            "Is the annual interest return a gain earned by the business? Yes, an Income.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["fixed_deposit_expense_myth", "interest_capitalized_myth"]
    }


def archetype_07_current_assets_liquidity_ladder_and_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"The accountant of {biz} is organizing the current assets on the Balance Sheet. In accounting, current assets "
        f"are listed in order of increasing liquidity (or time required to convert into ready cash).\n\n"
        f"Which list correctly orders South African sole trader current assets from **least liquid** to **most liquid**?"
    )
    correct = (
        "Trading Stock → Debtors Control → Bank (favourable) → Cash Float → Petty Cash."
    )
    distractors = [
        "Petty Cash → Cash Float → Bank → Debtors Control → Trading Stock.",
        "Land & Buildings → Vehicles → Equipment → Trading Stock → Bank.",
        "Creditors Control → Bank Overdraft → Mortgage Loan → Capital."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "07_current_assets_liquidity_ladder_and_definition",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Assets"),
        "table": {
            "columns": ["Current Asset", "Liquidity Stage", "Conversion Requirement"],
            "rows": [
                ["1. Trading Stock", "Least liquid current asset", "Must first be sold to customers"],
                ["2. Debtors Control", "Intermediate liquidity", "Credit accounts must be collected"],
                ["3. Bank", "Highly liquid", "Available in commercial bank account"],
                ["4. Cash Float & Petty Cash", "Most liquid (ready cash)", "Immediately available in till / petty cash box"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Trading Stock as least liquid and Cash Float/Petty Cash as most liquid", "marks": 1},
            {"criterion": "Orders sequence correctly: Stock -> Debtors -> Bank -> Cash Float -> Petty Cash", "marks": 1}
        ],
        "hints": [
            "Which takes longer to turn into cash: stock sitting on shelves or cash already in the till?",
            "Stock must be sold first (often on credit), then collected from debtors, before reaching the bank.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["liquidity_order_inversion", "fixed_asset_in_current_assets_error"]
    }


def archetype_08_liabilities_classification_non_current_loan_vs_current_creditors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    loan_bal = rng.choice([250000, 350000, 500000])
    creditors_bal = rng.choice([32000, 45000, 58000])

    question_text = (
        f"{biz} has two outstanding obligations at financial year-end:\n"
        f"1. A Mortgage Loan from Standard Bank of {format_rand(loan_bal)} repayable over 15 years.\n"
        f"2. Outstanding supplier balances in Creditors Control of {format_rand(creditors_bal)} payable within 30 days.\n\n"
        f"How must these two obligations be classified in the **Liabilities** section of the Balance Sheet?"
    )
    correct = (
        f"Standard Bank Loan ({format_rand(loan_bal)}) is a **Non-Current Liability** (repayable beyond 12 months); "
        f"Creditors Control ({format_rand(creditors_bal)}) is a **Current Liability** (repayable within 12 months)."
    )
    distractors = [
        f"Both obligations are Non-Current Liabilities because both are owed to external parties.",
        f"Standard Bank Loan is a Current Liability, while Creditors Control is an Owner's Equity account.",
        f"Creditors Control is an asset because suppliers provide merchandise to the business."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "08_liabilities_classification_non_current_loan_vs_current_creditors",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Liabilities"),
        "table": {
            "columns": ["Obligation", "Balance", "Maturity Horizon", "Balance Sheet Classification"],
            "rows": [
                ["Mortgage Loan: Standard Bank", format_rand(loan_bal), "15 years (> 12 months)", "Non-Current Liability"],
                ["Creditors Control", format_rand(creditors_bal), "30 days (<= 12 months)", "Current Liability"]
            ]
        },
        "marking_schema": [
            {"criterion": "Classifies long-term mortgage loan as Non-Current Liability", "marks": 1},
            {"criterion": "Classifies 30-day creditors balance as Current Liability", "marks": 1}
        ],
        "hints": [
            "Does the loan take longer than 12 months to repay? Yes (Non-Current).",
            "Must trade creditors be paid within 30 to 60 days? Yes (Current).",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["liability_timeframe_confusion", "creditors_asset_confusion"]
    }


def archetype_09_source_document_identification_cash_receipts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    owner = ctx["owner"]
    amt = rng.choice([1500, 2400, 3800, 4500])

    question_text = (
        f"{biz} conducts daily cash transactions. A customer purchases merchandise for {format_rand(amt)} in cash, "
        f"and the transaction is recorded at the point of sale.\n\n"
        f"Which source documents authenticate cash received in a South African retail sole proprietorship?"
    )
    correct = (
        "A **Cash Register Tape (CRT)** or duplicate **Receipt** serves as the verifiable source document to record "
        "cash received in the Cash Receipts Journal (CRJ)."
    )
    distractors = [
        "A Cheque Counterfoil or electronic EFT payment confirmation.",
        "An original Debit Note received from a credit supplier.",
        "A Petty Cash Voucher signed by an employee requesting an advance."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "09_source_document_identification_cash_receipts",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 2),
        "table": {
            "columns": ["Transaction Type", "Primary Source Document", "Subsidiary Journal Entered"],
            "rows": [
                ["Daily Cash Sales", "Cash Register Tape (CRT) / Till Roll", "Cash Receipts Journal (CRJ)"],
                ["Cash received from Debtor / Tenant", "Duplicate Receipt", "Cash Receipts Journal (CRJ)"],
                ["Direct bank deposit by debtor", "Bank Statement", "Cash Receipts Journal (CRJ)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Cash Register Tape (CRT) and Duplicate Receipt for cash receipts", "marks": 1},
            {"criterion": "Links source document directly to Cash Receipts Journal (CRJ)", "marks": 1}
        ],
        "hints": [
            "What piece of paper comes out of a till when a customer pays cash? A Cash Register Tape (CRT).",
            "When a tenant pays rent in cash, what do you issue? A Receipt (keeping the duplicate).",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["crt_cheque_confusion", "receipt_as_payment_myth"]
    }


def archetype_10_source_document_identification_cash_payments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    amt = rng.choice([6000, 8500, 12000, 15000])

    question_text = (
        f"{biz} pays {format_rand(amt)} for monthly business rent via commercial electronic funds transfer (EFT) "
        f"from its business cheque account.\n\n"
        f"Which source document provides objective proof of this cash outflow to enter into the Cash Payments Journal (CPJ)?"
    )
    correct = (
        "An **EFT payment advice / bank transfer confirmation** (or Cheque Counterfoil) serves as the authentic "
        "source document for entries in the Cash Payments Journal (CPJ)."
    )
    distractors = [
        "A duplicate Sales Invoice issued to a credit customer and recorded in the Debtors Journal.",
        "A Credit Note issued to reduce a customer's debit balance for damaged goods returned.",
        "A daily Cash Register Tape (CRT) extracted from the retail point-of-sale cash register till."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "10_source_document_identification_cash_payments",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 2),
        "table": {
            "columns": ["Payment Method", "Primary Source Document", "Target Journal"],
            "rows": [
                ["Electronic Funds Transfer (EFT)", "EFT Payment Advice / Bank Confirmation", "Cash Payments Journal (CPJ)"],
                ["Bank Cheque", "Cheque Counterfoil", "Cash Payments Journal (CPJ)"],
                ["Direct Debit Order / Stop Order", "Bank Statement", "Cash Payments Journal (CPJ)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies EFT payment confirmation / cheque counterfoil as payment source doc", "marks": 1},
            {"criterion": "Associates document with entry into Cash Payments Journal (CPJ)", "marks": 1}
        ],
        "hints": [
            "When money leaves the business bank account, what document proves the transfer? An EFT payment confirmation.",
            "Historically, what part of the cheque book stayed with the business? The cheque counterfoil.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["payment_invoice_confusion", "source_doc_journal_mismatch"]
    }


def archetype_11_source_document_credit_transactions_invoices_and_notes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    debtor = ctx["debtor"]
    creditor = ctx["creditor"]

    question_text = (
        f"{biz} engages in credit trading with both customers and suppliers:\n"
        f"1. Goods sold on credit to debtor {debtor}.\n"
        f"2. Goods returned by debtor {debtor} due to damage.\n"
        f"3. Goods purchased on credit from creditor {creditor}.\n"
        f"4. Damaged goods returned to creditor {creditor}.\n\n"
        f"Which set of source documents correctly authenticates these four credit transactions?"
    )
    correct = (
        "1. Duplicate Invoice (DJ) | 2. Duplicate Credit Note (DAJ) | 3. Original Invoice (CJ) | 4. Debit Note (CAJ)."
    )
    distractors = [
        "1. Original Receipt | 2. Cheque Counterfoil | 3. Petty Cash Voucher | 4. Cash Register Tape.",
        "1. Debit Note | 2. Original Invoice | 3. Duplicate Credit Note | 4. Bank Statement.",
        "1. Bank Deposit Slip | 2. Till Roll | 3. Duplicate Receipt | 4. Cheque Counterfoil."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "11_source_document_credit_transactions_invoices_and_notes",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 2),
        "table": {
            "columns": ["Credit Event", "Source Document", "Business Copy", "Target Journal"],
            "rows": [
                ["Credit Sales to Debtor", "Tax Invoice", "Duplicate Invoice", "Debtors Journal (DJ)"],
                ["Debtor Returns Stock", "Credit Note", "Duplicate Credit Note", "Debtors Allowances Journal (DAJ)"],
                ["Credit Purchase from Supplier", "Tax Invoice", "Original Invoice", "Creditors Journal (CJ)"],
                ["Stock Returned to Supplier", "Debit Note", "Copy of Debit Note", "Creditors Allowances Journal (CAJ)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Duplicate Invoice for DJ and Duplicate Credit Note for DAJ", "marks": 1},
            {"criterion": "Identifies Original Invoice for CJ and Debit Note for CAJ", "marks": 1}
        ],
        "hints": [
            "When we sell on credit, we give the original invoice to the buyer and keep the duplicate.",
            "When a debtor returns goods, we credit their account and issue a Credit Note.",
            "When we return goods to our supplier, we debit their account and send a Debit Note."
        ],
        "misconception_tags": ["credit_note_debit_note_inversion", "duplicate_vs_original_confusion"]
    }


def archetype_12_petty_cash_voucher_and_bank_statement_source_documents(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    charges = rng.choice([380, 450, 520, 610])
    tea = rng.choice([85, 120, 150])

    question_text = (
        f"{biz} processes two minor accounting events:\n"
        f"• The monthly bank statement reflects bank service charges and cash deposit fees of {format_rand(charges)}.\n"
        f"• An employee purchases office tea and milk for {format_rand(tea)} using cash from the petty cash box.\n\n"
        f"Which source documents authenticate these events, and in which journals are they recorded?"
    )
    correct = (
        f"Bank charges ({format_rand(charges)}) are recorded from the **Bank Statement** into the CPJ; "
        f"tea purchases ({format_rand(tea)}) are recorded from a signed **Petty Cash Voucher** into the Petty Cash Journal (PCJ)."
    )
    distractors = [
        "Bank charges are recorded from a Duplicate Invoice into the DJ; tea is recorded from a Debit Note into the CJ.",
        "Both transactions are entered into the Cash Receipts Journal using Cash Register Tapes.",
        "Bank charges require a Court Order; petty cash requires a Certificate of Incorporation."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "12_petty_cash_voucher_and_bank_statement_source_documents",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 2),
        "table": {
            "columns": ["Event Description", "Amount", "Source Document", "Subsidiary Journal"],
            "rows": [
                ["Bank Service Charges", format_rand(charges), "Bank Statement", "Cash Payments Journal (CPJ)"],
                ["Staff Refreshments (Tea/Milk)", format_rand(tea), "Petty Cash Voucher", "Petty Cash Journal (PCJ)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Bank Statement as source doc for bank charges in CPJ", "marks": 1},
            {"criterion": "Identifies Petty Cash Voucher for petty cash expenses in PCJ", "marks": 1}
        ],
        "hints": [
            "Does the bank send you an invoice for bank fees? No, it appears directly on your Bank Statement.",
            "What small internal document is filled out before taking coins from the petty cash tin? A Petty Cash Voucher.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["bank_charges_invoice_myth", "petty_cash_without_voucher_error"]
    }


def archetype_13_cash_receipts_journal_analysis_of_receipts_and_bank_posting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    sales_1 = rng.choice([3200, 4500, 5000])
    debtor_pmt = rng.choice([1800, 2500, 3000])
    total_banked = sales_1 + debtor_pmt

    question_text = (
        f"On 15 March, {biz} completes two cash receipts:\n"
        f"• Cash sales according to the Cash Register Tape: {format_rand(sales_1)}\n"
        f"• Receipt issued to debtor T. Khumalo settling an account: {format_rand(debtor_pmt)}\n\n"
        f"How are these two amounts entered in the **Analysis of Receipts** column and the **Bank** column of the CRJ?"
    )
    correct = (
        f"Both {format_rand(sales_1)} and {format_rand(debtor_pmt)} are entered individually in the Analysis of Receipts column "
        f"as they are received; at the end of the day, their combined total ({format_rand(total_banked)}) is entered in the Bank column upon banking intact."
    )
    distractors = [
        f"Only {format_rand(sales_1)} is entered in the Bank column; the debtor payment ({format_rand(debtor_pmt)}) is kept in the owner's wallet.",
        f"{format_rand(total_banked)} is entered twice in the Bank column, creating a double entry of {format_rand(total_banked * 2)}.",
        f"Neither amount is entered in the Analysis column because all retail cash is deposited only once a year."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "13_cash_receipts_journal_analysis_of_receipts_and_bank_posting",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 3),
        "table": {
            "columns": ["Date", "Details", "Analysis of Receipts", "Bank", "Sales", "Debtors Control"],
            "rows": [
                ["15", "Cash Sales", format_rand(sales_1), "", format_rand(sales_1), ""],
                ["15", "T. Khumalo", format_rand(debtor_pmt), format_rand(total_banked), "", format_rand(debtor_pmt)]
            ]
        },
        "marking_schema": [
            {"criterion": "Explains individual entries in Analysis of Receipts column", "marks": 1},
            {"criterion": f"Explains single daily deposit total in Bank column: {format_rand(total_banked)}", "marks": 1}
        ],
        "hints": [
            "What is the purpose of the Analysis of Receipts column? To hold individual receipts during the trading day.",
            "When all money is deposited into the commercial bank at 16:00, what amount goes into the Bank column? The day's total.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["analysis_column_redundancy_myth", "double_banking_error"]
    }


def archetype_14_cash_receipts_journal_cost_of_sales_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    cost = rng.choice([10000, 15000, 20000, 24000])
    markup = rng.choice([25, 50, 75, 100])
    sales_amt = int(cost * (1 + markup / 100))

    question_text = (
        f"{biz} applies a uniform profit markup of {markup}% on cost. On a given trading day, cash sales recorded "
        f"in the Cash Receipts Journal total {format_rand(sales_amt)}.\n\n"
        f"What amount must be entered in the **Cost of Sales** column of the CRJ for this transaction?"
    )
    correct = (
        f"{format_rand(cost)}. Cost of Sales is calculated as: Sales × 100 / (100 + Markup%) = "
        f"{format_rand(sales_amt)} × 100 / {100 + markup} = {format_rand(cost)}."
    )
    distractors = [
        f"{format_rand(sales_amt)}. Cost of Sales is always identical to the selling price in retail stores.",
        f"{format_rand(int(sales_amt * markup / 100))}. Cost of Sales is calculated by taking {markup}% directly of the selling price.",
        f"{format_rand(sales_amt + cost)}. Cost of Sales is calculated by adding the markup to the selling price."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "14_cash_receipts_journal_cost_of_sales_calculation",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 3),
        "table": {
            "columns": ["Item", "Formula / Ratio", "Amount"],
            "rows": [
                ["Selling Price (Sales)", f"100% + {markup}% = {100 + markup}%", format_rand(sales_amt)],
                ["Profit Markup", f"{markup}% on cost", format_rand(sales_amt - cost)],
                ["Cost Price (Cost of Sales)", f"100% / {100 + markup}%", format_rand(cost)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Applies formula: Cost = Sales * 100 / (100 + {markup})", "marks": 1},
            {"criterion": f"Calculates correct Cost of Sales: {format_rand(cost)}", "marks": 1}
        ],
        "hints": [
            "Is the selling price equal to 100% or (100 + Markup)%? It equals (100 + Markup)%.",
            f"Divide {format_rand(sales_amt)} by {1 + markup / 100:.2f} to determine original cost.",
            f"The correct Cost of Sales is {format_rand(cost)}."
        ],
        "misconception_tags": ["markup_on_sales_confusion", "cost_equals_selling_price_error"]
    }


def archetype_15_cash_payments_journal_bank_and_analysis_columns(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    stock_amt = rng.choice([8000, 12000, 15000])
    wages_amt = rng.choice([3500, 4200, 5000])
    stat_amt = rng.choice([1200, 1500, 1800])
    total_bank = stock_amt + wages_amt + stat_amt

    question_text = (
        f"{biz} issues three electronic payments on the same date:\n"
        f"• EFT 101: Metro Wholesalers for merchandise stock: {format_rand(stock_amt)}\n"
        f"• EFT 102: Weekly casual wages: {format_rand(wages_amt)}\n"
        f"• EFT 103: Top Office Supplies for printer paper & pens: {format_rand(stat_amt)}\n\n"
        f"In the Cash Payments Journal (CPJ), what is the total credit impact on the **Bank** column, "
        f"and how are the debit columns analyzed?"
    )
    correct = (
        f"Total credit to Bank is {format_rand(total_bank)}; individual debits are recorded as: Trading Stock {format_rand(stock_amt)}, "
        f"Wages {format_rand(wages_amt)}, and Stationery {format_rand(stat_amt)}."
    )
    distractors = [
        f"Total credit to Bank is R0 because electronic EFT payments do not count as commercial banking.",
        f"All three amounts ({format_rand(total_bank)}) must be debited to Drawings because the owner authorized the EFT.",
        f"Trading stock is credited with {format_rand(stock_amt)}, and Bank is debited with {format_rand(total_bank)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "15_cash_payments_journal_bank_and_analysis_columns",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Expenses"),
        "table": {
            "columns": ["Doc No", "Payee", "Bank (Cr)", "Trading Stock (Dr)", "Wages (Dr)", "Stationery (Dr)"],
            "rows": [
                ["EFT 101", "Metro Wholesalers", format_rand(stock_amt), format_rand(stock_amt), "", ""],
                ["EFT 102", "Cash: Wages", format_rand(wages_amt), "", format_rand(wages_amt), ""],
                ["EFT 103", "Top Office Supplies", format_rand(stat_amt), "", "", format_rand(stat_amt)],
                ["Totals", "Monthly Castings", format_rand(total_bank), format_rand(stock_amt), format_rand(wages_amt), format_rand(stat_amt)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates total Bank credit column: {format_rand(total_bank)}", "marks": 1},
            {"criterion": "Allocates respective debits to Trading Stock, Wages, and Stationery", "marks": 1}
        ],
        "hints": [
            "In the CPJ, Bank is always the credit column (money leaving the bank account).",
            "The individual analysis columns (Trading Stock, Wages, Stationery) represent the corresponding debits.",
            f"Sum the payments: {format_rand(stock_amt)} + {format_rand(wages_amt)} + {format_rand(stat_amt)} = {format_rand(total_bank)}."
        ],
        "misconception_tags": ["cpj_bank_debit_confusion", "misallocation_to_drawings"]
    }


def archetype_16_debtors_journal_recording_credit_sales_at_selling_and_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    debtor = ctx["debtor"]
    cost = rng.choice([6000, 8000, 10000, 12000])
    markup = rng.choice([25, 50, 75, 100])
    selling = int(cost * (1 + markup / 100))

    question_text = (
        f"{biz} sells merchandise on credit to {debtor} on Duplicate Invoice 204. The cost price of the goods "
        f"is {format_rand(cost)}, and the business applies a {markup}% profit markup on cost.\n\n"
        f"How is this transaction recorded in the **Debtors Journal (DJ)**, and what are the two double-entry effects?"
    )
    correct = (
        f"Invoice 204 is entered in the DJ with Sales at {format_rand(selling)} and Cost of Sales at {format_rand(cost)}. "
        f"Double entry: Debit Debtors Control & Credit Sales ({format_rand(selling)}); Debit Cost of Sales & Credit Trading Stock ({format_rand(cost)})."
    )
    distractors = [
        f"Entered in DJ with Sales at {format_rand(cost)} and Cost of Sales at {format_rand(selling)}, reversing the values.",
        f"Only {format_rand(selling)} is recorded; Cost of Sales is ignored until the debtor pays cash in the CRJ.",
        f"Entered in the Creditors Journal because all credit transactions belong in the CJ under South African rules."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "16_debtors_journal_recording_credit_sales_at_selling_and_cost",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 3),
        "table": {
            "columns": ["Invoice No", "Debtor", "Folio", "Sales (Selling Price)", "Cost of Sales (Cost Price)"],
            "rows": [
                ["Inv 204", debtor, "DL1", format_rand(selling), format_rand(cost)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Records Sales at {format_rand(selling)} and Cost of Sales at {format_rand(cost)} in DJ", "marks": 1},
            {"criterion": "Specifies two-fold double entry: Debtors/Sales and Cost of Sales/Trading Stock", "marks": 1}
        ],
        "hints": [
            "Does the DJ require two money columns? Yes: Sales and Cost of Sales.",
            "Selling price is charged to the customer; Cost price reflects the inventory reduction.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["dj_cost_of_sales_omission", "selling_cost_inversion"]
    }


def archetype_17_debtors_allowances_journal_returns_and_price_reductions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    debtor = ctx["debtor"]
    selling = rng.choice([1500, 1800, 2400, 3000])
    cost = int(selling / 1.5)

    question_text = (
        f"{debtor} returns defective merchandise previously bought on credit from {biz}. {biz} issues Credit Note 51 "
        f"for {format_rand(selling)} (original cost price {format_rand(cost)}). The goods are returned to shelf stock.\n\n"
        f"How is this event recorded in the **Debtors Allowances Journal (DAJ)**, and what is the double-entry posting?"
    )
    correct = (
        f"Recorded in DAJ with Debtors Allowances at {format_rand(selling)} and Cost of Sales at {format_rand(cost)}. "
        f"Postings: Debit Debtors Allowances & Credit Debtors Control ({format_rand(selling)}); Debit Trading Stock & Credit Cost of Sales ({format_rand(cost)})."
    )
    distractors = [
        f"Recorded in the CPJ as a cash refund of {format_rand(selling)} paid immediately out of the bank account.",
        f"Recorded in the CJ because returning goods always turns a customer into a creditor.",
        f"Debtors Allowances is credited with {format_rand(selling)}, and Debtors Control is debited with {format_rand(cost)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "17_debtors_allowances_journal_returns_and_price_reductions",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 3),
        "table": {
            "columns": ["Credit Note", "Debtor", "Folio", "Debtors Allowances", "Cost of Sales"],
            "rows": [
                ["CN 51", debtor, "DL1", format_rand(selling), format_rand(cost)]
            ]
        },
        "marking_schema": [
            {"criterion": "Records Debtors Allowances and Cost of Sales in DAJ", "marks": 1},
            {"criterion": "Identifies reversing stock effect: Trading Stock Dr and Cost of Sales Cr", "marks": 1}
        ],
        "hints": [
            "What journal records credit returns by customers? The Debtors Allowances Journal (DAJ).",
            "When goods return to the shelf, does inventory increase again? Yes (Debit Trading Stock).",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["daj_cash_refund_confusion", "daj_stock_omission"]
    }


def archetype_18_creditors_journal_credit_purchases_of_stock_and_equipment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    creditor = ctx["creditor"]
    stock_purch = rng.choice([18000, 25000, 32000])
    equip_purch = rng.choice([12000, 15000, 20000])
    total_inv = stock_purch + equip_purch

    question_text = (
        f"{biz} receives Invoice 882 from supplier {creditor} for purchases on 30-day credit:\n"
        f"• Trading inventory for resale: {format_rand(stock_purch)}\n"
        f"• New office display equipment: {format_rand(equip_purch)}\n\n"
        f"How is this original invoice entered in the **Creditors Journal (CJ)**?"
    )
    correct = (
        f"Total amount of {format_rand(total_inv)} is entered in the **Creditors Control** column; "
        f"{format_rand(stock_purch)} is entered in **Trading Stock**, and {format_rand(equip_purch)} is entered in **Sundry Accounts (Equipment)**."
    )
    distractors = [
        f"Entered in the CPJ as an immediate bank credit of {format_rand(total_inv)}.",
        f"Only Trading Stock ({format_rand(stock_purch)}) can be entered; equipment purchased on credit is omitted until paid.",
        f"Entered in the Debtors Journal because all invoices belong in the DJ."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "18_creditors_journal_credit_purchases_of_stock_and_equipment",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 3),
        "table": {
            "columns": ["Invoice No", "Creditor", "Creditors Control (Cr)", "Trading Stock (Dr)", "Sundry Accounts (Dr)"],
            "rows": [
                ["Inv 882", creditor, format_rand(total_inv), format_rand(stock_purch), f"{format_rand(equip_purch)} (Equipment)"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Enters total {format_rand(total_inv)} under Creditors Control", "marks": 1},
            {"criterion": "Splits debits into Trading Stock and Sundry Accounts (Equipment)", "marks": 1}
        ],
        "hints": [
            "When we buy on credit from a supplier, what journal do we use? Creditors Journal (CJ).",
            "Creditors Control is the credit total representing our increased liability.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["cj_equipment_omission_myth", "cj_cpj_confusion"]
    }


def archetype_19_creditors_allowances_journal_debit_notes_and_rebates(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    creditor = ctx["creditor"]
    ret_amt = rng.choice([2500, 3400, 4200, 5000])

    question_text = (
        f"{biz} returns damaged merchandise costing {format_rand(ret_amt)} to supplier {creditor}, issuing Debit Note 34.\n\n"
        f"How is this transaction recorded in the **Creditors Allowances Journal (CAJ)**, and what is the double-entry impact?"
    )
    correct = (
        f"Debit Note 34 is entered in the CAJ under Creditors Control ({format_rand(ret_amt)}) and Trading Stock ({format_rand(ret_amt)}). "
        f"Double-entry posting: Debit Creditors Control (liability decreases) and Credit Trading Stock (inventory decreases)."
    )
    distractors = [
        f"Recorded in the CRJ as cash received of {format_rand(ret_amt)} from the supplier.",
        f"Recorded in the DAJ because all allowances must be grouped in a single allowances journal.",
        f"Creditors Control is credited and Trading Stock is debited, increasing both balances."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "19_creditors_allowances_journal_debit_notes_and_rebates",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 3),
        "table": {
            "columns": ["Debit Note", "Creditor", "Creditors Control (Dr)", "Trading Stock (Cr)"],
            "rows": [
                ["DN 34", creditor, format_rand(ret_amt), format_rand(ret_amt)]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Debit Note 34 in Creditors Allowances Journal (CAJ)", "marks": 1},
            {"criterion": "States double entry: Debit Creditors Control and Credit Trading Stock", "marks": 1}
        ],
        "hints": [
            "What document does a buyer issue when returning goods to a creditor? A Debit Note.",
            "What journal records returns to creditors? Creditors Allowances Journal (CAJ).",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["caj_cash_receipt_myth", "debit_note_sales_confusion"]
    }


def archetype_20_petty_cash_journal_imprest_system_and_restoration(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    imprest_float = rng.choice([1500, 2000, 2500])
    spent_postage = rng.choice([220, 280, 310])
    spent_cleaning = rng.choice([340, 420, 450])
    spent_tea = rng.choice([180, 210, 250])
    total_spent = spent_postage + spent_cleaning + spent_tea
    remaining_cash = imprest_float - total_spent

    question_text = (
        f"{biz} maintains a petty cash float of {format_rand(imprest_float)} under the **Imprest System**. During the month, "
        f"vouchers total: Postage {format_rand(spent_postage)}, Cleaning {format_rand(spent_cleaning)}, and Tea {format_rand(spent_tea)}. "
        f"Remaining cash in the tin is {format_rand(remaining_cash)}.\n\n"
        f"Under the Imprest System, what amount must be drawn via EFT from the main business bank account to restore the float?"
    )
    correct = (
        f"{format_rand(total_spent)}. Under the Imprest System, the reimbursement cheque or EFT must equal the exact "
        f"total amount disbursed ({format_rand(total_spent)}), restoring the physical float to its fixed balance of {format_rand(imprest_float)}."
    )
    distractors = [
        f"{format_rand(imprest_float)}. Under the imprest rule, the entire float is drawn anew every month regardless of spending.",
        f"{format_rand(remaining_cash)}. Only the leftover cash balance is reimbursed from the bank account.",
        "R0. The petty cash box cannot be replenished until all coins and notes have reached zero."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "20_petty_cash_journal_imprest_system_and_restoration",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 3),
        "table": {
            "columns": ["Component", "Calculation / Description", "Amount"],
            "rows": [
                ["Fixed Imprest Float", "Established initial petty cash balance", format_rand(imprest_float)],
                ["Disbursements (Vouchers)", f"Postage + Cleaning + Refreshments", format_rand(total_spent)],
                ["Cash Remaining in Tin", f"{format_rand(imprest_float)} - {format_rand(total_spent)}", format_rand(remaining_cash)],
                ["Restorative EFT / Cheque", f"Exact amount spent to restore float", format_rand(total_spent)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates total disbursements of {format_rand(total_spent)}", "marks": 1},
            {"criterion": "Defines imprest restoration as reimbursing exact amount spent", "marks": 1}
        ],
        "hints": [
            "What does 'imprest' mean? It means keeping a fixed, constant starting balance.",
            "How much must you put back into the tin to bring it back to the original float? Exactly what was spent.",
            f"The reimbursement amount is {format_rand(total_spent)}."
        ],
        "misconception_tags": ["imprest_full_float_redrawn_myth", "remaining_cash_restoration_error"]
    }


def archetype_21_rules_of_debit_and_credit_dead_clic_framework(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"A trainee bookkeeper at {biz} is mastering General Ledger double-entry posting rules.\n\n"
        f"According to the **DEAD CLIC** framework in South African accounting, which groups of accounts "
        f"increase on the **Debit** side, and which increase on the **Credit** side?"
    )
    correct = (
        "**Debit increases (+):** Drawings, Expenses, and Assets (D.E.A.D.); "
        "**Credit increases (+):** Liabilities, Incomes, and Capital (C.L.I.C.)."
    )
    distractors = [
        "Debit increases Liabilities and Capital; Credit increases Assets and Expenses.",
        "Debit increases only when money is received in cash; Credit increases only when money is lost.",
        "All accounts increase on the Debit side and decrease on the Credit side without exception."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "21_rules_of_debit_and_credit_dead_clic_framework",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Framework"),
        "table": {
            "columns": ["Mnemonic", "Account Types", "Normal Increase (+)", "Normal Balance"],
            "rows": [
                ["D.E.A.D.", "Debit: Expenses, Assets, Drawings", "DEBIT Side", "Debit Balance"],
                ["C.L.I.C.", "Credit: Liabilities, Income, Capital", "CREDIT Side", "Credit Balance"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Debit increases for Drawings, Expenses, Assets (DEAD)", "marks": 1},
            {"criterion": "Identifies Credit increases for Liabilities, Incomes, Capital (CLIC)", "marks": 1}
        ],
        "hints": [
            "Remember DEAD: Debit increases Expenses, Assets, and Drawings.",
            "Remember CLIC: Credit increases Liabilities, Income, and Capital.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["dead_clic_inversion_error", "debit_cash_only_myth"]
    }


def archetype_22_capital_and_drawings_accounts_posting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    owner = ctx["owner"]
    cap_amt = rng.choice([50000, 75000, 100000])
    draw_amt = rng.choice([4000, 6000, 8000])

    question_text = (
        f"{owner} completes two owner equity transactions for {biz}:\n"
        f"1. Deposits {format_rand(cap_amt)} personal savings into the business bank account as initial capital.\n"
        f"2. Withdraws {format_rand(draw_amt)} cash via business EFT for personal family living expenses.\n\n"
        f"How are these two events recorded in the General Ledger accounts?"
    )
    correct = (
        f"1. Capital contribution: Debit Bank & Credit Capital ({format_rand(cap_amt)}).\n"
        f"2. Owner drawings: Debit Drawings & Credit Bank ({format_rand(draw_amt)})."
    )
    distractors = [
        f"1. Debit Capital & Credit Bank ({format_rand(cap_amt)}).\n2. Debit Bank & Credit Drawings ({format_rand(draw_amt)}).",
        f"Both transactions are entered in the Salaries Expense account because the owner works in the business.",
        f"Capital is debited and Drawings is credited, cancelling both entries out to R0."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "22_capital_and_drawings_accounts_posting",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ledger_t_account_svg(
            seed, "Capital",
            [], [("Mar 01", "Bank (CRJ)", format_rand(cap_amt))]
        ),
        "table": {
            "columns": ["Transaction", "Source Document", "Account Debited", "Account Credited", "Equity Impact"],
            "rows": [
                ["Capital Contribution", "Receipt", "Bank (+A)", f"Capital (+OE: {format_rand(cap_amt)})", "Increases Equity"],
                ["Cash Drawings", "EFT Confirmation", f"Drawings (-OE: {format_rand(draw_amt)})", "Bank (-A)", "Decreases Equity"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Bank Dr and Capital Cr for capital contribution", "marks": 1},
            {"criterion": "Identifies Drawings Dr and Bank Cr for owner cash withdrawal", "marks": 1}
        ],
        "hints": [
            "Does money enter the bank when capital is introduced? Yes, Debit Bank, Credit Capital.",
            "Does drawings increase on the debit side and reduce owner's equity? Yes, Debit Drawings, Credit Bank.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["capital_debit_error", "drawings_as_salary_myth"]
    }


def archetype_23_fixed_assets_accounts_land_buildings_vehicles_equipment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    veh_cost = rng.choice([160000, 220000, 280000])

    question_text = (
        f"{biz} purchases a new delivery vehicle for {format_rand(veh_cost)} from Apex Motors, paying cash via EFT.\n\n"
        f"In which General Ledger account is this asset acquisition posted, and on which side?"
    )
    correct = (
        f"Posted to the **Vehicles** account on the **Debit** side with details 'Bank' ({format_rand(veh_cost)}), "
        f"reflecting an increase in fixed tangible assets."
    )
    distractors = [
        f"Posted to the Vehicles account on the Credit side, reflecting a decrease in company assets.",
        f"Posted to the Vehicle Expenses account because all motor vehicle transactions are operating expenses.",
        f"Posted to the Sales account because vehicles help generate turnover."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "23_fixed_assets_accounts_land_buildings_vehicles_equipment",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ledger_t_account_svg(
            seed, "Vehicles",
            [("Mar 10", "Bank (CPJ)", format_rand(veh_cost))], []
        ),
        "table": {
            "columns": ["General Ledger Account", "Classification", "Side of Entry", "Contra Account", "Amount"],
            "rows": [
                ["Vehicles", "Non-Current Asset (B1)", "DEBIT (+)", "Bank (CPJ)", format_rand(veh_cost)],
                ["Bank", "Current Asset (B8)", "CREDIT (-)", "Vehicles (CPJ)", format_rand(veh_cost)]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Vehicles account as Non-Current Asset", "marks": 1},
            {"criterion": f"Identifies Debit entry of {format_rand(veh_cost)} with contra account Bank", "marks": 1}
        ],
        "hints": [
            "Is a delivery vehicle a permanent fixed asset or an immediate expense? A fixed asset.",
            "Do assets increase on the Debit or Credit side? The Debit side (DEAD).",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["vehicle_expense_confusion", "asset_credit_posting_error"]
    }


def archetype_24_trading_stock_account_perpetual_system_postings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    op_stock = rng.choice([40000, 50000, 60000])
    cpj_purch = rng.choice([25000, 30000, 35000])
    cj_purch = rng.choice([45000, 50000, 55000])
    crj_cos = rng.choice([35000, 40000, 45000])
    dj_cos = rng.choice([20000, 25000, 30000])

    question_text = (
        f"{biz} uses the **Perpetual Inventory System**. At month-end, the bookkeeper posts journal totals to the "
        f"**Trading Stock** General Ledger account:\n"
        f"• Opening balance: {format_rand(op_stock)}\n"
        f"• CPJ purchases: {format_rand(cpj_purch)} | CJ purchases: {format_rand(cj_purch)}\n"
        f"• CRJ Cost of Sales: {format_rand(crj_cos)} | DJ Cost of Sales: {format_rand(dj_cos)}\n\n"
        f"Which postings appear on the **Debit** side, and which appear on the **Credit** side of Trading Stock?"
    )
    correct = (
        f"**Debit side (increases):** Opening Balance ({format_rand(op_stock)}), Bank/CPJ ({format_rand(cpj_purch)}), "
        f"and Creditors Control/CJ ({format_rand(cj_purch)}).\n"
        f"**Credit side (decreases):** Cost of Sales/CRJ ({format_rand(crj_cos)}) and Cost of Sales/DJ ({format_rand(dj_cos)})."
    )
    distractors = [
        "All purchases appear on the Credit side and all sales appear on the Debit side.",
        "Trading Stock has entries only once a year on 28 February; monthly journals are not posted.",
        "Only cash sales are recorded; credit purchases and credit sales are excluded from Trading Stock."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "24_trading_stock_account_perpetual_system_postings",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ledger_t_account_svg(
            seed, "Trading Stock",
            [("Mar 01", "Balance b/d", format_rand(op_stock)), ("Mar 31", "Bank (CPJ)", format_rand(cpj_purch))],
            [("Mar 31", "Cost of Sales (CRJ)", format_rand(crj_cos))]
        ),
        "table": {
            "columns": ["Journal Source", "Transaction Event", "Effect on Stock", "Trading Stock Side"],
            "rows": [
                ["Balance b/d", "Stock on hand at month start", "Existing asset balance", "DEBIT"],
                ["Cash Payments Journal (CPJ)", "Cash purchases of merchandise", "Stock increases (+)", "DEBIT"],
                ["Creditors Journal (CJ)", "Credit purchases from suppliers", "Stock increases (+)", "DEBIT"],
                ["Cash Receipts Journal (CRJ)", "Cost of merchandise sold for cash", "Stock decreases (-)", "CREDIT"],
                ["Debtors Journal (DJ)", "Cost of merchandise sold on credit", "Stock decreases (-)", "CREDIT"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies purchases (CPJ/CJ) as Debits increasing Trading Stock", "marks": 1},
            {"criterion": "Identifies Cost of Sales (CRJ/DJ) as Credits decreasing Trading Stock", "marks": 1}
        ],
        "hints": [
            "Trading Stock is an asset. When we buy goods, stock increases on the Debit side.",
            "When goods are sold to customers, stock leaves the business on the Credit side at cost price.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["trading_stock_periodic_confusion", "sales_price_in_trading_stock_error"]
    }


def archetype_25_debtors_control_account_postings_summary(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    op_bal = rng.choice([15000, 20000, 25000])
    dj_sales = rng.choice([32000, 40000, 48000])
    crj_receipts = rng.choice([28000, 34000, 42000])
    daj_allow = rng.choice([1200, 1800, 2400])

    question_text = (
        f"At the end of March, {biz} summarizes credit trading in the **Debtors Control** General Ledger account:\n"
        f"• Opening balance: {format_rand(op_bal)}\n"
        f"• Debtors Journal (DJ) total credit sales: {format_rand(dj_sales)}\n"
        f"• Cash Receipts Journal (CRJ) collections from debtors: {format_rand(crj_receipts)}\n"
        f"• Debtors Allowances Journal (DAJ) returns & rebates: {format_rand(daj_allow)}\n\n"
        f"How are these monthly totals posted to the **Debtors Control** account?"
    )
    correct = (
        f"**Debit side:** Opening Balance ({format_rand(op_bal)}) and Sales from DJ ({format_rand(dj_sales)}), increasing debtors owed.\n"
        f"**Credit side:** Bank/Receipts from CRJ ({format_rand(crj_receipts)}) and Debtors Allowances from DAJ ({format_rand(daj_allow)}), decreasing debtors owed."
    )
    distractors = [
        "Debtors Control is credited with DJ sales and debited with CRJ receipts, reversing the legal claims.",
        "All four figures are entered on the Debit side because Debtors Control is an asset.",
        "Receipts from debtors are posted only to the Bank account and ignored in Debtors Control."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "25_debtors_control_account_postings_summary",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ledger_t_account_svg(
            seed, "Debtors Control",
            [("Mar 01", "Balance b/d", format_rand(op_bal)), ("Mar 31", "Sales (DJ)", format_rand(dj_sales))],
            [("Mar 31", "Bank (CRJ)", format_rand(crj_receipts)), ("Mar 31", "Debtors Allow (DAJ)", format_rand(daj_allow))]
        ),
        "table": {
            "columns": ["Journal Source", "Description", "Effect on Debtors", "Posting Side in Debtors Control"],
            "rows": [
                ["Debtors Journal (DJ)", "Total Credit Sales (Selling Price)", "Debtors owe more (+)", "DEBIT"],
                ["Cash Receipts Journal (CRJ)", "Payments received from Debtors", "Debtors owe less (-)", "CREDIT"],
                ["Debtors Allowances Journal (DAJ)", "Returns / Price reductions", "Debtors owe less (-)", "CREDIT"],
                ["General Journal (GJ)", "Interest charged on overdue accounts", "Debtors owe more (+)", "DEBIT"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies DJ credit sales as Debit increasing Debtors Control", "marks": 1},
            {"criterion": "Identifies CRJ receipts and DAJ allowances as Credits decreasing Debtors Control", "marks": 1}
        ],
        "hints": [
            "Debtors Control is an asset representing money owed to the business.",
            "When we sell on credit, do debtors owe us more? Yes, Debit Debtors Control.",
            "When debtors pay us or return goods, do they owe us less? Yes, Credit Debtors Control."
        ],
        "misconception_tags": ["debtors_control_side_inversion", "control_account_omission_error"]
    }

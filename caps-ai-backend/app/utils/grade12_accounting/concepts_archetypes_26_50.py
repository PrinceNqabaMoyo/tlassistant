"""Grade 12 Accounting Term 1 Topic 1: Basic concepts of accounting — Archetypes 26 to 50.

Subskills:
26: 26_transaction_analysis_settlement_from_debtor_with_discount
27: 27_transaction_analysis_bad_debt_written_off
28: 28_transaction_analysis_owner_merchandise_drawings
29: 29_transaction_analysis_interest_on_bank_overdraft
30: 30_trial_balance_structure_balance_sheet_vs_nominal_accounts
31: 31_gaap_historical_cost_principle_application
32: 32_gaap_prudence_conservatism_principle_application
33: 33_gaap_matching_principle_accrual_basis
34: 34_gaap_going_concern_assumption_application
35: 35_gaap_materiality_concept_application
36: 36_gaap_business_entity_rule_application
37: 37_gaap_consistency_principle_application
38: 38_king_iv_ethical_foundations_integrity_and_competence
39: 39_king_iv_transparency_and_full_disclosure
40: 40_king_iv_accountability_and_board_responsibility
41: 41_king_iv_fairness_and_stakeholder_inclusivity
42: 42_king_iv_auditor_independence_and_audit_committee
43: 43_king_iv_conflict_of_interest_and_insider_trading
44: 44_king_iv_whistleblowing_and_fraud_protection
45: 45_king_iv_social_and_ethics_committee_mandate
46: 46_evaluating_internal_control_failures_through_gaap_lens
47: 47_evaluating_creative_accounting_and_earnings_manipulation
48: 48_comprehensive_accounting_equation_tabular_synthesis
49: 49_auditor_report_opinion_classification_unqualified_vs_qualified
50: 50_master_comprehensive_basic_concepts_case_study
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Tuple

from app.utils.grade12_accounting.concepts_common import (
    COMPANY_NAMES,
    build_accounting_equation_scales_svg,
    build_debit_credit_matrix_svg,
    build_gaap_governance_pyramid_svg,
    finish,
    make_hints,
    md_table,
    pct_fmt,
    pick,
    rand_fmt,
    shuffle_options,
)

# =====================================================================
# ARCHETYPES 26–30: TRANSACTION MECHANICS CONTINUED & TRIAL BALANCE
# =====================================================================


def arch_26(seed: int | None = None) -> Dict[str, Any]:
    """26_transaction_analysis_settlement_from_debtor_with_discount."""
    r = random.Random(seed)
    sub = "26_transaction_analysis_settlement_from_debtor_with_discount"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    debt_cleared = r.choice([10000, 15000, 20000])
    disc_rate = 5  # 5% discount
    disc_amt = int(debt_cleared * disc_rate / 100)
    cash_rcvd = debt_cleared - disc_amt

    q = (
        f"{comp} received an EFT of {rand_fmt(cash_rcvd)} from debtor B. Sithole in full settlement of an account of "
        f"{rand_fmt(debt_cleared)}, after allowing a {disc_rate}% prompt payment discount of {rand_fmt(disc_amt)}. "
        "Show the general ledger entries and the net impact on the Accounting Equation ($A = O + L$)."
    )
    correct = (
        f"Debit Bank {rand_fmt(cash_rcvd)}; Debit Discount Allowed {rand_fmt(disc_amt)}; Credit Debtors Control {rand_fmt(debt_cleared)};\n"
        f"Equation Effect: Assets: −{rand_fmt(disc_amt)} | Equity: −{rand_fmt(disc_amt)} | Liabilities: 0"
    )
    wrongs = [
        f"Debit Debtors Control {rand_fmt(debt_cleared)}; Credit Bank {rand_fmt(cash_rcvd)}; Assets: +{rand_fmt(cash_rcvd)} | Equity: 0 | Liabilities: 0",
        f"Debit Bank {rand_fmt(cash_rcvd)}; Credit Discount Received {rand_fmt(disc_amt)}; Assets: +{rand_fmt(cash_rcvd)} | Equity: +{rand_fmt(disc_amt)} | Liabilities: 0",
        f"Debit Discount Allowed {rand_fmt(disc_amt)}; Credit Bank {rand_fmt(cash_rcvd)}; Assets: −{rand_fmt(cash_rcvd)} | Equity: −{rand_fmt(disc_amt)} | Liabilities: 0",
        f"Debit Bank {rand_fmt(debt_cleared)}; Credit Debtors Control {rand_fmt(debt_cleared)}; Assets: 0 | Equity: 0 | Liabilities: 0",
        f"Debit Bad Debts {rand_fmt(disc_amt)}; Credit Debtors Control {rand_fmt(disc_amt)}; Assets: −{rand_fmt(debt_cleared)} | Equity: 0 | Liabilities: 0",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Ledger Account", "Debit / Credit", "Effect on Accounting Equation", "Amount"],
        [
            ["Bank", "Debit (Dr)", "Assets increase (+A)", f"+{rand_fmt(cash_rcvd)}"],
            ["Discount Allowed", "Debit (Dr)", "Equity decreases (−O expense)", f"−{rand_fmt(disc_amt)}"],
            ["Debtors Control", "Credit (Cr)", "Assets decrease (−A)", f"−{rand_fmt(debt_cleared)}"],
            ["**Net Total**", "--", f"Assets: −{rand_fmt(disc_amt)} = Equity: −{rand_fmt(disc_amt)}", "0 Liabilities"],
        ],
    )
    worked = (
        f"**Debtor Settlement with Discount Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"- Net change in Assets = +{rand_fmt(cash_rcvd)} (Bank) − {rand_fmt(debt_cleared)} (Debtors) = **−{rand_fmt(disc_amt)}**.\n"
        f"- Change in Owner's Equity = **−{rand_fmt(disc_amt)}** (Discount Allowed is an operating expense).\n"
        "- Equation: $A (−{rand_fmt(disc_amt)}) = O (−{rand_fmt(disc_amt)}) + L (0)$. Balanced!"
    )
    hints = make_hints(
        "Is discount allowed to debtors an expense that reduces equity?",
        "Bank increases by cash received; Debtors decreases by full account; Discount allowed decreases equity.",
        f"A: −{rand_fmt(disc_amt)}, O: −{rand_fmt(disc_amt)}, L: 0.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=cash_rcvd, equity=disc_amt, liabilities=0)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_27(seed: int | None = None) -> Dict[str, Any]:
    """27_transaction_analysis_bad_debt_written_off."""
    r = random.Random(seed)
    sub = "27_transaction_analysis_bad_debt_written_off"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    bad_debt = r.choice([2500, 3800, 5200, 6500])

    q = (
        f"{comp} decided to write off an insolvent debtor's outstanding balance of {rand_fmt(bad_debt)} as irrecoverable. "
        "Show the accounts debited and credited and the effect on the Accounting Equation ($A = O + L$)."
    )
    ans_str = rand_fmt(bad_debt)
    correct = (
        f"Account Debited: Bad Debts | Account Credited: Debtors Control | Assets: −{ans_str} | Equity: −{ans_str} | Liabilities: 0"
    )
    wrongs = [
        f"Account Debited: Debtors Control | Account Credited: Bad Debts | Assets: +{ans_str} | Equity: +{ans_str} | Liabilities: 0",
        f"Account Debited: Bad Debts | Account Credited: Bank | Assets: −{ans_str} | Equity: 0 | Liabilities: −{ans_str}",
        f"Account Debited: Provision for Bad Debts | Account Credited: Debtors Control | Assets: 0 | Equity: 0 | Liabilities: 0",
        f"Account Debited: Bad Debts | Account Credited: Sales | Assets: 0 | Equity: −{ans_str} | Liabilities: +{ans_str}",
        f"Account Debited: Trading Stock | Account Credited: Debtors Control | Assets: 0 | Equity: −{ans_str} | Liabilities: 0",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Account Debited", "Account Credited", "$A =$", "$O +$", "$L$"],
        [["Bad Debts (Expense +)", "Debtors Control (Asset −)", f"−{ans_str}", f"−{ans_str}", "0"]],
    )
    worked = (
        f"**Bad Debt Write-off Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"1. **Debit:** Bad Debts (Operating expense increases, reducing profit and equity by {ans_str}).\n"
        f"2. **Credit:** Debtors Control (Asset decreases by {ans_str} as the claim is cancelled).\n"
        f"3. **Equation:** $A (−{ans_str}) = O (−{ans_str}) + L (0)$. Balanced."
    )
    hints = make_hints(
        "Does writing off a bad debt reduce the debtor asset and reduce equity?",
        "Bad Debts is debited (−O) and Debtors Control is credited (−A).",
        f"Bad Debts / Debtors Control; A: −{ans_str}, O: −{ans_str}, L: 0.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_28(seed: int | None = None) -> Dict[str, Any]:
    """28_transaction_analysis_owner_merchandise_drawings."""
    r = random.Random(seed)
    sub = "28_transaction_analysis_owner_merchandise_drawings"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    draw_amt = r.choice([3500, 4800, 6200, 8000])

    q = (
        f"The director/proprietor of {comp} took merchandise with a cost price of {rand_fmt(draw_amt)} for personal use. "
        "Show the accounts debited and credited and the effect on the Accounting Equation ($A = O + L$)."
    )
    ans_str = rand_fmt(draw_amt)
    correct = (
        f"Account Debited: Drawings | Account Credited: Trading Stock | Assets: −{ans_str} | Equity: −{ans_str} | Liabilities: 0"
    )
    wrongs = [
        f"Account Debited: Trading Stock | Account Credited: Drawings | Assets: +{ans_str} | Equity: +{ans_str} | Liabilities: 0",
        f"Account Debited: Cost of Sales | Account Credited: Trading Stock | Assets: −{ans_str} | Equity: −{ans_str} | Liabilities: 0",
        f"Account Debited: Drawings | Account Credited: Sales | Assets: 0 | Equity: −{ans_str} | Liabilities: +{ans_str}",
        f"Account Debited: Drawings | Account Credited: Bank | Assets: −{ans_str} | Equity: 0 | Liabilities: −{ans_str}",
        f"Account Debited: Salaries | Account Credited: Trading Stock | Assets: −{ans_str} | Equity: +{ans_str} | Liabilities: 0",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Account Debited", "Account Credited", "$A =$", "$O +$", "$L$"],
        [["Drawings (Equity −)", "Trading Stock (Asset −)", f"−{ans_str}", f"−{ans_str}", "0"]],
    )
    worked = (
        f"**Merchandise Drawings Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"1. **Debit:** Drawings (Increases drawings, which reduces total Owner's Equity by {ans_str}).\n"
        f"2. **Credit:** Trading Stock (Asset decreases by {ans_str} at cost price).\n"
        f"3. **Equation:** $A (−{ans_str}) = O (−{ans_str}) + L (0)$."
    )
    hints = make_hints(
        "Which account is debited when an owner withdraws goods from the business?",
        "Debit Drawings (−O) and Credit Trading Stock (−A).",
        f"Drawings / Trading Stock; A: −{ans_str}, O: −{ans_str}, L: 0.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_29(seed: int | None = None) -> Dict[str, Any]:
    """29_transaction_analysis_interest_on_bank_overdraft."""
    r = random.Random(seed)
    sub = "29_transaction_analysis_interest_on_bank_overdraft"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    interest_amt = r.choice([1200, 1800, 2400, 3100])

    q = (
        f"The bank statement of {comp} shows interest on bank overdraft of {rand_fmt(interest_amt)} charged by the bank. "
        "Show the accounts debited and credited and the effect on the Accounting Equation ($A = O + L$)."
    )
    ans_str = rand_fmt(interest_amt)
    correct = (
        f"Account Debited: Interest on Overdraft | Account Credited: Bank | Assets: 0 | Equity: −{ans_str} | Liabilities: +{ans_str} "
        f"(Bank overdraft liability increases, and equity decreases due to finance cost expense)."
    )
    wrongs = [
        f"Account Debited: Bank | Account Credited: Interest on Overdraft | Assets: 0 | Equity: +{ans_str} | Liabilities: −{ans_str}",
        f"Account Debited: Interest Expense | Account Credited: Bank | Assets: −{ans_str} | Equity: −{ans_str} | Liabilities: 0 (Overdraft misclassified as positive bank asset)",
        f"Account Debited: Bank Charges | Account Credited: Creditors Control | Assets: 0 | Equity: −{ans_str} | Liabilities: +{ans_str}",
        f"Account Debited: Interest on Overdraft | Account Credited: Profit and Loss | Assets: +{ans_str} | Equity: 0 | Liabilities: +{ans_str}",
        f"Account Debited: Drawings | Account Credited: Bank | Assets: 0 | Equity: −{ans_str} | Liabilities: +{ans_str}",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Account Debited", "Account Credited", "$A =$", "$O +$", "$L$"],
        [["Interest on Overdraft (Expense +)", "Bank (Overdraft Liability +)", "0", f"−{ans_str}", f"+{ans_str}"]],
    )
    worked = (
        f"**Interest on Overdraft Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"1. **Debit:** Interest on Overdraft (Finance expense increases, reducing profit and equity by {ans_str}).\n"
        f"2. **Credit:** Bank (Since bank is overdrawn, crediting Bank increases the overdraft liability by {ans_str}).\n"
        f"3. **Equation:** $A (0) = O (−{ans_str}) + L (+{ans_str})$. Equation balances perfectly."
    )
    hints = make_hints(
        "Remember that when an account is overdrawn, Bank is a liability.",
        "Crediting an overdrawn bank account increases the liability.",
        f"Interest on Overdraft / Bank; A: 0, O: −{ans_str}, L: +{ans_str}.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=0, equity=interest_amt, liabilities=interest_amt)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_30(seed: int | None = None) -> Dict[str, Any]:
    """30_trial_balance_structure_balance_sheet_vs_nominal_accounts."""
    r = random.Random(seed)
    sub = "30_trial_balance_structure_balance_sheet_vs_nominal_accounts"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"In reviewing {comp}'s Trial Balance, the financial manager explains the distinction between the "
        "**Balance Sheet Accounts Section** and the **Nominal Accounts Section**. "
        "Which statement correctly defines their respective purposes?"
    )
    correct = (
        "The Balance Sheet section contains real and personal accounts (assets, equity, liabilities) measuring financial position "
        "at a specific date; the Nominal section contains temporary income and expense accounts measuring financial performance over a period."
    )
    wrongs = [
        "The Balance Sheet section contains expenses and revenues; the Nominal section contains fixed assets and capital.",
        "Both sections are identical and can be merged without impacting financial reporting.",
        "The Nominal section is kept for tax evasion purposes, while the Balance Sheet section is published.",
        "The Balance Sheet section is closed off to zero at the end of each year, while Nominal accounts carry forward balances.",
        "The Nominal section records non-current assets, while the Balance Sheet section records petty cash vouchers.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Trial Balance Structure Analysis for {comp}:**\n\n"
        "- **Balance Sheet Accounts Section:**\n"
        "  • Assets, Liabilities, and Capital / Drawings.\n"
        "  • Balances are **carried forward (b/d and c/d)** from one financial year to the next.\n"
        "  • Evaluates the solvency, liquidity, and net worth at year-end.\n"
        "- **Nominal Accounts Section:**\n"
        "  • Income and Expenses.\n"
        "  • Temporary accounts that are **closed off to zero** at year-end via Trading and Profit & Loss accounts."
    )
    hints = make_hints(
        "Are income and expenses nominal or balance sheet accounts?",
        "Nominal accounts measure performance and close off to Profit & Loss.",
        "Balance Sheet = financial position (carried forward); Nominal = financial performance (closed off).",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


# =====================================================================
# ARCHETYPES 31–45: GAAP / IFRS PRINCIPLES & KING IV GOVERNANCE
# =====================================================================


def arch_31(seed: int | None = None) -> Dict[str, Any]:
    """31_gaap_historical_cost_principle_application."""
    r = random.Random(seed)
    sub = "31_gaap_historical_cost_principle_application"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    purchase_price = r.choice([1500000, 2000000, 2500000])
    market_val = purchase_price + r.choice([600000, 800000, 1000000])

    q = (
        f"{comp} purchased commercial land and buildings five years ago for {rand_fmt(purchase_price)}. "
        f"A sworn real estate appraiser currently values the property at {rand_fmt(market_val)}. "
        "According to the **Historical Cost Principle**, at what value must the property be shown on the Balance Sheet?"
    )
    ans_str = rand_fmt(purchase_price)
    wrongs = [
        rand_fmt(market_val),
        rand_fmt(market_val - purchase_price),
        rand_fmt(purchase_price + market_val),
        rand_fmt(int(market_val * 0.8)),
        rand_fmt(purchase_price + 200000),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Valuation Basis", "Amount", "GAAP Principle Evaluation"],
        [
            ["Historical Cost (Invoice)", ans_str, "**MANDATORY (Historical Cost Rule)**: Objective, verifiable, supported by voucher"],
            ["Market Appraisal Value", rand_fmt(market_val), "Subjective estimate; cannot be entered in asset account without revaluation reserve"],
        ],
    )
    worked = (
        f"**Historical Cost Principle Application for {comp}:**\n\n"
        f"{table}\n\n"
        f"- Assets are recorded at their **original purchase price ({ans_str})**.\n"
        "- **Rationale:** Historical cost is objective and verifiable through source documents (deeds of sale, bank transfers). "
        "Appraisal values ({rand_fmt(market_val)}) are subjective estimates that fluctuate with market sentiment."
    )
    hints = make_hints(
        "Does the historical cost principle record the original price or current market value?",
        "Historical cost requires assets to be shown at original purchase cost.",
        f"Evaluate Historical Cost carefully and verify the Rand or percentage value.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_32(seed: int | None = None) -> Dict[str, Any]:
    """32_gaap_prudence_conservatism_principle_application."""
    r = random.Random(seed)
    sub = "32_gaap_prudence_conservatism_principle_application"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"The board of directors of {comp} is finalizing financial disclosures for the year. "
        "Which action correctly applies the **Prudence (Conservatism) Principle**?"
    )
    correct = (
        "Exercising caution when making accounting estimates: Anticipating and recognizing probable future losses and expenses immediately, "
        "while recognizing potential revenues only when realized, ensuring assets are not overstated and liabilities are not understated."
    )
    wrongs = [
        "Anticipating future sales revenue from potential contracts and recording them as realized profit immediately.",
        "Overstating company property values on the Balance Sheet to make the firm appear more creditworthy to banks.",
        "Hiding business expenses in secret reserves to show an artificially lower tax liability to SARS.",
        "Writing down all company assets to zero Rand to eliminate all financial accountability.",
        "Assuming that the business will enter liquidation next month without evidence.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Prudence Principle for {comp}:**\n\n"
        "- **Prudence (Conservatism):** When uncertainty exists, choose the valuation that is least likely to overstate assets/income "
        "or understate liabilities/expenses.\n"
        "- **Practical CAPS Examples:**\n"
        "  1. Creating a **Provision for Bad Debts** to anticipate debtors who may default.\n"
        "  2. Valuing inventory at the **lower of cost and net realisable value (NRV)**.\n"
        "  3. Refusing to recognize potential profits on legal claims until final court judgment is handed down."
    )
    hints = make_hints(
        "Does prudence mean being cautious about overstating profits and assets?",
        "Recognize expected losses immediately; recognize gains only when realized.",
        "Exercise caution: Record probable losses immediately; do not overstate assets.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_33(seed: int | None = None) -> Dict[str, Any]:
    """33_gaap_matching_principle_accrual_basis."""
    r = random.Random(seed)
    sub = "33_gaap_matching_principle_accrual_basis"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"Why does {comp} adjust its accounts at financial year-end for accrued expenses, prepaid expenses, "
        "and depreciation according to the **Matching Principle**?"
    )
    correct = (
        "To ensure that all expenses incurred in generating the revenues of the financial year are matched and subtracted "
        "from those revenues in the same accounting period, regardless of when cash was actually paid or received."
    )
    wrongs = [
        "To ensure that cash in the bank exactly matches total shareholders' equity at year-end.",
        "To match company tax payments with the personal income tax of the chief executive officer.",
        "To ensure that credit sales match cash sales in a 50/50 ratio.",
        "To match fixed asset depreciation with the commercial interest rate set by the Reserve Bank.",
        "To avoid paying audit fees to independent external chartered accountants.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Matching Principle Application for {comp}:**\n\n"
        "- **The Rule:** Incomes and the expenses incurred to earn that income must be matched in the **same financial period**.\n"
        "- **Accrual Basis Connection:** Underpins all year-end adjustments:\n"
        "  • Accrued expenses are added because the service was consumed this year.\n"
        "  • Prepaid expenses are subtracted because the benefit belongs to next year.\n"
        "  • Depreciation matches the cost of using fixed assets against the revenues they helped generate."
    )
    hints = make_hints(
        "What does 'matching' revenues and expenses mean?",
        "Expenses incurred to earn revenue must be reported in the same period as that revenue.",
        "Expenses incurred must be matched against revenues earned in the same period.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_34(seed: int | None = None) -> Dict[str, Any]:
    """34_gaap_going_concern_assumption_application."""
    r = random.Random(seed)
    sub = "34_gaap_going_concern_assumption_application"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"Under what fundamental GAAP assumption does {comp} prepare its annual financial statements, "
        "and how does this justify showing fixed assets at carrying value rather than forced liquidation (scrap) value?"
    )
    correct = (
        "The Going Concern Assumption; It assumes the business will continue operations for the foreseeable future, "
        "meaning assets are held to generate ongoing revenue rather than to be sold off in immediate liquidation."
    )
    wrongs = [
        "The Liquidation Assumption; It assumes the company will close down every 12 months and re-incorporate under a new name.",
        "The Materiality Assumption; It allows directors to omit all liabilities from the published Balance Sheet.",
        "The Cash Basis Rule; It assumes zero credit transactions will ever be settled by debtors.",
        "The Entity Principle; It assumes all assets belong personally to the chairman of the board.",
        "The Prudence Rule; It requires all assets to be written down to zero Rand immediately upon acquisition.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Going Concern Assumption for {comp}:**\n\n"
        "- **Definition:** The presumption that an enterprise has neither the intention nor the need to liquidate or curtail "
        "materially the scale of its operations in the foreseeable future (at least 12 months).\n"
        "- **Significance:** Justifies valuing non-current assets at **historical cost less accumulated depreciation**, "
        "rather than distress liquidation break-up values."
    )
    hints = make_hints(
        "Does the business plan to stay open or close down tomorrow?",
        "Going concern assumes the business will continue operating indefinitely.",
        "Going Concern Assumption: Business continues indefinitely; assets valued at carrying cost.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_35(seed: int | None = None) -> Dict[str, Any]:
    """35_gaap_materiality_concept_application."""
    r = random.Random(seed)
    sub = "35_gaap_materiality_concept_application"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    item_cost = r.choice([120, 180, 250, 350])
    item_name = r.choice(["heavy-duty paper punch", "desk calculator", "wastepaper bin", "stapler"])

    q = (
        f"{comp} purchased a {item_name} costing {rand_fmt(item_cost)} which is expected to last for five years. "
        "Instead of capitalizing it as an Equipment asset and calculating annual depreciation over five years, "
        "the accountant writes off the entire cost as Stationery Expense immediately. "
        "Which GAAP concept justifies this accounting shortcut?"
    )
    correct = (
        f"The Materiality Concept; The monetary cost ({rand_fmt(item_cost)}) is so insignificant that treating it as an "
        "operating expense will not mislead or influence the economic decisions of financial statement users."
    )
    wrongs = [
        "The Historical Cost Principle; It strictly forces all assets to be depreciated over a minimum of 20 years.",
        "The Business Entity Principle; It allows directors to take company calculators home for personal family use.",
        "The Consistency Principle; It requires all stationery items to be listed on the JSE stock exchange.",
        "The Going Concern Assumption; It assumes the paper punch will be destroyed at the end of the month.",
        "The Realisation Principle; It prohibits recording expenses until cash is withdrawn from petty cash.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Materiality Concept for {comp}:**\n\n"
        f"- An item is **material** if its omission or misstatement could influence the economic decisions of users.\n"
        f"- A {item_name} costing {rand_fmt(item_cost)} is trivial (immaterial) in the context of a company with millions in turnover.\n"
        "- Expensing it immediately saves administrative and depreciation tracking costs without distorting the true financial picture."
    )
    hints = make_hints(
        "Is R150 significant enough to change an investor's decision in a large company?",
        "Trivial amounts do not justify complicated depreciation calculations.",
        "Materiality Concept: Insignificant items can be expensed immediately to avoid administrative burden.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_36(seed: int | None = None) -> Dict[str, Any]:
    """36_gaap_business_entity_rule_application."""
    r = random.Random(seed)
    sub = "36_gaap_business_entity_rule_application"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"The managing director of {comp} used the company corporate credit card to pay for a private family holiday overseas. "
        "How should the accountant record this payment according to the **Business Entity Principle**?"
    )
    correct = (
        "Debit the director's personal Drawings / Loan account and Credit Bank; "
        "the expense must NOT be recorded as a business operating expense because the business is a separate financial entity."
    )
    wrongs = [
        "Debit Travel and Entertainment Expense in the Income Statement to claim a company tax deduction from SARS.",
        "Debit Goodwill under Intangible Assets and Credit Stated Capital.",
        "Debit Marketing and Public Relations Expense because directors represent the corporate brand at all times.",
        "Ignore the transaction completely because corporate credit card balances are exempt from audit scrutiny.",
        "Debit Land and Buildings and Credit Retained Income.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Business Entity Rule for {comp}:**\n\n"
        "- **The Rule:** The business is treated as a separate financial entity distinct from its owners or directors.\n"
        "- Personal expenses paid with company funds must be charged to **Drawings** (sole trader/partnership) or "
        "a **Director's Loan Account** (company).\n"
        "- Recording personal holidays as business expenses is illegal and breaches the business entity rule."
    )
    hints = make_hints(
        "Is the director's family holiday a legitimate business expense?",
        "The business is separate from the individual; personal costs must be treated as drawings/loans.",
        "Debit Drawings / Director Loan; Credit Bank (never claim personal costs as business expenses).",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_37(seed: int | None = None) -> Dict[str, Any]:
    """37_gaap_consistency_principle_application."""
    r = random.Random(seed)
    sub = "37_gaap_consistency_principle_application"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"Why must {comp} adhere to the **Consistency Principle** by using the same depreciation method (e.g. straight-line) "
        "and inventory valuation method (e.g. FIFO) from one financial year to the next?"
    )
    correct = (
        "To enable stakeholders to compare financial performance and position meaningfully across consecutive years, "
        "preventing management from arbitrarily manipulating reported net profit by switching methods."
    )
    wrongs = [
        "Because South African company law forbids businesses from ever buying new models of vehicles.",
        "To guarantee that the company's bank balance will remain identical at the end of every financial quarter.",
        "To eliminate the requirement to submit annual corporate tax returns to the South African Revenue Service.",
        "Because changing any accounting method automatically triggers immediate liquidation of company assets.",
        "To ensure that all employees receive the exact same salary regardless of job description.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Consistency Principle Application for {comp}:**\n\n"
        "- **Consistency:** Requires that the same accounting treatment and procedures be followed for similar items over time.\n"
        "- **Primary Objective:** Comparability. Users of financial statements must be able to track trends and evaluate "
        "real economic performance without distortions caused by fluctuating accounting policies."
    )
    hints = make_hints(
        "Why is it important to use the same rules each year when comparing profit trends?",
        "Comparability requires consistent application of policies across accounting periods.",
        "Ensures comparability of financial results across years; prevents profit manipulation.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_38(seed: int | None = None) -> Dict[str, Any]:
    """38_king_iv_ethical_foundations_integrity_and_competence."""
    r = random.Random(seed)
    sub = "38_king_iv_ethical_foundations_integrity_and_competence"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"Under the **King IV Report on Corporate Governance**, how is the governing body (Board of Directors) of {comp} "
        "expected to demonstrate ethical leadership?"
    )
    correct = (
        "By leading with integrity, competence, responsibility, accountability, fairness, and transparency, "
        "ensuring that the company's strategy creates sustainable value without compromising ethical standards."
    )
    wrongs = [
        "By maximizing short-term dividend payouts to executive directors at the expense of employee safety.",
        "By concealing environmental pollution fines from public disclosures to protect share prices.",
        "By appointing family relatives of the CEO to executive positions without open merit interviews.",
        "By paying cash bribes to municipal officials to expedite rezoning permits for company properties.",
        "By replacing independent external auditors with internal bookkeepers who do not question management decisions.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**King IV Ethical Leadership for {comp}:**\n\n"
        "- **Principle 1 of King IV:** The governing body should lead ethically and effectively.\n"
        "- **Core Ethical Characteristics:**\n"
        "  1. **Integrity:** Honest, truthful reporting and zero tolerance for corruption.\n"
        "  2. **Competence:** Acting with knowledge, skill, and diligent oversight.\n"
        "  3. **Responsibility:** Assuming stewardship of the company's assets and societal impact.\n"
        "  4. **Accountability:** Answering for decisions to all stakeholders."
    )
    hints = make_hints(
        "What are the core ethical characteristics required of directors by King IV?",
        "Integrity, competence, responsibility, accountability, fairness, and transparency.",
        "Leading ethically with integrity, competence, accountability, and transparency.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_39(seed: int | None = None) -> Dict[str, Any]:
    """39_king_iv_transparency_and_full_disclosure."""
    r = random.Random(seed)
    sub = "39_king_iv_transparency_and_full_disclosure"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"{comp} faces a significant pending environmental lawsuit that could result in substantial penalties. "
        "According to the King IV principle of **Transparency**, how should the board handle this information in the annual report?"
    )
    correct = (
        "Fully disclose the nature of the contingent liability, legal circumstances, and potential financial impact in the notes "
        "to the financial statements, allowing stakeholders to make informed assessments."
    )
    wrongs = [
        "Omit all mention of the lawsuit to prevent the company's JSE share price from declining.",
        "Classify the lawsuit as a Trade Secret and delete all email correspondence regarding the matter.",
        "Record the potential fine as an immediate cash dividend payable exclusively to major institutional shareholders.",
        "Pay an off-the-books cash settlement using unrecorded petty cash funds to keep the issue secret.",
        "Transfer the environmental liability to a defunct foreign shell company.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**King IV Transparency Standard for {comp}:**\n\n"
        "- **Transparency:** Information must be disclosed in a manner that is timely, accurate, complete, and understandable.\n"
        "- Concealing material lawsuits undermines stakeholder trust and violates IFRS contingent liability disclosure standards (IAS 37).\n"
        "- Clear, honest notes enable investors, regulators, and communities to evaluate corporate risk accurately."
    )
    hints = make_hints(
        "Does transparency mean hiding bad news or disclosing it fully in the notes?",
        "Full and frank disclosure in notes to financial statements is mandatory under King IV.",
        "Fully disclose contingent liability and potential impact in the financial notes.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_40(seed: int | None = None) -> Dict[str, Any]:
    """40_king_iv_accountability_and_board_responsibility."""
    r = random.Random(seed)
    sub = "40_king_iv_accountability_and_board_responsibility"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"In terms of King IV Corporate Governance, to whom is the Board of Directors of {comp} held **accountable**?"
    )
    correct = (
        "The board is accountable to both the company itself (shareholders) and responsible to the broader stakeholder community "
        "(employees, customers, suppliers, regulators, and the environment)."
    )
    wrongs = [
        "The board is accountable solely to the Chief Executive Officer and has no responsibility to external parties.",
        "The board is accountable exclusively to commercial banks that provide overdraft lending facilities.",
        "The board bears zero legal or ethical accountability once financial statements have been signed.",
        "The board is accountable only to trade unions and must prioritize wage hikes over company solvency.",
        "Directors are legally immune from accountability under South African corporate law.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Board Accountability under King IV for {comp}:**\n\n"
        "- **Stakeholder Inclusivity Model:** King IV advocates an inclusive stakeholder approach.\n"
        "- The board has fiduciary duties to the company, but must account for the legitimate interests of:\n"
        "  • Shareholders (capital providers)\n"
        "  • Employees (fair labor practices)\n"
        "  • Creditors & Suppliers (prompt payment)\n"
        "  • Society & Environment (sustainability and corporate citizenship)."
    )
    hints = make_hints(
        "Does modern corporate governance serve only the CEO or all stakeholders?",
        "King IV adopts an inclusive stakeholder model.",
        "Accountable to shareholders and responsible to broader stakeholders and society.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_41(seed: int | None = None) -> Dict[str, Any]:
    """41_king_iv_fairness_and_stakeholder_inclusivity."""
    r = random.Random(seed)
    sub = "41_king_iv_fairness_and_stakeholder_inclusivity"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"{comp} is reviewing its executive remuneration policy. "
        "Which remuneration decision demonstrates adherence to the King IV principle of **Fairness**?"
    )
    correct = (
        "Ensuring executive pay is fair, responsible, and transparent, tied to sustainable long-term performance targets "
        "rather than short-term gains, while addressing the wage gap with entry-level workers."
    )
    wrongs = [
        "Awarding executive directors guaranteed 100% bonuses even when the company suffers severe financial losses.",
        "Eliminating minimum wage protections for factory workers to fund luxury executive retreats.",
        "Hiding executive remuneration and share option awards in off-balance-sheet confidential trusts.",
        "Paying male directors double the salary of female directors with identical qualifications.",
        "Basing all executive bonuses on the number of workers retrenched during the financial year.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**King IV Fairness in Remuneration for {comp}:**\n\n"
        "- **Principle 14:** The governing body should ensure that the organization remunerates fairly, responsibly, and transparently.\n"
        "- **Key Tenets:**\n"
        "  1. Equitable remuneration that promotes sustainable value creation in the short, medium, and long term.\n"
        "  2. Fair treatment of all employees, addressing unjustifiable wage gaps.\n"
        "  3. Non-binding advisory shareholder votes on remuneration policy and implementation."
    )
    hints = make_hints(
        "How should executive pay be structured under King IV?",
        "Look for fair, responsible, and transparent remuneration linked to sustainable performance.",
        "Fair, responsible remuneration linked to long-term sustainability.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_42(seed: int | None = None) -> Dict[str, Any]:
    """42_king_iv_auditor_independence_and_audit_committee."""
    r = random.Random(seed)
    sub = "42_king_iv_auditor_independence_and_audit_committee"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"To maintain independence and objectivity, what does King IV prescribe regarding the composition of {comp}'s "
        "**Audit Committee** and its relationship with the external auditor?"
    )
    correct = (
        "The Audit Committee must comprise independent non-executive directors only, who oversee the appointment, independence, "
        "and effectiveness of the external auditor without executive management interference."
    )
    wrongs = [
        "The Audit Committee must be chaired by the Chief Executive Officer and staffed by branch storekeepers.",
        "The external auditor should also serve as the company's full-time marketing director to save advisory costs.",
        "The Audit Committee is strictly forbidden from meeting with external auditors under South African company law.",
        "The external auditor must own at least 25% of the company's shares to ensure alignment of interests.",
        "The Audit Committee is an optional informal gathering that produces no written minutes or reports.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Audit Committee Governance under King IV for {comp}:**\n\n"
        "- **Composition:** Exclusively **independent non-executive directors**.\n"
        "- **Mandate:**\n"
        "  1. Ensure external auditor independence (no conflicts of interest, restrictions on non-audit consulting services).\n"
        "  2. Review the integrity of the integrated annual report and financial statements.\n"
        "  3. Oversee internal financial control systems and risk management frameworks."
    )
    hints = make_hints(
        "Who must sit on the Audit Committee to guarantee objectivity?",
        "Independent non-executive directors only.",
        "Audit Committee must consist of independent non-executive directors.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_43(seed: int | None = None) -> Dict[str, Any]:
    """43_king_iv_conflict_of_interest_and_insider_trading."""
    r = random.Random(seed)
    sub = "43_king_iv_conflict_of_interest_and_insider_trading"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"A non-executive director of {comp} owns a 40% equity stake in a construction firm bidding for a major R50 million "
        f"warehouse tender with {comp}. "
        "What is the legally and ethically required action under King IV corporate governance standards?"
    )
    correct = (
        "The director must immediately declare their financial conflict of interest in writing, "
        "recuse themselves from all board discussions and tender evaluations, and abstain from voting on the contract."
    )
    wrongs = [
        "The director should use their board vote to award the contract to their own company without informing fellow directors.",
        "The director should secretly purchase additional shares in the construction company just before the announcement.",
        "The director should instruct the financial accountant to hide the tender payments under miscellaneous advertising.",
        "The director has no obligation to disclose personal investments because private business is separate from the board.",
        "The board should cancel all company accounting records to keep the contract confidential.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Conflict of Interest Protocol for {comp}:**\n\n"
        "- **Fiduciary Duty:** Directors are legally bound to avoid placing themselves in positions where personal interests "
        "conflict with their duties to the company (Companies Act 71 of 2008 & King IV).\n"
        "- **Mandatory Steps:**\n"
        "  1. Full prior declaration of personal financial interest.\n"
        "  2. Physical withdrawal (recusal) from meetings during deliberation.\n"
        "  3. Non-participation in any vote regarding the transaction."
    )
    hints = make_hints(
        "What must a director do when their own business bids for a contract with the company?",
        "Declare the conflict, recuse from discussions, and abstain from voting.",
        "Declare conflict of interest, recuse from discussions, and abstain from voting.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_44(seed: int | None = None) -> Dict[str, Any]:
    """44_king_iv_whistleblowing_and_fraud_protection."""
    r = random.Random(seed)
    sub = "44_king_iv_whistleblowing_and_fraud_protection"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"An accounts payable clerk at {comp} discovers that an executive director has created fictitious supplier profiles "
        "to embezzle company funds. "
        "What governance mechanism does King IV recommend to protect and encourage the reporting of this financial crime?"
    )
    correct = (
        "An independent, confidential, and anonymous whistleblowing hotline, backed by a robust anti-retaliation policy "
        "that protects the employee's identity and employment security under the Protected Disclosures Act."
    )
    wrongs = [
        "Requiring the clerk to confront the guilty director publicly in front of all staff members before reporting.",
        "Immediately terminating the clerk's employment contract for insubordination and breach of confidentiality.",
        "Publishing the clerk's personal phone number on the company website to invite public feedback.",
        "Instructing internal auditors to destroy all invoices related to the fictitious suppliers.",
        "Ignoring the report because junior clerks have no right to question director transactions.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Whistleblowing Governance for {comp}:**\n\n"
        "- **King IV Governance Expectation:** The governing body must foster an ethical culture with zero tolerance for fraud.\n"
        "- **Whistleblowing Framework:**\n"
        "  1. Independent external hotline (toll-free, 24/7, anonymous).\n"
        "  2. Protection against occupational detriment (dismissal, harassment) under the South African Protected Disclosures Act.\n"
        "  3. Independent forensic investigation overseen directly by the Audit Committee."
    )
    hints = make_hints(
        "How can an employee safely report fraud without fear of being fired?",
        "Anonymous, confidential whistleblowing hotline with anti-retaliation protection.",
        "Confidential, anonymous whistleblowing hotline with anti-retaliation protection.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_45(seed: int | None = None) -> Dict[str, Any]:
    """45_king_iv_social_and_ethics_committee_mandate."""
    r = random.Random(seed)
    sub = "45_king_iv_social_and_ethics_committee_mandate"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"Under South African corporate law and King IV, what is the primary mandate of {comp}'s "
        "**Social and Ethics Committee**?"
    )
    correct = (
        "To monitor and report on the company's performance regarding social and economic development, good corporate citizenship, "
        "environmental sustainability, consumer relations, employment equity, and anti-corruption compliance."
    )
    wrongs = [
        "To calculate weekly sales commission bonuses and approve staff annual leave applications across retail branches.",
        "To set daily retail selling prices for trading stock and negotiate bulk trade discounts with suppliers.",
        "To prepare daily source document journal vouchers for petty cash expenditures and bank reconciliations.",
        "To manage the scheduled mechanical maintenance and fuel logbooks of company delivery motor vehicles.",
        "To decide which political parties and external lobbying groups the company will fund during election years.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Social and Ethics Committee Mandate for {comp}:**\n\n"
        "- **Statutory Mandate (Companies Act Reg 43 & King IV):**\n"
        "  1. **Social & Economic Development:** Anti-corruption, B-BBEE, employment equity.\n"
        "  2. **Corporate Citizenship:** Promotion of equality, community development, charitable donations.\n"
        "  3. **Environment, Health & Safety:** Impact of company operations on public health and natural environment.\n"
        "  4. **Consumer Relationships:** Advertising standards, consumer protection, fair pricing."
    )
    hints = make_hints(
        "What broad social and ethical areas does this committee oversee?",
        "Corporate citizenship, environmental impact, employment equity, and anti-corruption.",
        "Monitors corporate citizenship, environment, employment equity, and ethics.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


# =====================================================================
# ARCHETYPES 46–50: SYNTHESIS, AUDIT REPORT OPINIONS & MASTER CASE
# =====================================================================


def arch_46(seed: int | None = None) -> Dict[str, Any]:
    """46_evaluating_internal_control_failures_through_gaap_lens."""
    r = random.Random(seed)
    sub = "46_evaluating_internal_control_failures_through_gaap_lens"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"At {comp}, the warehouse manager neglected to conduct any physical stocktaking at financial year-end, "
        "relying solely on computer estimates. "
        "Which fundamental GAAP principle and qualitative characteristic of financial reporting is violated by this internal control failure?"
    )
    correct = (
        "The Prudence Principle and Faithful Representation; Without a physical count, trading stock deficits cannot be detected, "
        "leading to an unverified, potentially overstated inventory asset on the Balance Sheet."
    )
    wrongs = [
        "The Historical Cost Principle; Omitting a stock count means assets cannot be depreciated.",
        "The Business Entity Principle; Omitting a stock count converts the company into a partnership.",
        "The Realisation Principle; Omitting a stock count forces the company to trade strictly on barter.",
        "The Money Measurement Concept; It makes it illegal to express figures in South African Rand.",
        "No principle is violated because physical stock counts are optional under IFRS rules.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Control Failure & GAAP Analysis for {comp}:**\n\n"
        "- **Control Breakdown:** Failure to count physical inventory at year-end.\n"
        "- **GAAP / IFRS Breach:**\n"
        "  • **Prudence:** Exercising caution requires verifying that assets actually exist and are not damaged/lost.\n"
        "  • **Faithful Representation:** Financial statements must be complete, neutral, and free from error. "
        "Relying on unverified computer figures risks material misstatement."
    )
    hints = make_hints(
        "Does unverified inventory violate the requirement that reports be truthful and cautious?",
        "Prudence and Faithful Representation require physical verification of inventory assets.",
        "Violates Prudence and Faithful Representation by risking overstated assets.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_47(seed: int | None = None) -> Dict[str, Any]:
    """47_evaluating_creative_accounting_and_earnings_manipulation."""
    r = random.Random(seed)
    sub = "47_evaluating_creative_accounting_and_earnings_manipulation"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"To meet earnings targets and secure performance bonuses, the finance director of {comp} records invoices for "
        "merchandise delivered in the next financial year as sales in the current year (premature revenue recognition). "
        "What accounting violation has occurred, and how does this affect the financial statements?"
    )
    correct = (
        "A breach of the Realisation (Revenue Recognition) and Matching Principles; "
        "Sales, Net Profit, and Trade Receivables are artificially overstated in the current year, "
        "misleading investors and presenting a distorted picture of corporate performance."
    )
    wrongs = [
        "A legitimate application of the Going Concern Assumption to reflect anticipated next-year business expansion in current profits.",
        "A standard commercial trade discount adjustment that reduces Debtors Control while having zero effect on reported net profit.",
        "A legally required conservative year-end adjustment under the Prudence Principle to anticipate future cash receipts.",
        "An acceptable materiality shortcut permitted under IFRS that reduces the company's administrative tax compliance costs.",
        "A non-cash accrual transaction that increases current liabilities while keeping reported net profit completely unchanged.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Creative Accounting Analysis for {comp}:**\n\n"
        "- **The Violation:** Recording sales before performance obligations are satisfied and ownership risks are transferred.\n"
        "- **Accounting Principles Breached:**\n"
        "  1. **Realisation Principle:** Revenue is only recognized when earned.\n"
        "  2. **Matching Principle:** Current year revenues are inflated by future year sales.\n"
        "- **Impact:** Artificially inflates Current Assets, Gross Profit, and Net Profit."
    )
    hints = make_hints(
        "Can a business record a sale before the customer has received the goods?",
        "Revenue can only be recognized when earned; premature recognition overstates profit.",
        "Breaches Realisation and Matching Principles; overstates profit and receivables.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_48(seed: int | None = None) -> Dict[str, Any]:
    """48_comprehensive_accounting_equation_tabular_synthesis."""
    r = random.Random(seed)
    sub = "48_comprehensive_accounting_equation_tabular_synthesis"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    # Three transactions:
    # 1. Paid rent by cheque: R10 000 (A: -10k, O: -10k, L: 0)
    # 2. Bought stock on credit: R40 000 (A: +40k, O: 0, L: +40k)
    # 3. Settled creditor of R15 000 with R1 000 discount (A: -14k, O: +1k, L: -15k)
    # Cumulative:
    # Assets: -10k + 40k - 14k = +16 000
    # Equity: -10k + 0 + 1k = -9 000
    # Liabilities: 0 + 40k - 15k = +25 000
    # Equation: +16k = -9k + 25k (16k = 16k)
    net_a = 16000
    net_o = -9000
    net_l = 25000

    q = (
        f"{comp} completes three consecutive transactions during the day:\n"
        "1. Paid office rent of R10 000 by EFT.\n"
        "2. Purchased trading stock of R40 000 on credit from suppliers.\n"
        "3. Settled a creditor's account of R15 000 by paying R14 000 cash, receiving a R1 000 discount.\n"
        "Calculate the **cumulative net effect** of all three transactions on the Accounting Equation ($A = O + L$)."
    )
    ans_str = f"Assets: +{rand_fmt(net_a)} | Equity: {rand_fmt(net_o)} | Liabilities: +{rand_fmt(net_l)}"
    wrongs = [
        f"Assets: +{rand_fmt(net_a + 5000)} | Equity: {rand_fmt(net_o)} | Liabilities: +{rand_fmt(net_l + 5000)}",
        f"Assets: {rand_fmt(net_o)} | Equity: +{rand_fmt(net_a)} | Liabilities: +{rand_fmt(net_l)}",
        f"Assets: +{rand_fmt(30000)} | Equity: {rand_fmt(-10000)} | Liabilities: +{rand_fmt(40000)}",
        f"Assets: +{rand_fmt(net_a)} | Equity: +{rand_fmt(abs(net_o))} | Liabilities: +{rand_fmt(net_l)}",
        f"Assets: 0 | Equity: 0 | Liabilities: 0",
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Transaction", "$A =$", "$O +$", "$L$"],
        [
            ["1. Paid office rent", "-R10 000", "-R10 000", "0"],
            ["2. Bought stock on credit", "+R40 000", "0", "+R40 000"],
            ["3. Settled creditor with discount", "-R14 000", "+R1 000", "-R15 000"],
            ["**Cumulative Total**", f"**+{rand_fmt(net_a)}**", f"**{rand_fmt(net_o)}**", f"**+{rand_fmt(net_l)}**"],
        ],
    )
    worked = (
        f"**Cumulative Equation Synthesis for {comp}:**\n\n"
        f"{table}\n\n"
        f"1. Assets: −R10 000 + R40 000 − R14 000 = **+{rand_fmt(net_a)}**.\n"
        f"2. Equity: −R10 000 + 0 + R1 000 = **{rand_fmt(net_o)}**.\n"
        f"3. Liabilities: 0 + R40 000 − R15 000 = **+{rand_fmt(net_l)}**.\n"
        f"4. Verification: $A (+{rand_fmt(net_a)}) = O ({rand_fmt(net_o)}) + L (+{rand_fmt(net_l)}) = +{rand_fmt(net_a)}$. Equation holds!"
    )
    hints = make_hints(
        "Calculate the column totals for Assets, Equity, and Liabilities across the 3 transactions.",
        "Assets = −10k + 40k − 14k; Equity = −10k + 1k; Liabilities = +40k − 15k.",
        f"{ans_str}.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=net_a, equity=abs(net_o), liabilities=net_l)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_49(seed: int | None = None) -> Dict[str, Any]:
    """49_auditor_report_opinion_classification_unqualified_vs_qualified."""
    r = random.Random(seed)
    sub = "49_auditor_report_opinion_classification_unqualified_vs_qualified"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"The independent external auditors have completed their statutory audit of {comp}'s financial statements. "
        "Which of the following correctly pairs an **Auditor's Report Opinion** with its professional accounting meaning?"
    )
    correct = (
        "Unqualified (Clean) Opinion: The financial statements fairly present, in all material respects, the financial position "
        "and performance of the company in accordance with IFRS and the Companies Act."
    )
    wrongs = [
        "Qualified Opinion: The auditors certify that the company has committed severe criminal tax fraud.",
        "Unqualified Opinion: The auditors were completely unqualified and lacked the competence to audit the books.",
        "Disclaimer of Opinion: The auditors confirm that all company assets are flawless and free from any debt.",
        "Adverse Opinion: The financial statements contain minor spelling errors that have zero financial impact.",
        "Clean Opinion: The company is guaranteed to never experience bankruptcy or cash flow shortages.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Audit Opinion Type", "Audit Finding", "Implication for Stakeholders"],
        [
            ["**Unqualified (Clean)**", "Fair presentation in all material respects under IFRS", "**High confidence**; reliable records"],
            ["**Qualified ('Except for')**", "Material misstatement in a specific isolated area", "Users must exercise caution regarding noted issue"],
            ["**Adverse**", "Material and pervasive misstatements throughout", "Statements are **misleading and unreliable**"],
            ["**Disclaimer of Opinion**", "Auditors unable to obtain sufficient audit evidence", "Auditors express no opinion; severe scope limitation"],
        ],
    )
    worked = (
        f"**Audit Opinion Classification Framework for {comp}:**\n\n"
        f"{table}\n\n"
        "- An **Unqualified Opinion** is the best possible audit outcome, confirming that the statements are free from material misstatements.\n"
        "- Note the common misconception: 'Unqualified' does *not* mean incompetent auditors; it means an unmodified, clean opinion."
    )
    hints = make_hints(
        "What does an 'unqualified' audit report mean in professional accounting?",
        "An unqualified report is a clean report confirming fair presentation under IFRS.",
        "Unqualified Opinion = Clean opinion confirming fair presentation in all material respects.",
    )
    diag = build_gaap_governance_pyramid_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_50(seed: int | None = None) -> Dict[str, Any]:
    """50_master_comprehensive_basic_concepts_case_study."""
    r = random.Random(seed)
    sub = "50_master_comprehensive_basic_concepts_case_study"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    # Master scenario:
    # 1. Total assets: R2 500 000
    # 2. Total liabilities: R900 000
    # 3. Owner's Equity = R1 600 000
    # 4. Sales: R1 200 000 with a 50% markup on cost -> COS = R800 000
    # 5. Gross profit = R400 000
    # 6. Unpaid water bill of R15 000 (Accrued expense -> Current liability)
    # 7. Unearned tenant rent of R25 000 (Deferred income -> Current liability)
    # Total Current Liabilities adjustments = R15k + R25k = R40k.
    tot_assets = 2500000
    tot_liab = 900000
    equity = tot_assets - tot_liab  # 1600000
    sales = 1200000
    cos = 800000  # 50% markup: 800k * 1.5 = 1.2m
    gp = 400000

    q = (
        f"{comp} ({city}) presents the following master summary at year-end on 28 February:\n"
        f"• Total Assets: {rand_fmt(tot_assets)} | Total Liabilities: {rand_fmt(tot_liab)}\n"
        f"• Total Sales: {rand_fmt(sales)} with a consistent mark-up of 50% on cost\n"
        "• Year-end adjustments not yet recorded:\n"
        "  1. Municipal electricity bill owing for February: R15 000\n"
        "  2. Tenant paid R25 000 rent in advance for March (next financial year)\n"
        "Calculate (1) the pre-adjustment Owner's Equity, (2) the Cost of Sales, and "
        "(3) the total increase in Current Liabilities resulting from the year-end adjustments."
    )
    ans_str = (
        f"Equity: {rand_fmt(equity)} | Cost of Sales: {rand_fmt(cos)} | Increase in Current Liabilities: R40 000"
    )
    wrongs = [
        f"Equity: {rand_fmt(tot_assets + tot_liab)} | Cost of Sales: {rand_fmt(cos)} | Increase in Current Liabilities: R40 000",
        f"Equity: {rand_fmt(equity)} | Cost of Sales: {rand_fmt(600000)} | Increase in Current Liabilities: R15 000",
        f"Equity: {rand_fmt(equity)} | Cost of Sales: {rand_fmt(cos)} | Increase in Current Liabilities: R10 000",
        f"Equity: {rand_fmt(equity - 40000)} | Cost of Sales: {rand_fmt(cos + 40000)} | Increase in Current Liabilities: R25 000",
        f"Equity: {rand_fmt(tot_liab)} | Cost of Sales: {rand_fmt(cos)} | Increase in Current Liabilities: R40 000",
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Calculation Element", "Formula / Derivation", "Computation", "Result"],
        [
            ["1. Owner's Equity", "Assets (A) − Liabilities (L)", f"{rand_fmt(tot_assets)} − {rand_fmt(tot_liab)}", rand_fmt(equity)],
            ["2. Cost of Sales", "Sales × 100 ÷ 150", f"{rand_fmt(sales)} × 100 ÷ 150", rand_fmt(cos)],
            ["3. Accrued Electricity", "Owing at year-end -> Current Liability", "R15 000", "R15 000"],
            ["4. Deferred Rent Income", "Received in advance -> Current Liability", "R25 000", "R25 000"],
            ["**Total Current Liabilities Increase**", "Accrued Expense + Deferred Income", "R15 000 + R25 000", "**R40 000**"],
        ],
    )
    worked = (
        f"**Master Case Study Solution for {comp}:**\n\n"
        f"{table}\n\n"
        f"1. **Owner's Equity:** {rand_fmt(tot_assets)} − {rand_fmt(tot_liab)} = **{rand_fmt(equity)}**.\n"
        f"2. **Cost of Sales:** {rand_fmt(sales)} × 100/150 = **{rand_fmt(cos)}**.\n"
        f"3. **Current Liabilities Increase:**\n"
        "   • Accrued electricity: R15 000 (Trade and other payables)\n"
        "   • Deferred rent income: R25 000 (Trade and other payables)\n"
        "   • Total increase = R15 000 + R25 000 = **R40 000**."
    )
    hints = make_hints(
        "Equity = Assets − Liabilities.",
        f"Evaluate Cost of Sales = Sales ({rand_fmt(sales)}) × 100/150 carefully and verify the Rand or percentage value.",
        f"{ans_str}.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=tot_assets, equity=equity, liabilities=tot_liab)
    return finish(sub, q, opts, idx, worked, hints, diag)


BUILDERS_26_50: Dict[str, Callable[[int | None], Dict[str, Any]]] = {
    "26_transaction_analysis_settlement_from_debtor_with_discount": arch_26,
    "27_transaction_analysis_bad_debt_written_off": arch_27,
    "28_transaction_analysis_owner_merchandise_drawings": arch_28,
    "29_transaction_analysis_interest_on_bank_overdraft": arch_29,
    "30_trial_balance_structure_balance_sheet_vs_nominal_accounts": arch_30,
    "31_gaap_historical_cost_principle_application": arch_31,
    "32_gaap_prudence_conservatism_principle_application": arch_32,
    "33_gaap_matching_principle_accrual_basis": arch_33,
    "34_gaap_going_concern_assumption_application": arch_34,
    "35_gaap_materiality_concept_application": arch_35,
    "36_gaap_business_entity_rule_application": arch_36,
    "37_gaap_consistency_principle_application": arch_37,
    "38_king_iv_ethical_foundations_integrity_and_competence": arch_38,
    "39_king_iv_transparency_and_full_disclosure": arch_39,
    "40_king_iv_accountability_and_board_responsibility": arch_40,
    "41_king_iv_fairness_and_stakeholder_inclusivity": arch_41,
    "42_king_iv_auditor_independence_and_audit_committee": arch_42,
    "43_king_iv_conflict_of_interest_and_insider_trading": arch_43,
    "44_king_iv_whistleblowing_and_fraud_protection": arch_44,
    "45_king_iv_social_and_ethics_committee_mandate": arch_45,
    "46_evaluating_internal_control_failures_through_gaap_lens": arch_46,
    "47_evaluating_creative_accounting_and_earnings_manipulation": arch_47,
    "48_comprehensive_accounting_equation_tabular_synthesis": arch_48,
    "49_auditor_report_opinion_classification_unqualified_vs_qualified": arch_49,
    "50_master_comprehensive_basic_concepts_case_study": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

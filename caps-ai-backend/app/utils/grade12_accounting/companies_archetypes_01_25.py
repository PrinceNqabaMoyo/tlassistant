"""Grade 12 Accounting: Companies & Corporate Governance — Archetypes 01 to 25.

Covers:
- Company Concepts, Governance & Legal Framework (01–15)
- Share Capital Issues & Buy-Back Accounting (16–25)

Strictly grounded in curriculum_docs_auto/Accounting_Gr12/Term 1/01. Companies.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.companies_common import (
    COMPANIES,
    build_audit_opinions_pyramid_svg,
    build_note_7_8_equity_bridge_svg,
    build_share_buyback_split_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
)


# =====================================================================
# 01–15: COMPANY CONCEPTS, GOVERNANCE & LEGAL FRAMEWORK
# =====================================================================

def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Public Company (Ltd) vs Private Company (Pty Ltd) vs Partnership."""
    r = random.Random(seed)
    company, desc, city = pick(r, COMPANIES)

    q_text = (
        f"**{company}** in {city} is registered as a public company offering {desc}. "
        f"Which statement best distinguishes a **Public Company (Ltd)** from a **Private Company (Pty Ltd)** "
        f"and a **Partnership** under South African law?"
    )

    options = [
        "A public company may offer shares to the general public and list on the JSE to raise capital; it has separate legal personality, limited liability for shareholders, and requires an independent annual audit under the Companies Act.",
        "A public company is owned by between 2 and 20 partners who are jointly and severally liable for all business debts.",
        "A public company cannot invite the public to subscribe for shares and is restricted to a maximum of 50 shareholders.",
        "A public company does not have legal personality and dissolves automatically whenever a shareholder passes away.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "A public company may offer shares to the general public and list on the JSE to raise capital; it has separate legal personality, limited liability for shareholders, and requires an independent annual audit under the Companies Act."
    )

    worked = (
        f"**Distinction of Public Company (Ltd)**\n\n"
        f"- **Public Offering**: Can invite the public to buy shares through a prospectus and trade on the Johannesburg Stock Exchange (JSE).\n"
        f"- **Legal Personality**: Entity exists separately from shareholders with perpetual succession.\n"
        f"- **Liability**: Limited liability protects shareholders' private assets.\n"
        f"- **Audit**: Mandatory external audit under the Companies Act 71 of 2008."
    )

    hints = make_hints(
        "Can a public company invite the public to buy shares?",
        "Recall that public companies can list on the JSE and must publish audited financial statements.",
        worked,
    )

    d_spec = build_audit_opinions_pyramid_svg(r, company_name=company)
    return finish("01_public_vs_private_company_and_partnership", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Separation of ownership and control (Shareholders vs Directors)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"A fundamental characteristic of **{company}** is the **separation of ownership and control**. "
        f"Which statement correctly defines the roles and relationship between **Shareholders** and **Directors**?"
    )

    options = [
        "Shareholders are the owners who contribute equity capital and elect Directors at the AGM; Directors are appointed to manage operations and owe fiduciary duties to act in good faith and in the company's best interests.",
        "Directors own 100% of the company's assets and distribute profits to shareholders purely at their personal whim without accountability.",
        "Shareholders manage the daily department operations, while Directors only vote on minor administrative policies.",
        "Shareholders and Directors are legally liable to pay company debts out of their personal bank accounts.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Shareholders are the owners who contribute equity capital and elect Directors at the AGM; Directors are appointed to manage operations and owe fiduciary duties to act in good faith and in the company's best interests."
    )

    worked = (
        f"**Separation of Ownership and Control**\n\n"
        f"1. **Shareholders (Owners)**: Provide share capital, vote on major resolutions, approve auditor appointments, and receive dividends.\n"
        f"2. **Directors (Management)**: Appointed by shareholders to formulate strategy, safeguard company assets, and manage daily trading.\n"
        f"3. **Fiduciary Duty**: Directors must act honestly, avoid conflicts of interest, and exhibit due skill and diligence."
    )

    hints = make_hints(
        "Who owns the company and who manages it daily?",
        "Shareholders own equity; Directors are elected to direct and manage operations.",
        worked,
    )

    d_spec = build_audit_opinions_pyramid_svg(r, company_name=company)
    return finish("02_separation_of_ownership_and_control", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Limited liability concept and separate legal personality."""
    r = random.Random(seed)
    company, _, city = pick(r, COMPANIES)

    q_text = (
        f"If **{company}** in {city} experiences severe trading losses and is placed into commercial liquidation with "
        f"unpaid creditor debts of R50 million, what does the concept of **Limited Liability** mean for individual shareholders?"
    )

    options = [
        "Shareholders risk losing only the amount they invested in purchasing their shares; their private personal assets (homes, cars, savings) cannot be seized to satisfy company debts.",
        "Shareholders must sell their private homes and cars to pay off the bank and trade creditors.",
        "Shareholders are sent to prison until the R50 million creditor debt is settled.",
        "Shareholders must personally pay all unpaid company taxes directly to SARS.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Shareholders risk losing only the amount they invested in purchasing their shares; their private personal assets (homes, cars, savings) cannot be seized to satisfy company debts."
    )

    worked = (
        f"**Limited Liability and Separate Legal Personality**\n\n"
        f"- **Separate Legal Entity**: The company contracts debts in its own name (e.g. Salomon v Salomon principle).\n"
        f"- **Limited Risk**: A shareholder's loss is limited to the capital invested in buying their shares.\n"
        f"- **Protection**: Creditors have no claim against the personal estate of shareholders unless fraud or reckless trading is proven under Section 424 of the Companies Act."
    )

    hints = make_hints(
        "What is the maximum amount an equity shareholder can lose if a company fails?",
        "Only the money they paid for their shares; private assets remain protected.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("03_limited_liability_and_legal_personality", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Role of regulatory bodies: CIPC, JSE, SARS, and SAICA."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"As a listed South African entity, **{company}** operates within a rigorous statutory environment. "
        f"Which pair correctly matches the regulatory body to its core mandate?"
    )

    options = [
        "CIPC: Registers companies and Memorandum of Incorporation (MOI) | JSE: Regulates listing requirements and transparent securities trading.",
        "JSE: Collects national corporate taxes | SARS: Enforces daily stock trading spreads.",
        "CIPC: Conducts external independent audits on financial statements | SAICA: Registers public trading licenses on the stock exchange.",
        "SARS: Sets the King IV corporate governance code | JSE: Determines municipal electricity tariffs.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "CIPC: Registers companies and Memorandum of Incorporation (MOI) | JSE: Regulates listing requirements and transparent securities trading."
    )

    worked = (
        f"**Regulatory Framework in South Africa**\n\n"
        f"- **CIPC (Companies and Intellectual Property Commission)**: Registers companies, deregister non-compliant entities, and receives annual returns.\n"
        f"- **JSE (Johannesburg Stock Exchange)**: Regulates listed securities, ensures market liquidity, and enforces JSE Listings Requirements.\n"
        f"- **SARS (South African Revenue Service)**: Administers corporate tax (27%), VAT, and PAYE.\n"
        f"- **SAICA / IRBA**: Professional bodies regulating chartered accountants and registered auditors."
    )

    hints = make_hints(
        "What does CIPC do? What does the JSE do?",
        "CIPC handles company registration and compliance; JSE operates the stock exchange.",
        worked,
    )

    d_spec = build_audit_opinions_pyramid_svg(r, company_name=company)
    return finish("04_regulatory_bodies_cipc_jse_sars_saica", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Internal auditor vs External (independent) auditor duties."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"In **{company}**, both internal and external auditors perform critical assurance functions. "
        f"Which statement correctly contrasts their independence, reporting lines, and primary objectives?"
    )

    options = [
        "Internal auditors are employees reporting to the Audit Committee/management to evaluate internal controls and operational efficiency; External auditors are independent professionals appointed by shareholders to express an audit opinion on whether financial statements fairly present in accordance with IFRS.",
        "Internal auditors express the official audit opinion published in the annual report; External auditors only check daily petty cash vouchers.",
        "External auditors work for the CEO and assist in compiling daily accounting journals; Internal auditors report directly to the JSE.",
        "Both internal and external auditors are personally liable for paying company tax if profits are under-declared.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Internal auditors are employees reporting to the Audit Committee/management to evaluate internal controls and operational efficiency; External auditors are independent professionals appointed by shareholders to express an audit opinion on whether financial statements fairly present in accordance with IFRS."
    )

    worked = (
        f"**Internal vs External Auditor Roles**\n\n"
        f"- **Internal Auditor**: Employee/consultant; continuous review; focuses on internal control, risk mitigation, and fraud prevention; reports to Audit Committee and Board.\n"
        f"- **External Auditor**: Independent registered auditor (IRBA); annual statutory audit; expresses an independent opinion on the fair presentation of financial statements in terms of IFRS; reports to Shareholders at the AGM."
    )

    hints = make_hints(
        "Who appoints the external auditor and to whom do they report?",
        "Shareholders appoint external auditors; internal auditors assist management with controls.",
        worked,
    )

    d_spec = build_audit_opinions_pyramid_svg(r, company_name=company)
    return finish("05_internal_vs_external_auditor_roles", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Authorised share capital vs Issued share capital."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    auth_shares = r.choice([2000000, 3000000, 5000000])
    issued_shares = int(auth_shares * r.choice([0.60, 0.70, 0.75]))
    unissued_shares = auth_shares - issued_shares

    q_text = (
        f"The Memorandum of Incorporation (MOI) of **{company}** reflects:\n\n"
        f"- Authorised ordinary share capital: **{auth_shares:,}** no-par value shares\n"
        f"- Issued ordinary share capital: **{issued_shares:,}** ordinary shares\n\n"
        f"What is the maximum number of additional shares the directors may issue in the future "
        f"without amending the MOI at a shareholder general meeting?"
    )

    w1 = auth_shares + issued_shares
    w2 = issued_shares
    w3 = unissued_shares + 100000

    options = [
        f"{unissued_shares:,} shares (Authorised {auth_shares:,} - Issued {issued_shares:,})",
        f"{auth_shares:,} shares (Total authorised limit)",
        f"{w1:,} shares (Combined total)",
        f"{w2:,} shares (Current issued total)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{unissued_shares:,} shares (Authorised {auth_shares:,} - Issued {issued_shares:,})")

    worked = (
        f"**Authorised vs Issued Share Capital**\n\n"
        f"1. **Authorised Share Capital**: The maximum number of shares the company is legally permitted to issue per its MOI: **{auth_shares:,}** shares.\n"
        f"2. **Issued Share Capital**: The number of shares actually issued to shareholders for capital: **{issued_shares:,}** shares.\n"
        f"3. **Unissued (Available) Shares**: {auth_shares:,} - {issued_shares:,} = **{unissued_shares:,}** shares."
    )

    hints = make_hints(
        "Subtract issued shares from the authorised share limit.",
        "Unissued shares = Authorised shares - Issued shares.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("06_authorised_vs_issued_share_capital", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: No-par value shares (Companies Act of 2008) vs legacy par value shares."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"Under the South African Companies Act 71 of 2008, all newly formed companies must issue "
        f"**shares of no par value**. What is the key accounting implication of no-par value shares "
        f"when issuing new shares at varying market prices over time?"
    )

    options = [
        "There is no nominal par value and no separate Share Premium account; the full proceeds of each share issue are credited directly to the Ordinary Share Capital account.",
        "Shares must always be issued at exactly R1.00 per share regardless of market valuation.",
        "Any amount received above R1.00 must be credited to a separate Share Premium account.",
        "Companies are prohibited from raising equity capital after their founding year.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "There is no nominal par value and no separate Share Premium account; the full proceeds of each share issue are credited directly to the Ordinary Share Capital account."
    )

    worked = (
        f"**No-Par Value Shares under Companies Act 2008**\n\n"
        f"- **Historical Par Value**: Previously, shares had an arbitrary nominal value (e.g. R1.00), and issues above par created a 'Share Premium' account.\n"
        f"- **Modern Regime**: Shares have no par value. All proceeds from share issues flow directly into **Ordinary Share Capital**.\n"
        f"- **Weighted Average**: Each new issue updates the weighted average issue price per share."
    )

    hints = make_hints(
        "Does the current Companies Act use a Share Premium account for new companies?",
        "No, all issue proceeds are credited directly to Ordinary Share Capital.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("07_no_par_value_shares_vs_par_value", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Market price of shares vs issue price vs book value."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    issued_shares = 1000000
    share_capital = 6000000
    retained_income = 2000000
    total_equity = share_capital + retained_income  # R8 000 000
    nav_per_share = total_equity / issued_shares    # R8.00
    market_price = r.choice([10.50, 11.20, 12.00, 13.50])

    q_text = (
        f"The audited records of **{company}** reflect:\n\n"
        f"- Issued shares: **{issued_shares:,}** ordinary shares\n"
        f"- Ordinary Share Capital: **{rand_fmt(share_capital)}** (average issue price R6.00)\n"
        f"- Retained Income: **{rand_fmt(retained_income)}**\n"
        f"- Current JSE quoted market price: **R{market_price:.2f}** per share\n\n"
        f"Calculate the **Net Asset Value (NAV / Book Value) per share** and compare it with the **Market Price**."
    )

    w1 = share_capital / issued_shares  # R6.00
    w2 = nav_per_share + 2.00
    w3 = market_price

    options = [
        f"NAV per share: R{nav_per_share:.2f} | Market Price: R{market_price:.2f} (Trading at a premium due to strong investor confidence)",
        f"NAV per share: R{w1:.2f} | Market Price: R{market_price:.2f} (Omitted Retained Income)",
        f"NAV per share: R{market_price:.2f} | Market Price: R{nav_per_share:.2f} (Values inverted)",
        f"NAV per share: R{w2:.2f} | Market Price: R{market_price:.2f} (Calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"NAV per share: R{nav_per_share:.2f} | Market Price: R{market_price:.2f} (Trading at a premium due to strong investor confidence)"
    )

    worked = (
        f"**NAV per Share vs Market Price**\n\n"
        f"1. **Total Shareholders' Equity** = Share Capital ({rand_fmt(share_capital)}) + Retained Income ({rand_fmt(retained_income)}) = **{rand_fmt(total_equity)}**\n"
        f"2. **NAV per Share** = Total Equity / Issued Shares = {rand_fmt(total_equity)} / {issued_shares:,} = **R{nav_per_share:.2f}**\n"
        f"3. **Market Price (R{market_price:.2f})**: Exceeds book value because the market factors in future earnings growth, brand value, and commercial goodwill."
    )

    hints = make_hints(
        "Net Asset Value (Book Value) = Total Equity / Number of Issued Shares.",
        "Total Equity includes both Share Capital and Retained Income.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, share_capital=share_capital, retained_income=retained_income)
    return finish("08_market_price_vs_issue_price_vs_nav", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Prospectus and underwriting of share issues."""
    r = random.Random(seed)
    company, _, city = pick(r, COMPANIES)

    shares_offered = r.choice([500000, 800000, 1000000])
    issue_price = r.choice([5.00, 7.50, 8.00])
    commission_pct = r.choice([2.5, 3.0, 4.0])
    total_val = shares_offered * issue_price
    commission_amt = total_val * (commission_pct / 100)

    q_text = (
        f"To finance a new distribution hub in {city}, **{company}** issued a formal **Prospectus** offering "
        f"**{shares_offered:,}** new ordinary shares at **R{issue_price:.2f}** each. "
        f"The issue was underwritten by Rand Merchant Bank at an underwriting commission of **{commission_pct}%**.\n\n"
        f"What is the primary commercial purpose of underwriting a public share issue, and what is the underwriting commission?"
    )

    options = [
        f"The underwriter guarantees to purchase any unsubscribed shares, ensuring the company secures full capital; Commission: {rand_fmt(commission_amt)}.",
        f"The underwriter takes over full managerial control of the company; Commission: {rand_fmt(commission_amt)}.",
        f"The underwriter guarantees that share prices will double within 6 months on the JSE; Commission: {rand_fmt(commission_amt * 2)}.",
        f"Underwriting is illegal under the Companies Act of South Africa.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"The underwriter guarantees to purchase any unsubscribed shares, ensuring the company secures full capital; Commission: {rand_fmt(commission_amt)}."
    )

    worked = (
        f"**Purpose of Underwriting & Commission**\n\n"
        f"1. **Capital Guarantee**: If the public does not subscribe for all shares, the underwriter buys the shortfall, eliminating capital-raising failure risk.\n"
        f"2. **Total Issue Value**: {shares_offered:,} shares x R{issue_price:.2f} = {rand_fmt(total_val)}\n"
        f"3. **Underwriting Commission**: {rand_fmt(total_val)} x {commission_pct}% = **{rand_fmt(commission_amt)}**."
    )

    hints = make_hints(
        "Why do companies pay financial institutions to underwrite a share issue?",
        "An underwriter guarantees that all shares will be taken up.",
        worked,
    )

    d_spec = build_share_buyback_split_svg(r, company_name=company, shares_repurchased=shares_offered, buyback_price=issue_price, avg_issue_price=issue_price)
    return finish("09_prospectus_and_underwriting_of_share_issues", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Rights and privileges of ordinary shareholders."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"Ordinary shareholders are the equity risk-bearers of **{company}**. "
        f"Which of the following describes a statutory right of ordinary shareholders under the South African Companies Act?"
    )

    options = [
        "The right to attend and vote at general meetings (AGM), the right to share pro-rata in declared dividends, and pre-emptive rights to participate in rights offers before shares are offered to third parties.",
        "The right to a fixed guaranteed dividend every year regardless of company profitability.",
        "The right to personally inspect confidential employee payroll files and customer contracts at any time.",
        "The right to demand immediate refund of their share capital from the bank whenever they choose.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "The right to attend and vote at general meetings (AGM), the right to share pro-rata in declared dividends, and pre-emptive rights to participate in rights offers before shares are offered to third parties."
    )

    worked = (
        f"**Rights of Ordinary Shareholders**\n\n"
        f"1. **Voting Rights**: 1 share = 1 vote on director appointments, auditor selections, and special resolutions.\n"
        f"2. **Dividend Participation**: Right to receive declared ordinary dividends (pro-rata).\n"
        f"3. **Pre-emptive Rights**: Entitlement to subscribe for new share issues proportionally to avoid dilution.\n"
        f"4. **Residual Claim**: Entitled to surplus assets upon liquidation after all creditors are paid."
    )

    hints = make_hints(
        "Do ordinary shareholders have guaranteed dividends or voting rights?",
        "Dividends depend on profitability and director declaration; voting rights and pre-emptive rights are core shareholder rights.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("10_rights_of_ordinary_shareholders", q_text, options, ans_idx, worked, hints, d_spec)


def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Capital structure: Debt financing (loans) vs Equity financing (shares)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    equity = r.randint(400, 700) * 10000
    debt = r.randint(200, 450) * 10000
    total_capital = equity + debt
    debt_ratio = (debt / total_capital) * 100

    q_text = (
        f"**{company}** requires funding to upgrade manufacturing machinery. Its current capital structure reflects:\n\n"
        f"- Ordinary Shareholders' Equity: **{rand_fmt(equity)}**\n"
        f"- Long-term Loan (Standard Bank at 12% p.a.): **{rand_fmt(debt)}**\n\n"
        f"Calculate the **Debt-to-Total-Capital ratio** and compare the risk of debt vs equity financing."
    )

    w1 = (debt / equity) * 100
    w2 = debt_ratio + 5.0
    w3 = (equity / total_capital) * 100

    options = [
        f"Debt Ratio: {pct_fmt(debt_ratio)} | Debt entails fixed mandatory interest and repayment risk, while equity carries no mandatory repayments but dilutes ownership.",
        f"Debt Ratio: {pct_fmt(w1)} | Debt has zero financial risk because interest is tax-deductible.",
        f"Debt Ratio: {pct_fmt(w3)} | Equity represents borrowed funds repayable in 5 years.",
        f"Debt Ratio: {pct_fmt(w2)} | Calculation error.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Debt Ratio: {pct_fmt(debt_ratio)} | Debt entails fixed mandatory interest and repayment risk, while equity carries no mandatory repayments but dilutes ownership."
    )

    worked = (
        f"**Debt vs Equity Financing Analysis**\n\n"
        f"1. **Total Capital Employed** = Equity ({rand_fmt(equity)}) + Debt ({rand_fmt(debt)}) = **{rand_fmt(total_capital)}**\n"
        f"2. **Debt Ratio** = Debt / Total Capital = {rand_fmt(debt)} / {rand_fmt(total_capital)} = **{pct_fmt(debt_ratio)}**\n"
        f"3. **Risk Profile**:\n"
        f"   - **Debt**: Fixed interest must be paid even during loss-making years; default can trigger liquidation.\n"
        f"   - **Equity**: Permanent capital; dividends paid only when profits permit; no solvency bankruptcy risk."
    )

    hints = make_hints(
        "Total Capital = Shareholders' Equity + Long-term Debt.",
        "Debt ratio = Debt / Total Capital.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, share_capital=equity)
    return finish("11_capital_structure_debt_vs_equity", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Gearing / Financial risk analysis: high-geared vs low-geared capital structure."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    equity = 5000000
    debt = r.choice([2000000, 6000000])  # either low geared (0.4:1) or high geared (1.2:1)
    gearing_ratio = debt / equity
    is_high = gearing_ratio > 0.50

    q_text = (
        f"An analysis of the Balance Sheet of **{company}** shows:\n\n"
        f"- Total Shareholders' Equity: **{rand_fmt(equity)}**\n"
        f"- Non-Current Liabilities (Loans): **{rand_fmt(debt)}**\n\n"
        f"Calculate the **Debt-Equity Ratio (Gearing)** and evaluate whether the company is **high-geared** or **low-geared**."
    )

    desc_correct = "High-geared (High financial risk; highly vulnerable to interest rate hikes)" if is_high else "Low-geared (Low financial risk; conservative financing structure)"

    options = [
        f"Debt-Equity Ratio: {gearing_ratio:.2f}:1 | {desc_correct}",
        f"Debt-Equity Ratio: {1 / gearing_ratio:.2f}:1 | (Inverted ratio)",
        f"Debt-Equity Ratio: {gearing_ratio + 0.5:.2f}:1 | (Calculation error)",
        f"Debt-Equity Ratio: 1.00:1 | (Neutral gearing regardless of amounts)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Debt-Equity Ratio: {gearing_ratio:.2f}:1 | {desc_correct}")

    worked = (
        f"**Gearing (Debt-Equity Ratio) Evaluation**\n\n"
        f"1. **Debt-Equity Ratio** = Non-Current Liabilities / Shareholders' Equity = {rand_fmt(debt)} / {rand_fmt(equity)} = **{gearing_ratio:.2f}:1**\n"
        f"2. **Interpretation**:\n"
        f"   - Ratio > 0.50:1 is considered **high-geared** (the business relies significantly on borrowed funds, increasing interest burden and solvency risk).\n"
        f"   - Ratio < 0.50:1 is **low-geared** (equity dominant; low risk of default)."
    )

    hints = make_hints(
        "Debt-Equity Ratio = Non-Current Liabilities : Shareholders' Equity.",
        "Compare debt against equity: if debt is more than 50% of equity, it is typically high-geared.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, share_capital=equity)
    return finish("12_gearing_ratio_and_financial_risk", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Memorandum of Incorporation (MOI): statutory governance document."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"What is the legal standing and primary role of the **Memorandum of Incorporation (MOI)** "
        f"in the governance of **{company}**?"
    )

    options = [
        "It is the founding constitutional document of the company lodged with CIPC, defining the rights, duties, and responsibilities of shareholders and directors, as well as the number of authorised shares.",
        "It is an informal internal spreadsheet prepared weekly by the storekeeper to log stock movements.",
        "It is the tax receipt issued annually by SARS after assessment.",
        "It is a contract between the company and its primary banking provider.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "It is the founding constitutional document of the company lodged with CIPC, defining the rights, duties, and responsibilities of shareholders and directors, as well as the number of authorised shares."
    )

    worked = (
        f"**Role of the Memorandum of Incorporation (MOI)**\n\n"
        f"- **Statutory Constitution**: The MOI is the supreme internal governing document under the Companies Act 2008.\n"
        f"- **Contents**: Sets out the classes and number of authorised shares, director appointment rules, meeting quorum rules, and limitations on powers.\n"
        f"- **Registration**: Filed with CIPC upon company incorporation."
    )

    hints = make_hints(
        "What document serves as the constitution of a company?",
        "The Memorandum of Incorporation (MOI) registered with CIPC.",
        worked,
    )

    d_spec = build_audit_opinions_pyramid_svg(r, company_name=company)
    return finish("13_memorandum_of_incorporation_moi_role", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Annual General Meeting (AGM) procedure, proxy voting, appointing auditors."""
    r = random.Random(seed)
    company, _, city = pick(r, COMPANIES)

    q_text = (
        f"At the upcoming **Annual General Meeting (AGM)** of **{company}** in {city}, a shareholder unable to attend in person "
        f"wishes to exercise their voting rights. What statutory procedure is provided under the Companies Act?"
    )

    options = [
        "The shareholder may appoint a Proxy in writing to attend, speak, and vote on their behalf at the meeting.",
        "The shareholder's votes are forfeited and automatically assigned to the Chief Executive Officer.",
        "The shareholder can telephone the receptionist during the meeting to cast an unverified verbal vote.",
        "The AGM must be postponed until every single registered shareholder can physically attend.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "The shareholder may appoint a Proxy in writing to attend, speak, and vote on their behalf at the meeting."
    )

    worked = (
        f"**AGM Governance and Proxy Voting**\n\n"
        f"- **Proxy Appointment**: Under Section 58 of the Companies Act, a shareholder may appoint any individual (who need not be a shareholder) as a proxy to participate and vote.\n"
        f"- **Core AGM Agenda**: Consideration of audited financial statements, election of directors, appointment of the external auditor, and approval of the Audit Committee."
    )

    hints = make_hints(
        "What is the official term for someone appointed to vote on a shareholder's behalf?",
        "A Proxy appointed in writing.",
        worked,
    )

    d_spec = build_audit_opinions_pyramid_svg(r, company_name=company)
    return finish("14_agm_procedure_and_proxy_voting", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: King IV core governance values: Transparency, Accountability, Fairness, Responsibility."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"The Board of Directors of **{company}** pledges full adherence to the **King IV Code on Corporate Governance**. "
        f"Which choice accurately defines the four overarching governance values underpinning King IV?"
    )

    options = [
        "Transparency (clear open reporting), Accountability (taking responsibility for actions), Fairness (equitable treatment of all stakeholders), and Responsibility (ethical stewardship of assets and environment).",
        "Profit maximisation, aggressive tax sheltering, cutting employee benefits, and minimizing public disclosure.",
        "Eliminating minority shareholder votes, hiding executive bonuses, avoiding independent audits, and delaying tax returns.",
        "Fixing selling prices with competitors, insider trading by directors, and external borrowing without board approval.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Transparency (clear open reporting), Accountability (taking responsibility for actions), Fairness (equitable treatment of all stakeholders), and Responsibility (ethical stewardship of assets and environment)."
    )

    worked = (
        f"**King IV Core Governance Values**\n\n"
        f"1. **Transparency**: Open and complete disclosure in financial reports and integrated sustainability disclosures.\n"
        f"2. **Accountability**: Directors are accountable to shareholders and broader stakeholders for their stewardship.\n"
        f"3. **Fairness**: Equitable treatment of all shareholders, including minority shareholders.\n"
        f"4. **Responsibility**: Acting responsibly towards society, employees, and the environment."
    )

    hints = make_hints(
        "Remember the four pillars of King IV: T-A-F-R.",
        "Recall the four foundational ethical values of King IV corporate governance.",
        worked,
    )

    d_spec = build_audit_opinions_pyramid_svg(r, company_name=company)
    return finish("15_king_iv_core_governance_values", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 16–25: SHARE CAPITAL ISSUES & BUY-BACK ACCOUNTING
# =====================================================================

def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Recording new share issues: CRJ and Ordinary Share Capital account."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    shares_issued = r.randint(100, 300) * 1000
    issue_price = r.choice([4.00, 5.00, 6.50, 7.00])
    total_proceeds = int(shares_issued * issue_price)

    q_text = (
        f"On 15 June, **{company}** issued **{shares_issued:,}** new ordinary shares to the public at **R{issue_price:.2f}** each. "
        f"All shares were taken up and the money was received in the company's bank account.\n\n"
        f"What is the correct journal and ledger accounting entry to record this transaction?"
    )

    options = [
        f"Cash Receipts Journal (CRJ): Debit Bank {rand_fmt(total_proceeds)} | Credit Ordinary Share Capital {rand_fmt(total_proceeds)}.",
        f"General Journal (GJ): Debit Ordinary Share Capital {rand_fmt(total_proceeds)} | Credit Bank {rand_fmt(total_proceeds)}.",
        f"Cash Receipts Journal (CRJ): Debit Bank {rand_fmt(total_proceeds)} | Credit Retained Income {rand_fmt(total_proceeds)}.",
        f"Cash Payments Journal (CPJ): Debit Shareholders for Dividends {rand_fmt(total_proceeds)} | Credit Bank {rand_fmt(total_proceeds)}.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Cash Receipts Journal (CRJ): Debit Bank {rand_fmt(total_proceeds)} | Credit Ordinary Share Capital {rand_fmt(total_proceeds)}."
    )

    worked = (
        f"**Recording New Share Issue**\n\n"
        f"1. **Proceeds Received**: {shares_issued:,} shares x R{issue_price:.2f} = **{rand_fmt(total_proceeds)}**\n"
        f"2. **Double Entry**:\n"
        f"   - **Debit**: Bank Account (Asset increases): {rand_fmt(total_proceeds)}\n"
        f"   - **Credit**: Ordinary Share Capital Account (Equity increases): {rand_fmt(total_proceeds)}\n"
        f"3. Note: Under the 2008 Companies Act, no par value applies, so the entire proceed is credited to Ordinary Share Capital."
    )

    hints = make_hints(
        "Money is received in the bank, so Bank is debited.",
        "The equity of the company increases, so Ordinary Share Capital is credited.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, share_capital=total_proceeds)
    return finish("16_recording_new_share_issues_crj_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Application and allotment of oversubscribed shares."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    shares_offered = 200000
    issue_price = 5.00
    shares_applied = 250000
    unsuccessful_shares = shares_applied - shares_offered
    refund_amt = unsuccessful_shares * issue_price

    q_text = (
        f"**{company}** invited public applications for **{shares_offered:,}** ordinary shares at **R{issue_price:.2f}** each. "
        f"Applications were received for **{shares_applied:,}** shares accompanied by full payment. "
        f"The directors allotted the {shares_offered:,} shares and refunded the unsuccessful applicants in full.\n\n"
        f"Calculate the **Refund Amount** paid back to unsuccessful applicants via the Cash Payments Journal (CPJ)."
    )

    w1 = shares_applied * issue_price
    w2 = shares_offered * issue_price
    w3 = refund_amt + 50000

    options = [
        f"{rand_fmt(refund_amt)} ({unsuccessful_shares:,} rejected shares x R{issue_price:.2f})",
        f"{rand_fmt(w1)} (total application money received)",
        f"{rand_fmt(w2)} (total capital allotted)",
        f"{rand_fmt(w3)} (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(refund_amt)} ({unsuccessful_shares:,} rejected shares x R{issue_price:.2f})")

    worked = (
        f"**Accounting for Oversubscription**\n\n"
        f"1. **Oversubscribed Shares** = Applied ({shares_applied:,}) - Offered ({shares_offered:,}) = **{unsuccessful_shares:,}** shares\n"
        f"2. **Refund to Unsuccessful Applicants** = {unsuccessful_shares:,} shares x R{issue_price:.2f} = **{rand_fmt(refund_amt)}**\n"
        f"3. Recorded in CPJ: Debit Application & Allotment / Ordinary Share Capital, Credit Bank."
    )

    hints = make_hints(
        "Subtract offered shares from applied shares to find excess applications.",
        "Multiply excess applications by the issue price to find the refund.",
        worked,
    )

    d_spec = build_share_buyback_split_svg(r, company_name=company, shares_repurchased=unsuccessful_shares, buyback_price=issue_price, avg_issue_price=issue_price)
    return finish("17_oversubscribed_shares_allotment_refund", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Share issue expenses treatment."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    issue_expenses = r.randint(25, 60) * 1000

    q_text = (
        f"In issuing new shares to the public, **{company}** incurred legal, underwriting, and prospectus printing costs "
        f"of **{rand_fmt(issue_expenses)}**. How should **Share Issue Expenses** be accounted for in accordance with "
        f"South African curriculum accounting practice?"
    )

    options = [
        f"Debited against Retained Income (or written off as an expense) and credited to Bank for {rand_fmt(issue_expenses)}.",
        f"Capitalized as a permanent Non-Current Asset on the Balance Sheet under Property, Plant and Equipment.",
        f"Added directly to Ordinary Share Capital as an increase in contributed capital.",
        f"Claimed as an Input VAT refund at 15% without recording the underlying expense.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Debited against Retained Income (or written off as an expense) and credited to Bank for {rand_fmt(issue_expenses)}."
    )

    worked = (
        f"**Accounting for Share Issue Expenses**\n\n"
        f"- **Nature**: Direct costs of raising equity capital.\n"
        f"- **Treatment**: Under standard CAPS accounting practice, share issue expenses of {rand_fmt(issue_expenses)} are debited to **Retained Income** (or recognized as an expense in the Statement of Comprehensive Income) and credited to **Bank**.\n"
        f"- They must NEVER be added to the carrying value of tangible fixed assets."
    )

    hints = make_hints(
        "Share issue expenses are costs associated with issuing shares.",
        "They are written off against Retained Income or recorded as an administrative expense, reducing Bank.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, retained_income=500000 - issue_expenses)
    return finish("18_share_issue_expenses_treatment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Solvency and Liquidity requirements for share buy-backs."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"Section 46 and 48 of the Companies Act 71 of 2008 permit **{company}** to buy back (repurchase) its own shares "
        f"from existing shareholders. What mandatory legal test must the Board of Directors perform and officially minute "
        f"BEFORE executing any share repurchase?"
    )

    options = [
        "The Solvency and Liquidity Test: proving that assets exceed liabilities (fairly valued) and the company will be able to pay its debts as they become due in the ordinary course of business for the next 12 months.",
        "The Profit Maximisation Test: ensuring the company reports at least a 20% increase in net profit before tax.",
        "The SARS Approval Test: obtaining written exemption from corporate income tax for the next 3 years.",
        "The Shareholder Unanimity Test: receiving written consent from 100% of all registered shareholders.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "The Solvency and Liquidity Test: proving that assets exceed liabilities (fairly valued) and the company will be able to pay its debts as they become due in the ordinary course of business for the next 12 months."
    )

    worked = (
        f"**Solvency and Liquidity Test (Companies Act 71 of 2008)**\n\n"
        f"1. **Solvency Test**: $\\text{{Fair Value of Assets}} > \\text{{Fair Value of Liabilities}}$ after the repurchase payment.\n"
        f"2. **Liquidity Test**: The company is reasonably capable of paying its operational debts as they fall due over the next 12 months.\n"
        f"3. **Director Liability**: Directors who vote in favor of a repurchase without meeting this test face personal legal liability for any resulting creditor losses."
    )

    hints = make_hints(
        "What two financial tests protect creditors when a company buys back shares?",
        "The Solvency Test (Assets > Liabilities) and Liquidity Test (able to pay debts for 12 months).",
        worked,
    )

    d_spec = build_share_buyback_split_svg(r, company_name=company)
    return finish("19_solvency_and_liquidity_test_for_buyback", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Calculating weighted average issue price per share before a share repurchase."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    init_shares = 600000
    init_price = 5.00
    init_val = int(init_shares * init_price)  # 3 000 000

    new_shares = 200000
    new_price = 7.00
    new_val = int(new_shares * new_price)     # 1 400 000

    total_shares = init_shares + new_shares   # 800 000
    total_val = init_val + new_val            # 4 400 000
    weighted_avg = total_val / total_shares   # R5.50

    q_text = (
        f"Prior to a proposed share repurchase, the share capital records of **{company}** reflect:\n\n"
        f"- Balance at beginning of year: **{init_shares:,}** ordinary shares valued at **{rand_fmt(init_val)}**\n"
        f"- New shares issued on 1 September: **{new_shares:,}** ordinary shares at **R{new_price:.2f}** each ({rand_fmt(new_val)})\n\n"
        f"Calculate the **Weighted Average Issue Price per share** that must be applied to any subsequent share buy-back."
    )

    w1 = (init_price + new_price) / 2  # simple average R6.00
    w2 = weighted_avg + 0.50
    w3 = new_price

    options = [
        f"R{weighted_avg:.2f} per share (Total capital {rand_fmt(total_val)} / Total shares {total_shares:,})",
        f"R{w1:.2f} per share (Simple arithmetic average error)",
        f"R{w3:.2f} per share (Latest issue price error)",
        f"R{w2:.2f} per share (Calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"R{weighted_avg:.2f} per share (Total capital {rand_fmt(total_val)} / Total shares {total_shares:,})")

    worked = (
        f"**Weighted Average Issue Price Calculation**\n\n"
        f"1. **Total Ordinary Share Capital** = Initial ({rand_fmt(init_val)}) + New Issue ({rand_fmt(new_val)}) = **{rand_fmt(total_val)}**\n"
        f"2. **Total Issued Shares** = {init_shares:,} + {new_shares:,} = **{total_shares:,}** shares\n"
        f"3. **Weighted Average Issue Price** = {rand_fmt(total_val)} / {total_shares:,} shares = **R{weighted_avg:.2f} per share**.\n"
        f"*Note*: Never use a simple arithmetic average when share quantities differ."
    )

    hints = make_hints(
        "Divide Total Share Capital (in Rands) by Total Issued Shares (in units).",
        "Total capital in Rands / Total shares = Weighted average price.",
        worked,
    )

    d_spec = build_share_buyback_split_svg(r, company_name=company, avg_issue_price=weighted_avg)
    return finish("20_weighted_average_issue_price_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Recording share buy-back at average issue price in Ordinary Share Capital account."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    shares_bought = r.choice([40000, 50000, 60000])
    avg_price = r.choice([6.00, 7.00, 8.00])
    buyback_price = avg_price + r.choice([1.50, 2.00, 2.50])

    osc_debit = int(shares_bought * avg_price)
    ri_debit = int(shares_bought * (buyback_price - avg_price))
    bank_credit = osc_debit + ri_debit

    q_text = (
        f"**{company}** repurchased **{shares_bought:,}** ordinary shares from the estate of a deceased founding shareholder "
        f"at an agreed price of **R{buyback_price:.2f}** per share. The weighted average issue price on that date was **R{avg_price:.2f}**.\n\n"
        f"What amount must be **debited to the Ordinary Share Capital account** in the General Ledger?"
    )

    w1 = bank_credit  # total cash paid
    w2 = ri_debit     # premium only
    w3 = osc_debit + 10000

    options = [
        f"{rand_fmt(osc_debit)} ({shares_bought:,} shares x weighted average price of R{avg_price:.2f})",
        f"{rand_fmt(w1)} (total cash payment of R{buyback_price:.2f} per share)",
        f"{rand_fmt(w2)} (premium portion above average price)",
        f"{rand_fmt(w3)} (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(osc_debit)} ({shares_bought:,} shares x weighted average price of R{avg_price:.2f})")

    worked = (
        f"**Ordinary Share Capital Debit on Buy-Back**\n\n"
        f"1. **Rule**: Ordinary Share Capital is strictly debited at the **weighted average issue price**.\n"
        f"2. **Calculation**: {shares_bought:,} shares x R{avg_price:.2f} = **{rand_fmt(osc_debit)}**.\n"
        f"3. The excess of {rand_fmt(ri_debit)} paid above average price is debited to **Retained Income**, and Bank is credited for {rand_fmt(bank_credit)}."
    )

    hints = make_hints(
        "Remember the legal split rule for share repurchases.",
        "Ordinary Share Capital is always debited at the weighted average price per share.",
        worked,
    )

    d_spec = build_share_buyback_split_svg(r, company_name=company, shares_repurchased=shares_bought, buyback_price=buyback_price, avg_issue_price=avg_price)
    return finish("21_share_buyback_at_average_price_osc_debit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Recording buy-back premium in Retained Income account."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    shares_bought = r.choice([30000, 50000, 75000])
    avg_price = 6.50
    buyback_price = 9.00
    premium = buyback_price - avg_price  # R2.50

    ri_debit = int(shares_bought * premium)
    osc_debit = int(shares_bought * avg_price)
    total_paid = osc_debit + ri_debit

    q_text = (
        f"**{company}** repurchased **{shares_bought:,}** ordinary shares at **R{buyback_price:.2f}** per share. "
        f"The weighted average issue price of the shares prior to the buy-back was **R{avg_price:.2f}** per share.\n\n"
        f"What amount must be **debited to Retained Income** to record the premium paid above the average issue price?"
    )

    w1 = total_paid
    w2 = osc_debit
    w3 = ri_debit + 15000

    options = [
        f"{rand_fmt(ri_debit)} ({shares_bought:,} shares x premium of R{premium:.2f})",
        f"{rand_fmt(w1)} (total purchase price paid out of bank)",
        f"{rand_fmt(w2)} (portion debited to Ordinary Share Capital)",
        f"{rand_fmt(w3)} (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(ri_debit)} ({shares_bought:,} shares x premium of R{premium:.2f})")

    worked = (
        f"**Retained Income Debit for Buy-Back Premium**\n\n"
        f"1. **Premium per share** = Buy-back price (R{buyback_price:.2f}) - Average issue price (R{avg_price:.2f}) = **R{premium:.2f}**\n"
        f"2. **Debit to Retained Income** = {shares_bought:,} shares x R{premium:.2f} = **{rand_fmt(ri_debit)}**\n"
        f"3. **Rationale**: Paying above the contributed average price reduces accumulated undistributed profits belonging to continuing shareholders."
    )

    hints = make_hints(
        "Subtract average price from buyback price to find the premium per share.",
        "Multiply the premium per share by the number of shares repurchased.",
        worked,
    )

    d_spec = build_share_buyback_split_svg(r, company_name=company, shares_repurchased=shares_bought, buyback_price=buyback_price, avg_issue_price=avg_price)
    return finish("22_share_buyback_premium_retained_income_debit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Recording share buy-back when price is below average price."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    shares_bought = 50000
    avg_price = 8.00
    buyback_price = 7.00  # bought at a discount
    discount = avg_price - buyback_price  # R1.00

    osc_debit = int(shares_bought * avg_price)        # 400 000
    bank_credit = int(shares_bought * buyback_price)   # 350 000
    ri_credit = osc_debit - bank_credit                # 50 000

    q_text = (
        f"During a market downturn, **{company}** repurchased **{shares_bought:,}** ordinary shares at **R{buyback_price:.2f}** each, "
        f"which was below the existing weighted average issue price of **R{avg_price:.2f}** per share.\n\n"
        f"How is the difference of **{rand_fmt(ri_credit)}** treated in the General Ledger?"
    )

    options = [
        f"Ordinary Share Capital is debited at average price {rand_fmt(osc_debit)}, Bank is credited for cash paid {rand_fmt(bank_credit)}, and the gain of {rand_fmt(ri_credit)} is credited to Retained Income (or Capital Reserve).",
        f"The discount of {rand_fmt(ri_credit)} is debited to Retained Income as a financial loss.",
        f"The full cash amount of {rand_fmt(bank_credit)} is debited to SARS Income Tax.",
        f"The company is not legally permitted to repurchase shares below their average issue price.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Ordinary Share Capital is debited at average price {rand_fmt(osc_debit)}, Bank is credited for cash paid {rand_fmt(bank_credit)}, and the gain of {rand_fmt(ri_credit)} is credited to Retained Income (or Capital Reserve)."
    )

    worked = (
        f"**Buy-Back Below Weighted Average Price**\n\n"
        f"1. **Debit Ordinary Share Capital**: {shares_bought:,} shares x R{avg_price:.2f} = **{rand_fmt(osc_debit)}**\n"
        f"2. **Credit Bank**: {shares_bought:,} shares x R{buyback_price:.2f} = **{rand_fmt(bank_credit)}**\n"
        f"3. **Credit Retained Income / Capital Reserve**: {shares_bought:,} shares x R{discount:.2f} = **{rand_fmt(ri_credit)}**\n"
        f"4. This represents a net equity benefit to continuing shareholders."
    )

    hints = make_hints(
        "When buy-back price is less than average price, the company pays less cash than average capital.",
        "Debit OSC at average price, credit Bank for cash paid, and credit the saving to Retained Income.",
        worked,
    )

    d_spec = build_share_buyback_split_svg(r, company_name=company, shares_repurchased=shares_bought, buyback_price=buyback_price, avg_issue_price=avg_price)
    return finish("23_share_buyback_below_average_price", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Ordinary Share Capital General Ledger T-account (opening, issues, buy-backs, closing)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    open_shares = 800000
    open_cap = 4800000  # R6.00 avg

    issued_shares = 200000
    issue_price = 8.00
    issue_cap = int(issued_shares * issue_price)  # 1 600 000

    # Before buyback: 1 000 000 shares, R6 400 000 cap -> avg R6.40
    tot_shares_before_bb = open_shares + issued_shares
    tot_cap_before_bb = open_cap + issue_cap
    avg_bb = tot_cap_before_bb / tot_shares_before_bb  # R6.40

    repurchased_shares = 100000
    bb_cap_reduction = int(repurchased_shares * avg_bb)  # 640 000

    close_cap = tot_cap_before_bb - bb_cap_reduction    # 5 760 000
    close_shares = tot_shares_before_bb - repurchased_shares  # 900 000

    q_text = (
        f"The Ordinary Share Capital account of **{company}** reflects the following for the financial year:\n\n"
        f"- Balance on 1 March: **{open_shares:,}** shares valued at **{rand_fmt(open_cap)}**\n"
        f"- 1 October: Issued **{issued_shares:,}** shares at **R{issue_price:.2f}** each ({rand_fmt(issue_cap)})\n"
        f"- 1 December: Repurchased **{repurchased_shares:,}** shares at R9.00 each (average issue price **R{avg_bb:.2f}**)\n\n"
        f"Calculate the **Closing Balance of Ordinary Share Capital** on 28 February to be disclosed in Note 7."
    )

    w1 = tot_cap_before_bb - (repurchased_shares * 9.00)  # deducted at R9.00
    w2 = tot_cap_before_bb
    w3 = close_cap + 20000

    options = [
        f"{rand_fmt(close_cap)} ({close_shares:,} shares at average R{avg_bb:.2f})",
        f"{rand_fmt(w1)} (incorrectly deducted buy-back at market price R9.00)",
        f"{rand_fmt(w2)} (omitted share buy-back deduction)",
        f"{rand_fmt(w3)} (arithmetic error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(close_cap)} ({close_shares:,} shares at average R{avg_bb:.2f})")

    worked = (
        f"**Ordinary Share Capital Ledger Balance**\n\n"
        f"1. **Opening Capital (Cr)**: {rand_fmt(open_cap)}\n"
        f"2. **Add: New Share Issue (Cr)**: +{rand_fmt(issue_cap)}\n"
        f"3. **Total before Buy-Back**: {rand_fmt(tot_cap_before_bb)} ({tot_shares_before_bb:,} shares)\n"
        f"4. **Weighted Average Price**: {rand_fmt(tot_cap_before_bb)} / {tot_shares_before_bb:,} = **R{avg_bb:.2f}**\n"
        f"5. **Less: Repurchase (Dr)**: {repurchased_shares:,} shares x R{avg_bb:.2f} = -{rand_fmt(bb_cap_reduction)}\n"
        f"6. **Closing Balance (Cr)** = {rand_fmt(tot_cap_before_bb)} - {rand_fmt(bb_cap_reduction)} = **{rand_fmt(close_cap)}** ({close_shares:,} shares)."
    )

    hints = make_hints(
        "Add new share issue proceeds to opening share capital.",
        "Deduct the repurchased shares multiplied by the weighted average issue price.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, share_capital=close_cap)
    return finish("24_ordinary_share_capital_taccount_closing_balance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Bank account net cash flow from share transactions."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    shares_issued = 150000
    issue_price = 6.00
    cash_inflow = int(shares_issued * issue_price)  # 900 000

    shares_bought = 50000
    buyback_price = 8.50
    cash_outflow = int(shares_bought * buyback_price)  # 425 000

    net_cash_flow = cash_inflow - cash_outflow  # +475 000

    q_text = (
        f"During the financial year, **{company}** completed two equity capital transactions:\n\n"
        f"1. Issued **{shares_issued:,}** ordinary shares at **R{issue_price:.2f}** each.\n"
        f"2. Repurchased **{shares_bought:,}** ordinary shares at **R{buyback_price:.2f}** each.\n\n"
        f"What was the **Net Cash Flow from Share Capital financing activities** to be reported in the Cash Flow Statement?"
    )

    w1 = cash_inflow
    w2 = cash_outflow
    w3 = net_cash_flow - 50000

    options = [
        f"Net Inflow of {rand_fmt(net_cash_flow)} (Inflow {rand_fmt(cash_inflow)} - Outflow {rand_fmt(cash_outflow)})",
        f"Net Inflow of {rand_fmt(w1)} (omitted buy-back cash payment)",
        f"Net Outflow of {rand_fmt(w2)} (only considered share buy-back)",
        f"Net Inflow of {rand_fmt(w3)} (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Net Inflow of {rand_fmt(net_cash_flow)} (Inflow {rand_fmt(cash_inflow)} - Outflow {rand_fmt(cash_outflow)})")

    worked = (
        f"**Net Cash Flow from Financing Activities (Shares)**\n\n"
        f"1. **Proceeds from Shares Issued**: {shares_issued:,} shares x R{issue_price:.2f} = **+{rand_fmt(cash_inflow)}**\n"
        f"2. **Payments for Shares Repurchased**: {shares_bought:,} shares x R{buyback_price:.2f} = **-{rand_fmt(cash_outflow)}**\n"
        f"3. **Net Cash Flow**: +{rand_fmt(cash_inflow)} - {rand_fmt(cash_outflow)} = **+{rand_fmt(net_cash_flow)}** (Net Inflow)."
    )

    hints = make_hints(
        "Cash received from shares issued is an inflow (+).",
        "Cash paid for shares repurchased is an outflow (-).",
        worked,
    )

    d_spec = build_share_buyback_split_svg(r, company_name=company, shares_repurchased=shares_bought, buyback_price=buyback_price, avg_issue_price=issue_price)
    return finish("25_bank_net_cash_flow_from_share_transactions", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_public_vs_private_company_and_partnership": arch_01,
    "02_separation_of_ownership_and_control": arch_02,
    "03_limited_liability_and_legal_personality": arch_03,
    "04_regulatory_bodies_cipc_jse_sars_saica": arch_04,
    "05_internal_vs_external_auditor_roles": arch_05,
    "06_authorised_vs_issued_share_capital": arch_06,
    "07_no_par_value_shares_vs_par_value": arch_07,
    "08_market_price_vs_issue_price_vs_nav": arch_08,
    "09_prospectus_and_underwriting_of_share_issues": arch_09,
    "10_rights_of_ordinary_shareholders": arch_10,
    "11_capital_structure_debt_vs_equity": arch_11,
    "12_gearing_ratio_and_financial_risk": arch_12,
    "13_memorandum_of_incorporation_moi_role": arch_13,
    "14_agm_procedure_and_proxy_voting": arch_14,
    "15_king_iv_core_governance_values": arch_15,
    "16_recording_new_share_issues_crj_ledger": arch_16,
    "17_oversubscribed_shares_allotment_refund": arch_17,
    "18_share_issue_expenses_treatment": arch_18,
    "19_solvency_and_liquidity_test_for_buyback": arch_19,
    "20_weighted_average_issue_price_calculation": arch_20,
    "21_share_buyback_at_average_price_osc_debit": arch_21,
    "22_share_buyback_premium_retained_income_debit": arch_22,
    "23_share_buyback_below_average_price": arch_23,
    "24_ordinary_share_capital_taccount_closing_balance": arch_24,
    "25_bank_net_cash_flow_from_share_transactions": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

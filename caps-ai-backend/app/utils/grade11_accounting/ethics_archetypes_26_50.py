"""Grade 11 Accounting: Ethics — Archetypes 26 to 50.

Covers:
- Financial Statement Manipulation, Fraud & Tax Evasion Part 2 (26–30)
- Partnership Ethics, Fiduciary Duty & Conflicts of Interest (31–40)
- Whistleblowing, Ethical Resolution Framework & Case Studies (41–50)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 2/01. Ethics.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.ethics_common import (
    PARTNERSHIP_BUSINESSES,
    build_fraud_triangle_svg,
    build_king_iv_governance_pillars_svg,
    build_saica_code_principles_wheel_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


# =====================================================================
# 26–30: FINANCIAL STATEMENT MANIPULATION, FRAUD & TAX EVASION (PART 2)
# =====================================================================

def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Claiming fraudulent Input VAT on personal expenses or fictitious supplier tax invoices."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    vat_amt = r.choice([22500, 36000, 48000, 67500])

    q_text = (
        f"Partner **{p1}** instructs the bookkeeper at **{biz}** to include private home renovation invoices totaling "
        f"**{rand_fmt(vat_amt)}** in Input VAT in the VAT 201 return submitted to SARS. "
        f"Why is this practice considered fraudulent under South African tax law?"
    )

    options = [
        "Input VAT may only be claimed on valid tax invoices for goods or services acquired strictly for the furtherance of the partnership's taxable enterprise, making claims for private domestic expenditure illegal tax evasion.",
        "Input VAT on private renovations can only be claimed if the home contains a designated home office measuring at least 50% of total floor space.",
        "The claim is legally valid provided the building contractor holds a valid CIDB registration certificate.",
        "The claim is acceptable if the partnership agreement permits annual domestic entertainment allowances.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Input VAT may only be claimed on valid tax invoices for goods or services acquired strictly for the furtherance of the partnership's taxable enterprise, making claims for private domestic expenditure illegal tax evasion."
    )

    worked = (
        f"**Input VAT Fraud & Tax Evasion**\n\n"
        f"- **Statutory Standard (VAT Act s16 & s20)**: Input VAT deduction is permissible solely when goods/services "
        f"are acquired for making taxable supplies in the business enterprise.\n"
        f"- **Nature of Breach**: Submitting personal household invoices for {rand_fmt(vat_amt)} claiming Input VAT "
        f"constitutes intentional tax evasion, subjecting the partnership to 200% understatement penalties and criminal prosecution.\n"
        f"- **Accounting Treatment**: Private expenditures must be debited directly to the partner's Drawings account at full cost (no VAT claim)."
    )

    hints = make_hints(
        "Can a business claim Input VAT from SARS for personal household expenses of a partner?",
        "No; Input VAT claims require valid tax invoices for bona fide business purposes.",
        worked,
    )

    d_spec = build_fraud_triangle_svg(
        r,
        business_name=biz,
        pressure_desc="Personal lifestyle and home upgrade costs",
        opportunity_desc="Unchecked bookkeeper submissions of VAT 201",
        rationalization_desc="'We pay too much tax to SARS anyway'",
    )
    return finish("26_fraudulent_input_vat_claims", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Fictitious ghost employees on the payroll: transferring business funds to private accounts."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    stolen_salaries = r.choice([75000, 120000, 185000, 240000])

    q_text = (
        f"An internal audit of **{biz}** reveals that the payroll officer created three non-existent ('ghost') "
        f"warehouse employees and routed monthly net salary payments totaling **{rand_fmt(stolen_salaries)}** "
        f"into personal bank accounts. What is the fundamental internal control breakdown that permitted this fraud?"
    )

    options = [
        "Lack of segregation of duties, allowing the same individual who adds new employees to the payroll database to authorize monthly wage distributions without independent HR verification.",
        "Failure to register the partnership with the Bargaining Council for wholesale distribution.",
        "Using electronic funds transfers (EFT) instead of physical cash wage envelopes for staff payments.",
        "Failure to require employees to submit monthly medical aid certificates before payroll processing.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Lack of segregation of duties, allowing the same individual who adds new employees to the payroll database to authorize monthly wage distributions without independent HR verification."
    )

    worked = (
        f"**Payroll Fraud: Ghost Employees**\n\n"
        f"- **Internal Control Failure**: The primary vulnerability is lack of segregation of duties. The authorization "
        f"of new personnel, maintenance of employee records, and payroll processing/disbursement should be divided among separate staff.\n"
        f"- **Preventive Controls**: Independent HR authorization for new additions, biometric clock-in records, physical headcounts, "
        f"and quarterly payroll register reviews by managing partners {p1} and {p2}.\n"
        f"- **Remedy**: Immediate suspension, criminal charges of theft and fraud, and civil proceedings to freeze and recover the {rand_fmt(stolen_salaries)}."
    )

    hints = make_hints(
        "What key internal control prevents one person from creating fake workers and paying themselves?",
        "Segregation of duties between employee record creation and wage payment authorization.",
        worked,
    )

    d_spec = build_fraud_triangle_svg(
        r,
        business_name=biz,
        pressure_desc="Accumulated private debts and gambling expenses",
        opportunity_desc="Sole control of payroll database and EFT approvals",
        rationalization_desc="'The business makes huge profits and won't miss it'",
    )
    return finish("27_ghost_employees_payroll_fraud", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Embezzlement and unauthorized skimming of cash from cash registers or petty cash."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    shortage = r.choice([14500, 22000, 31500, 45000])

    q_text = (
        f"At **{biz}**, a surprise cash count of the petty cash box and tills conducted by partner **{p2}** "
        f"discovers an unexplained cash deficit of **{rand_fmt(shortage)}**. "
        f"Which preventive internal control measure is most effective in eliminating cash skimming?"
    )

    options = [
        "Implementing the Imprest Petty Cash System with strict pre-numbered vouchers requiring dual signatures and supporting till receipts, alongside daily independent till cash reconciliations.",
        "Allowing cashiers to replenish the petty cash float using unbanked cash sales takings from the register.",
        "Increasing the total petty cash float to R100 000 so small cash variances do not disrupt daily operations.",
        "Allowing senior staff members to borrow temporary I.O.U. slips from petty cash without recording repayment dates.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Implementing the Imprest Petty Cash System with strict pre-numbered vouchers requiring dual signatures and supporting till receipts, alongside daily independent till cash reconciliations."
    )

    worked = (
        f"**Cash Skimming & Petty Cash Internal Controls**\n\n"
        f"- **Imprest System**: A fixed float is maintained. Cash is replenished only upon presentation and cancellation "
        f"of authorized, pre-numbered petty cash vouchers with valid fiscal receipts.\n"
        f"- **Daily Reconciliation**: Cash register receipts must equal daily bank deposits; cashiers must not have access "
        f"to general ledger entries.\n"
        f"- **Prohibited Practices**: Mixing petty cash with sales takings, unrecorded I.O.U.s, and single-signature disbursements "
        f"create opportunity for theft of {rand_fmt(shortage)}."
    )

    hints = make_hints(
        "How should petty cash be controlled to prevent theft and unauthorized withdrawals?",
        "Through the imprest system, pre-numbered vouchers with supporting receipts, and dual signatures.",
        worked,
    )

    d_spec = build_fraud_triangle_svg(
        r,
        business_name=biz,
        pressure_desc="Living beyond one's means or urgent financial crises",
        opportunity_desc="Unchecked cash boxes and absence of surprise audits",
        rationalization_desc="'I am just borrowing till payday; nobody was looking'",
    )
    return finish("28_cash_skimming_and_petty_cash_embezzlement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Kickbacks, secret commissions, and bribes accepted by procurement managers from suppliers."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    bribe_pct = r.choice([5, 8, 10, 12])

    q_text = (
        f"The procurement manager at **{biz}** secretly receives a {bribe_pct}% cash kickback from an electrical wholesaler "
        f"in exchange for awarding them sole-supplier contracts at inflated prices. "
        f"Under King IV and South African anti-corruption law (PRECCA), how should this conduct be addressed?"
    )

    options = [
        "It constitutes corrupt commercial bribery and a gross breach of fiduciary duty; the manager is liable for immediate dismissal, civil recovery of secret profits, and criminal prosecution under PRECCA.",
        "It is acceptable commercial commission practice provided the supplier delivers standard quality products.",
        "It is permissible as long as the purchasing manager shares the kickback equally with both partners.",
        "It is regarded as an informal volume discount that requires only an adjusting entry in the Creditors Journal.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "It constitutes corrupt commercial bribery and a gross breach of fiduciary duty; the manager is liable for immediate dismissal, civil recovery of secret profits, and criminal prosecution under PRECCA."
    )

    worked = (
        f"**Bribery, Kickbacks & Secret Commissions**\n\n"
        f"- **Legal Framework**: Under the Prevention and Combating of Corrupt Activities Act (PRECCA), accepting "
        f"or soliciting secret gratification in commercial transactions is a criminal offense.\n"
        f"- **King IV Governance**: Violates the pillars of **Accountability**, **Fairness**, and **Transparency**; "
        f"the business pays inflated prices, eroding partnership profits.\n"
        f"- **Remedial Action**: Disciplinary hearing, dismissal, reporting to the South African Police Service (SAPS), "
        f"and suing the employee and supplier to recover all illicit kickbacks."
    )

    hints = make_hints(
        "Is an employee allowed to receive secret payments from suppliers who win business contracts?",
        "No; accepting kickbacks is commercial bribery under PRECCA and a gross ethical breach.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("29_kickbacks_and_procurement_bribery", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Unethical manipulation of bad debts provisions to manage earnings and smooth profits across years."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    prov_excess = r.choice([35000, 60000, 95000, 120000])

    q_text = (
        f"During a highly profitable year, partner **{p1}** insists on creating an artificially inflated Provision for "
        f"Bad Debts that is **{rand_fmt(prov_excess)}** higher than justifiable by debtors' credit ratings, "
        f"planning to reverse it next year to artificially boost future profits. Why is this practice unethical?"
    )

    options = [
        "It constitutes earnings manipulation ('cookie-jar reserves') that distorts the financial statements, violating the Matching and Prudence concepts and failing to present a true and fair reflection of financial performance.",
        "It is mandatory under IFRS to reduce taxable profit whenever net income exceeds previous year averages.",
        "It is fully ethical because conservatism dictates that bad debts should always be estimated as high as possible.",
        "It is acceptable provided the South African Revenue Service receives written notification of the adjustment.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "It constitutes earnings manipulation ('cookie-jar reserves') that distorts the financial statements, violating the Matching and Prudence concepts and failing to present a true and fair reflection of financial performance."
    )

    worked = (
        f"**Earnings Smoothing & Manipulation of Provisions**\n\n"
        f"- **Prudence Concept**: Provisions must be reasonable estimates based on objective evidence (e.g. past default rates, aging schedules).\n"
        f"- **Cookie-Jar Reserves**: Deliberately overstating provisions by {rand_fmt(prov_excess)} in good years to create a reserve "
        f"to draw down in bad years intentionally misleads investors, banks, and tax authorities.\n"
        f"- **SAICA Code Principle**: Violates **Integrity** and **Objectivity** by falsifying period net profit."
    )

    hints = make_hints(
        "Can accountants deliberately inflate provisions in good years just to boost profits in future years?",
        "No; manipulating estimates to smooth income misrepresents financial performance.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("30_bad_debts_provision_earnings_management", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 31–40: PARTNERSHIP ETHICS, FIDUCIARY DUTY & CONFLICTS OF INTEREST
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Fiduciary duty of utmost good faith (uberrima fides) between commercial partners."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"Partners **{p1}** and **{p2}** form **{biz}**. In South African commercial partnership law, "
        f"what is the legal and ethical doctrine that governs the mutual obligations between partners?"
    )

    options = [
        "Partners owe one another the utmost good faith (uberrima fides), meaning they must act with complete loyalty, honesty, and openness, and account to the partnership for any private advantage derived from firm affairs.",
        "Partners operate at arm's length as legal adversaries, with each partner legally entitled to prioritize personal profit over firm solvency.",
        "Partners are protected by limited corporate liability and owe fiduciary duties solely to external registered creditors.",
        "Partners are required by law to consult municipal ombudsmen before finalizing monthly drawing distributions.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Partners owe one another the utmost good faith (uberrima fides), meaning they must act with complete loyalty, honesty, and openness, and account to the partnership for any private advantage derived from firm affairs."
    )

    worked = (
        f"**Partnership Fiduciary Duty: Uberrima Fides**\n\n"
        f"- **Core Legal Principle**: Partnership is a contract of **utmost good faith** (*uberrima fides*).\n"
        f"- **Obligations**: Full financial disclosure, complete honesty, avoidance of conflicts of interest, "
        f"and an absolute ban on retaining secret profits obtained through partnership dealings.\n"
        f"- **Agency**: Each partner acts as an agent and principal of the firm; breach of good faith justifies dissolution and damages."
    )

    hints = make_hints(
        "What legal Latin term describes the duty of highest honesty between business partners?",
        "Uberrima fides — utmost good faith and mutual loyalty.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("31_partnership_fiduciary_duty_uberrima_fides", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Partner conflict of interest: running a private side-business that competes directly with the partnership."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    secret_profit = r.choice([80000, 140000, 210000, 320000])

    q_text = (
        f"Without informing partner **{p2}**, partner **{p1}** opens an independent warehouse across town selling identical "
        f"merchandise to the firm's regular customers at discounted rates, generating **{rand_fmt(secret_profit)}** in private net profit. "
        f"What legal remedy and ethical sanction does partner **{p2}** have against **{p1}**?"
    )

    options = [
        f"Partner {p1} breached the fiduciary duty not to compete with the partnership; partner {p2} can demand that {p1} disgorge and surrender the entire {rand_fmt(secret_profit)} profit to the partnership, and may seek judicial dissolution.",
        f"Partner {p1} has the right to free commercial trade, and partner {p2} has no legal recourse unless a restraint of trade agreement was registered with the Master of the High Court.",
        f"Partner {p2} may deduct the {rand_fmt(secret_profit)} directly from municipal property rates paid by the partnership.",
        f"Partner {p1} is required to pay a 10% administrative surcharge to the South African Institute of Chartered Accountants (SAICA).",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Partner {p1} breached the fiduciary duty not to compete with the partnership; partner {p2} can demand that {p1} disgorge and surrender the entire {rand_fmt(secret_profit)} profit to the partnership, and may seek judicial dissolution."
    )

    worked = (
        f"**Direct Competition & Breach of Fiduciary Duty**\n\n"
        f"- **Prohibition on Competition**: A partner cannot compete with their own firm without express mutual consent.\n"
        f"- **Remedies**: All secret earnings ({rand_fmt(secret_profit)}) acquired through competing activities belong in law to the partnership.\n"
        f"- **Judicial Dissolution**: Such conduct shatters the mutual trust essential for partnership, entitling {p2} to dissolve the firm with costs."
    )

    hints = make_hints(
        "Can a partner secretly run a side business competing with their own partnership?",
        "No; they must account for and surrender all secret profits to the firm.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("32_competing_private_business_conflict_of_interest", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Partner misappropriation of assets: taking partnership merchandise or vehicles without recording drawings."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    stock_val = r.choice([28000, 42000, 56000, 75000])

    q_text = (
        f"Partner **{p1}** removes **{rand_fmt(stock_val)}** worth of building supplies from **{biz}**'s inventory "
        f"for personal home additions, instructing the inventory clerk to record it as 'stock shrinkage/breakage' "
        f"instead of debiting **Drawings: {p1}**. What is the accounting and ethical impact of this action?"
    )

    options = [
        f"It conceals personal drawings, artificially inflates cost of sales, depresses partnership net profit, and unfairly reduces the profit share of co-partner {p2}.",
        "It is acceptable practice because partners co-own all assets and are entitled to withdraw stock without bookkeeping adjustments.",
        "It accurately reflects trading stock losses under the perpetual inventory system.",
        "It provides a legitimate tax shield by writing off stock before annual assessment by SARS.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"It conceals personal drawings, artificially inflates cost of sales, depresses partnership net profit, and unfairly reduces the profit share of co-partner {p2}."
    )

    worked = (
        f"**Misappropriation of Trading Stock & Concealed Drawings**\n\n"
        f"- **Business Entity Rule**: The transactions of the partnership must be kept strictly distinct from the private affairs of the owners.\n"
        f"- **Accounting Impact**: Hiding {rand_fmt(stock_val)} of drawings as stock loss overstates Cost of Sales, lowering partnership profit.\n"
        f"- **Harm to Partner {p2}**: {p2}'s legitimate distribution of final profit is reduced because {p1}'s private gain was recorded as a shared business loss."
    )

    hints = make_hints(
        "What happens when a partner takes stock for private use but calls it a business loss?",
        "It artificially lowers the profit of the firm and cheats the co-partner of their rightful share.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("33_misappropriation_of_partnership_assets_drawings", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Partner using business funds to settle private household debts or personal credit cards."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    private_exp = r.choice([38000, 52000, 68000, 84000])

    q_text = (
        f"Partner **{p1}** uses the partnership's electronic banking facility to settle **{rand_fmt(private_exp)}** "
        f"in private credit card debts and holiday flights, directing the accountant to classify the payments as "
        f"'Travel and Entertainment' business expenses. What accounting principle is breached, and how must this be corrected?"
    )

    options = [
        f"Breaches the Business Entity Principle; the R{private_exp:,} must be debited to Drawings: {p1} and credited to Bank, ensuring operating expenses are not falsely inflated.",
        f"Breaches the Going Concern Principle; the partnership must immediately file for liquidation with the CIPC.",
        f"Breaches the Materiality Principle; no adjusting entry is needed if partnership turnover exceeds R5 000 000.",
        f"Breaches the Historical Cost Principle; the amount must be credited directly to the Capital account of {p2}.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Breaches the Business Entity Principle; the R{private_exp:,} must be debited to Drawings: {p1} and credited to Bank, ensuring operating expenses are not falsely inflated."
    )

    worked = (
        f"**Business Entity Concept & Private Expenditures**\n\n"
        f"- **Entity Principle**: The business enterprise is a separate financial entity from its partners.\n"
        f"- **Misclassification Error**: Booking personal expenses of {rand_fmt(private_exp)} as business overheads "
        f"artificially suppresses net profit and cheats SARS and the other partner.\n"
        f"- **Correcting Entry**:\n"
        f"  Debit: Drawings: {p1} ({rand_fmt(private_exp)})\n"
        f"  Credit: Travel and Entertainment Expense ({rand_fmt(private_exp)})"
    )

    hints = make_hints(
        "Which accounting principle says private spending must not be mixed with company expenses?",
        "The Business Entity Principle; private spending must be recorded as Drawings.",
        worked,
    )

    d_spec = build_fraud_triangle_svg(
        r,
        business_name=biz,
        pressure_desc="High personal credit card debt and luxury travel",
        opportunity_desc="Access to commercial EFT banking tokens without dual sign-off",
        rationalization_desc="'I work harder than my partner, so I deserve company perks'",
    )
    return finish("34_private_debts_settled_with_partnership_funds", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Failure to disclose personal interest in a supplier awarded a lucrative contract by the partnership."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    contract_val = r.choice([250000, 450000, 600000, 850000])

    q_text = (
        f"Partner **{p1}** awards a **{rand_fmt(contract_val)}** logistics contract on behalf of **{biz}** to a transport firm "
        f"wholly owned by {p1}'s domestic spouse, without disclosing this relationship or obtaining competitive quotes. "
        f"Which King IV governance principle has been directly violated?"
    )

    options = [
        "Transparency and Fairness, because failing to disclose a personal conflict of interest and bypassing competitive tender processes prevents fair market pricing and abuses partnership trust.",
        "Corporate Social Responsibility, because the logistics firm is located within the same municipal district.",
        "Employment Equity, because the contractor was selected without affirmative action weighting.",
        "Triple Bottom Line, because logistics transport increases the carbon footprint of the firm.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Transparency and Fairness, because failing to disclose a personal conflict of interest and bypassing competitive tender processes prevents fair market pricing and abuses partnership trust."
    )

    worked = (
        f"**Conflict of Interest & King IV Disclosure**\n\n"
        f"- **King IV Governance**: Leaders must act with **Transparency** and **Accountability**.\n"
        f"- **Related-Party Transactions**: When awarding contracts ({rand_fmt(contract_val)}) to family members or affiliated entities, "
        f"the partner must make full formal disclosure of their interest and recuse themselves from the procurement decision.\n"
        f"- **Fairness**: Procuring without competitive tenders risks overpaying, violating the fiduciary obligation to partner {p2}."
    )

    hints = make_hints(
        "What governance pillar requires full disclosure when doing business with a partner's family member?",
        "Transparency and Fairness; conflicts of interest must be disclosed openly.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("35_undisclosed_related_party_supplier_conflict", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Disproportionate workload disputes: active managing partner vs silent partner profit entitlement."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"Partner **{p1}** works 60 hours per week managing daily warehouse operations at **{biz}**, while partner **{p2}** "
        f"acts as a dormant (silent) partner who only contributed capital. Feeling aggrieved, partner **{p1}** unilaterally "
        f"transfers an extra R25 000 monthly from the partnership account into their personal account as a 'hard-work allowance'. "
        f"What is the lawful and ethical procedure to resolve this imbalance?"
    )

    options = [
        f"Partner {p1} cannot unilaterally self-award unagreed remuneration; both partners must formally renegotiate the Partnership Agreement to provide an agreed monthly Partner Salary to {p1} before dividing remaining profits.",
        f"Partner {p1} is legally entitled to withdraw any amount necessary to match industry executive remuneration benchmarks.",
        f"Partner {p1} should alter the ownership registration at the Deeds Office to transfer all equity to themselves.",
        f"Partner {p2} must be expelled automatically from the partnership under the Basic Conditions of Employment Act.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Partner {p1} cannot unilaterally self-award unagreed remuneration; both partners must formally renegotiate the Partnership Agreement to provide an agreed monthly Partner Salary to {p1} before dividing remaining profits."
    )

    worked = (
        f"**Workload Imbalance & Partnership Remuneration**\n\n"
        f"- **Legal Baseline**: Under the Partnership Act, partners are not entitled to remuneration for services rendered "
        f"unless expressly stipulated in the partnership agreement.\n"
        f"- **Unilateral Withdrawals**: Withdrawing unauthorized funds constitutes misappropriation of assets.\n"
        f"- **Ethical Resolution**: Formal renegotiation of the partnership deed to grant {p1} an agreed salary allowance "
        f"as an primary appropriation of profit in the Appropriation Account."
    )

    hints = make_hints(
        "Can a partner simply take extra cash because they work longer hours than their partner?",
        "No; compensation terms must be formally agreed upon in the Partnership Agreement.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("36_disproportionate_workload_and_profit_sharing_disputes", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Unethical alteration of partnership agreement clauses regarding interest on capital or salary allowances."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    old_rate = r.choice([6, 8, 10])
    new_rate = old_rate + r.choice([4, 5, 6])

    q_text = (
        f"Partner **{p1}**, who contributed 75% of the initial capital in **{biz}**, secretly instructs the accounting clerk "
        f"to calculate interest on capital at **{new_rate}%** instead of the contractually agreed **{old_rate}%** "
        f"stipulated in the signed partnership deed. Why is this alteration legally void and ethically corrupt?"
    )

    options = [
        "A partnership agreement is a legally binding contract between all partners; terms regarding profit distribution, salaries, and interest on capital can only be altered through mutual written consent of all partners.",
        "Interest on capital is strictly prohibited by SARS under the Income Tax Act for commercial retail partnerships.",
        "The change is valid as long as the partner with majority capital contribution approves it in writing.",
        "Alterations are permitted provided the bank overdraft interest rate exceeds the capital interest rate.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "A partnership agreement is a legally binding contract between all partners; terms regarding profit distribution, salaries, and interest on capital can only be altered through mutual written consent of all partners."
    )

    worked = (
        f"**Sanctity of Partnership Contracts**\n\n"
        f"- **Contractual Law**: The partnership agreement sets the terms of association. No single partner, regardless "
        f"of capital weighting, has the unilateral right to amend clauses.\n"
        f"- **Appropriation Impact**: Arbitrarily raising interest from {old_rate}% to {new_rate}% diverts partnership earnings "
        f"to {p1}, depriving {p2} of their rightful share of final net profit.\n"
        f"- **Breach of Trust**: Concealing the instruction from co-partner {p2} constitutes active deceit."
    )

    hints = make_hints(
        "Can a majority capital contributor change the interest rate without the other partner's agreement?",
        "No; changes to a partnership contract require mutual agreement from all partners.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("37_unauthorized_alteration_of_partnership_agreement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Unilateral borrowing: partner taking out unauthorized loans in the firm's name."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    loan_amt = r.choice([200000, 350000, 500000, 750000])

    q_text = (
        f"Without the knowledge or consent of partner **{p2}**, partner **{p1}** uses the partnership letterhead "
        f"and business credentials to obtain a **{rand_fmt(loan_amt)}** commercial bank loan, subsequently diverting "
        f"the borrowed funds into a speculative private property development. What are the legal implications for the firm and {p2}?"
    )

    options = [
        f"Under mutual agency, external third parties (the bank) acting in good faith may hold the partnership jointly and severally liable; however, internally, {p1} has committed severe breach of fiduciary duty and fraud, and must personally indemnify {p2} and the firm.",
        f"The partnership bears zero legal liability because commercial banks cannot enforce loans without biometric signatures of all partners.",
        f"Partner {p2} is solely liable to repay the loan because {p1} acted as the managing representative.",
        f"The debt is automatically transferred to the South African Reserve Bank under insolvency guarantee legislation.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Under mutual agency, external third parties (the bank) acting in good faith may hold the partnership jointly and severally liable; however, internally, {p1} has committed severe breach of fiduciary duty and fraud, and must personally indemnify {p2} and the firm."
    )

    worked = (
        f"**Mutual Agency & Unauthorized Borrowing**\n\n"
        f"- **External Liability (Third Parties)**: Because each partner has apparent authority as an agent of the firm, "
        f"a commercial bank lending {rand_fmt(loan_amt)} in good faith can enforce repayment against partnership assets.\n"
        f"- **Internal Fiduciary Breach**: Internally, partner {p1} acted ultra vires (beyond authority) and with fraudulent intent.\n"
        f"- **Remedies for Partner {p2}**: {p2} can hold {p1} personally liable to repay all principal, interest, and costs, "
        f"and can initiate criminal fraud charges."
    )

    hints = make_hints(
        "Is the partnership liable to the bank when one partner takes out a loan in the firm's name without consent?",
        "Yes, external creditors can hold the firm liable under mutual agency, but the rogue partner must indemnify the firm.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("38_unilateral_unauthorized_borrowing_in_firm_name", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Covering up partnership trading losses to mislead commercial banks for loan refinancing."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    loss_amt = r.choice([150000, 280000, 420000, 600000])

    q_text = (
        f"Facing cash-flow difficulties, **{biz}** incurred a net trading loss of **{rand_fmt(loss_amt)}**. "
        f"To secure a critical bank overdraft renewal, partners **{p1}** and **{p2}** conspire to suppress accrued interest "
        f"and overstate closing inventory to present a fictitious net profit. What are the legal consequences of this deceit?"
    )

    options = [
        "It constitutes common-law fraud and fraudulent misrepresentation; the bank is entitled to immediately cancel the facility, demand full repayment, and lay criminal charges against both partners.",
        "It is standard commercial negotiation and does not carry legal penalties if the loan is subsequently repaid.",
        "The partners face only an administrative warning from the Registrar of Companies (CIPC).",
        "It is treated as a routine non-material accounting error that is corrected in the subsequent year's trial balance.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "It constitutes common-law fraud and fraudulent misrepresentation; the bank is entitled to immediately cancel the facility, demand full repayment, and lay criminal charges against both partners."
    )

    worked = (
        f"**Fraudulent Misrepresentation to Creditors**\n\n"
        f"- **Definition of Fraud**: An unlawful and intentional making of a misrepresentation which causes actual or potential prejudice.\n"
        f"- **Consequences**: Falsifying financial statements to conceal a {rand_fmt(loss_amt)} loss defrauds the lending institution.\n"
        f"- **Legal Liability**: Criminal prosecution under South African law, immediate revocation of banking facilities, "
        f"and personal sequestration of the partners."
    )

    hints = make_hints(
        "What happens when business owners falsify accounts to get a bank loan?",
        "It is criminal fraud; the bank can cancel the loan and lay criminal charges.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("39_covering_up_trading_losses_for_bank_refinancing", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Confidentiality breaches: partner disclosing confidential client lists or product formulas to competitors."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    payment = r.choice([50000, 90000, 135000, 200000])

    q_text = (
        f"Partner **{p1}** copies **{biz}**'s proprietary customer pricing database and confidential wholesale supplier discounts, "
        f"selling the data to a commercial competitor for a private cash payment of **{rand_fmt(payment)}**. "
        f"Which ethical principles and statutes are violated by this breach?"
    )

    options = [
        "Violates the SAICA principle of Confidentiality, King IV Accountability, common-law fiduciary loyalty, and provisions of the Protection of Personal Information Act (POPIA).",
        "Violates the Basic Conditions of Employment Act regarding overtime compensation.",
        "Violates the Value-Added Tax Act regarding zero-rated export supplies.",
        "Violates only the National Credit Act regarding reckless lending disclosures.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Violates the SAICA principle of Confidentiality, King IV Accountability, common-law fiduciary loyalty, and provisions of the Protection of Personal Information Act (POPIA)."
    )

    worked = (
        f"**Confidentiality & Data Protection Breaches**\n\n"
        f"- **Confidentiality Principle**: Professionals and business owners must not disclose confidential business "
        f"information acquired in the course of operations without proper authority.\n"
        f"- **POPIA Compliance**: Disclosing client data breaches statutory data protection obligations.\n"
        f"- **Remedy**: Partner {p1} must forfeit the {rand_fmt(payment)} illicit proceeds to the firm and faces civil damages for lost business goodwill."
    )

    hints = make_hints(
        "What principle is breached when business secrets or client lists are leaked to rivals?",
        "Confidentiality and common-law fiduciary loyalty, as well as POPIA legislation.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("40_breach_of_confidentiality_client_data_leak", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 41–50: WHISTLEBLOWING, ETHICAL RESOLUTION FRAMEWORK & CASE STUDIES
# =====================================================================

def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Whistleblowing definition, ethical duty, and the Protected Disclosures Act."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"An assistant bookkeeper at **{biz}** discovers systematic VAT fraud orchestrated by the partners. "
        f"The employee fears being dismissed if they disclose this information to the authorities. "
        f"How does South Africa's **Protected Disclosures Act (Act 26 of 2000)** protect this employee?"
    )

    options = [
        "It shields employees from occupational detriment (such as dismissal, suspension, demotion, harassment, or civil liability) when making a bona fide protected disclosure of criminal or unlawful conduct.",
        "It guarantees an automatic cash reward of 20% of all recovered tax revenues from SARS.",
        "It immediately dissolves the partnership and transfers business assets to the reporting employee.",
        "It requires the employee to obtain written permission from the partners before contacting law enforcement.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "It shields employees from occupational detriment (such as dismissal, suspension, demotion, harassment, or civil liability) when making a bona fide protected disclosure of criminal or unlawful conduct."
    )

    worked = (
        f"**Whistleblowing & The Protected Disclosures Act**\n\n"
        f"- **Purpose**: To encourage employees to disclose unlawful conduct without fear of retaliation.\n"
        f"- **Occupational Detriment**: The Act prohibits employers from subjecting whistleblowers to disciplinary action, "
        f"dismissal, demotion, or harassment.\n"
        f"- **Protected Route**: Disclosures made in good faith to prescribed bodies (e.g. SARS, Public Protector, SAPS, or internal hotlines) "
        f"are legally protected."
    )

    hints = make_hints(
        "What protection does the Protected Disclosures Act give to whistleblowers?",
        "It protects employees against occupational detriment such as dismissal, demotion, or harassment.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("41_whistleblowing_definition_and_protected_disclosures_act", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Internal reporting channels: ethics hotlines, audit committees, and ombudsman mechanisms."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"**{biz}** decides to establish an internal whistleblowing mechanism. "
        f"Which design feature is most critical to ensure that employees feel safe and willing to report ethical violations?"
    )

    options = [
        "Establishing an independent, confidential, anonymous reporting hotline operated by a dedicated third-party provider, accompanied by a strict zero-retaliation corporate policy.",
        "Requiring all reports to be submitted in person to the managing partner during quarterly performance evaluations.",
        "Requiring employees to deposit a R500 administration fee before an investigation is initiated.",
        "Publishing the names and staff numbers of all informants on the staff tearoom noticeboard.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Establishing an independent, confidential, anonymous reporting hotline operated by a dedicated third-party provider, accompanied by a strict zero-retaliation corporate policy."
    )

    worked = (
        f"**Effective Whistleblowing Mechanisms**\n\n"
        f"- **Confidentiality & Anonymity**: Employees only report wrongdoing when they are confident their identities cannot be compromised.\n"
        f"- **Third-Party Hotlines**: Independent toll-free hotlines remove internal conflicts of interest.\n"
        f"- **Zero-Tolerance for Retaliation**: Enforcing harsh penalties against managers who intimidate whistleblowers fosters an ethical culture."
    )

    hints = make_hints(
        "What makes employees trust a company whistleblowing hotline?",
        "Total anonymity, independent operation, and strict protection against retaliation.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("42_internal_reporting_mechanisms_ethics_hotlines", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: External reporting obligations: when accountants must report illegal acts (SARS, FIC)."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    laundered_sum = r.choice([350000, 600000, 950000, 1500000])

    q_text = (
        f"A registered accounting officer inspecting the books of **{biz}** uncovers clear documentary proof of "
        f"systematic money laundering involving **{rand_fmt(laundered_sum)}** in cash deposits. "
        f"Under the Financial Intelligence Centre Act (FICA) Section 29, what is the accountant's statutory obligation?"
    )

    options = [
        "The accountant has a mandatory legal obligation to submit a Suspicious Transaction Report (STR) to the Financial Intelligence Centre (FIC); statutory duty overrides client confidentiality.",
        "The accountant must preserve absolute client confidentiality and remain silent under all circumstances.",
        "The accountant must advise the partners to spread the deposits across multiple accounts to avoid automated detection.",
        "The accountant may only report the matter after receiving written authorization from the partners.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "The accountant has a mandatory legal obligation to submit a Suspicious Transaction Report (STR) to the Financial Intelligence Centre (FIC); statutory duty overrides client confidentiality."
    )

    worked = (
        f"**Statutory Reporting Under FICA (Section 29)**\n\n"
        f"- **Mandatory Duty**: Accountants and accountable institutions must report suspicious or unusual transactions "
        f"to the Financial Intelligence Centre (FIC).\n"
        f"- **Confidentiality vs Public Duty**: Statutory anti-money laundering reporting overrides professional client confidentiality.\n"
        f"- **Tipping Off**: The reporter is legally prohibited from informing the business that a report has been filed."
    )

    hints = make_hints(
        "Does client confidentiality protect business owners who commit money laundering?",
        "No; FICA Section 29 requires reporting suspicious transactions to the FIC.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("43_external_reporting_obligations_sars_and_fic", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: The Fraud Triangle model: Pressure/Incentive, Opportunity, and Rationalization analysis."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"An accountant at **{biz}** who has severe personal gambling debts notices that inventory counts are never "
        f"verified by management. They steal stock, thinking: 'The owners make millions while I am underpaid.' "
        f"In Donald Cressey's **Fraud Triangle**, which factor does the lack of inventory verification represent?"
    )

    options = [
        "Opportunity (the perceived absence of internal controls that allows the perpetrator to commit and conceal the fraud).",
        "Pressure / Incentive (the financial problem or debt pushing the individual to steal).",
        "Rationalization (the internal moral justification manufactured to defend the crime).",
        "Fiduciary Accountability (the legal governance mandate).",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Opportunity (the perceived absence of internal controls that allows the perpetrator to commit and conceal the fraud)."
    )

    worked = (
        f"**The Fraud Triangle Elements**\n\n"
        f"1. **Pressure / Incentive**: Personal gambling debts and financial strain.\n"
        f"2. **Opportunity**: Lack of inventory verification, missing stock counts, and weak segregation of duties.\n"
        f"3. **Rationalization**: 'The owners make millions while I am underpaid.'\n\n"
        f"- **Internal Control Invariant**: Management cannot easily eliminate an employee's personal pressure or mental thoughts, "
        f"but strict internal controls can eliminate **Opportunity**."
    )

    hints = make_hints(
        "Which corner of the fraud triangle relates to weak internal controls?",
        "Opportunity represents the weakness in controls that allows fraud to happen.",
        worked,
    )

    d_spec = build_fraud_triangle_svg(
        r,
        business_name=biz,
        pressure_desc="Severe personal gambling debt crisis",
        opportunity_desc="Inventory counts never verified by management",
        rationalization_desc="'The owners make millions while I am underpaid'",
    )
    return finish("44_fraud_triangle_three_elements_analysis", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: 5-step Ethical Decision-Making Framework."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"When faced with a complex commercial dilemma at **{biz}**, which sequence correctly reflects "
        f"the standard **Ethical Decision-Making Framework** used in professional accounting?"
    )

    options = [
        "1. Identify and define the ethical dilemma -> 2. Identify affected stakeholders -> 3. Evaluate consequences and legal implications -> 4. Apply ethical principles and alternatives -> 5. Decide and implement the ethical course of action.",
        "1. Maximize immediate short-term revenue -> 2. Consult the commercial bank -> 3. Settle creditor claims -> 4. Publish press release -> 5. Finalize audited accounts.",
        "1. Conceal variances from auditors -> 2. Identify the whistleblower -> 3. Terminate employee contracts -> 4. Revise trial balance -> 5. Distribute partner drawings.",
        "1. Calculate tax liability -> 2. Submit provisional return -> 3. Dispute municipal rates -> 4. Review depreciation -> 5. Appoint new suppliers.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "1. Identify and define the ethical dilemma -> 2. Identify affected stakeholders -> 3. Evaluate consequences and legal implications -> 4. Apply ethical principles and alternatives -> 5. Decide and implement the ethical course of action."
    )

    worked = (
        f"**Ethical Decision-Making Framework Steps**\n\n"
        f"1. **Define the Issue**: Clearly pinpoint what moral or accounting rule is in question.\n"
        f"2. **Identify Stakeholders**: Determine who will be harmed or affected (partners, employees, SARS, bank, public).\n"
        f"3. **Evaluate Implications**: Analyze legal regulations and King IV principles.\n"
        f"4. **Develop Alternatives**: Formulate courses of action consistent with professional integrity.\n"
        f"5. **Execute & Monitor**: Choose the most ethical path and verify compliance."
    )

    hints = make_hints(
        "What is the first step in solving any ethical dilemma?",
        "Identifying and defining the specific dilemma and affected stakeholders.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("45_five_step_ethical_decision_making_framework", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Remedial disciplinary and legal actions: dismissal, civil recovery of stolen funds, criminal prosecution."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    theft_amt = r.choice([95000, 160000, 240000, 380000])

    q_text = (
        f"Following a forensic investigation, an accounts clerk at **{biz}** is caught having embezzled **{rand_fmt(theft_amt)}**. "
        f"What are the three distinct legal and disciplinary avenues that management must pursue to achieve full accountability?"
    )

    options = [
        "1. Internal labour disciplinary hearing (leading to summary dismissal for gross misconduct); 2. Civil litigation (to freeze assets and obtain a court restitution order); 3. Criminal reporting (opening a docket with the SAPS for fraud).",
        "1. Verbal warning; 2. Salary advance; 3. Transfer to the procurement department.",
        "1. Requesting the employee to resign voluntarily without recording the theft; 2. Writing off the loss as discount allowed; 3. Closing the customer account.",
        "1. Withholding UIF contributions; 2. Deducting the theft from other employees' wages; 3. Paying SARS a penalty fee.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "1. Internal labour disciplinary hearing (leading to summary dismissal for gross misconduct); 2. Civil litigation (to freeze assets and obtain a court restitution order); 3. Criminal reporting (opening a docket with the SAPS for fraud)."
    )

    worked = (
        f"**Threefold Legal Remedy for Commercial Embezzlement**\n\n"
        f"1. **Disciplinary Action (Labour Law)**: Fair disciplinary inquiry per the Labour Relations Act, resulting in dismissal.\n"
        f"2. **Civil Recovery (Civil Law)**: Suing the perpetrator for {rand_fmt(theft_amt)} to recover stolen partnership assets.\n"
        f"3. **Criminal Justice (Criminal Law)**: Reporting the crime to the SAPS for formal prosecution under the Criminal Procedure Act."
    )

    hints = make_hints(
        "What three tracks must a business pursue when an employee steals money?",
        "Internal dismissal (labour), suing for money back (civil), and opening a police case (criminal).",
        worked,
    )

    d_spec = build_fraud_triangle_svg(
        r,
        business_name=biz,
        pressure_desc="Extravagant personal expenditure demands",
        opportunity_desc="Uncontrolled access to accounts receivable ledger",
        rationalization_desc="'The business earns plenty; I need it more'",
    )
    return finish("46_remedial_disciplinary_and_legal_consequences", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Analyzing ethical dilemmas involving junior bookkeeper ordered by senior partner to falsify entries."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"Senior partner **{p1}** commands a newly hired junior bookkeeper at **{biz}** to backdate sales invoices "
        f"and conceal customer credit notes to inflate monthly revenue, threatening: 'Do this or your probation will be terminated.' "
        f"What is the ethically and professionally correct action for the bookkeeper?"
    )

    options = [
        f"Refuse to falsify records, document the instruction in writing, seek advice from senior partner {p2} or an independent professional accounting body (e.g. SAIPA/SAICA), and report through whistleblowing channels if coerced.",
        "Comply fully because subordinates are legally exempt from culpability when following direct instructions of their employers.",
        "Falsify the records quietly and ask the partner for a 10% salary increase as compensation.",
        "Delete all accounting software backups so no historical trail can be audited.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Refuse to falsify records, document the instruction in writing, seek advice from senior partner {p2} or an independent professional accounting body (e.g. SAIPA/SAICA), and report through whistleblowing channels if coerced."
    )

    worked = (
        f"**Subordinate Dilemma & Unlawful Orders**\n\n"
        f"- **No Defense in Law**: 'I was just following orders' is not a legal or ethical defense for falsifying financial records.\n"
        f"- **Professional Duty**: The bookkeeper must maintain **Integrity** and **Objectivity**.\n"
        f"- **Procedure**: (1) Politely decline, (2) Document date/time/content of instruction, (3) Escalate to co-partner {p2} "
        f"or external professional institute, (4) Use the Protected Disclosures Act if threatened."
    )

    hints = make_hints(
        "Is an employee allowed to follow an illegal order from their boss?",
        "No; employees must not carry out fraudulent instructions and must document and report the coercion.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("47_junior_accountant_dilemma_superior_instruction_to_falsify", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Social media ethics: employee or partner venting online about confidential business disputes."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"After a heated internal disagreement regarding profit distributions at **{biz}**, partner **{p1}** publishes "
        f"disparaging remarks on public social media, claiming the business is near insolvency and accusing partner **{p2}** "
        f"of dishonesty. How does this conduct violate King IV principles and commercial ethics?"
    )

    options = [
        "Violates the King IV principle of Responsible Leadership and the duty of loyalty, inflicting severe reputational harm, shattering public trust, and destroying business goodwill.",
        "It is protected free speech that has zero legal or contractual relevance to commercial partnerships.",
        "It is permissible provided the post receives fewer than 1 000 online impressions.",
        "It is standard advertising practice to generate consumer interest in forthcoming clearance sales.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Violates the King IV principle of Responsible Leadership and the duty of loyalty, inflicting severe reputational harm, shattering public trust, and destroying business goodwill."
    )

    worked = (
        f"**Social Media Conduct & Fiduciary Duty**\n\n"
        f"- **King IV Leadership**: Leaders must act with **Responsibility** to preserve the organization's reputation and stakeholder value.\n"
        f"- **Harm to Enterprise**: Public disparagement impairs bank credit lines, frightens suppliers, and drives away customers.\n"
        f"- **Legal Consequences**: Partner {p2} and the partnership can sue for defamation and breach of partnership loyalty, "
        f"seeking interdicts and damages."
    )

    hints = make_hints(
        "What happens when a partner airs company grievances on social media?",
        "It violates responsible leadership and good faith, damaging business goodwill and reputation.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("48_social_media_ethics_and_business_reputation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Supplier relationship ethics: accepting lavish hospitality, gifts, or overseas trips from prospective vendors."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    trip_val = r.choice([35000, 50000, 75000, 110000])

    q_text = (
        f"While evaluating three competing tenders for commercial packaging machinery at **{biz}**, one vendor offers "
        f"the procurement committee an all-expenses-paid luxury overseas vacation valued at **{rand_fmt(trip_val)}**. "
        f"Why must the committee refuse this offer according to professional procurement ethics?"
    )

    options = [
        "Accepting lavish gifts or hospitality creates a severe conflict of interest and familiarity threat that compromises professional objectivity, predisposing the committee to award contracts based on personal perks rather than commercial merit.",
        "The committee should accept the vacation provided all members travel in economy class.",
        "Accepting the gift is mandatory under customary international commercial trade etiquette.",
        "The offer is acceptable if the vendor deducts the R35 000 from the final capital equipment invoice.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Accepting lavish gifts or hospitality creates a severe conflict of interest and familiarity threat that compromises professional objectivity, predisposing the committee to award contracts based on personal perks rather than commercial merit."
    )

    worked = (
        f"**Gifts, Hospitality & Professional Objectivity**\n\n"
        f"- **Threat to Independence**: Lavish gifts ({rand_fmt(trip_val)}) create severe **Self-Interest** and **Familiarity** threats.\n"
        f"- **SAICA Principle of Objectivity**: Commercial decisions must be founded solely on price, quality, and supplier reliability.\n"
        f"- **Corporate Gift Policy**: Organizations should enforce a clear threshold (e.g. modest promotional items only) and a strict ban on all gifts during active tender bidding."
    )

    hints = make_hints(
        "Can a purchasing team accept expensive holidays from companies bidding on contracts?",
        "No; accepting lavish gifts destroys objectivity and compromises the tender process.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("49_supplier_hospitality_and_gift_policy_ethics", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Master Case: evaluating a multi-dimensional commercial scandal formulating a formal King IV report."""
    r = random.Random(seed)
    biz, p1, p2, city = pick(r, PARTNERSHIP_BUSINESSES)
    fraud_total = r.choice([450000, 750000, 1100000, 1500000])

    q_text = (
        f"A forensic audit of **{biz}** in {city} uncovers a systemic crisis: unrecorded cash sales of {rand_fmt(fraud_total // 3)}, "
        f"ghost workers on payroll, undisclosed kickbacks to the procurement officer, and retaliatory dismissal of an internal whistleblower. "
        f"As an independent King IV governance advisor, which holistic remediation strategy must you recommend to restore institutional integrity?"
    )

    options = [
        "1. Institute external forensic audit and restate all financial and tax returns; 2. Enact strict segregation of duties and third-party anonymous hotlines; 3. Enforce King IV governance pillars (Transparency, Accountability, Fairness, Responsibility); 4. Pursue criminal, civil, and labour sanctions against all culpable individuals.",
        "1. Increase retail selling prices by 25% to cover the losses; 2. Suppress the audit findings to avoid bank suspicion; 3. Replace all local staff with temporary agency workers.",
        "1. Dissolve the partnership immediately and re-register under a new name to erase tax debts; 2. Offer the whistleblower a confidential cash settlement.",
        "1. Write off all unaccounted funds as goodwill in the balance sheet; 2. Prohibit employees from discussing financial matters.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "1. Institute external forensic audit and restate all financial and tax returns; 2. Enact strict segregation of duties and third-party anonymous hotlines; 3. Enforce King IV governance pillars (Transparency, Accountability, Fairness, Responsibility); 4. Pursue criminal, civil, and labour sanctions against all culpable individuals."
    )

    worked = (
        f"**Comprehensive King IV Master Governance Recovery Plan**\n\n"
        f"1. **Transparency**: Full disclosure to SARS, creditors, and banks, followed by formal restatement of falsified accounts.\n"
        f"2. **Accountability**: Summary disciplinary dismissal, civil asset forfeiture to recover {rand_fmt(fraud_total)}, and criminal charges under PRECCA.\n"
        f"3. **Fairness**: Immediate reinstatement and compensation for the retaliated whistleblower under the Protected Disclosures Act.\n"
        f"4. **Responsibility**: Re-engineering internal controls, independent payroll verification, and a culture of moral leadership."
    )

    hints = make_hints(
        "How does King IV guide the total remediation of a major commercial scandal?",
        "Through full disclosure, strong internal controls, whistleblower protection, and legal accountability.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("50_master_case_multi_dimensional_commercial_scandal", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_fraudulent_input_vat_claims": arch_26,
    "27_ghost_employees_payroll_fraud": arch_27,
    "28_cash_skimming_and_petty_cash_embezzlement": arch_28,
    "29_kickbacks_and_procurement_bribery": arch_29,
    "30_bad_debts_provision_earnings_management": arch_30,
    "31_partnership_fiduciary_duty_uberrima_fides": arch_31,
    "32_competing_private_business_conflict_of_interest": arch_32,
    "33_misappropriation_of_partnership_assets_drawings": arch_33,
    "34_private_debts_settled_with_partnership_funds": arch_34,
    "35_undisclosed_related_party_supplier_conflict": arch_35,
    "36_disproportionate_workload_and_profit_sharing_disputes": arch_36,
    "37_unauthorized_alteration_of_partnership_agreement": arch_37,
    "38_unilateral_unauthorized_borrowing_in_firm_name": arch_38,
    "39_covering_up_trading_losses_for_bank_refinancing": arch_39,
    "40_breach_of_confidentiality_client_data_leak": arch_40,
    "41_whistleblowing_definition_and_protected_disclosures_act": arch_41,
    "42_internal_reporting_mechanisms_ethics_hotlines": arch_42,
    "43_external_reporting_obligations_sars_and_fic": arch_43,
    "44_fraud_triangle_three_elements_analysis": arch_44,
    "45_five_step_ethical_decision_making_framework": arch_45,
    "46_remedial_disciplinary_and_legal_consequences": arch_46,
    "47_junior_accountant_dilemma_superior_instruction_to_falsify": arch_47,
    "48_social_media_ethics_and_business_reputation": arch_48,
    "49_supplier_hospitality_and_gift_policy_ethics": arch_49,
    "50_master_case_multi_dimensional_commercial_scandal": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

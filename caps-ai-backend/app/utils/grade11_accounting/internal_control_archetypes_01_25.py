"""Grade 11 Accounting Term 2 Topic 12: Internal Control — Archetypes 01 to 25.

Covers:
- Internal Control Principles & COSO Framework (01–10)
- Internal Control over Cash, Banking & Payments (11–20)
- Internal Control over Inventories & Trading Stock (21–25)

Grounded in curriculum_docs_auto/Accounting_Gr11/Term 2/01. Internal Control.md and the COSO framework.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.internal_control_common import (
    BUSINESS_NAMES,
    build_coso_pyramid_svg,
    build_fraud_vulnerability_matrix_svg,
    build_internal_control_cycle_flow_svg,
    finish,
    make_hints,
    md_table,
    pct_fmt,
    pick,
    rand_fmt,
    ratio_fmt,
    shuffle_options,
)


# =====================================================================
# 01–10: INTERNAL CONTROL PRINCIPLES & COSO FRAMEWORK
# =====================================================================

def arch_01(seed: int, **kw: Any) -> Dict[str, Any]:
    """01: Definition, fundamental purpose, and core objectives of internal control systems."""
    r = random.Random(seed)
    biz, partners, city = pick(r, BUSINESS_NAMES)

    q = (
        f"The managing partners of **{biz}** in {city} are reviewing their operational procedures. "
        f"Which statement best defines the **fundamental purpose and core objectives of an internal control system** "
        f"in a commercial enterprise?"
    )
    ans = (
        "To safeguard business assets, ensure the accuracy and reliability of financial records, "
        "promote operational efficiency, and encourage adherence to prescribed managerial policies and legal regulations."
    )
    wrongs = [
        "To guarantee that the business achieves a 100% markup on cost across all product categories without exception.",
        "To eliminate all operating expenses and replace external audit procedures entirely.",
        "To delegate all financial management responsibilities exclusively to junior clerical staff.",
        "To ensure that all sales are conducted strictly on a cash-only basis to avoid bad debts.",
        "To prevent SARS from conducting tax audits on the partnership's annual VAT declarations.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Definition and Core Objectives of Internal Control**\n\n"
        f"An internal control system consists of all the policies, procedures, and practices adopted by management to:\n"
        f"1. **Safeguard Assets**: Protect physical inventory, cash, and equipment from theft, fraud, and waste.\n"
        f"2. **Ensure Accurate Financial Records**: Guarantee completeness and reliability in accounting journals and ledgers.\n"
        f"3. **Promote Operational Efficiency**: Minimize duplicate work, errors, and supply bottlenecks.\n"
        f"4. **Ensure Compliance**: Adhere to relevant laws (e.g., VAT Act, BCEA, King IV) and internal directives."
    )
    h = make_hints(
        "Think about what internal controls protect: assets, records, efficiency, and compliance.",
        "Internal controls safeguard assets, ensure accurate reporting, and promote efficient compliance.",
        worked,
    )
    d = build_coso_pyramid_svg(r, 1, biz)
    return finish("01_internal_control_definition_and_core_objectives", q, opts, ai, worked, h, d)


def arch_02(seed: int, **kw: Any) -> Dict[str, Any]:
    """02: The 5 components of the COSO internal control framework."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    comp_idx = pick(r, [1, 2, 3, 4, 5])

    details = {
        1: ("Control Environment", "The foundational ethical tone set by leadership, integrity values, and governance structure."),
        2: ("Risk Assessment", "The ongoing systematic process of identifying, analyzing, and managing commercial and fraud risks."),
        3: ("Control Activities", "The actual policies, authorizations, segregation of duties, and physical safeguards implemented."),
        4: ("Information & Communication", "The timely capture and transmission of operational data and policies across all departments."),
        5: ("Monitoring Activities", "Regular managerial reviews, internal audit evaluations, and supervisory inspections of control effectiveness."),
    }
    target_name, target_desc = details[comp_idx]

    q = (
        f"Under the internationally recognized **COSO Internal Control Framework**, five interrelated components work together "
        f"to protect business operations. Management of **{biz}** is evaluating the following component:\n\n"
        f"*\"{target_desc}\"*\n\n"
        f"Which COSO component is described?"
    )
    ans = target_name
    all_names = [v[0] for v in details.values()]
    wrongs = [name for name in all_names if name != ans]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**COSO Internal Control Framework Component Analysis**\n\n"
        f"- Target Description: *\"{target_desc}\"*\n"
        f"- Correct Component: **{ans}**\n\n"
        f"The 5 COSO layers build sequentially from the **Control Environment** (foundation), through **Risk Assessment**, "
        f"**Control Activities**, **Information & Communication**, to ongoing **Monitoring Activities**."
    )
    h = make_hints(
        f"Read the description carefully: '{target_desc}'.",
        "Match the ongoing risk-identification and management process to its COSO internal-control component.",
        worked,
    )
    d = build_coso_pyramid_svg(r, comp_idx, biz)
    return finish("02_coso_five_integrated_components", q, opts, ai, worked, h, d)


def arch_03(seed: int, **kw: Any) -> Dict[str, Any]:
    """03: General controls vs Application controls in computerized accounting systems."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    scenarios = [
        ("Requiring strong biometric or alpha-numeric passwords and multi-factor authentication (MFA) to log into the accounting server.", "General IT Control", "Application Control"),
        ("An automatic software input validation check that flags an error if a debtor's ID number does not contain exactly 13 digits.", "Application Control", "General IT Control"),
        ("Installing automated firewalls and off-site cloud server backups to protect the entire company IT network.", "General IT Control", "Application Control"),
        ("The accounting system preventing a sales order from processing if the invoice total exceeds the debtor's pre-set credit limit.", "Application Control", "General IT Control"),
    ]
    scenario, correct_type, wrong_type = pick(r, scenarios)

    q = (
        f"**{biz}** operates a computerized accounting information system. Consider the following control measure:\n\n"
        f"*\"{scenario}\"*\n\n"
        f"How is this internal control correctly classified?"
    )
    ans = f"{correct_type} (specific to overall IT environment or specific data processing)"
    wrongs = [
        f"{wrong_type} (incorrect scope of software application)",
        "Corrective Hardware Replacement Procedure",
        "Informal Detective Bookkeeping Practice",
        "Discretionary Management Guideline",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**General Controls vs Application Controls in IT Accounting**\n\n"
        f"- **General IT Controls**: Pertain to the overall IT infrastructure, server security, passwords, data backups, and firewalls.\n"
        f"- **Application Controls**: Specific automated routines embedded inside accounting software to validate input, processing, and output of specific transactions (e.g. limit checks, check digits, pre-numbered sequence checks).\n\n"
        f"- Scenario: *\"{scenario}\"*\n"
        f"- Classification: **{correct_type}**."
    )
    h = make_hints(
        "General controls apply to the entire IT environment; application controls apply to specific transaction data inputs.",
        f"This control relates to {correct_type}.",
        worked,
    )
    d = build_coso_pyramid_svg(r, 3, biz)
    return finish("03_general_controls_versus_application_controls_it", q, opts, ai, worked, h, d)


def arch_04(seed: int, **kw: Any) -> Dict[str, Any]:
    """04: The principle of Segregation of Duties: separating authorization, execution, custody, and recordkeeping."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"At **{biz}**, the senior cashier receives cash over the counter, issues receipts, records the entries in the "
        f"Cash Receipts Journal (CRJ), posts to the Debtors Ledger, and personally takes the deposit bag to the bank.\n\n"
        f"What fundamental accounting internal control principle is being severely violated?"
    )
    ans = (
        "Segregation of Duties: a single individual has custody of physical cash, authorizes transactions, "
        "and maintains the accounting records, enabling undetected theft and fraud."
    )
    wrongs = [
        "The Historical Cost Principle: cash transactions must always be adjusted for consumer price inflation.",
        "The Matching Principle: cash received must match expenses incurred on the same trading day.",
        "The Materiality Principle: small cash receipts under R5 000 do not require accounting ledger disclosure.",
        "The Business Entity Rule: cashiers are legally prohibited from possessing personal bank accounts.",
        "The Prudence Principle: assets must always be recorded at estimated resale value.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Principle of Segregation of Duties (Division of Responsibilities)**\n\n"
        f"To prevent fraud and error, four key functions must NEVER be performed by the same employee:\n"
        f"1. **Authorization**: Approving sales, discounts, or purchases.\n"
        f"2. **Execution**: Ordering goods or conducting sales.\n"
        f"3. **Custody**: Handling physical cash or managing inventory.\n"
        f"4. **Recording**: Writing up journals and subsidiary ledgers.\n\n"
        f"When the cashier handles cash AND writes the books, they can steal cash and conceal it via "
        f"fraudulent credit entries or *teeming-and-lading*."
    )
    h = make_hints(
        "No single employee should handle cash and also write up the accounting books.",
        "This violates the Segregation of Duties principle.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 2, biz)
    return finish("04_segregation_of_duties_core_accounting_principle", q, opts, ai, worked, h, d)


def arch_05(seed: int, **kw: Any) -> Dict[str, Any]:
    """05: Preventive controls vs Detective controls vs Corrective controls."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    items = [
        ("Requiring dual digital authorization codes on all bank payments exceeding R10 000.", "Preventive Control", "Detective Control"),
        ("Conducting monthly surprise physical cash counts of the petty cash box against vouchers.", "Detective Control", "Preventive Control"),
        ("Installing security cameras and locked biometric access doors on the warehouse entrance.", "Preventive Control", "Detective Control"),
        ("Preparing a monthly Bank Reconciliation Statement to identify discrepancies between the Cash Book and Bank Statement.", "Detective Control", "Preventive Control"),
        ("Performing a comprehensive physical stocktaking at financial year-end to count actual trading stock.", "Detective Control", "Preventive Control"),
    ]
    measure, correct_cat, wrong_cat = pick(r, items)

    q = (
        f"Internal controls are classified into Preventive, Detective, and Corrective measures. "
        f"**{biz}** implements the following control:\n\n"
        f"*\"{measure}\"*\n\n"
        f"How is this internal control measure correctly categorized?"
    )
    ans = f"{correct_cat} (designed to {'deter/stop errors or fraud before they happen' if 'Preventive' in correct_cat else 'uncover and expose errors or theft after they have occurred'})"
    wrongs = [
        f"{wrong_cat} (misinterprets the timing and operational objective of the control)",
        "Corrective Remedial Reprimand",
        "External Regulatory Mandate",
        "Informal Discretionary Guideline",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Classification of Internal Controls by Function**\n\n"
        f"- **Preventive Controls**: Stop errors, unauthorized transactions, or theft from happening initially (e.g. locks, passwords, dual authorization).\n"
        f"- **Detective Controls**: Identify and uncover errors, discrepancies, or theft after they occur (e.g. bank reconciliations, stocktakes, surprise cash audits).\n"
        f"- **Corrective Controls**: Remedy identified issues, revise broken procedures, and recover losses.\n\n"
        f"- Measure: *\"{measure}\"*\n"
        f"- Classification: **{correct_cat}**."
    )
    h = make_hints(
        "Ask: Does this stop the event from happening beforehand (preventive), or discover it afterwards (detective)?",
        f"This is a {correct_cat}.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 4 if 'Detective' in correct_cat else 3, biz)
    return finish("05_preventive_detective_and_corrective_controls_classification", q, opts, ai, worked, h, d)


def arch_06(seed: int, **kw: Any) -> Dict[str, Any]:
    """06: Limitations of internal control systems: human error, collusion, management override, cost-benefit constraint."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"Even the most sophisticated, meticulously designed internal control system cannot guarantee 100% prevention "
        f"of all fraud and errors. Which combination of factors represents the **inherent limitations of internal control**?"
    )
    ans = (
        "Human error, employee fatigue, collusion between two or more staff members, "
        "management override of established controls, and the cost-benefit constraint."
    )
    wrongs = [
        "Changes in the national repo rate, consumer inflation, and corporate tax rate adjustments by SARS.",
        "The mandatory requirement to employ only chartered accountants in every operational department.",
        "The complete absence of computerized accounting software and internet banking facilities in South Africa.",
        "The requirement to publish audited annual financial statements in national newspapers.",
        "Excessive cash sales volume causing ledger accounts to balance prematurely.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Inherent Limitations of Internal Control Systems**\n\n"
        f"Internal control systems provide *reasonable assurance*, not *absolute guarantee*, due to:\n"
        f"1. **Collusion**: Two or more dishonest employees conspiring together can easily bypass segregation of duties.\n"
        f"2. **Management Override**: Senior executives abusing their authority to bypass controls for personal gain.\n"
        f"3. **Human Error**: Genuine mistakes, fatigue, misunderstanding, or lack of training.\n"
        f"4. **Cost vs. Benefit**: The cost of implementing a control must not exceed the potential financial loss protected."
    )
    h = make_hints(
        "Think about human weaknesses: staff conspiring together (collusion), bosses bypassing rules (override), and cost.",
        "Collusion, management override, human error, and cost constraints are the classic limitations.",
        worked,
    )
    d = build_coso_pyramid_svg(r, 2, biz)
    return finish("06_limitations_of_internal_control_collusion_and_override", q, opts, ai, worked, h, d)


def arch_07(seed: int, **kw: Any) -> Dict[str, Any]:
    """07: The role of internal auditors vs external auditors in evaluating internal controls."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"The partners of **{biz}** discuss the distinct roles of internal auditors and external auditors. "
        f"Which statement correctly distinguishes between their primary responsibilities?"
    )
    ans = (
        "Internal auditors are employees who continuously evaluate operational efficiency and internal controls for management, "
        "whereas external auditors are independent professionals who express an objective opinion on whether annual financial statements are fairly presented."
    )
    wrongs = [
        "Internal auditors report directly to SARS, while external auditors report exclusively to the commercial banks.",
        "External auditors design the daily internal controls, while internal auditors only calculate income tax liabilities.",
        "Internal auditors are legally required to prosecute dishonest staff, while external auditors manage daily petty cash.",
        "Both internal and external auditors perform identical functions and must be rotated every six months by law.",
        "External auditors work full-time inside the business to authorize daily electronic bank transfers.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Comparison: Internal Auditors vs External Auditors**\n\n"
        + md_table(
            ["Feature", "Internal Auditor", "External Auditor"],
            [
                ["Status", "Employee of the firm or outsourced consultant", "Independent registered audit professional"],
                ["Primary Client", "Management and Partners", "External stakeholders, banks, SARS, and public"],
                ["Focus", "Operational efficiency, fraud detection, control strength", "Truth and fairness of annual financial statements"],
                ["Timing", "Continuous ongoing testing year-round", "Periodic statutory review at financial year-end"],
            ],
        )
    )
    h = make_hints(
        "Internal auditors assist management with ongoing controls; external auditors provide an independent report to outsiders.",
        "Internal auditors serve management; external auditors are independent and report on the financial statements.",
        worked,
    )
    d = build_coso_pyramid_svg(r, 5, biz)
    return finish("07_role_of_internal_auditors_versus_external_auditors", q, opts, ai, worked, h, d)


def arch_08(seed: int, **kw: Any) -> Dict[str, Any]:
    """08: Management's responsibility for designing, implementing, and maintaining effective controls."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"Following an internal stock theft incident at **{biz}**, a partner claims: "
        f"*\"Our external auditor visited last month, so any control failure is solely the auditor's legal fault.\"*\n\n"
        f"Evaluate this claim under South African corporate governance and accounting principles."
    )
    ans = (
        "The claim is false. Management and the partners hold the ultimate, non-delegable legal and operational "
        "responsibility for designing, implementing, and enforcing effective internal controls."
    )
    wrongs = [
        "The claim is true because external auditors provide an unconditional legal warranty against all employee theft.",
        "The claim is true because the South African Companies Act transfers all operational liability to external auditors.",
        "The claim is false because internal control is solely the responsibility of junior warehouse security guards.",
        "The claim is true provided the partnership paid the annual audit fee in advance.",
        "The claim is false because the South African Police Service (SAPS) is legally responsible for business internal controls.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Management Responsibility for Internal Control**\n\n"
        f"- Under King IV principles and South African common law, **management and the owners/partners** are "
        f"strictly responsible for establishing, monitoring, and enforcing effective internal controls.\n"
        f"- External auditors only evaluate controls to determine the extent of substantive audit testing required.\n"
        f"- An external audit is not a substitute for management's ongoing fiduciary duty to protect business assets."
    )
    h = make_hints(
        "Who runs the business on a daily basis? Management bears the primary duty for internal controls.",
        "Management holds ultimate responsibility for controls; auditors only evaluate them.",
        worked,
    )
    d = build_coso_pyramid_svg(r, 1, biz)
    return finish("08_management_responsibility_governance_oversight", q, opts, ai, worked, h, d)


def arch_09(seed: int, **kw: Any) -> Dict[str, Any]:
    """09: Internal control documentation: policies, procedures manuals, and job descriptions."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** ({city}) expands rapidly from 5 to 45 staff members. New employees frequently make errors "
        f"and execute contradictory procedures. Which administrative control measure is urgently required?"
    )
    ans = (
        "Compiling comprehensive written Standard Operating Procedure (SOP) manuals and clear, documented job descriptions "
        "defining exact duties, authorization limits, and operational workflows for every post."
    )
    wrongs = [
        "Abolishing all job titles and permitting employees to perform whichever tasks they prefer each morning.",
        "Replacing all human staff with temporary contract workers every four weeks to avoid formal documentation.",
        "Relying solely on verbal instructions passed casually between senior and junior employees at lunch breaks.",
        "Eliminating all accounting source documents to reduce administrative paperwork.",
        "Doubling staff salaries across the board without clarifying operational roles.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Internal Control Documentation & Operational Clarity**\n\n"
        f"Effective internal control requires formal documentation:\n"
        f"1. **Policy Manuals**: Codify company rules on credit granting, purchasing limits, and return policies.\n"
        f"2. **Job Descriptions**: Clearly delineate responsibilities and prevent overlapping duties or gaps.\n"
        f"3. **Standard Operating Procedures (SOPs)**: Provide standardized step-by-step guides for processing transactions, "
        f"ensuring consistency and accountability across staff rotations."
    )
    h = make_hints(
        "What written tools help employees understand their duties and standard operating rules?",
        "Formal written Standard Operating Procedure (SOP) manuals and clear job descriptions.",
        worked,
    )
    d = build_coso_pyramid_svg(r, 4, biz)
    return finish("09_internal_control_documentation_policy_manuals", q, opts, ai, worked, h, d)


def arch_10(seed: int, **kw: Any) -> Dict[str, Any]:
    """10: Establishing an ethical culture as the foundation of strong internal control."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"At **{biz}**, the managing partner routinely takes cash from the register for personal weekend leisure without "
        f"recording drawings, yet demands that cashiers balance their tills to the exact cent. "
        f"How does this behavior undermine the entire internal control system?"
    )
    ans = (
        "It poisons the 'tone at the top' and destroys the ethical control environment, signaling to employees that rules "
        "can be flouted with impunity, thereby encouraging widespread theft, cynicism, and fraud."
    )
    wrongs = [
        "It improves internal control by demonstrating that partners have unlimited legal discretion over cash.",
        "It has zero impact on employee behavior because cashiers are bound by written employment contracts.",
        "It reduces the partnership's taxable income and therefore improves business liquidity.",
        "It automatically converts the partnership into a public company under South African law.",
        "It serves as a motivational incentive for junior employees to work overtime.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Tone at the Top & The Control Environment**\n\n"
        f"- The **Control Environment** is the foundational base of the COSO pyramid.\n"
        f"- When senior management displays hypocrisy, dishonesty, or disregard for controls, employees quickly adopt "
        f"the same rationalization (*\"If the boss can take cash, so can I\"*).\n"
        f"- A strong ethical culture modeled by leaders is the single most effective deterrent against occupational fraud."
    )
    h = make_hints(
        "What happens when leaders break their own rules? Employees lose respect and follow suit.",
        "It destroys the ethical 'tone at the top', which is the foundation of all internal controls.",
        worked,
    )
    d = build_coso_pyramid_svg(r, 1, biz)
    return finish("10_ethical_culture_tone_at_the_top_foundation", q, opts, ai, worked, h, d)


# =====================================================================
# 11–20: INTERNAL CONTROL OVER CASH, BANKING & PAYMENTS
# =====================================================================

def arch_11(seed: int, **kw: Any) -> Dict[str, Any]:
    """11: Control over cash receipts: cash register rolls, immediate receipts, daily intact banking."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)
    daily_cash = r.randint(25, 60) * 1000

    q = (
        f"**{biz}** in {city} generates approximately {rand_fmt(daily_cash)} in daily cash sales. "
        f"Which internal control procedure is essential to prevent theft between receipt and banking?"
    )
    ans = (
        "Issue pre-numbered till slips/receipts immediately for every sale, lock audit rolls inside cash registers, "
        "and deposit all cash takings intact into the bank daily without using unbanked cash for business expenses."
    )
    wrongs = [
        "Keep cash in an open drawer for several weeks and use it directly to pay suppliers and employee cash wages.",
        "Allow cashiers to clear cash register memory totals whenever customer queues become congested.",
        "Cease issuing till slips to save paper and rely entirely on cashiers' verbal memory at day-end.",
        "Permit individual cashiers to take the daily cash takings home overnight for safekeeping.",
        "Record sales only once a month when the commercial bank sends the monthly statement.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Essential Controls over Cash Receipts**\n\n"
        f"1. **Immediate Pre-Numbered Receipts**: Guarantees a permanent record of all cash collected.\n"
        f"2. **Locked Audit Rolls**: Cash registers record all transactions on a tamper-proof audit trail.\n"
        f"3. **Daily Intact Banking**: 100% of cash receipts must be deposited into the bank account daily. "
        f"Paying expenses directly out of cash takings (*skimming*) destroys the audit trail and hides theft."
    )
    h = make_hints(
        "All cash takings must be banked intact daily without paying expenses from the till.",
        "Issue pre-numbered receipts immediately and deposit all cash intact into the bank daily.",
        worked,
    )
    d = build_fraud_vulnerability_matrix_svg(r, "Critical", "Moderate", "Low", "Low", biz)
    return finish("11_cash_receipts_daily_intact_banking_controls", q, opts, ai, worked, h, d)


def arch_12(seed: int, **kw: Any) -> Dict[str, Any]:
    """12: Separation of cash handling from ledger bookkeeping (preventing teeming and lading / lapping)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"A dishonest clerk intercepts a R5 000 cash payment from Debtor A and pockets it for personal use. "
        f"Next week, when Debtor B pays R5 000, the clerk credits Debtor A's account. Later, Debtor C's payment is credited "
        f"to Debtor B. What is this fraudulent technique called, and what control stops it?"
    )
    ans = (
        "Teeming and lading (lapping); it is prevented by strictly separating the cashier who collects cash from "
        "the ledger clerk who updates debtor subsidiary accounts."
    )
    wrongs = [
        "Window-dressing; prevented by charging 15% VAT on credit sales.",
        "Capital expenditure skimming; prevented by purchasing fixed assets via hire-purchase agreements.",
        "Ghost employee fraud; prevented by installing biometric clocking machines in the warehouse.",
        "Straight-line asset depreciation; prevented by updating the fixed asset register annually.",
        "Double-entry bookkeeping; prevented by eliminating debtor ledger accounts.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Teeming and Lading (Lapping) Mechanism**\n\n"
        f"- **Fraud Mechanics**: A clerk steals cash from one customer and covers the deficit using subsequent receipts "
        f"from other customers, constantly rolling the shortfall forward.\n"
        f"- **Vulnerability**: This fraud can ONLY occur when the same person handles physical cash AND posts entries to "
        f"the Debtors Ledger.\n"
        f"- **Remedy**: **Segregation of Duties** — the cashier deposits cash and cannot access debtor ledger records; "
        f"an independent bookkeeper posts from bank deposit slips and monthly debtor statements are sent directly to customers."
    )
    h = make_hints(
        "Using Customer B's payment to cover stolen money from Customer A is called teeming and lading (lapping).",
        "This is teeming and lading; prevented by separating cash handling from debtors ledger posting.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 2, biz)
    return finish("12_separation_cash_handling_from_bookkeeping_teeming_lading", q, opts, ai, worked, h, d)


def arch_13(seed: int, **kw: Any) -> Dict[str, Any]:
    """13: Independent verification of cash receipts against bank deposit slips and bank statements."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"At **{biz}**, the cashier deposits cash at the bank daily. Which independent detective procedure "
        f"must the accounting supervisor perform each morning?"
    )
    ans = (
        "Reconcile the daily cash register Z-reading totals against the stamped bank deposit slip and verify that "
        "the exact amount appears as a cleared credit on the bank statement."
    )
    wrongs = [
        "Permit the cashier to verify their own bank slips at the end of each calendar quarter.",
        "Assume the bank deposit is correct without checking, provided the cashier has worked there for over a year.",
        "Recalculate the straight-line depreciation on delivery vehicles to ensure cash balances match.",
        "Destroy all duplicate deposit slips once the cashier returns from the bank.",
        "Instruct debtors to pay cash directly to sales representatives on the road without issuing receipts.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Independent Verification of Daily Banking**\n\n"
        f"To verify that cash collected was actually deposited:\n"
        f"1. Match **Till Register Z-Reading** (total cash rung up) against\n"
        f"2. **Bank Deposit Slip** (stamped by commercial bank teller or electronic ATM receipt) against\n"
        f"3. **Online Bank Statement** (cleared bank credit).\n\n"
        f"This 3-way check detects cash skimming before funds reach the bank."
    )
    h = make_hints(
        "Match the till tape total against the stamped bank deposit slip and bank statement credit.",
        "Verify till Z-readings against stamped deposit slips and bank statement credits.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 4, biz)
    return finish("13_independent_verification_cash_receipts_deposit_slips", q, opts, ai, worked, h, d)


def arch_14(seed: int, **kw: Any) -> Dict[str, Any]:
    """14: Control over electronic funds transfers (EFT) and online banking: dual authorization, password security, token generators."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** processes all supplier payments via electronic funds transfer (EFT). "
        f"Which internal control measure provides the strongest protection against unauthorized electronic withdrawals?"
    )
    ans = (
        "Dual authorization: requiring one senior clerk to load the payment batch and a separate partner to verify "
        "supporting documents and authorize the transfer using a secondary secure digital OTP token."
    )
    wrongs = [
        "Sharing a single master banking password among all five office staff members to speed up payments.",
        "Writing the online banking password on a sticky note attached to the office computer monitor.",
        "Permitting junior bookkeepers to authorize unlimited payments from their personal mobile phones.",
        "Eliminating supplier invoices and paying rounded estimated amounts via EFT on the 1st of every month.",
        "Disabling all two-factor authentication (2FA) to prevent login delays during month-end payroll.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**EFT & Electronic Banking Internal Controls**\n\n"
        f"Best practice online banking controls include:\n"
        f"1. **Dual Authorization (Segregation of Duties)**: The person who loads/creates the payment batch CANNOT authorize it.\n"
        f"2. **Multi-Factor Authentication (MFA)**: Hardware tokens or secure mobile OTP generators for authorization.\n"
        f"3. **Payment Limits**: Setting daily electronic transfer ceilings on business bank profiles.\n"
        f"4. **Verified Beneficiary Details**: Phoning suppliers on landlines to confirm banking details before adding new beneficiaries."
    )
    h = make_hints(
        "Two separate people should be required to load and approve electronic bank payments.",
        "Dual authorization: one person loads the payment, a separate partner authorizes with OTP.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 1, biz)
    return finish("14_electronic_funds_transfer_dual_authorization_eft", q, opts, ai, worked, h, d)


def arch_15(seed: int, **kw: Any) -> Dict[str, Any]:
    """15: Payment authorization procedures: matching supplier invoice, GRN, and purchase order (3-way match)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"Before an accounts payable clerk at **{biz}** authorizes payment for a supplier's tax invoice, "
        f"which **three source documents** must be matched and verified (*the 3-way match*)?"
    )
    ans = (
        "The official Purchase Order (authorized order), the Goods Received Note (GRN confirming physical delivery and condition), "
        "and the Supplier's Tax Invoice (billing amounts, prices, and calculations)."
    )
    wrongs = [
        "The Cash Receipts Journal, the Bank Reconciliation Statement, and the Partner Current Account Note.",
        "The Employee Clock Card, the Unemployment Insurance Fund (UIF) return, and the Fixed Asset Register.",
        "The Customer Credit Application, the Debtors Age Analysis, and the Petty Cash Voucher.",
        "The Nominal Ledger Trial Balance, the SARS VAT 201 return, and the Memorandum of Incorporation.",
        "The Lease Agreement, the Municipal Water Account, and the Owner Drawings Journal.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**The 3-Way Matching Control in Procurement**\n\n"
        f"Prior to disbursing company funds to a supplier, accounts payable must verify:\n"
        f"1. **Purchase Order (PO)**: Proves the purchase was officially approved with agreed prices.\n"
        f"2. **Goods Received Note (GRN)**: Proves the goods actually arrived in warehouse, in correct quantity and undamaged condition.\n"
        f"3. **Supplier Tax Invoice**: Ensures quantities and prices billed match the PO and GRN exactly.\n\n"
        f"This prevents paying for goods never ordered or never received (*fictitious supplier invoices*)."
    )
    h = make_hints(
        "Match the order document, the receiving document, and the billing invoice.",
        "Purchase Order + Goods Received Note (GRN) + Supplier Tax Invoice = The 3-way match.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 1, biz)
    return finish("15_three_way_matching_supplier_payment_authorization", q, opts, ai, worked, h, d)


def arch_16(seed: int, **kw: Any) -> Dict[str, Any]:
    """16: Petty cash imprest system controls: fixed float, approved petty cash vouchers, original supporting receipts."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    float_amt = pick(r, [1500, 2000, 2500, 3000])

    q = (
        f"**{biz}** maintains a petty cash float of **{rand_fmt(float_amt)}** under the **imprest system**. "
        f"Which operating rule is mandatory to preserve internal control over the petty cash box?"
    )
    ans = (
        f"Every cash payout requires a pre-numbered Petty Cash Voucher signed by an authorized manager with the original "
        f"tax receipt/cash slip attached, and reimbursement exactly equals the total of valid vouchers spent."
    )
    wrongs = [
        "Staff may take cash from the petty cash box without receipts provided they return it at month-end.",
        "The petty cash float is increased automatically whenever cashiers have excess personal funds.",
        "Petty cash vouchers may be discarded once cash is handed over to avoid filling filing cabinets.",
        "The petty cashier is allowed to cash personal cheques for friends using the petty cash float.",
        "Large capital vehicle purchases should be paid directly out of the petty cash box.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Internal Control Rules for Petty Cash (Imprest System)**\n\n"
        f"1. **Fixed Float**: The float is established at {rand_fmt(float_amt)}.\n"
        f"2. **Documentation**: No cash is issued without a completed, signed **Petty Cash Voucher** with the merchant slip attached.\n"
        f"3. **Reimbursement**: A cheque/EFT is drawn for the exact amount spent, restoring the cash box back to {rand_fmt(float_amt)}.\n"
        f"4. **Independent Surprise Audits**: Management conducts unannounced cash counts to verify: Cash in Box + Vouchers = {rand_fmt(float_amt)}."
    )
    h = make_hints(
        "Under the imprest system, cash remaining plus valid vouchers must always equal the fixed float.",
        f"Authorized vouchers with original slips attached, and reimbursement restoring the {rand_fmt(float_amt)} float.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 3, biz)
    return finish("16_petty_cash_imprest_system_controls_and_vouchers", q, opts, ai, worked, h, d)


def arch_17(seed: int, **kw: Any) -> Dict[str, Any]:
    """17: Bank reconciliation as an independent detective control: monthly preparation by someone independent of cash handling."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"At **{biz}**, the Bank Reconciliation Statement is prepared each month. "
        f"To ensure that this detective control operates effectively, who should compile the bank reconciliation?"
    )
    ans = (
        "An independent senior accountant or partner who has zero involvement in handling physical cash, "
        "signing cheques, or making online EFT payments."
    )
    wrongs = [
        "The frontline cashiers who receive customer cash at the sales counter.",
        "The junior purchasing clerk who receives incoming physical delivery boxes at the warehouse.",
        "The external bank teller who processes the commercial deposits over the counter.",
        "The supplier representative who delivers merchandise to the store.",
        "The debt collection agency responsible for tracing defaulting credit customers.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Independence of Bank Reconciliation Control**\n\n"
        f"- The Bank Reconciliation compares the entity's internal records (**Bank Account in General Ledger**) with the "
        f"independent external record (**Bank Statement** from the commercial bank).\n"
        f"- If the person who steals cash is also allowed to prepare the bank reconciliation, they can easily hide the theft "
        f"by fabricating fictitious *outstanding deposits* or *unpresented payments* on the reconciliation statement.\n\n"
        f"- **Segregation of Duties**: The compiler of the bank recon must be entirely independent of cash handling."
    )
    h = make_hints(
        "The person checking the bank account must be independent of the people handling cash.",
        "An independent accountant or partner who does not handle or authorize cash payments.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 4, biz)
    return finish("17_bank_reconciliation_independent_detective_control", q, opts, ai, worked, h, d)


def arch_18(seed: int, **kw: Any) -> Dict[str, Any]:
    """18: Prompt investigation and clearing of long-outstanding deposits and unpresented payments."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    stale_amt = r.randint(12, 35) * 1000

    q = (
        f"The November Bank Reconciliation Statement of **{biz}** reveals an *Outstanding Deposit* of **{rand_fmt(stale_amt)}** "
        f"dated 14 September (over two months ago). What is the accounting implication and required managerial action?"
    )
    ans = (
        f"This indicates that cash of {rand_fmt(stale_amt)} entered in the Cash Receipts Journal was never credited by the bank, "
        f"suggesting serious theft/skimming by the banking messenger; management must investigate immediately and file a police report if stolen."
    )
    wrongs = [
        "Outstanding deposits can safely take up to twelve months to clear through the South African Reserve Bank.",
        "The bank has legally confiscated the money to cover future VAT payments on behalf of SARS.",
        "Management should credit the Sales account again to record a second cash deposit in the General Ledger.",
        "Outstanding deposits older than 30 days automatically convert into owner capital additions.",
        "No action is required because bank reconciliations are purely theoretical estimates.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Audit of Stale Outstanding Deposits**\n\n"
        f"- A legitimate cash deposit should appear on the bank statement within **1 to 2 business days**.\n"
        f"- An outstanding deposit of {rand_fmt(stale_amt)} lingering since September indicates that cash was rung up "
        f"on the books but never reached the commercial bank teller.\n"
        f"- **Action**: Immediate investigation with the courier/messenger, inspection of stamped deposit slips, and "
        f"reporting potential cash theft."
    )
    h = make_hints(
        "A real bank deposit clears in 1-2 days. If it has not cleared after 2 months, cash was likely stolen.",
        f"Cash was rung up but never reached the bank. Investigate immediately for theft/fraud.",
        worked,
    )
    d = build_fraud_vulnerability_matrix_svg(r, "Critical", "Low", "Low", "Low", biz)
    return finish("18_investigating_long_outstanding_bank_recon_items", q, opts, ai, worked, h, d)


def arch_19(seed: int, **kw: Any) -> Dict[str, Any]:
    """19: Physical security of cash on premises: drop safes, cash-in-transit security, panic buttons, CCTV monitoring."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** in {city} operates a high-volume retail outlet. Which combination of **physical security controls** "
        f"best minimizes the risk of armed robbery and internal cash theft on the premises?"
    )
    ans = (
        "Installing cash-register drop safes (so cashiers cannot access accumulated notes), operating 24-hour CCTV over "
        "all till points, fitting panic alarm buttons linked to armed response, and using armored cash-in-transit (CIT) couriers."
    )
    wrongs = [
        "Storing all daily cash takings in unlocked cardboard boxes beneath the sales counter for convenient customer change.",
        "Allowing cashiers to transport hundreds of thousands of rands in plastic grocery bags on public commuter taxis.",
        "Turning off security cameras during trading hours to respect employee privacy rights.",
        "Permitting unauthorized friends of cashiers to sit inside the cash office during cash cashing-up.",
        "Refusing to insure business cash to save money on monthly commercial insurance premiums.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Physical Safeguards over Cash on Business Premises**\n\n"
        f"1. **Drop Safes**: Excess notes are dropped into a safe that cashiers cannot open (requires dual keys/CIT codes).\n"
        f"2. **CCTV Monitoring**: Provides indisputable visual evidence of till transactions and cash handling.\n"
        f"3. **Armed Security & Cash-In-Transit**: Professional armored vehicles collect cash, transferring transit risk to insurers.\n"
        f"4. **Emergency Panic Alarms**: Immediate link to private security and SAPS."
    )
    h = make_hints(
        "Think of physical security hardware: drop safes, CCTV, panic alarms, and armored cash collection.",
        "Drop safes, CCTV cameras, panic buttons, and armored cash-in-transit services.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 3, biz)
    return finish("19_physical_cash_safeguards_drop_safes_cctv", q, opts, ai, worked, h, d)


def arch_20(seed: int, **kw: Any) -> Dict[str, Any]:
    """20: Establishing and reviewing authorized bank signatory limits."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    thresh = pick(r, [5000, 10000, 15000])

    q = (
        f"To manage banking risk, the partnership agreement of **{biz}** sets a **bank signatory threshold** of **{rand_fmt(thresh)}**. "
        f"How does this authorization control operate in practice?"
    )
    ans = (
        f"Routine operational payments up to {rand_fmt(thresh)} may be signed/authorized by the branch manager alone, "
        f"while any payment exceeding {rand_fmt(thresh)} requires mandatory dual signatures from both partners."
    )
    wrongs = [
        f"Payments over {rand_fmt(thresh)} must be paid strictly in physical unbanked cash banknotes.",
        f"Any payment below {rand_fmt(thresh)} does not require any supporting tax invoice or receipt.",
        f"All payments regardless of amount may be authorized by any temporary cashier on duty.",
        f"The bank will automatically cancel all supplier contracts exceeding {rand_fmt(thresh)}.",
        f"Payments over {rand_fmt(thresh)} are illegal under the South African National Payment System Act.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Bank Signatory Limits & Dual Authorization**\n\n"
        f"- Graduated authorization limits prevent minor routine purchases (stationery, tea) from bottlenecking partners, "
        f"while ensuring that large financial commitments ({rand_fmt(thresh)}+) receive strict partner oversight.\n"
        f"- Prevents unauthorized large transfers by a single rogue manager."
    )
    h = make_hints(
        f"Payments under {rand_fmt(thresh)} need one signature; payments above {rand_fmt(thresh)} require dual partner authorization.",
        f"Single signature up to {rand_fmt(thresh)}, dual partner signatures for amounts above {rand_fmt(thresh)}.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 1, biz)
    return finish("20_bank_signatory_limits_and_dual_signature_policy", q, opts, ai, worked, h, d)


# =====================================================================
# 21–25: INTERNAL CONTROL OVER INVENTORIES & TRADING STOCK
# =====================================================================

def arch_21(seed: int, **kw: Any) -> Dict[str, Any]:
    """21: Perpetual inventory system controls vs Periodic inventory controls."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"From an internal control perspective, why is the **Perpetual Inventory System** vastly superior to the "
        f"**Periodic Inventory System** for monitoring trading stock?"
    )
    ans = (
        "It updates inventory and Cost of Sales continuously with barcode scans after every purchase and sale, "
        "allowing immediate comparison between computer book stock and physical counts to detect stock shrinkage and theft."
    )
    wrongs = [
        "It eliminates the need to perform annual physical stocktaking counts or maintain physical security locks on warehouse gates.",
        "It guarantees that wholesale supplier purchase prices remain fixed and completely immune to annual inflation cost increases.",
        "It ensures that all retail trading stock purchases and credit sales are legally exempt from 15% Value Added Tax (VAT).",
        "It allows warehouse managers to sell damaged trading stock to cash customers without issuing pre-numbered tax invoices.",
        "It calculates straight-line monthly depreciation on unsold retail trading stock automatically at the end of every week.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Perpetual vs Periodic Inventory Internal Control Superiority**\n\n"
        f"- Under the **Periodic System**, Cost of Sales is only calculated at year-end via formula. "
        f"Any stock stolen during the year is buried undetected inside Cost of Sales!\n"
        f"- Under the **Perpetual System**, the ledger records the exact quantity of stock that *should* be on shelves right now.\n"
        f"- A stock count immediately exposes the discrepancy: $\\text{{Book Stock}} - \\text{{Physical Stock}} = \\text{{Trading Stock Deficit (Theft/Loss)}}$."
    )
    h = make_hints(
        "Perpetual tracking records stock continuously, so physical stock counts can immediately expose missing stock.",
        "Perpetual system updates balances continuously, enabling instant detection of stock shrinkage/theft.",
        worked,
    )
    d = build_fraud_vulnerability_matrix_svg(r, "Low", "Critical", "Low", "Low", biz)
    return finish("21_perpetual_versus_periodic_inventory_control_mechanisms", q, opts, ai, worked, h, d)


def arch_22(seed: int, **kw: Any) -> Dict[str, Any]:
    """22: Physical security of stockrooms and warehouses: security guards, access cards, locked storage."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** ({city}) wholesales expensive electronic smartphones and power tools. "
        f"Which combination of **physical inventory safeguards** should be enforced in the warehouse?"
    )
    ans = (
        "Strict access control cards for authorized storemen only, locked security cages for high-value items, "
        "24-hour CCTV coverage across all aisles and loading bays, and security searches of all staff leaving the premises."
    )
    wrongs = [
        "Leaving warehouse roller doors open overnight so delivery trucks can drop off goods unassisted.",
        "Allowing retail customers and delivery drivers free unrestricted access to wander inside storage racks.",
        "Prohibiting security guards from inspecting outgoing vehicles to avoid offending truck drivers.",
        "Storing expensive smartphones in unmarked open cardboard boxes near the front pedestrian exit.",
        "Relying solely on an honor system where employees write down items they take home on a chalkboard.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Physical Warehouse Safeguards**\n\n"
        f"1. **Restricted Access**: Only vetted warehouse staff permitted inside storage facilities.\n"
        f"2. **High-Value Cages**: High-theft items (electronics, spirits) kept under lock and key requiring dual sign-out.\n"
        f"3. **Perimeter Controls**: Security guards and physical searches at exit turnstiles.\n"
        f"4. **CCTV Surveillance**: Continuous monitoring of receiving docks and dispatch bays."
    )
    h = make_hints(
        "Look for locked cages, restricted badge access, CCTV, and physical exit searches.",
        "Access control cards, locked cages for high-value stock, CCTV, and staff exit searches.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 3, biz)
    return finish("22_physical_security_access_control_warehouse", q, opts, ai, worked, h, d)


def arch_23(seed: int, **kw: Any) -> Dict[str, Any]:
    """23: Reorder levels, minimum stock levels, and maximum stock levels."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    lead_time_days = pick(r, [5, 7, 10])
    daily_usage = pick(r, [20, 30, 40])
    safety_stock = pick(r, [50, 80, 100])
    reorder_level = (daily_usage * lead_time_days) + safety_stock

    q = (
        f"**{biz}** sells a popular fast-moving product. Daily customer demand averages **{daily_usage} units**, "
        f"supplier delivery lead time is **{lead_time_days} days**, and the partnership maintains a minimum safety stock "
        f"buffer of **{safety_stock} units**. Calculate the **Reorder Stock Level** at which a new purchase order must be placed."
    )
    ans_str = f"{reorder_level} units"
    wrongs = [
        f"{daily_usage * lead_time_days} units",  # Omitting safety stock
        f"{reorder_level + 50} units",
        f"{reorder_level - 40} units",
        f"{daily_usage + safety_stock} units",
        f"{safety_stock * 2} units",
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)
    worked = (
        f"**Reorder Stock Level Determination**\n\n"
        f"- Formula: $\\text{{Reorder Level}} = (\\text{{Daily Usage}} \\times \\text{{Lead Time in Days}}) + \\text{{Minimum Safety Stock}}$\n"
        f"- Lead Time Demand: {daily_usage} units/day $\\times$ {lead_time_days} days = {daily_usage * lead_time_days} units\n"
        f"- Safety Buffer: {safety_stock} units\n"
        f"- $\\text{{Reorder Level}} = {daily_usage * lead_time_days} + {safety_stock} = \\mathbf{{{ans_str}}}$\n\n"
        f"**Internal Control Value**: Automating orders when inventory hits {ans_str} prevents stockouts (lost sales) "
        f"while avoiding excessive over-investment that locks up cash."
    )
    h = make_hints(
        "Multiply daily usage by lead time, then add the safety stock buffer.",
        f"Evaluate ({daily_usage} x {lead_time_days}) + {safety_stock} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 1, biz)
    return finish("23_inventory_reorder_minimum_maximum_stock_levels", q, opts, ai, worked, h, d)


def arch_24(seed: int, **kw: Any) -> Dict[str, Any]:
    """24: Goods receiving clerk verification procedures: checking deliveries against purchase orders."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"A supplier's truck arrives at the receiving bay of **{biz}**. "
        f"Which procedure must the Goods Receiving Clerk follow before signing the delivery note?"
    )
    ans = (
        "Unpack and physically count all items, inspect for damage, and compare description and quantity against the "
        "original approved Purchase Order; record actual items accepted on a Goods Received Note (GRN)."
    )
    wrongs = [
        "Sign the delivery note immediately while the boxes are still inside the truck so the driver can leave quickly.",
        "Refuse to count boxes and assume the supplier's printed delivery note is completely accurate.",
        "Take delivery of extra unordered goods and pay the delivery driver cash directly out of personal funds.",
        "Sign delivery documents only after the goods have already been displayed on retail shop shelves for two weeks.",
        "Instruct the delivery driver to dump boxes on the sidewalk without checking invoice numbers.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Goods Receiving Internal Control Procedures**\n\n"
        f"1. **Never Blindly Sign**: Signing a delivery note acknowledges legal receipt of the goods listed.\n"
        f"2. **Physical Inspection**: Verify item description, quantity, and inspect for transit damage/breakage.\n"
        f"3. **Match Purchase Order**: Confirm goods were actually ordered by the business (reject unauthorized deliveries).\n"
        f"4. **Issue GRN**: The Goods Received Note serves as the internal proof for the accounting department to process payment."
    )
    h = make_hints(
        "Never sign a delivery note without counting the items and checking against the original purchase order.",
        "Count items, check for damage, match against the purchase order, and issue a Goods Received Note (GRN).",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 3, biz)
    return finish("24_goods_receiving_clerk_verification_procedures", q, opts, ai, worked, h, d)


def arch_25(seed: int, **kw: Any) -> Dict[str, Any]:
    """25: Stock issuing controls: approved requisition notes, tracking inventory movements."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"A storeman at **{biz}** hands out R8 000 worth of power tools to an employee who states: "
        f"*\"The manager told me verbally to take these for a client job.\"* No paperwork is signed.\n\n"
        f"What internal control procedure was breached, and what is the risk?"
    )
    ans = (
        "Breached the internal requisition protocol: stock must NEVER leave storage without an approved, written "
        "Stock Requisition Note signed by an authorized supervisor, creating high risk of unrecorded employee theft."
    )
    wrongs = [
        "Breached the VAT Act because tools issued internally must be declared as export sales to SARS.",
        "Breached the Diminishing Balance rule because tools cannot be moved without calculating depreciation.",
        "Breached the Acid-Test ratio by turning current inventory into trade receivables prematurely.",
        "Breached the King IV corporate governance mandate requiring shareholders to approve daily warehouse requisitions.",
        "Breached the BCEA overtime regulations by issuing equipment during normal working hours.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Stock Requisition & Internal Movement Controls**\n\n"
        f"- **Vulnerability**: Issuing goods on verbal requests leaves zero audit trail. When tools go missing, "
        f"the storeman and employee will point fingers at each other.\n"
        f"- **Standard Control**: **Pre-Numbered Stock Requisition Note**:\n"
        f"  * Specifies item codes, quantity, department, and business purpose.\n"
        f"  * Signed by authorized departmental manager.\n"
        f"  * Counter-signed by the person physically collecting the items."
    )
    h = make_hints(
        "Never issue stock on verbal requests. A signed, authorized Stock Requisition Note is required.",
        "Stock must never leave storage without an authorized Stock Requisition Note; verbal requests lead to untracked theft.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 2, biz)
    return finish("25_stock_issuing_controls_approved_requisition_notes", q, opts, ai, worked, h, d)


# =====================================================================
# REGISTRY EXPORT
# =====================================================================

_FUNCS = [
    arch_01, arch_02, arch_03, arch_04, arch_05,
    arch_06, arch_07, arch_08, arch_09, arch_10,
    arch_11, arch_12, arch_13, arch_14, arch_15,
    arch_16, arch_17, arch_18, arch_19, arch_20,
    arch_21, arch_22, arch_23, arch_24, arch_25,
]

_KEYS = [
    "01_internal_control_definition_and_core_objectives",
    "02_coso_five_integrated_components",
    "03_general_controls_versus_application_controls_it",
    "04_segregation_of_duties_core_accounting_principle",
    "05_preventive_detective_and_corrective_controls_classification",
    "06_limitations_of_internal_control_collusion_and_override",
    "07_role_of_internal_auditors_versus_external_auditors",
    "08_management_responsibility_governance_oversight",
    "09_internal_control_documentation_policy_manuals",
    "10_ethical_culture_tone_at_the_top_foundation",
    "11_cash_receipts_daily_intact_banking_controls",
    "12_separation_cash_handling_from_bookkeeping_teeming_lading",
    "13_independent_verification_cash_receipts_deposit_slips",
    "14_electronic_funds_transfer_dual_authorization_eft",
    "15_three_way_matching_supplier_payment_authorization",
    "16_petty_cash_imprest_system_controls_and_vouchers",
    "17_bank_reconciliation_independent_detective_control",
    "18_investigating_long_outstanding_bank_recon_items",
    "19_physical_cash_safeguards_drop_safes_cctv",
    "20_bank_signatory_limits_and_dual_signature_policy",
    "21_perpetual_versus_periodic_inventory_control_mechanisms",
    "22_physical_security_access_control_warehouse",
    "23_inventory_reorder_minimum_maximum_stock_levels",
    "24_goods_receiving_clerk_verification_procedures",
    "25_stock_issuing_controls_approved_requisition_notes",
]

BUILDERS_01_25: Dict[str, Callable[..., Dict[str, Any]]] = dict(zip(_KEYS, _FUNCS))
SUBSKILLS_01_25: List[str] = list(_KEYS)

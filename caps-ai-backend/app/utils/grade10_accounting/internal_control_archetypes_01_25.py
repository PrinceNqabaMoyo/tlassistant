"""Grade 10 Accounting Term 2 Topic 2: Internal Control - Archetypes 01 to 25.

Grounding: curriculum_docs_auto/Accounting_Gr10/Term 2/01. Internal control.md
Subskills 01 to 25:
- 01 to 10: Internal Control Foundations, Objectives & Principles
  * 01: Concept definition (Internal + Control = management actions for efficiency & profit)
  * 02: Universal responsibility (Shared responsibility of all employees, not solely owners/managers)
  * 03: Four-step control process cycle (1. Set Objectives -> 2. Information Gathering -> 3. Analysis -> 4. Action)
  * 04: Setting operational objectives (Defining short-term and long-term targets)
  * 05: Information gathering (Identifying operational strengths & shortcomings)
  * 06: Analysis of operational shortcomings (Evaluating causes of errors, waste, and bottlenecks)
  * 07: Corrective action implementation (Executing immediate remedial control protocols)
  * 08: Division / Segregation of duties principle (Authorizing, Custody, Recording, Reconciliation)
  * 09: Preventing fraud, theft, and collusion (Job rotation, mandatory leave, dual authorization)
  * 10: Cost-benefit principle of internal control (Control cost must not exceed economic risk prevented)
- 11 to 20: Stock / Inventory Control
  * 11: Stock physical security & storage (Weatherproof warehousing, locked storerooms, CCTV)
  * 12: Stock insurance coverage (Adequate coverage against fire, storm, water, burglary, transit)
  * 13: Stock record-keeping (Continuous perpetual stock sheets / inventory ledger cards)
  * 14: Stock issue requisitions & authorization (Requisition forms signed by authorized personnel)
  * 15: Maintaining optimum inventory levels (Balancing stockout risks vs excessive holding costs)
  * 16: Regular physical stocktaking procedures (Independent count teams, blind count sheets)
  * 17: Investigating stock discrepancies (Theft/shrinkage, damage/spoilage vs clerical errors)
  * 18: Accounting for inventory deficit (Debit Trading Stock Deficit expense, Credit Trading Stock)
  * 19: Quality inspection & returns tracking (Inspecting incoming deliveries, tracking damaged packaging)
  * 20: Seasonal inventory planning (Forecasting seasonal demand peaks, managing lead times)
- 21 to 25: Cash Control Foundations
  * 21: Cash receipts control (Cash registers with locked audit rolls, immediate receipt issuance)
  * 22: Prompt and intact daily banking (Banking all cash takings intact; zero payments from till)
  * 23: Segregation of cashier vs ledger clerk (Cashier collecting funds never posts to ledgers)
  * 24: Electronic Funds Transfer (EFT) dual authorization (Dual approval tokens / password holders)
  * 25: Cheque payment controls & signatories (Consecutively numbered cheques, two signatures, no blank cheques)
"""

from __future__ import annotations
import random
from typing import Any, Dict, List

from .internal_control_common import (
    BUSINESS_NAMES,
    OWNER_NAMES,
    EMPLOYEE_NAMES,
    PRODUCT_NAMES,
    QItem,
    T,
    pick,
    finish,
    rand_fmt,
    build_control_process_cycle_svg,
    build_separation_of_duties_matrix_svg,
    build_stock_reorder_sawtooth_svg,
    build_cash_control_architecture_svg,
)


# ============================================================================
# ARCHETYPES 01–10: FOUNDATIONS, OBJECTIVES & PRINCIPLES
# ============================================================================

def archetype_01_concept_definition(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    diag = build_control_process_cycle_svg(r)

    q_text = (
        f"{owner}, the sole proprietor of {biz}, is reviewing administrative operations with staff members.\n\n"
        f"Which statement provides the complete and accurate definition of internal control in a business?"
    )
    correct = (
        "The systematic set of policies, procedures, and actions implemented by management and staff "
        "to exercise full authority over business activities, safeguard assets, and ensure operational efficiency and maximum profit."
    )
    distractors = [
        "A statutory annual financial review conducted exclusively by external registered auditors to inspect tax calculations.",
        "An informal set of verbal instructions given by the storekeeper to security guards at the main entrance gate.",
        "The sole responsibility of the commercial bank to track whether the business maintains a positive bank balance.",
    ]
    expl = (
        "Internal control refers to the set of actions taken within the business by management and employees "
        "to exercise authority over business operations, protect assets, prevent fraud, and achieve maximum profitability."
    )
    hint = "Notice both components: 'internal' refers to inside the business, while 'control' means exercising authority."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 1, "01_concept_definition_internal_control", item, "mcq", ["internal_control_definition"])


def archetype_02_universal_responsibility(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"At {biz}, employee {emp} remarks that internal control is solely the responsibility of the owner, {owner}, "
        f"and the senior accountant, so general workers do not need to concern themselves with control procedures.\n\n"
        f"How should management address this statement based on South African curriculum standards?"
    )
    correct = (
        "Incorrect; internal control is the shared responsibility of every employee in the enterprise, "
        "and everyone must actively participate in executing control measures."
    )
    distractors = [
        "Correct; general workers are legally exempt from reporting fraud or adhering to asset security protocols.",
        "Correct; only staff members who possess an accredited university degree in auditing bear responsibility for controls.",
        "Incorrect; only the external SARS tax inspector bears legal responsibility for internal business controls.",
    ]
    expl = (
        "Internal control is never solely the responsibility of managers or owners. Every employee in the enterprise "
        "shares responsibility, from till operators and warehouse clerks to administrative and accounting staff."
    )
    hint = "Successful internal control requires active compliance and vigilance across all organizational levels."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 2, "02_responsibility_all_employees_and_management", item, "mcq", ["control_responsibility"])


def archetype_03_control_process_cycle(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_control_process_cycle_svg(r)

    q_text = (
        f"Management at {biz} is restructuring its operational monitoring framework.\n\n"
        f"What is the correct sequential order of the four stages in the internal control process cycle?"
    )
    correct = "1. Set Objectives -> 2. Information Gathering -> 3. Analysis -> 4. Action against shortcomings"
    distractors = [
        "1. Action against shortcomings -> 2. Analysis -> 3. Information Gathering -> 4. Set Objectives",
        "1. Information Gathering -> 2. Set Objectives -> 3. Action against shortcomings -> 4. Analysis",
        "1. Analysis -> 2. Action against shortcomings -> 3. Set Objectives -> 4. Information Gathering",
    ]
    expl = (
        "The standard 4-step internal control cycle proceeds logically: first decide on business objectives, "
        "then gather factual data regarding strengths and shortcomings, analyse the identified issues, "
        "and finally take decisive corrective action."
    )
    hint = "Management must first know what goal to achieve before evaluating shortcomings and taking remedial action."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 3, "03_control_process_cycle_four_steps", item, "mcq", ["control_process_stages"])


def archetype_04_setting_objectives(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    target_reduction = r.randint(15, 35)
    diag = build_control_process_cycle_svg(r)

    q_text = (
        f"In Step 1 of the internal control cycle at {biz}, management establishes a formal target:\n"
        f"'Reduce inventory shrinkage and damaged goods write-offs by {target_reduction}% over the next 6 months.'\n\n"
        f"Why is setting specific, measurable operational objectives crucial in internal control?"
    )
    correct = (
        "It provides a clear performance benchmark against which actual business results can be objectively measured, "
        "allowing management to evaluate whether controls are succeeding."
    )
    distractors = [
        "It guarantees that zero theft or damage can ever occur during the financial year.",
        "It eliminates the necessity of carrying out physical stocktakes at month-end.",
        "It permits the enterprise to avoid submitting tax returns to the South African Revenue Service.",
    ]
    expl = (
        "Setting precise short-term and long-term objectives creates standard benchmarks. Without defined targets, "
        "management cannot assess whether operational deviations represent acceptable variances or severe shortcomings."
    )
    hint = "Objectives define the standard of performance required for effective monitoring and comparison."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 4, "04_setting_operational_objectives", item, "mcq", ["objective_setting"])


def archetype_05_information_gathering(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_control_process_cycle_svg(r)

    q_text = (
        f"During Step 2 (Information Gathering) of the control cycle at {biz}, the storekeeper gathers daily warehouse logs, "
        f"delivery notes, and customer return forms.\n\n"
        f"What is the primary purpose of this information-gathering stage?"
    )
    correct = (
        "To collect reliable, factual data highlighting both the strong operational points and the vulnerable shortcomings of the business."
    )
    distractors = [
        "To immediately dismiss warehouse staff without conducting an investigation into discrepancies.",
        "To inflate reported trading revenue on the income statement prior to banking the proceeds.",
        "To duplicate every paper document five times and store them in unlocked filing cabinets.",
    ]
    expl = (
        "Step 2 focuses on gathering evidence and data regarding business performance. This provides an objective foundation "
        "for identifying what the enterprise is doing well (strengths) and where losses or vulnerabilities occur (shortcomings)."
    )
    hint = "Information gathering provides the factual evidence needed to analyze operational realities."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 5, "05_information_gathering_strengths_and_shortcomings", item, "mcq", ["information_gathering"])


def archetype_06_analysis_shortcomings(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    variance_pct = r.randint(12, 28)
    diag = build_control_process_cycle_svg(r)

    q_text = (
        f"During Step 3 (Analysis) at {biz}, management discovers that delivery vehicle fuel expenses exceeded "
        f"the budgeted allocation by {variance_pct}%.\n\n"
        f"What analytical action should management undertake before deciding on corrective measures?"
    )
    correct = (
        "Investigate vehicle logbooks, fuel receipts, and delivery routes to determine whether the variance arose "
        "from unauthorized private trips, engine inefficiencies, or general fuel price inflation."
    )
    distractors = [
        "Immediately double the selling prices of all merchandise to cover the fuel expense without checking records.",
        "Conceal the fuel variance by writing off the excess as an asset addition to vehicles.",
        "Instruct all drivers to cease delivering goods to customers indefinitely.",
    ]
    expl = (
        "Analysis requires probing the underlying root causes of identified variances and shortcomings. Comparing logbooks "
        "and odometer readings reveals whether the deviation was caused by waste, personal misuse, or external cost increases."
    )
    hint = "Effective analysis determines the exact root cause of a financial or operational deviation."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 6, "06_analysis_operational_shortcomings", item, "mcq", ["variance_analysis"])


def archetype_07_corrective_action(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_control_process_cycle_svg(r)

    q_text = (
        f"Following an operational review at {biz}, management confirms that unauthorized private trips by drivers "
        f"caused severe fuel overruns.\n\n"
        f"Which remedial action best exemplifies Step 4 (Action against shortcomings) in the internal control process?"
    )
    correct = (
        "Fit GPS tracking devices to all delivery vehicles, enforce mandatory trip logbook sign-offs, and implement "
        "disciplinary sanctions for non-business vehicle usage."
    )
    distractors = [
        "Ignore the issue and allow drivers to continue using business vehicles for personal weekend trips.",
        "Destroy all vehicle logbooks so that discrepancies are no longer visible in future audits.",
        "Reduce customer credit limits to compensate for the fuel losses incurred by the transport section.",
    ]
    expl = (
        "Step 4 entails executing targeted corrective action to eliminate the shortcoming. Installing GPS trackers and "
        "enforcing vehicle logbooks directly remedies unauthorized usage and enforces driver accountability."
    )
    hint = "Corrective action must directly address and close the specific loophole causing the operational loss."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 7, "07_corrective_action_implementation", item, "mcq", ["corrective_action"])


def archetype_08_division_of_duties(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"The fundamental principle of division (segregation) of duties states that:\n"
        f"'No single employee should be in complete control of all phases of an important business transaction.'\n\n"
        f"Which four functional responsibilities must be segregated across different individuals at {biz}?"
    )
    correct = "Authorization of transactions, Custody of physical assets, Recording in journals/ledgers, and Periodic Reconciliations."
    distractors = [
        "Marketing strategy, Social media advertising, Product photography, and Customer telephone support.",
        "Setting office temperature, Organizing employee social lunches, Vacuuming floors, and Decorating the storefront.",
        "Supplier manufacturing, Long-distance maritime shipping, Currency minting, and Wholesale price index calculation.",
    ]
    expl = (
        "The classic segregation of duties framework divides functions into: 1. Authorization (approving orders/payments), "
        "2. Custody (holding physical cash/stock), 3. Recording (bookkeeping/journal entry), and 4. Reconciliation (independent review)."
    )
    hint = "Look for the four core financial duties: Authorizing, Custody, Recording, and Reconciling."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 8, "08_division_of_duties_principle", item, "mcq", ["segregation_of_duties"])


def archetype_09_preventing_collusion_fraud(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"{biz} has grown from a small family shop into a large retailer with 25 employees.\n\n"
        f"Which internal control policy is specifically designed to uncover fraud or collusion that might occur "
        f"between employees who work together in the same department?"
    )
    correct = (
        "Mandatory annual leave policies combined with regular job rotation and periodic unannounced surprise audits."
    )
    distractors = [
        "Allowing senior employees to bypass password requirements and share user credentials freely.",
        "Permitting employees to conduct personal cash loans directly out of the daily sales till float.",
        "Restricting internal audits so that staff records are only inspected once every ten years.",
    ]
    expl = (
        "When employees take mandatory leave or rotate duties, another worker takes over their desk. Ongoing fraudulent "
        "cover-ups (such as skimming cash or manipulating records) typically collapse when the perpetrator is temporarily absent."
    )
    hint = "When a worker is temporarily replaced on leave or rotation, hidden irregularities quickly come to light."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 9, "09_preventing_fraud_theft_and_collusion", item, "mcq", ["fraud_prevention"])


def archetype_10_cost_benefit_principle(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_control_process_cycle_svg(r)

    q_text = (
        f"A security consultant recommends that {biz} install an advanced biometric retinal scanner costing {rand_fmt(250000)} "
        f"to secure a storage cupboard containing office stationery valued at {rand_fmt(3000)}.\n\n"
        f"Why should management reject this proposal based on the cost-benefit principle of internal control?"
    )
    correct = (
        "The financial cost of implementing the control measure substantially exceeds the potential loss or economic value "
        "of the asset being protected."
    )
    distractors = [
        "Retinal scanners are prohibited under South African labor legislation in commercial workplaces.",
        "Office stationery is not classified as a business asset under South African GAAP.",
        "Internal controls should only ever be applied to delivery vehicles and never to consumable goods.",
    ]
    expl = (
        "The cost-benefit principle dictates that the cost of an internal control measure must not exceed the expected "
        "economic benefit or the value of the assets protected. Spending R250 000 to safeguard R3 000 of stationery violates this rule."
    )
    hint = "An internal control measure must be cost-effective relative to the financial risk involved."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 10, "10_cost_benefit_principle_internal_control", item, "mcq", ["cost_benefit_control"])


# ============================================================================
# ARCHETYPES 11–20: STOCK / INVENTORY CONTROL
# ============================================================================

def archetype_11_stock_physical_security(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"During a risk evaluation of the warehouse at {biz}, management observes that delivery drivers, cleaners, "
        f"and customers can enter the stockroom unescorted.\n\n"
        f"Which physical security control must management institute immediately to safeguard trading inventory?"
    )
    correct = (
        "Restrict storeroom access to authorized warehouse personnel only, secure entry doors with lockable access control, "
        "and maintain continuous CCTV surveillance over loading bays."
    )
    distractors = [
        "Leave warehouse gates wide open during business hours so that staff can move merchandise faster.",
        "Instruct warehouse staff to stop recording inventory issues on formal dispatch sheets.",
        "Store high-value electronics outside in the open parking yard to free up warehouse space.",
    ]
    expl = (
        "Physical security requires restricting storeroom access strictly to authorized personnel, securing doors with "
        "locks/keycards, protecting goods from weather damage, and utilizing CCTV surveillance over packing and dispatch areas."
    )
    hint = "Physical security prevents unauthorized individuals from accessing inventory without accountability."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 11, "11_stock_physical_security_and_storage", item, "mcq", ["physical_stock_security"])


def archetype_12_stock_insurance_coverage(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    stock_val = r.randint(60, 150) * 10000
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"{biz} carries trading inventory with an average cost price of {rand_fmt(stock_val)} in its warehouse.\n\n"
        f"Why is maintaining comprehensive, up-to-date insurance coverage an essential internal control for inventory?"
    )
    correct = (
        "It protects the business against catastrophic financial loss resulting from unforeseen events such as fire, "
        "flooding, storm damage, armed robbery, or goods damaged in transit."
    )
    distractors = [
        "It guarantees that trading stock can never be subject to theft or stocktake shrinkage.",
        "It replaces the statutory requirement to prepare an annual trading account and statement of financial position.",
        "It allows the enterprise to eliminate the division of duties between storekeeper and receiving clerk.",
    ]
    expl = (
        "Even with strong physical security, risks like fire, flooding, and major burglary cannot be entirely eliminated. "
        "Adequate insurance transfers the risk of ruinous financial loss to an insurance underwriter."
    )
    hint = "Insurance provides financial indemnification when catastrophic natural or criminal losses occur."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 12, "12_stock_insurance_coverage", item, "mcq", ["stock_insurance"])


def archetype_13_stock_record_keeping(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    prod = pick(r, PRODUCT_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"{biz} utilizes a perpetual inventory system for managing {prod}.\n\n"
        f"Which documentation protocol is required to maintain accurate and continuous stock records?"
    )
    correct = (
        "Maintain individual inventory ledger cards (stock sheets) recording every unit received, issued, and on hand, "
        "supported by verified purchase invoices and sales dispatch documents."
    )
    distractors = [
        "Record inventory purchases only once a year on scrap paper when annual tax returns are compiled.",
        "Discard all supplier delivery notes immediately after trucks are offloaded at the warehouse.",
        "Rely solely on visual estimates of warehouse shelf fullness without maintaining written stock cards.",
    ]
    expl = (
        "Under effective inventory control, stock records must be continuously updated. Every delivery from a supplier and "
        "every issue to sales must be documented on stock sheets/cards with quantities and values."
    )
    hint = "Perpetual inventory records require recording every receipt and issue continuously."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 13, "13_stock_record_keeping_perpetual_sheets", item, "mcq", ["stock_record_keeping"])


def archetype_14_stock_issue_requisitions(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    prod = pick(r, PRODUCT_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"The sales manager at {biz} requests {prod} from the main warehouse to fulfill a priority customer order.\n\n"
        f"Which internal control document must be completed and authorized before warehouse staff release the merchandise?"
    )
    correct = (
        "An internally authorized Stock Requisition Form signed by the requesting departmental head and acknowledged "
        "by the receiving employee."
    )
    distractors = [
        "An informal verbal phone message left on the warehouse supervisor's answering machine.",
        "A duplicate bank deposit slip stamped by the commercial bank cashier.",
        "A blank cheque signed in advance by the enterprise's sole proprietor.",
    ]
    expl = (
        "Stock should never leave the storeroom without an authorized Stock Requisition Form. This formal document proves who "
        "authorized the release, what specific items were transferred, and who accepted custody."
    )
    hint = "Formal written requisition documents create an auditable paper trail for every asset movement."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 14, "14_stock_issue_requisitions_and_authorization", item, "mcq", ["stock_requisitions"])


def archetype_15_optimum_inventory_levels(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    max_s = r.randint(600, 1000)
    reord_s = r.randint(300, 500)
    min_s = r.randint(100, 200)
    diag = build_stock_reorder_sawtooth_svg(r, max_s, reord_s, min_s)

    q_text = (
        f"{biz} is reviewing its inventory policy to balance customer demand with operational costs.\n\n"
        f"What twin operational risks does management avoid by maintaining optimum stock levels between "
        f"minimum safety stock ({min_s} units) and maximum capacity ({max_s} units)?"
    )
    correct = (
        "Understocking risks (lost sales, halted production, dissatisfied customers) and Overstocking risks "
        "(excessive storage costs, tied-up working capital, increased danger of spoilage and obsolescence)."
    )
    distractors = [
        "The risk of commercial banks altering prime interest rates and the risk of paying statutory corporate taxes.",
        "The risk of accounting software becoming obsolete and the risk of employees demanding higher overtime wages.",
        "The risk of customers paying cash instead of utilizing 30-day credit facilities.",
    ]
    expl = (
        "Maintaining optimum stock levels strikes a balance: avoiding understocking (which leads to stockouts, lost sales, "
        "and lost customer goodwill) while preventing overstocking (which ties up cash and raises carrying/spoilage costs)."
    )
    hint = "Consider the negative financial consequences of holding too few goods versus holding far too many."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 15, "15_stock_optimum_inventory_levels", item, "mcq", ["optimum_stock_levels"])


def archetype_16_physical_stocktaking(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"{biz} conducts a formal physical stocktake at the end of the financial year.\n\n"
        f"Which procedure ensures that the physical stock count is reliable, objective, and resistant to fraud?"
    )
    correct = (
        "Use independent count teams that include employees who do not work in the warehouse, and utilize blind count "
        "sheets that do not reveal expected ledger quantities to the counters."
    )
    distractors = [
        "Allow the warehouse supervisor to conduct the count alone without supervision and adjust records without oversight.",
        "Estimate total stock quantities by looking through storeroom windows without opening packaging boxes.",
        "Copy the ledger quantities directly onto the count sheet without actually counting physical merchandise.",
    ]
    expl = (
        "Reliable stocktaking requires independent counters who have no custody of stock. Providing 'blind' count sheets "
        "(without pre-printed book quantities) forces counters to perform genuine physical counts rather than rubber-stamping records."
    )
    hint = "Stocktaking must be independent and verify actual shelf quantities without bias from ledger balances."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 16, "16_stock_regular_physical_stocktaking", item, "mcq", ["physical_stocktaking"])


def archetype_17_investigating_discrepancies(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    prod = pick(r, PRODUCT_NAMES)
    book_qty = r.randint(450, 600)
    phys_qty = book_qty - r.randint(25, 45)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"At {biz}, the perpetual inventory ledger indicates {book_qty} units of {prod} on hand, "
        f"but a physical stock count reveals only {phys_qty} units on the shelves.\n\n"
        f"What should management do before immediately concluding that staff theft occurred?"
    )
    correct = (
        "Investigate potential clerical errors: verify recent dispatch notes, unrecorded customer returns, "
        "supplier delivery omissions, and documented breakages before confirming shrinkage."
    )
    distractors = [
        "Immediately report all warehouse staff to the police without reviewing source documents or invoices.",
        "Alter the physical count sheet to match the ledger balance so that the variance disappears.",
        "Debit Capital and Credit Bank for the difference without opening an investigation.",
    ]
    expl = (
        "Stock discrepancies can arise from recording errors (omitted invoices, wrong unit postings, unrecorded returns), "
        "physical damage, or genuine theft. A thorough audit of source documents must precede any disciplinary action."
    )
    hint = "First verify whether bookkeeper recording errors or unrecorded documents created the paper difference."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 17, "17_stock_investigating_discrepancies", item, "mcq", ["stock_discrepancies"])


def archetype_18_recording_inventory_deficit(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    unit_cost = r.randint(50, 150)
    missing_units = r.randint(15, 30)
    deficit_val = missing_units * unit_cost
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"At {biz}, an exhaustive investigation confirms an irrecoverable physical stock shrinkage of {missing_units} units "
        f"costing {rand_fmt(unit_cost)} each (total deficit: {rand_fmt(deficit_val)}).\n\n"
        f"How is this inventory deficit recorded in the General Ledger under the perpetual inventory system?"
    )
    correct = f"Debit Trading Stock Deficit (Expense) {rand_fmt(deficit_val)} and Credit Trading Stock (Asset) {rand_fmt(deficit_val)}."
    distractors = [
        f"Debit Trading Stock (Asset) {rand_fmt(deficit_val)} and Credit Bank {rand_fmt(deficit_val)}.",
        f"Debit Cost of Sales {rand_fmt(deficit_val)} and Credit Debtors Control {rand_fmt(deficit_val)}.",
        f"Debit Drawings {rand_fmt(deficit_val)} and Credit Creditors Control {rand_fmt(deficit_val)}.",
    ]
    expl = (
        "The inventory deficit reduces the asset Trading Stock (Credit Trading Stock) and creates an operating expense "
        "representing lost inventory (Debit Trading Stock Deficit). This brings the ledger balance into alignment with physical reality."
    )
    hint = "Reducing the asset Trading Stock requires a credit; recording the loss requires a debit to an expense account."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 18, "18_stock_recording_inventory_deficit", item, "mcq", ["trading_stock_deficit"])


def archetype_19_quality_inspection_returns(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"Over the past quarter, {biz} received repeated customer complaints regarding damaged merchandise packaging, "
        f"resulting in higher customer returns.\n\n"
        f"What internal control procedure should the sales and purchasing departments execute collaboratively?"
    )
    correct = (
        "Track returned goods on defect analysis logs, inspect supplier packaging specifications, and switch to "
        "improved packaging materials or request supplier credit notes if substandard packing caused the damage."
    )
    distractors = [
        "Refuse all customer returns and ban unhappy customers from shopping at the store in future.",
        "Instruct warehouse staff to throw all returned damaged goods into general rubbish bins without recording.",
        "Repackage broken merchandise and sell it to unsuspecting cash customers at full selling price.",
    ]
    expl = (
        "Tracking returned goods allows management to identify quality defects and inadequate packaging. If packaging "
        "is weak, management must upgrade packaging standards or demand supplier compensation."
    )
    hint = "Quality tracking evaluates defect patterns to prevent recurring damage and protect enterprise reputation."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 19, "19_stock_quality_inspection_and_returns", item, "mcq", ["quality_and_returns"])


def archetype_20_seasonal_inventory_planning(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    peak_factor = r.choice(["festive December holiday season", "back-to-school January rush", "Easter retail peak"])
    lead_weeks = r.randint(3, 6)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"{biz} experiences an annual surge in customer sales during the {peak_factor}. "
        f"Suppliers require a delivery lead time of {lead_weeks} weeks.\n\n"
        f"How should the purchasing department manage seasonal inventory to prevent both stockouts and post-season surpluses?"
    )
    correct = (
        f"Forecast seasonal sales based on previous years' historical sales patterns, place purchase orders at least "
        f"{lead_weeks} weeks in advance, and plan promotional reductions to clear surplus stock immediately after the peak."
    )
    distractors = [
        "Wait until the peak shopping week arrives before telephoning suppliers to order stock on emergency credit.",
        "Order five times the annual sales volume and store excess stock in unsecured outdoor tents for the rest of the year.",
        "Stop purchasing merchandise completely during seasonal peaks to conserve cash in the bank account.",
    ]
    expl = (
        "Seasonal inventory management requires demand forecasting grounded in prior sales data, factoring in supplier lead times, "
        "and planning post-season clearance to avoid obsolescence and tied-up working capital."
    )
    hint = "Purchasing must account for supplier lead times well in advance of known seasonal demand spikes."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 20, "20_stock_seasonal_inventory_planning", item, "mcq", ["seasonal_inventory"])


# ============================================================================
# ARCHETYPES 21–25: CASH CONTROL FOUNDATIONS
# ============================================================================

def archetype_21_cash_receipts_controls(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_cash_control_architecture_svg(r)

    q_text = (
        f"{biz} processes hundreds of daily cash transactions at its retail counter.\n\n"
        f"Which internal control measures must be enforced at the cash till point to ensure all money received is accounted for?"
    )
    correct = (
        "Ring up every sale immediately on a cash register fitted with a locked internal audit roll, and issue an "
        "official till slip (or pre-numbered duplicate receipt) to every customer."
    )
    distractors = [
        "Allow cashiers to deposit customer cash directly into their personal pockets and settle accounts at week-end.",
        "Operate cash drawers without audit rolls to reduce stationery expenses.",
        "Issue till slips only to customers who explicitly demand one in writing.",
    ]
    expl = (
        "Cash receipts control requires issuing a source document (till slip or receipt) for every amount received and "
        "recording the transaction on a locked audit tape. This prevents cashiers from pocketing cash unrecorded."
    )
    hint = "An immediate source document and locked register roll prevent unrecorded cash skimming."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 21, "21_cash_receipts_cash_registers_and_receipts", item, "mcq", ["cash_receipts_controls"])


def archetype_22_cash_daily_intact_banking(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    takings = r.randint(25, 60) * 1000
    diag = build_cash_control_architecture_svg(r)

    q_text = (
        f"At the close of trading on Friday, cash collections at {biz} total {rand_fmt(takings)}. "
        f"The manager wishes to take {rand_fmt(3000)} from the cash till to pay casual maintenance workers.\n\n"
        f"Why does standard internal control strictly forbid making payments directly out of unbanked daily cash takings?"
    )
    correct = (
        "Daily takings must be banked 100% intact so that the total cash recorded in the Cash Receipts Journal exactly matches "
        "the bank deposit slip and bank statement, eliminating opportunities for unrecorded skimming or teeming and lading."
    )
    distractors = [
        "Maintenance workers are legally prohibited from receiving cash payments under South African labor law.",
        "Commercial banks levy a penalty fine if business takings deposited exceed R10 000.",
        "Paying cash from the till automatically converts the enterprise into a registered public company.",
    ]
    expl = (
        "The golden rule of cash control is 'bank daily collections intact'. Paying expenses from the till obscures the audit trail, "
        "creates discrepancies between till records and bank deposits, and enables undetected misappropriation."
    )
    hint = "Banking intact ensures the total recorded receipts equal the exact bank deposit amount."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 22, "22_cash_daily_intact_banking", item, "mcq", ["daily_banking_intact"])


def archetype_23_cash_segregation_cashier_clerk(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cashier = pick(r, EMPLOYEE_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"At {biz}, {cashier} operates the main cash receipt till and also posts entries into the Debtors Ledger "
        f"and General Ledger at month-end.\n\n"
        f"What serious internal control weakness exists in this operational arrangement?"
    )
    correct = (
        "A lack of segregation of duties allows the cashier to steal cash received from customers and conceal the theft "
        "by fraudulently crediting debtor accounts or creating fictitious write-offs in the ledgers."
    )
    distractors = [
        "The cashier will receive double employee pension contributions under South African tax legislation.",
        "Commercial banks will refuse to issue monthly bank statements to the enterprise.",
        "The enterprise will be forced to change its financial year-end from February to December.",
    ]
    expl = (
        "Combining cash custody with accounting recording allows a dishonest employee to misappropriate cash and conceal the shortage "
        "through fraudulent bookkeeping (e.g. writing off legitimate balances as bad debts or discounts)."
    )
    hint = "An employee who holds cash should never have access to the accounting records that verify cash."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 23, "23_cash_segregation_cashier_vs_ledger_clerk", item, "mcq", ["cash_segregation"])


def archetype_24_cash_eft_dual_authorization(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_cash_control_architecture_svg(r)

    q_text = (
        f"{biz} conducts all supplier payments and operational expense settlements via electronic funds transfer (EFT).\n\n"
        f"Which electronic banking internal control prevents unauthorized payments or fraudulent diversions of business funds?"
    )
    correct = (
        "Dual authorization protocols requiring one authorized employee to load the payment batch and a senior manager "
        "to independently verify supporting invoices and authorize the release using a separate security token/MFA password."
    )
    distractors = [
        "Sharing a single online banking password on a yellow sticky note stuck to the front of the shared office computer.",
        "Permitting any clerk with internet access to process online payments without managerial review.",
        "Conducting all business payments using untraceable cryptocurrency vouchers on foreign websites.",
    ]
    expl = (
        "Dual authorization ensures that no single individual can initiate and release an online bank transfer. "
        "One person captures the transaction, and an independent manager verifies source documents before releasing funds."
    )
    hint = "Dual authorization requires two independent individuals with separate credentials to release funds."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 24, "24_cash_electronic_funds_transfer_dual_auth", item, "mcq", ["eft_dual_authorization"])


def archetype_25_cash_cheque_payments_signatories(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_cash_control_architecture_svg(r)

    q_text = (
        f"For paper-based cheque payments, {biz} enforces strict cheque control guidelines.\n\n"
        f"Which operational practice represents an intolerable internal control breach that must be strictly prohibited?"
    )
    correct = (
        "Signing blank cheques in advance to allow subordinates to make payments while managers are away on holiday."
    )
    distractors = [
        "Crossing cheques with two parallel transverse lines marked 'Not Transferable'.",
        "Entering cheque numbers in consecutive numerical sequence in the Cash Payments Journal.",
        "Requiring two authorized signatories on all cheques exceeding R1 000.",
    ]
    expl = (
        "Signing blank cheques is a catastrophic control breach. Anyone who acquires a signed blank cheque can insert any name "
        "and amount, leaving the business completely unprotected against total theft of bank funds."
    )
    hint = "Signing blank cheques gives unlimited, unauthorized access to enterprise funds."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 25, "25_cash_cheque_payments_and_signatories", item, "mcq", ["cheque_payment_controls"])


# ============================================================================
# EXPORT REGISTRY BUILDERS 01–25
# ============================================================================

BUILDERS_01_25: Dict[str, Any] = {
    "01_concept_definition_internal_control": archetype_01_concept_definition,
    "02_responsibility_all_employees_and_management": archetype_02_universal_responsibility,
    "03_control_process_cycle_four_steps": archetype_03_control_process_cycle,
    "04_setting_operational_objectives": archetype_04_setting_objectives,
    "05_information_gathering_strengths_and_shortcomings": archetype_05_information_gathering,
    "06_analysis_operational_shortcomings": archetype_06_analysis_shortcomings,
    "07_corrective_action_implementation": archetype_07_corrective_action,
    "08_division_of_duties_principle": archetype_08_division_of_duties,
    "09_preventing_fraud_theft_and_collusion": archetype_09_preventing_collusion_fraud,
    "10_cost_benefit_principle_internal_control": archetype_10_cost_benefit_principle,
    "11_stock_physical_security_and_storage": archetype_11_stock_physical_security,
    "12_stock_insurance_coverage": archetype_12_stock_insurance_coverage,
    "13_stock_record_keeping_perpetual_sheets": archetype_13_stock_record_keeping,
    "14_stock_issue_requisitions_and_authorization": archetype_14_stock_issue_requisitions,
    "15_stock_optimum_inventory_levels": archetype_15_optimum_inventory_levels,
    "16_stock_regular_physical_stocktaking": archetype_16_physical_stocktaking,
    "17_stock_investigating_discrepancies": archetype_17_investigating_discrepancies,
    "18_stock_recording_inventory_deficit": archetype_18_recording_inventory_deficit,
    "19_stock_quality_inspection_and_returns": archetype_19_quality_inspection_returns,
    "20_stock_seasonal_inventory_planning": archetype_20_seasonal_inventory_planning,
    "21_cash_receipts_cash_registers_and_receipts": archetype_21_cash_receipts_controls,
    "22_cash_daily_intact_banking": archetype_22_cash_daily_intact_banking,
    "23_cash_segregation_cashier_vs_ledger_clerk": archetype_23_cash_segregation_cashier_clerk,
    "24_cash_electronic_funds_transfer_dual_auth": archetype_24_cash_eft_dual_authorization,
    "25_cash_cheque_payments_and_signatories": archetype_25_cash_cheque_payments_signatories,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

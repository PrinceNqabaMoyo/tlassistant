"""Grade 10 Business Studies Term 1/3 Topic 13: Business Functions & the Activities of Business.
Archetypes 01 to 25.

Subskills:
01_eight_business_functions_overview
02_leadership_vs_management_concepts
03_management_levels_and_strategic_roles
04_top_management_responsibilities
05_middle_management_functional_oversight
06_lower_management_operational_supervision
07_management_task_planning_and_goal_setting
08_management_task_organising_and_resource_delegation
09_management_task_leading_and_workforce_direction
10_management_task_controlling_and_benchmarking
11_organisational_structures_functional_matrix
12_administration_function_data_and_records
13_office_automation_and_digital_filing
14_popia_compliance_in_administration
15_financial_function_capital_requirements
16_fixed_capital_vs_working_capital
17_own_capital_vs_borrowed_capital_sources
18_cash_budgeting_and_liquidity_management
19_purchasing_function_role_and_objectives
20_purchasing_five_rights_framework
21_procurement_procedure_step_by_step
22_purchasing_cash_vs_credit_terms
23_stock_control_and_holding_costs
24_national_credit_act_purpose_and_consumer_rights
25_national_credit_act_credit_provider_obligations
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .business_functions_common import (
    ENTERPRISE_FUNCTIONS_BANK,
    build_eight_functions_radar_svg,
    build_management_polc_levels_svg,
    build_purchasing_production_marketing_loop_svg,
    make_6pillar_question,
)


def archetype_01_eight_business_functions_overview(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    f_focus = "General Management"
    svg = build_eight_functions_radar_svg(f_focus, seed=seed)

    question_text = (
        f"At {enterprise['name']} in {enterprise['location']}, senior executives are reviewing how different departments "
        f"work together. Which statement accurately outlines the collective purpose of the eight business functions?"
    )
    correct = (
        "They operate as an interdependent system where each specialized department performs vital tasks to achieve overall enterprise objectives."
    )
    distractors = [
        "Each function operates in complete isolation to prevent interference and eliminate shared financial accountability.",
        "Only the production and sales functions generate value, while administrative and financial departments represent unnecessary overheads.",
        "The eight functions operate sequentially one after another, meaning financial management only begins once production is complete.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="01_eight_business_functions_overview",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The eight business functions (General Management, Purchasing, Production, Marketing, Financial, Administration, "
            "Human Resources, and Public Relations) are deeply interdependent. Success requires continuous coordination and mutual support."
        ),
        diagram_svg=svg,
        hints=[
            "Recall that modern enterprises rely on specialization working towards unified organizational goals.",
            "Consider whether departments operate in silos or as part of an integrated, coordinated whole.",
            "Identify the option highlighting departmental interdependence and cross-functional support.",
        ],
        misconception_tags=["isolated_functional_silos_fallacy", "overlooking_cross_departmental_interdependence"],
        difficulty="easy",
    )


def archetype_02_leadership_vs_management_concepts(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_management_polc_levels_svg("Top Management", "Leading", seed=seed)

    question_text = (
        f"{enterprise['director']} is restructuring {enterprise['name']} and needs to differentiate between the concepts "
        f"of management and leadership. Which option correctly identifies a fundamental distinction?"
    )
    correct = (
        "Managers focus on planning, organizing systems, and maintaining orderly control, whereas leaders inspire vision, motivate people, and drive change."
    )
    distractors = [
        "Leadership applies only to lower-level team supervisors, whereas management is practiced exclusively by external company auditors.",
        "Management focuses exclusively on interpersonal charisma, whereas leadership is limited to administrative bookkeeping and record keeping.",
        "Managers never possess formal authority within an enterprise, while leaders rely solely on disciplinary sanctions to enforce compliance.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="02_leadership_vs_management_concepts",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Management involves administering processes, organizing resources, and establishing operational control (doing things right). "
            "Leadership focuses on vision, alignment, guiding human potential, and initiating strategic transformation (doing the right things)."
        ),
        diagram_svg=svg,
        hints=[
            "Think about the difference between managing procedures vs inspiring individuals.",
            "Management deals with systems, structure, and control; leadership deals with people, vision, and inspiration.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_leadership_with_managerial_status", "conflating_systems_oversight_with_vision"],
        difficulty="easy",
    )


def archetype_03_management_levels_and_strategic_roles(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_management_polc_levels_svg("Top Management", "Planning", seed=seed)

    question_text = (
        f"A organizational audit at {enterprise['name']} examines the three management tiers (Top, Middle, Lower). "
        f"Which statement correctly classifies their respective operational timeframes and strategic roles?"
    )
    correct = (
        "Top management formulates long-term strategic plans; middle management develops medium-term tactical plans; lower management executes short-term operational plans."
    )
    distractors = [
        "Top management handles daily factory floor shifts; middle management sets board vision; lower management negotiates multi-year bank loans.",
        "All three levels focus solely on daily shift rosters, while long-term strategic vision is outsourced to trade union delegates.",
        "Lower management establishes 10-year corporate visions; middle management oversees shareholder equity; top management carries out basic assembly.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="03_management_levels_and_strategic_roles",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Management hierarchy reflects strategic scope: Top Management focuses on long-term strategy (3-5+ years); "
            "Middle Management focuses on tactical implementation (1-3 years); Lower/First-line Management focuses on daily/weekly operational routines."
        ),
        diagram_svg=svg,
        hints=[
            "Recall the traditional management pyramid: top, middle, and first-line.",
            "Match top level with strategic long-term, middle with tactical medium-term, and lower with daily operational focus.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["inverted_management_hierarchy", "ignoring_temporal_planning_horizons"],
        difficulty="medium",
    )


def archetype_04_top_management_responsibilities(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_management_polc_levels_svg("Top Management", "Planning", seed=seed)

    question_text = (
        f"The board of directors of {enterprise['name']} is evaluating executive governance. Which set of roles and titles "
        f"is characteristic of top-level management?"
    )
    correct = (
        "Chief Executive Officer (CEO), Managing Director, and Board of Directors determining overall corporate policy, mission, and long-range goals."
    )
    distractors = [
        "Floor foremen and shift charge-hands monitoring daily raw material throughput on the assembly lines.",
        "Branch inventory storekeepers checking supplier delivery notes and issuing stock requisitions.",
        "Regional sales representatives demonstrating retail products directly to walk-in supermarket consumers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="04_top_management_responsibilities",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Top management consists of executives such as the CEO, COO, CFO, and Managing Director. They bear ultimate fiduciary "
            "responsibility, formulate corporate mission/vision, and decide broad policies."
        ),
        diagram_svg=svg,
        hints=[
            "Look for executive-level job titles with enterprise-wide authority.",
            "Consider who is responsible for overall mission, vision, and strategic direction.",
            "Identify the option listing the CEO and Board of Directors.",
        ],
        misconception_tags=["confusing_executive_governance_with_shopfloor_supervision", "misclassifying_operational_roles_as_executive"],
        difficulty="easy",
    )


def archetype_05_middle_management_functional_oversight(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_management_polc_levels_svg("Middle Management", "Organising", seed=seed)

    question_text = (
        f"At {enterprise['name']}, departmental heads are meeting to align operations. What is the core responsibility of "
        f"middle-level managers in an organization?"
    )
    correct = (
        "Translating top-level strategic vision into departmental tactical plans, allocating divisional budgets, and coordinating lower-level supervisors."
    )
    distractors = [
        "Directly assembling finished goods and performing manual maintenance on physical factory machinery.",
        "Representing shareholders at the annual general meeting to vote on the total enterprise dividend payout.",
        "Conducting routine physical security searches of workers at the perimeter security gates.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="05_middle_management_functional_oversight",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Middle managers (e.g. Marketing Manager, Financial Manager, Production Manager) act as the vital communication bridge. "
            "They translate top management's broad vision into practical departmental targets and guide operational supervisors."
        ),
        diagram_svg=svg,
        hints=[
            "Middle management connects the top executive suite with front-line workers.",
            "Departmental heads and functional directors represent this tier.",
            "Find the answer emphasizing tactical coordination and transmitting directives down to supervisors.",
        ],
        misconception_tags=["overlooking_middle_management_bridging_role", "conflating_tactical_oversight_with_manual_labor"],
        difficulty="medium",
    )


def archetype_06_lower_management_operational_supervision(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_management_polc_levels_svg("Lower Management", "Controlling", seed=seed)

    question_text = (
        f"On the operations floor of {enterprise['name']}, section leaders and foremen oversee daily tasks. "
        f"Which statement best characterizes the primary function of lower-level (first-line) management?"
    )
    correct = (
        "Directly supervising operative employees, maintaining immediate quality standards, enforcing safety rules, and ensuring daily production targets are met."
    )
    distractors = [
        "Designing the enterprise's 10-year diversification strategy and negotiating corporate takeovers.",
        "Approving the statutory annual financial statements and distributing quarterly dividends to institutional investors.",
        "Drafting national legislation and presenting constitutional amendments to the national parliament.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="06_lower_management_operational_supervision",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Lower-level (first-line) managers include foremen, team leaders, and shift supervisors. They interact directly with the workforce, "
            "supervising day-to-day execution, work quality, and safety."
        ),
        diagram_svg=svg,
        hints=[
            "First-line managers are in daily contact with operative staff on the floor.",
            "Their planning horizon is very short-term: shifts, days, and weeks.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["misclassifying_first_line_supervisors_as_strategic_executives", "underestimating_supervisory_operational_impact"],
        difficulty="easy",
    )


def archetype_07_management_task_planning_and_goal_setting(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_management_polc_levels_svg("Top Management", "Planning", seed=seed)

    question_text = (
        f"{enterprise['director']} is initiating the annual POLC cycle at {enterprise['name']}. "
        f"Which activity is a fundamental element of the management task of 'Planning'?"
    )
    correct = (
        "Setting measurable organizational objectives, forecasting future business conditions, and selecting courses of action to achieve target goals."
    )
    distractors = [
        "Reprimanding late workers and imposing immediate docking of monthly remuneration.",
        "Inspecting the physical cleanliness of the employee staff cafeteria at the end of every Friday.",
        "Replacing worn conveyor belt bearings with greased ball bearings during routine maintenance shutdowns.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="07_management_task_planning_and_goal_setting",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Planning is the foundational POLC task: it involves establishing vision and objectives, evaluating alternatives, "
            "allocating future resources, and formulating strategies before operational execution starts."
        ),
        diagram_svg=svg,
        hints=[
            "Planning answers: Where is the enterprise now, where does it want to go, and how will it get there?",
            "Look for setting objectives, forecasting trends, and mapping future actions.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_planning_with_reactive_reprimands", "omitting_future_forecasting_from_planning"],
        difficulty="medium",
    )


def archetype_08_management_task_organising_and_resource_delegation(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_management_polc_levels_svg("Middle Management", "Organising", seed=seed)

    question_text = (
        f"To meet growing market demand, {enterprise['name']} is applying the management task of 'Organising'. "
        f"What does organizing primarily entail?"
    )
    correct = (
        "Structuring tasks, delegating authority, establishing clear reporting lines, and grouping human and physical resources into coordinated departments."
    )
    distractors = [
        "Dictating personal political ideologies to subordinate staff during union lunch hours.",
        "Calculating the final corporate income tax deduction on the enterprise's SARS annual return.",
        "Conducting spontaneous random drug testing on warehouse loading dock drivers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="08_management_task_organising_and_resource_delegation",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Organising arranges organizational resources and establishes a formal organizational structure. It specifies job descriptions, "
            "delegates authority and responsibility, and sets up departmental workflows."
        ),
        diagram_svg=svg,
        hints=[
            "Organising decides who does what, who reports to whom, and how tasks are coordinated.",
            "Consider organizational charts, delegation, and grouping related activities.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_organising_with_taxation", "failing_to_recognize_delegation_as_core_organising"],
        difficulty="medium",
    )


def archetype_09_management_task_leading_and_workforce_direction(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_management_polc_levels_svg("Lower Management", "Leading", seed=seed)

    question_text = (
        f"Production supervisors at {enterprise['name']} are participating in leadership development. "
        f"Which managerial behavior illustrates the POLC task of 'Leading'?"
    )
    correct = (
        "Guiding, motivating, communicating clearly, and influencing employees to work enthusiastically toward corporate goals."
    )
    distractors = [
        "Auditing double-entry ledger postings to detect minor bookkeeping rounding variances.",
        "Purchasing industrial safety helmets from wholesale suppliers on 60-day open credit accounts.",
        "Locking fire escapes during night shifts to prevent stock shrinkage by logistics staff.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="09_management_task_leading_and_workforce_direction",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Leading involves guiding, activating, inspiring, and directing employees. It relies on effective communication, motivation, "
            "mentorship, and conflict resolution to encourage peak human performance."
        ),
        diagram_svg=svg,
        hints=[
            "Leading is the interpersonal, human dimension of management.",
            "It centers on motivating, communicating, and inspiring teams.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["reducing_leadership_to_accounting_audits", "confusing_authoritarian_restriction_with_leadership"],
        difficulty="easy",
    )


def archetype_10_management_task_controlling_and_benchmarking(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_management_polc_levels_svg("Middle Management", "Controlling", seed=seed)

    question_text = (
        f"{enterprise['name']} is standardizing its quality systems. Which sequence correctly reflects "
        f"the core steps of the management task of 'Controlling'?"
    )
    correct = (
        "Setting performance standards -> Measuring actual performance -> Comparing actual against standards -> Implementing corrective action."
    )
    distractors = [
        "Implementing corrective action -> Setting arbitrary targets -> Measuring randomly -> Cancelling employee contracts.",
        "Measuring performance -> Ignoring variances -> Lowering standards to match output -> Deleting previous benchmarks.",
        "Writing a press release -> Celebrating record revenues -> Firing middle managers -> Drafting new articles of association.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="10_management_task_controlling_and_benchmarking",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The controlling process follows four logical stages: (1) establishing clear benchmarks/standards, (2) measuring real performance, "
            "(3) comparing performance to detect deviations/variances, and (4) taking timely corrective action."
        ),
        diagram_svg=svg,
        hints=[
            "Think of controlling as a continuous feedback loop.",
            "You cannot measure deviations without first establishing a benchmark standard.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["inverted_controlling_sequence", "omitting_corrective_action_from_control_cycle"],
        difficulty="medium",
    )


def archetype_11_organisational_structures_functional_matrix(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_management_polc_levels_svg("Middle Management", "Organising", seed=seed)

    question_text = (
        f"{enterprise['name']} is reorganizing into a matrix organizational structure for specialized client projects. "
        f"What is a defining characteristic of a matrix structure?"
    )
    correct = (
        "Employees report simultaneously to two managers: a functional department head and a dedicated project manager."
    )
    distractors = [
        "Every single employee reports directly and exclusively to the external company auditor.",
        "There are no managers, job titles, or reporting lines whatsoever across the entire firm.",
        "Workers are prohibited from communicating with colleagues outside their assigned 2-meter physical cubicle.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="11_organisational_structures_functional_matrix",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A matrix structure combines functional departmentalization with project teams. Employees have dual reporting lines "
            "(to their functional head and their project team lead), promoting cross-functional collaboration on complex projects."
        ),
        diagram_svg=svg,
        hints=[
            "Matrix structures overlay horizontal project teams onto vertical functional departments.",
            "Notice the dual command structure (two supervisors).",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["ignoring_dual_chain_of_command_in_matrix", "assuming_matrix_means_zero_management"],
        difficulty="hard",
    )


def archetype_12_administration_function_data_and_records(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Administration", seed=seed)

    question_text = (
        f"The administration department at {enterprise['name']} handles daily organizational information flows. "
        f"What is the primary operational role of the Administration Function?"
    )
    correct = (
        "Collecting, processing, storing, retrieving, and safely disseminating accurate business data and official documentation."
    )
    distractors = [
        "Fabricating heavy steel ship hulls in the dry dock using electric arc welding equipment.",
        "Negotiating syndicated multi-billion rand international equity swaps with foreign central banks.",
        "Designing television commercials and executing national billboard advertising campaigns.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="12_administration_function_data_and_records",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Administration Function manages information as an essential enterprise resource: collecting source documents, processing data, "
            "maintaining records/filing systems, and ensuring timely information delivery to all decision-makers."
        ),
        diagram_svg=svg,
        hints=[
            "Administration acts as the central information processing hub of the business.",
            "Focus on records, documentation, data flow, and filing systems.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_administration_with_physical_production", "narrowing_administration_to_trivial_clerical_tasks"],
        difficulty="easy",
    )


def archetype_13_office_automation_and_digital_filing(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Administration", seed=seed)

    question_text = (
        f"{enterprise['name']} is upgrading its administration department from paper filing cabinets to a modern cloud-based "
        f"electronic document management system. What is a key benefit of this office automation?"
    )
    correct = (
        "Faster document retrieval, reduced physical storage costs, automated backup security, and improved collaborative data access."
    )
    distractors = [
        "Elimination of all electricity usage and zero need for computer hardware or internet connectivity.",
        "Complete exemption from all South African corporate tax and labour laws.",
        "Guarantee that no employee ever needs to be trained or read an invoice again.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="13_office_automation_and_digital_filing",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Office automation and digital document management streamline administration by providing instant searchability, "
            "secure encrypted backups, reduced physical footprint, and seamless simultaneous access across branches."
        ),
        diagram_svg=svg,
        hints=[
            "Consider what happens when physical paper files are digitized into the cloud.",
            "Think about speed of access, storage space, and data security.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["unrealistic_technological_expectations", "overlooking_data_redundancy_and_cloud_efficiency"],
        difficulty="easy",
    )


def archetype_14_popia_compliance_in_administration(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Administration", seed=seed)

    question_text = (
        f"The administration officer at {enterprise['name']} is implementing South Africa's Protection of Personal Information Act "
        f"(POPIA). Which administrative practice directly complies with POPIA requirements?"
    )
    correct = (
        "Obtaining clear consent from clients, securing personal data against unauthorized access, and processing data only for defined, lawful business purposes."
    )
    distractors = [
        "Selling client cellphone numbers and identity numbers to third-party telemarketing agencies without consent.",
        "Leaving employee salary files and medical records unencrypted on public internet servers.",
        "Discarding confidential client credit card application forms into open street refuse bins.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="14_popia_compliance_in_administration",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Under POPIA, organizations that collect personal information must act as responsible parties: ensuring informed consent, "
            "limiting processing to lawful business purposes, safeguarding confidentiality, and protecting individuals' constitutional right to privacy."
        ),
        diagram_svg=svg,
        hints=[
            "POPIA protects personal data privacy in South Africa.",
            "Think about consent, purpose specification, and security safeguards.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["assuming_personal_data_can_be_freely_monetized", "disregarding_popia_confidentiality_mandates"],
        difficulty="medium",
    )


def archetype_15_financial_function_capital_requirements(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Financial", seed=seed)

    question_text = (
        f"The financial director at {enterprise['name']} is assessing capital requirements. What is the fundamental "
        f"responsibility of the Financial Function within a business enterprise?"
    )
    correct = (
        "Acquiring necessary capital from optimal sources, allocating funds efficiently across departments, and exercising strict financial control."
    )
    distractors = [
        "Operating the robotic painting arms on the factory assembly line during night shifts.",
        "Printing promotional t-shirts and distributing bumper stickers at local community flea markets.",
        "Conducting disciplinary inquiries and drafting formal written warnings for employee insubordination.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="15_financial_function_capital_requirements",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Financial Function is responsible for procuring funds (equity or debt), managing working capital, allocating funds "
            "prudently to operational and capital projects, and maintaining financial health and liquidity."
        ),
        diagram_svg=svg,
        hints=[
            "Finance deals with money, capital acquisition, and budgetary discipline.",
            "Look for acquiring funds, allocating resources, and managing budgets.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_finance_with_physical_production", "limiting_finance_strictly_to_petty_cash"],
        difficulty="easy",
    )


def archetype_16_fixed_capital_vs_working_capital(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Financial", seed=seed)

    question_text = (
        f"{enterprise['name']} requires R{rng.randint(2, 6) * 100_000} to purchase industrial machinery and R{rng.randint(5, 9) * 10_000} "
        f"to fund raw materials and monthly wages. How should these two capital allocations be classified?"
    )
    correct = (
        "Industrial machinery is funded by fixed capital (non-current assets); raw materials and wages are funded by working capital (operating liquidity)."
    )
    distractors = [
        "Industrial machinery is funded by working capital, while daily wages represent permanent fixed capital assets.",
        "Both expenditures represent fixed capital because all business spending creates permanent shareholder equity.",
        "Both expenditures represent working capital because machinery and wages are fully consumed within 24 hours.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="16_fixed_capital_vs_working_capital",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Fixed capital finances long-term permanent assets (buildings, heavy machinery, vehicles) that generate income over many years. "
            "Working capital finances day-to-day operating expenses (inventory, wages, electricity, trade debtors)."
        ),
        diagram_svg=svg,
        hints=[
            "Fixed capital = durable non-current assets used for years.",
            "Working capital = circulating funds needed for daily operations.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_fixed_and_working_capital_definitions", "misidentifying_operating_expenses_as_fixed_assets"],
        difficulty="medium",
    )


def archetype_17_own_capital_vs_borrowed_capital_sources(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Financial", seed=seed)

    question_text = (
        f"{enterprise['name']} is evaluating whether to issue new equity shares or apply for a commercial bank mortgage loan. "
        f"Which statement correctly compares own capital with borrowed capital?"
    )
    correct = (
        "Own capital is provided by owners/shareholders with no fixed interest burden, whereas borrowed capital must be repaid with interest regardless of profitability."
    )
    distractors = [
        "Borrowed capital never has to be repaid and incurs zero interest charges under South African commercial law.",
        "Own capital represents funds borrowed from micro-lenders that carry mandatory monthly mortgage instalments.",
        "Commercial banks take permanent 100% equity ownership of any business that takes out a short-term bank overdraft.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="17_own_capital_vs_borrowed_capital_sources",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Own capital (equity, retained earnings, owner's contribution) carries no fixed debt repayment obligation; returns depend on profits. "
            "Borrowed capital (bank loans, debentures, overdrafts) creates a legal obligation to pay interest and repay the principal."
        ),
        diagram_svg=svg,
        hints=[
            "Own capital comes from internal sources/owners (equity).",
            "Borrowed capital comes from external creditors and requires interest payments.",
            "Find the option contrasting equity freedom with legal interest and debt repayment obligations.",
        ],
        misconception_tags=["confusing_equity_with_debt_obligations", "believing_borrowed_debt_has_no_interest_burden"],
        difficulty="medium",
    )


def archetype_18_cash_budgeting_and_liquidity_management(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Financial", seed=seed)

    question_text = (
        f"The financial accountant at {enterprise['name']} prepares a 6-month cash budget. "
        f"What is the primary objective of drafting a cash budget?"
    )
    correct = (
        "Anticipating future cash inflows and outflows to identify anticipated cash shortfalls or surpluses in advance."
    )
    distractors = [
        "Calculating the historical market valuation of competing enterprises in the same geographical district.",
        "Guaranteeing that no customer ever defaults on long-term installment purchase agreements.",
        "Replacing the need for annual audited balance sheets and statutory company tax filings.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="18_cash_budgeting_and_liquidity_management",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A cash budget forecasts expected cash receipts and disbursements over upcoming periods. It enables management to arrange overdraft facilities "
            "ahead of deficits or plan short-term investments for temporary cash surpluses."
        ),
        diagram_svg=svg,
        hints=[
            "A cash budget is an essential forecasting tool for liquidity.",
            "It maps out anticipated cash coming in and cash going out over future months.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_cash_budget_with_retrospective_financial_statements", "assuming_budgets_guarantee_zero_customer_defaults"],
        difficulty="medium",
    )


def archetype_19_purchasing_function_role_and_objectives(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Purchasing", seed=seed)

    question_text = (
        f"The procurement manager at {enterprise['name']} is revamping purchasing policies. "
        f"What is the core function of the Purchasing Function?"
    )
    correct = (
        "Procuring raw materials, equipment, and services needed by all departments at optimal terms to ensure continuous operations."
    )
    distractors = [
        "Selling finished products door-to-door to suburban residential consumers.",
        "Managing the firm's pension fund investments on the Johannesburg Stock Exchange (JSE).",
        "Writing official press releases to repair corporate goodwill after environmental pollution scandals.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="19_purchasing_function_role_and_objectives",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Purchasing Function is responsible for procuring the right goods and services from reliable suppliers at competitive terms "
            "so that production and other business departments can operate smoothly without interruption."
        ),
        diagram_svg=svg,
        hints=[
            "Purchasing supplies all departments with required inputs.",
            "It interacts with external suppliers to secure goods and services.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_purchasing_with_outbound_selling", "conflating_procurement_with_public_relations"],
        difficulty="easy",
    )


def archetype_20_purchasing_five_rights_framework(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Purchasing", seed=seed)

    question_text = (
        f"When placing orders for raw materials, the purchasing manager of {enterprise['name']} strictly adheres to the "
        f"'Five Rights of Purchasing'. Which list correctly identifies these five principles?"
    )
    correct = (
        "Right Quality, Right Quantity, Right Time, Right Price, and Right Place."
    )
    distractors = [
        "Right Trademark, Right Nationality, Right Currency, Right Marketing Channel, and Right Slogan.",
        "Right Executive Salary, Right Bonus Tier, Right Vacation Days, Right Company Car, and Right Title.",
        "Right Legal Personality, Right Perpetual Succession, Right Share Capital, Right MOI, and Right CIPC Notice.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="20_purchasing_five_rights_framework",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Five Rights of Purchasing are: (1) Right Quality (suitable grade), (2) Right Quantity (avoids stockouts and overstocking), "
            "(3) Right Time (delivered when needed), (4) Right Price (competitive cost), and (5) Right Place (delivered to designated facility)."
        ),
        diagram_svg=svg,
        hints=[
            "Remember the five core operational criteria every procurement buyer checks.",
            "They all start with 'Right...': Quality, Quantity, Time, Price, Place.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_purchasing_rights_with_consumer_legal_rights", "misattributing_corporate_governance_terms_to_procurement"],
        difficulty="easy",
    )


def archetype_21_procurement_procedure_step_by_step(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Purchasing", seed=seed)

    question_text = (
        f"{enterprise['name']} is training junior buyers on standard operating procedures. "
        f"Which sequence accurately outlines the standard procurement procedure?"
    )
    correct = (
        "Identify need & receive requisition -> Source quotations -> Select supplier & issue purchase order -> Receive & inspect goods -> Authorize invoice payment."
    )
    distractors = [
        "Authorize payment -> Issue purchase order -> Identify need -> Inspect goods 6 months later -> Source quotations.",
        "Select supplier -> Sell finished goods -> Receive requisition -> Discard supplier delivery note -> Pay cash immediately.",
        "Issue invoice to supplier -> Receive requisition -> Order without quotation -> Reject delivery -> Write press release.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="21_procurement_procedure_step_by_step",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The professional procurement procedure follows: (1) requisition/need identification, (2) sourcing supplier quotes, "
            "(3) issuing official purchase order, (4) receiving and quality inspection against delivery note, and (5) invoice matching and payment authorization."
        ),
        diagram_svg=svg,
        hints=[
            "Procurement starts internally with an authorized purchase requisition.",
            "Payment is only authorized after goods are received and inspected against the order.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["inverted_procurement_steps", "authorizing_payment_prior_to_goods_inspection"],
        difficulty="medium",
    )


def archetype_22_purchasing_cash_vs_credit_terms(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Purchasing", seed=seed)

    question_text = (
        f"The purchasing manager at {enterprise['name']} is weighing up cash purchases against 30-day credit purchases. "
        f"What is a primary advantage of purchasing on credit terms?"
    )
    correct = (
        "It preserves immediate cash liquidity and allows the business to convert raw materials into sales revenue before settling supplier invoices."
    )
    distractors = [
        "Suppliers provide 100% debt write-offs if the goods fail to sell within the first 48 hours.",
        "Purchasing on credit completely eliminates all bookkeeping requirements and accounting ledger entries.",
        "Credit purchases entitle the buying company to assume permanent ownership of the supplier's factory premises.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="22_purchasing_cash_vs_credit_terms",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Trade credit enables a business to acquire inventory without immediate cash outlay, allowing it to process, package, "
            "and sell goods to generate the cash required to pay the supplier within the credit window (e.g. 30 or 60 days)."
        ),
        diagram_svg=svg,
        hints=[
            "Trade credit supports working capital management and cash flow timing.",
            "Think about having time to sell goods before having to pay the supplier.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["assuming_credit_purchases_are_free_gifts", "overlooking_working_capital_timing_benefits"],
        difficulty="easy",
    )


def archetype_23_stock_control_and_holding_costs(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Purchasing", seed=seed)

    question_text = (
        f"The warehouse manager at {enterprise['name']} is evaluating stockholding levels. "
        f"Why is excessive inventory storage detrimental to business performance?"
    )
    correct = (
        "It ties up working capital, increases warehousing and insurance costs, and elevates the risk of damage, obsolescence, and theft."
    )
    distractors = [
        "It triggers mandatory immediate shutdown by the South African Revenue Service (SARS).",
        "It forces the company to convert into a state-owned enterprise (SOC Ltd).",
        "It automatically reduces consumer demand for all manufactured goods to zero.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="23_stock_control_and_holding_costs",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Holding excessive stock (overstocking) carries significant holding costs: tied-up cash capital, storage rental, "
            "insurance premiums, spoilage, shrinkage (theft), and technological or fashion obsolescence."
        ),
        diagram_svg=svg,
        hints=[
            "Storing goods in a warehouse costs money and locks up cash.",
            "Think about insurance, deterioration, theft, and tied-up funds.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["assuming_unlimited_stockholding_is_risk_free", "ignoring_carrying_and_holding_costs"],
        difficulty="medium",
    )


def archetype_24_national_credit_act_purpose_and_consumer_rights(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Financial", seed=seed)

    question_text = (
        f"When granting customer store credit accounts, {enterprise['name']} must comply with the National Credit Act (NCA) 34 of 2005. "
        f"What is the overarching purpose of the NCA?"
    )
    correct = (
        "Promoting a fair and transparent credit market, preventing reckless lending, and protecting consumers against over-indebtedness."
    )
    distractors = [
        "Abolishing all interest rates and forcing South African banks to distribute interest-free grants to all citizens.",
        "Prohibiting commercial enterprises from charging any money for products delivered to retail consumers.",
        "Transferring ownership of private commercial banks to municipal local government councils.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="24_national_credit_act_purpose_and_consumer_rights",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The NCA protects consumers by regulating credit bureaus and credit providers, curbing reckless lending, ensuring clear "
            "disclosure of all fees and interest, and providing debt counselling mechanisms to assist over-indebted consumers."
        ),
        diagram_svg=svg,
        hints=[
            "The NCA was passed to protect South African consumers from reckless credit.",
            "Look for preventing reckless lending and over-indebtedness.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["believing_nca_bans_all_credit", "confusing_credit_regulation_with_unconditional_debt_forgiveness"],
        difficulty="easy",
    )


def archetype_25_national_credit_act_credit_provider_obligations(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Financial", seed=seed)

    question_text = (
        f"A sales manager at {enterprise['name']} is assessing a credit application for an instalment purchase agreement. "
        f"Under the National Credit Act (NCA), what mandatory duty must the credit provider fulfill before granting credit?"
    )
    correct = (
        "Conduct a comprehensive credit assessment of the consumer's income, debt obligations, and repayment affordability to avoid reckless lending."
    )
    distractors = [
        "Require the consumer to transfer their primary residential property title deed to the sales manager personally.",
        "Approve the credit facility within 60 seconds without reviewing any income slips, bank statements, or existing debt records.",
        "Confiscate the customer's national identity book and bank debit card until the full contract balance is settled.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="25_national_credit_act_credit_provider_obligations",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The NCA places a strict statutory duty on credit providers to conduct an affordability assessment. Granting credit "
            "without assessing the consumer's financial capacity constitutes reckless lending, which courts can declare void."
        ),
        diagram_svg=svg,
        hints=[
            "Credit providers cannot simply hand out credit without checking financial means.",
            "Think about verifying salary, existing debts, and affordability.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["assuming_affordability_checks_are_optional", "misunderstanding_statutory_reckless_lending_prohibitions"],
        difficulty="medium",
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_eight_business_functions_overview": archetype_01_eight_business_functions_overview,
    "02_leadership_vs_management_concepts": archetype_02_leadership_vs_management_concepts,
    "03_management_levels_and_strategic_roles": archetype_03_management_levels_and_strategic_roles,
    "04_top_management_responsibilities": archetype_04_top_management_responsibilities,
    "05_middle_management_functional_oversight": archetype_05_middle_management_functional_oversight,
    "06_lower_management_operational_supervision": archetype_06_lower_management_operational_supervision,
    "07_management_task_planning_and_goal_setting": archetype_07_management_task_planning_and_goal_setting,
    "08_management_task_organising_and_resource_delegation": archetype_08_management_task_organising_and_resource_delegation,
    "09_management_task_leading_and_workforce_direction": archetype_09_management_task_leading_and_workforce_direction,
    "10_management_task_controlling_and_benchmarking": archetype_10_management_task_controlling_and_benchmarking,
    "11_organisational_structures_functional_matrix": archetype_11_organisational_structures_functional_matrix,
    "12_administration_function_data_and_records": archetype_12_administration_function_data_and_records,
    "13_office_automation_and_digital_filing": archetype_13_office_automation_and_digital_filing,
    "14_popia_compliance_in_administration": archetype_14_popia_compliance_in_administration,
    "15_financial_function_capital_requirements": archetype_15_financial_function_capital_requirements,
    "16_fixed_capital_vs_working_capital": archetype_16_fixed_capital_vs_working_capital,
    "17_own_capital_vs_borrowed_capital_sources": archetype_17_own_capital_vs_borrowed_capital_sources,
    "18_cash_budgeting_and_liquidity_management": archetype_18_cash_budgeting_and_liquidity_management,
    "19_purchasing_function_role_and_objectives": archetype_19_purchasing_function_role_and_objectives,
    "20_purchasing_five_rights_framework": archetype_20_purchasing_five_rights_framework,
    "21_procurement_procedure_step_by_step": archetype_21_procurement_procedure_step_by_step,
    "22_purchasing_cash_vs_credit_terms": archetype_22_purchasing_cash_vs_credit_terms,
    "23_stock_control_and_holding_costs": archetype_23_stock_control_and_holding_costs,
    "24_national_credit_act_purpose_and_consumer_rights": archetype_24_national_credit_act_purpose_and_consumer_rights,
    "25_national_credit_act_credit_provider_obligations": archetype_25_national_credit_act_credit_provider_obligations,
}

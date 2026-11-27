"""Grade 10 Business Studies Term 1 Topic 1: Micro Environment.
Subskills 26–50: Span of Control, The Eight Business Functions, Interdependence, Functional Failure, and Master Case.

Strictly compliant with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_business_studies.term_1.micro_environment_common import (
    make_micro_env_question,
    num_fmt,
    rand_fmt,
)

COMPANIES = [
    "Khumalo Fresh Produce CC",
    "Mokoena CleanTech (Pty) Ltd",
    "Van der Merwe Logistics Ltd",
    "Naidoo & Chetty Distributors",
    "Baloyi Cold-Chain Freight (Pty) Ltd",
    "Hendricks Marine Fabrication CC",
    "Sarah's Artisanal Bakery",
    "Sithole Clothing Manufacturers",
    "Venter Industrial Engineering",
    "Dlamini Solar Energy Systems",
]


# ---------------------------------------------------------------------------
# Subskills 26–35: Organogram Principles & The Eight Business Functions
# ---------------------------------------------------------------------------

def build_26_organogram_span_of_control_and_chain_of_command(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    sub_count = 4 + (seed % 4)
    return make_micro_env_question(
        subskill="26_organogram_span_of_control_and_chain_of_command",
        title="Span of Control and Chain of Command Principles",
        prompt=(
            f"In the organogram of {co}, the Operations Manager directly supervises {sub_count} plant foremen, who each receive orders exclusively from that manager. "
            "Which pair of management principles is demonstrated here?"
        ),
        correct=f"Span of control (the {sub_count} subordinates reporting to one manager) and unity of command (each subordinate reporting to only one superior).",
        distractors=[
            "External regulation and involuntary macroeconomic price capping.",
            "Subcontractor outsourcing and foreign currency hedging reserves.",
            "Informal hallway socializing and voluntary recreational union clubs.",
        ],
        solution_steps=[
            "Define span of control: the number of subordinates reporting directly to a single manager.",
            "Define unity of command: each employee should receive instructions from and report to only one direct supervisor.",
            "Combine these principles to correctly identify the structural mechanisms shown on the organogram.",
        ],
        hints=[
            "How many subordinates report directly to this single manager? That is the span of control.",
            "Reporting to only one manager upholds the principle of unity of command.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Operations Director", [
            "Plant Foreman Alpha", "Plant Foreman Beta", "Plant Foreman Gamma", "Plant Foreman Delta"
        ], [
            "Assembly Shift 1", "Assembly Shift 2", "Assembly Shift 3", "Assembly Shift 4"
        ]),
        misconception_tags=["span_of_control_chain_of_command"],
    )


def build_27_eight_business_functions_overview_and_core_purposes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="27_eight_business_functions_overview_and_core_purposes",
        title="Overview of the Eight Core Business Functions",
        prompt=(
            f"The directors of {co} are reviewing the eight core business functions. "
            "Why must these eight business functions operate in close coordination under standard South African principles?"
        ),
        correct="Each function performs specialized tasks, but all eight must be synchronized to achieve the overall goals and profitability of the business.",
        distractors=[
            "Each function operates as an independent competitor trying to drive the other seven into liquidation.",
            "The eight functions exist solely to satisfy mandatory annual commercial tax filing quotas.",
            "Only the general management function is permitted to employ human workers; the other seven must use machines.",
        ],
        solution_steps=[
            "Review the eight business functions: General Management, Purchasing, Production, Marketing, PR, HR, Admin, Financial.",
            "Recognize their interdependence: a failure in any single function disrupts the entire business system.",
            "Conclude that synchronization and cross-departmental coordination are essential for organizational success.",
        ],
        hints=[
            "Are the eight departments isolated rivals or interdependent partners?",
            "Coordination ensures that all functions pull in the same direction towards company goals.",
            "Specialization paired with coordination creates a functioning internal system.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "General Management", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["eight_business_functions_overview"],
    )


def build_28_general_management_function_coordinating_all_departments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="28_general_management_function_coordinating_all_departments",
        title="General Management Function: Coordinating All Departments",
        prompt=(
            f"At {co}, the General Management team establishes strategic goals, sets departmental budgets, and coordinates the other seven business functions. "
            "What is the PRIMARY purpose of the GENERAL MANAGEMENT function?"
        ),
        correct="To plan, organise, lead, and control all internal resources and coordinate all other seven functions to achieve business goals.",
        distractors=[
            "To physically operate the factory cutting machines and mix dough ingredients on the night shift.",
            "To act exclusively as the receptionist answering public switchboard telephone inquiries.",
            "To write press releases defending external industry competitors against legal prosecution.",
        ],
        solution_steps=[
            "Identify the role of General Management: it is the central coordinating hub of the entire business.",
            "Apply the POLC framework: Planning, Organising, Leading, and Controlling.",
            "General management harmonizes all operational departments towards unified business goals.",
        ],
        hints=[
            "General management sits at the center of the business functions wheel.",
            "It coordinates all other departments using planning, organising, leading, and controlling.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "General Management", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["general_management_role"],
    )


def build_29_purchasing_function_five_rights_and_procurement_process(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="29_purchasing_function_five_rights_and_procurement_process",
        title="Purchasing Function: The Five Rights of Procurement",
        prompt=(
            f"The procurement department of {co} ensures that raw materials are ordered at the right price, right quality, right quantity, right time, and from the right supplier. "
            "Which business function is responsible for these 'Five Rights' of procurement?"
        ),
        correct="The Purchasing function, responsible for acquiring all resources and raw materials needed for business operations.",
        distractors=[
            "The Public Relations function, responsible for press conferences with community leaders.",
            "The Human Resources function, responsible for settling internal employee disciplinary hearings.",
            "The Administration function, responsible for archiving historical correspondence and stationery.",
        ],
        solution_steps=[
            "Recall the Five Rights of purchasing: right price, right quality, right quantity, right time, right place/supplier.",
            "Identify the function responsible for buying materials, supplies, and equipment needed by the business: Purchasing.",
            "Distinguish procurement (Purchasing) from advertising (Marketing) or media relations (PR).",
        ],
        hints=[
            "Buying resources and inventory is the core role of procurement.",
            "The 'Five Rights' govern effective purchasing operations.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Purchasing", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["purchasing_function_five_rights"],
    )


def build_30_production_function_transformation_of_raw_materials_and_quality(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="30_production_function_transformation_of_raw_materials_and_quality",
        title="Production Function: Transforming Raw Materials and Quality Control",
        prompt=(
            f"At {co}'s plant, raw inputs undergo mechanical processing, assembly, and quality testing to create finished commercial goods. "
            "Which business function is responsible for this transformation process?"
        ),
        correct="The Production function, responsible for converting raw materials into finished or semi-finished products that satisfy customer demand.",
        distractors=[
            "The Financial function, responsible for calculating monthly corporate tax payments to SARS.",
            "The Marketing function, responsible for conducting telephone consumer preference surveys.",
            "The Human Resources function, responsible for advertising job vacancies in weekend newspapers.",
        ],
        solution_steps=[
            "Identify the operational task: processing raw materials into finished or semi-finished goods.",
            "Recall the definition of the Production function: transforms inputs into outputs while enforcing quality standards.",
            "Select Production as the department managing manufacturing and assembly.",
        ],
        hints=[
            "Converting raw inputs into finished products is the definition of production.",
            "This department manages the factory floor and manufacturing quality control.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Production", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["production_function_transformation"],
    )


def build_31_marketing_function_market_research_and_the_four_ps(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="31_marketing_function_market_research_and_the_four_ps",
        title="Marketing Function: Market Research and the Four Ps",
        prompt=(
            f"{co} conducts customer surveys to understand buyer needs, determines promotional strategies, and sets retail selling prices. "
            "Which business function is responsible for market research and the Marketing Mix (Product, Price, Place, Promotion)?"
        ),
        correct="The Marketing function, responsible for identifying customer needs and driving sales through the 4 Ps.",
        distractors=[
            "The Administration function, responsible for sorting incoming courier packages and printing memos.",
            "The Purchasing function, responsible for ordering industrial grease for factory conveyor belts.",
            "The Public Relations function, responsible for drafting internal employee safety handbooks.",
        ],
        solution_steps=[
            "Analyze the tasks: market research, customer surveys, promotional campaigns, selling price determination.",
            "Recall the core mandate of the Marketing function: getting the right product to the right customer via the 4 Ps.",
            "Confirm that customer research and promotion belong to the Marketing function.",
        ],
        hints=[
            "Who determines customer needs and manages promotion and advertising?",
            "Market research and the Four Ps (Product, Price, Place, Promotion) are marketing tasks.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Marketing", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["marketing_function_four_ps"],
    )


def build_32_public_relations_function_positive_image_and_stakeholder_engagement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="32_public_relations_function_positive_image_and_stakeholder_engagement",
        title="Public Relations Function: Building a Positive Corporate Image",
        prompt=(
            f"When an accidental effluent leak occurred at {co}'s plant, a dedicated corporate spokesperson briefed community leaders and issued a transparent press statement. "
            "Which business function manages communication with external stakeholders to protect and foster a positive business image?"
        ),
        correct="The Public Relations (PR) function, responsible for creating and sustaining a positive image and managing stakeholder communication.",
        distractors=[
            "The Production function, responsible for testing boiler temperatures and welding metal joints.",
            "The Financial function, responsible for reconciling commercial bank accounts and cash books.",
            "The Purchasing function, responsible for negotiating trade discounts on industrial solvent drums.",
        ],
        solution_steps=[
            "Evaluate the action: briefing the press and community leaders during an incident to safeguard brand reputation.",
            "Recall the role of Public Relations (PR): building and maintaining goodwill and two-way communication with all stakeholders.",
            "Differentiate PR (reputation/goodwill management) from Marketing (promoting and selling goods).",
        ],
        hints=[
            "Who handles press releases, media inquiries, and corporate reputation?",
            "Protecting the public image and communicating with stakeholders is the job of PR.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Public Relations", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["public_relations_stakeholder_image"],
    )


def build_33_human_resources_function_recruitment_training_and_retention(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="33_human_resources_function_recruitment_training_and_retention",
        title="Human Resources Function: Recruitment, Training, and Employee Relations",
        prompt=(
            f"{co} places advertisements for vacant technical posts, shortlists applicants, conducts interviews, and arranges skills development workshops. "
            "Which business function owns this employee lifecycle management?"
        ),
        correct="The Human Resources (HR) function, responsible for workforce planning, recruitment, selection, training, and employee well-being.",
        distractors=[
            "The Purchasing function, responsible for ordering paper reams and toner cartridges.",
            "The Production function, responsible for lubricating conveyor belt pulleys and gears.",
            "The Marketing function, responsible for billboards promoting discounted retail product ranges.",
        ],
        solution_steps=[
            "Identify the activities: recruitment advertising, shortlisting, interviewing, and employee training.",
            "Recall the mandate of Human Resources: acquiring, developing, retaining, and supporting the workforce.",
            "Choose HR as the function dedicated to workforce management.",
        ],
        hints=[
            "Hiring staff, running interviews, and organizing training belongs to which department?",
            "Human Resources manages everything related to employees and labour relations.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Human Resources", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["human_resources_recruitment_training"],
    )


def build_34_administration_function_information_processing_and_documentation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="34_administration_function_information_processing_and_documentation",
        title="Administration Function: Information Management and Record Keeping",
        prompt=(
            f"The central office of {co} collects, processes, files, and securely stores all business correspondence, legal contracts, and electronic records. "
            "Which business function is responsible for managing data, documentation, and office information systems?"
        ),
        correct="The Administration function, responsible for collecting, handling, storing, and distributing information required by the enterprise.",
        distractors=[
            "The Production function, responsible for calibrating automated packaging robots.",
            "The Purchasing function, responsible for vetting timber and steel raw material suppliers.",
            "The Public Relations function, responsible for organizing charity golf days for local schools.",
        ],
        solution_steps=[
            "Review the activities: data processing, document filing, record keeping, office IT handling.",
            "Recall the CAPS definition of Administration: responsible for collecting, processing, and storing all information needed by the business.",
            "Confirm that record keeping and documentation management belong to the Administration function.",
        ],
        hints=[
            "Handling office documents, filing contracts, and storing data is which department's job?",
            "Information handling and clerical systems define the administration function.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Administration", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["administration_function_record_keeping"],
    )


def build_35_financial_function_capital_requirements_and_fund_allocation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="35_financial_function_capital_requirements_and_fund_allocation",
        title="Financial Function: Sourcing Capital and Managing Funds",
        prompt=(
            f"{co} assesses its capital requirements, prepares annual cash budgets, and invests surplus funds in interest-bearing notice deposits. "
            "Which business function oversees the acquisition and efficient utilization of all corporate monetary resources?"
        ),
        correct="The Financial function, responsible for determining financial needs, sourcing capital, budgeting, and safeguarding funds.",
        distractors=[
            "The Public Relations function, responsible for drafting seasonal customer holiday newsletters.",
            "The Production function, responsible for establishing safety guidelines around welding sparks.",
            "The Purchasing function, responsible for inspecting delivery boxes of raw flour and sugar.",
        ],
        solution_steps=[
            "Analyze the tasks: assessing capital needs, drafting cash budgets, investing surplus funds, managing money.",
            "Recall the role of the Financial function: ensures money is available and used productively to maximize profitability.",
            "Select the Financial function as the custodian of business capital and cash flow.",
        ],
        hints=[
            "Who manages budgets, acquires capital, and monitors cash flows?",
            "Money management, budgeting, and financial planning belong to finance.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Financial", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["financial_function_capital_management"],
    )


# ---------------------------------------------------------------------------
# Subskills 36–45: Scenario Identification, Interdependence, Functional Failure
# ---------------------------------------------------------------------------

def build_36_identifying_business_functions_from_authentic_scenarios(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="36_identifying_business_functions_from_authentic_scenarios",
        title="Matching Scenario Actions to Specific Business Functions",
        prompt=(
            f"Read the following scenario at {co}:\n"
            "'The business negotiated a R50 000 credit facility with suppliers to acquire fresh fabric batches, after which creative designers stitched new garments for an upcoming promotional launch.'\n"
            "Which THREE business functions were directly involved in these activities?"
        ),
        correct="Financial (credit facility), Purchasing (acquiring fabric), and Production (stitching garments).",
        distractors=[
            "Public Relations, Human Resources, and Administration exclusively.",
            "General Management, Public Relations, and Secretarial Reception.",
            "Legal Compliance, Internal Auditing, and Corporate Governance.",
        ],
        solution_steps=[
            "Analyze the first action: 'negotiated a credit facility' -> Financial function (sourcing funding).",
            "Analyze the second action: 'acquired fresh fabric batches' -> Purchasing function (procuring materials).",
            "Analyze the third action: 'stitched new garments' -> Production function (manufacturing goods).",
            "Identify the combination: Financial, Purchasing, Production.",
        ],
        hints=[
            "Break down the scenario into its three actions.",
            "Credit facility = Financial; Buying fabric = Purchasing; Stitching garments = Production.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Financial", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["scenario_business_functions_matching"],
    )


def build_37_interdependence_between_purchasing_and_production_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="37_interdependence_between_purchasing_and_production_functions",
        title="Interdependence: Purchasing and Production Functions",
        prompt=(
            f"At {co}, the factory floor ran out of timber, causing machinery to stand idle and delaying delivery deadlines. "
            "What does this operational stoppage reveal about the INTERDEPENDENCE between Purchasing and Production?"
        ),
        correct="Production cannot operate without the Purchasing department procuring the required quality and quantity of raw materials on time.",
        distractors=[
            "Purchasing is legally prohibited from communicating with factory floor supervisors.",
            "Production can always manufacture finished furniture with zero physical raw materials.",
            "Purchasing is responsible only for selling finished goods to supermarket customers.",
        ],
        solution_steps=[
            "Observe the cause of stoppage: factory had no timber -> Purchasing failed to supply raw materials.",
            "Recognize interdependence: Production depends directly on Purchasing to secure quality inputs when needed.",
            "Conclude that smooth manufacturing requires seamless coordination between buyers and plant managers.",
        ],
        hints=[
            "Can factory machines produce items without raw materials?",
            "Production depends entirely on Purchasing to deliver inputs on schedule.",
            "This highlights the critical operational link between the two departments.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Purchasing", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["interdependence_purchasing_production"],
    )


def build_38_interdependence_between_production_and_marketing_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="38_interdependence_between_production_and_marketing_functions",
        title="Interdependence: Production and Marketing Functions",
        prompt=(
            f"The marketing department at {co} launched a major advertising campaign that created massive customer demand, but the factory lacked capacity to fulfill the orders. "
            "How should Production and Marketing interact to prevent this failure?"
        ),
        correct="Marketing must share demand forecasts with Production so the factory can schedule capacity before launching promotional campaigns.",
        distractors=[
            "Marketing should permanently cancel all customer advertising and cease selling goods.",
            "Production should fire all quality inspectors and sell damaged scrap to the public.",
            "Both departments should stop communicating and let general management dissolve.",
        ],
        solution_steps=[
            "Identify the mismatch: Marketing generated high demand, but Production lacked capacity to fulfill orders.",
            "Understand functional cooperation: Marketing provides sales projections; Production verifies manufacturing capacity.",
            "Effective coordination ensures that customer expectations created by marketing are met by production output.",
        ],
        hints=[
            "Why did the business fail to fulfill customer orders?",
            "Marketing and production must synchronize advertising campaigns with factory manufacturing capacity.",
            "Sharing demand forecasts prevents order shortages.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Production", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["interdependence_production_marketing"],
    )


def build_39_interdependence_between_financial_and_purchasing_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="39_interdependence_between_financial_and_purchasing_functions",
        title="Interdependence: Financial and Purchasing Functions",
        prompt=(
            f"The purchasing manager at {co} identified a bulk discount on raw steel, but could not place the order because the finance department reported a temporary cash deficit. "
            "How does this scenario illustrate the relationship between Purchasing and Finance?"
        ),
        correct="Purchasing's ability to procure goods depends on Finance allocating sufficient liquid capital and approving credit terms.",
        distractors=[
            "Purchasing operates without any regard to monetary budgets or available bank funds.",
            "Finance is responsible for driving delivery bakkies to steel foundries.",
            "Bulk buying discounts can always be settled using employee holiday vouchers.",
        ],
        solution_steps=[
            "Identify the constraint: Purchasing wanted to buy, but Finance had no funds available.",
            "Acknowledge the financial control principle: All procurement activities must align with cash flow and budgetary limits.",
            "Conclude that Purchasing requires financial authorization and available working capital before buying.",
        ],
        hints=[
            "Can buyers purchase inventory if the business has no money in the bank?",
            "Purchasing relies on Finance to release funds and negotiate supplier payment terms.",
            "Budgets set by Finance govern the purchasing capacity of procurement.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Financial", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["interdependence_purchasing_finance"],
    )


def build_40_interdependence_between_human_resources_and_all_departments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="40_interdependence_between_human_resources_and_all_departments",
        title="Interdependence: Human Resources Supporting All Seven Functions",
        prompt=(
            f"When {co} expanded, every departmental manager submitted job specifications to Human Resources requesting new personnel. "
            "How does the Human Resources function support all other business functions?"
        ),
        correct="By recruiting, inducting, training, and retaining competent personnel with the specialized skills needed by each department.",
        distractors=[
            "By setting the retail prices for consumer goods in supermarket brochures.",
            "By negotiating bank overdraft interest rates with financial loan officers.",
            "By physically servicing delivery trucks and testing warehouse fire extinguishers.",
        ],
        solution_steps=[
            "Recognize HR's cross-functional support role: Every single department requires competent people to operate.",
            "HR recruits the marketers, factory workers, accountants, buyers, and clerks needed across the business.",
            "Without HR providing trained staff, none of the other seven functions can achieve their targets.",
        ],
        hints=[
            "Every department needs qualified employees to do the work.",
            "Human Resources acts as the central talent provider for all seven other departments.",
            "Recruiting and training suitable personnel is HR's universal contribution.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Human Resources", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["human_resources_cross_functional_support"],
    )


def build_41_interdependence_between_public_relations_and_marketing_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="41_interdependence_between_public_relations_and_marketing_functions",
        title="Interdependence: Public Relations and Marketing Collaboration",
        prompt=(
            f"Before {co} launched its new eco-friendly product range, the Public Relations team secured positive press coverage in regional newspapers. "
            "How does Public Relations reinforce the Marketing function?"
        ),
        correct="PR builds widespread corporate goodwill and positive brand reputation, making customers more receptive to marketing campaigns.",
        distractors=[
            "PR calculates the specific profit mark-up percentage added to factory manufacturing costs.",
            "PR takes over factory assembly lines when machine operators take lunch breaks.",
            "PR replaces the need for any product design or physical manufacturing.",
        ],
        solution_steps=[
            "Analyze the impact: PR established community credibility and positive press before marketing began selling.",
            "Understand the complementary roles: PR creates goodwill and favorable public perception; Marketing leverages that trust to sell products.",
            "A respected corporate brand significantly boosts the effectiveness of commercial advertisements.",
        ],
        hints=[
            "Does a good company reputation help marketing sell products?",
            "PR builds corporate credibility and goodwill that paves the way for marketing campaigns.",
            "Public goodwill makes promotional efforts much more persuasive to buyers.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Public Relations", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["pr_marketing_synergy"],
    )


def build_42_consequences_of_functional_failure_on_overall_business_profitability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="42_consequences_of_functional_failure_on_overall_business_profitability",
        title="Impact of Functional Failure on Overall Business Profitability",
        prompt=(
            f"At {co}, the production department produced excellent products on schedule, but the marketing department failed to conduct market research or advertise the brand. "
            "What was the resulting consequence on the business as a whole?"
        ),
        correct="Finished inventory piled up unsold, cash flow suffered, and overall business profitability was compromised despite production excellence.",
        distractors=[
            "The business automatically doubled its profits because no money was wasted on advertising.",
            "The South African government took over the business and distributed the goods for free.",
            "The company's organogram immediately converted from three levels into thirty levels.",
        ],
        solution_steps=[
            "Observe the imbalance: Production succeeded, but Marketing failed.",
            "Apply systems thinking: A breakdown in one function undermines the profitability of the entire enterprise.",
            "Unsold stock ties up capital and leads to liquidity shortages and financial losses.",
        ],
        hints=[
            "What happens to goods if nobody knows they exist or wants to buy them?",
            "Even if production is perfect, failing to market leads to unsold inventory and financial distress.",
            "Every function must perform for the business to succeed.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Marketing", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["functional_failure_consequences"],
    )


def build_43_aligning_business_functions_with_mission_statement_and_goals(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="43_aligning_business_functions_with_mission_statement_and_goals",
        title="Aligning Departmental Operations with the Business Mission",
        prompt=(
            f"{co}'s mission statement commits to: 'Providing affordable, durable solar kits to rural households.' "
            "Which departmental decision directly aligns with this corporate mission?"
        ),
        correct="Purchasing sourcing durable, weather-resistant solar components at bulk discount rates to keep retail prices affordable.",
        distractors=[
            "Marketing spending 80% of its budget promoting luxury private speedboats in seaside resorts.",
            "Production using delicate decorative glass that breaks easily under outdoor rural conditions.",
            "HR hiring only luxury yacht captains and diamond gem appraisers.",
        ],
        solution_steps=[
            "Review the mission statement: affordable, durable solar kits for rural homes.",
            "Evaluate each option against this mission: Sourcing robust components at bulk discounts directly fulfills durability and affordability.",
            "Eliminate distractors that promote irrelevant luxury products (speedboats/yachts).",
        ],
        hints=[
            "Find the option that matches the words 'affordable', 'durable', and 'solar kits'.",
            "Departmental actions must reinforce the corporate mission statement.",
            "Purchasing durable components at low prices aligns with the mission.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Purchasing", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["departmental_mission_alignment"],
    )


def build_44_adapting_organisational_culture_to_support_business_growth(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="44_adapting_organisational_culture_to_support_business_growth",
        title="Adapting Organisational Culture to Support Enterprise Growth",
        prompt=(
            f"As {co} transitioned from a family workshop into a multi-branch corporate enterprise, employees experienced confusion regarding reporting lines and standards. "
            "How can management adapt the organisational culture to foster productivity and retain employees?"
        ),
        correct="Establish clear core values, formalize communication channels, recognize high performance, and reinforce shared business norms.",
        distractors=[
            "Abolish all workplace rules and encourage employees to arrive at work at whatever hour they please.",
            "Transfer 100% of executive authority to external competitor companies.",
            "Terminate all employee contracts and replace all human workers with paper manuals.",
        ],
        solution_steps=[
            "Identify the organizational challenge: growing pains causing role confusion and standard dilution.",
            "Apply cultural leadership principles: clear values, consistent communication, positive reinforcement of norms.",
            "A proactive, shared culture clarifies expectations, builds morale, and supports sustainable growth.",
        ],
        hints=[
            "How does management build confidence and clarity during business expansion?",
            "Clear values, strong communication, and recognizing good performance strengthen culture.",
            "Eliminate extreme distractors like abandoning all rules.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Executive Leadership", [
            "Culture & Induction", "Communication Desk", "Talent Management", "Operations"
        ], [
            "Culture Champions", "Liaison Officers", "Mentorship Leads", "Supervisors"
        ]),
        misconception_tags=["adapting_organisational_culture"],
    )


def build_45_evaluating_resource_constraints_in_small_vs_large_enterprises(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="45_evaluating_resource_constraints_in_small_vs_large_enterprises",
        title="Resource Constraints in Small vs Large Enterprises",
        prompt=(
            f"Unlike large public companies with abundant capital, small sole traders and CCs like {co} often face resource constraints. "
            "How do small businesses typically manage the eight business functions when human and financial resources are limited?"
        ),
        correct="By combining multiple functions under the owner or a few multi-skilled staff members who perform several roles.",
        distractors=[
            "By shutting down seven of the functions permanently and never selling any products.",
            "By taking out compulsory billion-Rand overseas loans with zero repayment terms.",
            "By ordering local police to perform daily book-keeping and administrative tasks.",
        ],
        solution_steps=[
            "Recall the textbook principle on business size: Large enterprises establish separate departments for all 8 functions.",
            "In small businesses, several functions are combined under the owner or small staff (e.g. the owner handles management, marketing, and finance).",
            "Multi-tasking and flexible job roles allow small firms to operate all essential functions within resource limits.",
        ],
        hints=[
            "How does an entrepreneur running a small shop handle all 8 functions?",
            "In small businesses, functions are combined; one person often manages finance, purchasing, and marketing.",
            "Large firms have dedicated departments, while small firms combine roles.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Owner + 3 multi-skilled workers", "Small rented workshop & 1 utility bakkie", "Personal savings & small bank loan", "Smartphone bookkeeping & messaging app"),
        misconception_tags=["resource_constraints_small_enterprises"],
    )


# ---------------------------------------------------------------------------
# Subskills 46–50: Organogram Restructuring, Leadership Styles, Master Case
# ---------------------------------------------------------------------------

def build_46_organogram_restructuring_to_eliminate_bottlenecks_and_delays(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="46_organogram_restructuring_to_eliminate_bottlenecks_and_delays",
        title="Organogram Restructuring to Eliminate Operational Bottlenecks",
        prompt=(
            f"At {co}, every minor purchasing decision required written sign-off from the busy CEO, causing weeks of factory delay. "
            "How should the organogram and delegation structure be adjusted to solve this bottleneck?"
        ),
        correct="Delegate routine purchasing authority to the Middle-Level Purchasing Manager within predefined budget thresholds.",
        distractors=[
            "Transfer all procurement responsibilities to external retail supermarket shoppers.",
            "Eliminate the purchasing department entirely and stop acquiring all raw materials.",
            "Require all shop floor machine operators to attend daily four-hour executive board meetings.",
        ],
        solution_steps=[
            "Identify the bottleneck: Top management over-centralization causing operational delays.",
            "Apply delegation principles: Middle managers should be empowered with authority over departmental operational decisions.",
            "Delegating routine purchasing within budget thresholds removes CEO delays and speeds up workflow.",
        ],
        hints=[
            "Why is the CEO creating a delay for routine supply purchases?",
            "Routine decisions should be delegated to the middle-level purchasing manager.",
            "Delegation improves efficiency and eliminates managerial bottlenecks.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Chief Executive Officer", [
            "Purchasing Manager (Delegated)", "Production Manager", "Financial Manager", "HR Manager"
        ], [
            "Senior Buyers", "Floor Foremen", "Ledger Clerks", "Recruiters"
        ]),
        misconception_tags=["delegation_organogram_restructuring"],
    )


def build_47_leadership_styles_and_their_impact_on_employee_morale(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="47_leadership_styles_and_their_impact_on_employee_morale",
        title="Leadership Styles and Their Impact on Employee Motivation",
        prompt=(
            f"The new general manager at {co} consults employees before finalizing shift rosters, listens to worker suggestions, and shares business updates openly. "
            "Which leadership approach is demonstrated, and what is its expected effect on the workforce?"
        ),
        correct="Democratic / Participative leadership, which boosts employee morale, engagement, and commitment to business objectives.",
        distractors=[
            "Autocratic dictatorship, which creates widespread fear, high staff turnover, and silent rebellion.",
            "Laissez-faire negligence, which causes complete absence of guidance and total organizational breakdown.",
            "Involuntary servitude, which breaches fundamental South African labor relations legislation.",
        ],
        solution_steps=[
            "Examine manager behavior: consulting employees, listening to ideas, transparent communication.",
            "Identify the leadership style: Democratic/Participative leadership invites staff participation in decision-making.",
            "Recognize the organizational impact: Increases employee morale, job satisfaction, and dedication to company goals.",
        ],
        hints=[
            "What style involves asking employees for their input and listening to suggestions?",
            "Participative or democratic leadership involves team members in decisions.",
            "This approach enhances employee morale and motivation.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Participative General Manager", [
            "Employee Consultation", "Open Communication", "Continuous Feedback", "Shared Goals"
        ], [
            "Shift Representatives", "Safety Delegates", "Quality Circles", "Team Facilitators"
        ]),
        misconception_tags=["leadership_styles_morale"],
    )


def build_48_quality_control_coordination_between_purchasing_and_production(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="48_quality_control_coordination_between_purchasing_and_production",
        title="Quality Control Coordination: Purchasing and Production",
        prompt=(
            f"Customers complained that {co}'s products broke easily. An internal investigation revealed that the purchasing department bought sub-standard, cheap plastic without consulting production engineers. "
            "How can management rectify this micro-environmental quality issue?"
        ),
        correct="Establish clear technical material specifications agreed upon jointly by Production and Purchasing before orders are placed.",
        distractors=[
            "Raise retail prices by 500% to discourage dissatisfied customers from ordering items.",
            "Blame external competitors in newspaper advertisements and deny all product defects.",
            "Eliminate quality control checks so defective units can be shipped out faster.",
        ],
        solution_steps=[
            "Identify the root cause: Purchasing bought poor materials without production's technical input.",
            "Apply inter-functional coordination: Production must specify exact quality grades, and Purchasing must enforce them.",
            "Joint technical specifications ensure that procurement buys materials fit for production standards.",
        ],
        hints=[
            "How can purchasing know what quality of raw materials production requires?",
            "Both departments must agree on technical material specifications before buying.",
            "Joint planning prevents purchasing from buying inadequate raw materials.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Production", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["quality_control_purchasing_production"],
    )


def build_49_ethical_administration_and_safeguarding_business_information(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="49_ethical_administration_and_safeguarding_business_information",
        title="Ethical Administration: Information Security and Confidentiality",
        prompt=(
            f"An administration clerk at {co} was approached by a competitor offering cash for client contact lists and trade pricing secrets. "
            "Why must the Administration function enforce strict confidentiality and information security policies?"
        ),
        correct="To protect confidential customer data, safeguard proprietary commercial information, and uphold ethical business standards.",
        distractors=[
            "Because sharing company data with competitors is required by the South African Reserve Bank.",
            "To prevent the marketing department from advertising goods to new potential buyers.",
            "Because selling trade secrets is standard commercial practice taught in Business Studies.",
        ],
        solution_steps=[
            "Analyze the situation: Competitor attempting to obtain proprietary customer data from administration.",
            "Recall the ethical responsibilities of the Administration function: Safeguarding records, privacy, and commercial secrets.",
            "Protecting data is essential for business reputation, competitive advantage, and legal compliance (e.g. POPIA).",
        ],
        hints=[
            "Why must client lists and trade secrets be kept strictly confidential?",
            "Safeguarding information protects customer trust, competitive edge, and ethical integrity.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "Administration", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["ethical_administration_confidentiality"],
    )


def build_50_master_comprehensive_micro_environment_audit_and_strategic_alignment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="50_master_comprehensive_micro_environment_audit_and_strategic_alignment",
        title="Comprehensive Micro Environment Strategic Audit and Systemic Integration",
        prompt=(
            f"In an annual review, the board of {co} evaluated its vision/mission, organogram, organisational culture, 4 resource types, and all 8 business functions. "
            "Which synthesis accurately captures the fundamental CAPS principle governing the MICRO ENVIRONMENT as a unified operating system?"
        ),
        correct="The micro environment is the internal operating system over which the business has full control, where resources and functions must align with the vision, mission, and culture to achieve sustainable success.",
        distractors=[
            "The micro environment consists entirely of external government departments over which the business has zero control or influence.",
            "The micro environment exists solely during the first three weeks of registering a new company and dissolves once production begins.",
            "The eight business functions operate in complete isolation with zero connection to the company's organogram or long-term goals.",
        ],
        solution_steps=[
            "Review the complete micro environment framework in Grade 10 CAPS:",
            "1. Internal operating system over which management exercises full control.",
            "2. Anchored by the vision, mission, goals, and objectives.",
            "3. Enriched by a shared organisational culture (norms, values, beliefs).",
            "4. Powered by four resource types: Human, Physical, Financial, Technological.",
            "5. Structured by an organogram delineating top, middle, and lower management authority.",
            "6. Executed through the eight coordinated business functions led by General Management.",
            "Confirm that systemic alignment of all internal components drives business success.",
        ],
        hints=[
            "This master question brings together all components of the micro environment.",
            "Remember: internal operating system + full control + alignment of resources and functions with vision and mission.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Board of Directors & CEO", [
            "General Management", "Operations & Purchasing", "Finance & Admin", "Marketing & PR"
        ], [
            "Executive Coordinators", "Plant Foremen", "Senior Accountants", "Brand Managers"
        ]),
        misconception_tags=["master_micro_environment_synthesis"],
    )


# ---------------------------------------------------------------------------
# Master Builders Map for Subskills 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_organogram_span_of_control_and_chain_of_command": build_26_organogram_span_of_control_and_chain_of_command,
    "27_eight_business_functions_overview_and_core_purposes": build_27_eight_business_functions_overview_and_core_purposes,
    "28_general_management_function_coordinating_all_departments": build_28_general_management_function_coordinating_all_departments,
    "29_purchasing_function_five_rights_and_procurement_process": build_29_purchasing_function_five_rights_and_procurement_process,
    "30_production_function_transformation_of_raw_materials_and_quality": build_30_production_function_transformation_of_raw_materials_and_quality,
    "31_marketing_function_market_research_and_the_four_ps": build_31_marketing_function_market_research_and_the_four_ps,
    "32_public_relations_function_positive_image_and_stakeholder_engagement": build_32_public_relations_function_positive_image_and_stakeholder_engagement,
    "33_human_resources_function_recruitment_training_and_retention": build_33_human_resources_function_recruitment_training_and_retention,
    "34_administration_function_information_processing_and_documentation": build_34_administration_function_information_processing_and_documentation,
    "35_financial_function_capital_requirements_and_fund_allocation": build_35_financial_function_capital_requirements_and_fund_allocation,
    "36_identifying_business_functions_from_authentic_scenarios": build_36_identifying_business_functions_from_authentic_scenarios,
    "37_interdependence_between_purchasing_and_production_functions": build_37_interdependence_between_purchasing_and_production_functions,
    "38_interdependence_between_production_and_marketing_functions": build_38_interdependence_between_production_and_marketing_functions,
    "39_interdependence_between_financial_and_purchasing_functions": build_39_interdependence_between_financial_and_purchasing_functions,
    "40_interdependence_between_human_resources_and_all_departments": build_40_interdependence_between_human_resources_and_all_departments,
    "41_interdependence_between_public_relations_and_marketing_functions": build_41_interdependence_between_public_relations_and_marketing_functions,
    "42_consequences_of_functional_failure_on_overall_business_profitability": build_42_consequences_of_functional_failure_on_overall_business_profitability,
    "43_aligning_business_functions_with_mission_statement_and_goals": build_43_aligning_business_functions_with_mission_statement_and_goals,
    "44_adapting_organisational_culture_to_support_business_growth": build_44_adapting_organisational_culture_to_support_business_growth,
    "45_evaluating_resource_constraints_in_small_vs_large_enterprises": build_45_evaluating_resource_constraints_in_small_vs_large_enterprises,
    "46_organogram_restructuring_to_eliminate_bottlenecks_and_delays": build_46_organogram_restructuring_to_eliminate_bottlenecks_and_delays,
    "47_leadership_styles_and_their_impact_on_employee_morale": build_47_leadership_styles_and_their_impact_on_employee_morale,
    "48_quality_control_coordination_between_purchasing_and_production": build_48_quality_control_coordination_between_purchasing_and_production,
    "49_ethical_administration_and_safeguarding_business_information": build_49_ethical_administration_and_safeguarding_business_information,
    "50_master_comprehensive_micro_environment_audit_and_strategic_alignment": build_50_master_comprehensive_micro_environment_audit_and_strategic_alignment,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

"""Grade 10 Business Studies Term 1 Topic 1: Micro Environment.
Subskills 01–25: Definitions, Vision, Mission, Goals, Objectives, Culture, Resources, Management vs Leadership, and Organogram Structure.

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
# Subskills 01–10: Definitions, Vision, Mission, Goals, Objectives, Culture
# ---------------------------------------------------------------------------

def build_01_micro_environment_definition_and_internal_operating_system(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="01_micro_environment_definition_and_internal_operating_system",
        title="Micro Environment Definition and Operating System",
        prompt=(
            f"{co} is reviewing its business structure during a strategic planning session. "
            "Which statement BEST describes the micro environment of a business under standard South African principles standards?"
        ),
        correct="The internal operating system comprising all internal affairs over which the business exercises full and complete control.",
        distractors=[
            "The external operating arena consisting of competitors and consumers over which the business has limited influence.",
            "The broad external environment including political and legal forces over which the business has zero control.",
            "The international trade network governing import tariffs and global exchange rates.",
        ],
        solution_steps=[
            "Identify the definition of the micro environment: it includes everything inside the enterprise.",
            "Recognize that the micro environment is also known as the business's internal operating system.",
            "Confirm the core characteristic: management and owners exercise full/complete control over all internal affairs.",
        ],
        hints=[
            "Focus on whether the micro environment refers to internal affairs or external markets.",
            "Recall that the micro environment is also referred to as the internal operating system.",
            "The key CAPS principle is that a business has full and complete control over its micro environment.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "General Management", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["micro_environment_internal_definition"],
    )


def build_02_micro_environment_full_control_concept_and_scope(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="02_micro_environment_full_control_concept_and_scope",
        title="Degree of Control Over the Micro Environment",
        prompt=(
            f"The management board of {co} is analyzing the scope of executive authority. "
            "What extent of control does a business possess over its micro environment components compared to external environments?"
        ),
        correct="Full and complete control over internal operations, resources, and departmental structures.",
        distractors=[
            "Only partial influence, as internal workers are governed strictly by external labor unions.",
            "Zero control, because general economic inflation dictates all internal budgetary allocations.",
            "Limited control, identical to the degree of influence exercised over industry competitors.",
        ],
        solution_steps=[
            "Distinguish between the three business environments: micro (internal), market (immediate external), and macro (broad external).",
            "Contrast the degrees of control: Micro = full control; Market = influence/limited control; Macro = no control.",
            "Select the option confirming complete managerial authority over internal resources and structures.",
        ],
        hints=[
            "Review the control continuum across the three concentric business environments.",
            "Internal affairs are directed and decided directly by business owners and directors.",
            "The micro environment is the ONLY environment over which the business exercises complete control.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Board of Directors & CEO", [
            "Operations Dept", "Procurement Dept", "Accounting Dept", "Human Capital"
        ], [
            "Floor Supervisors", "Buyers", "Bookkeepers", "Trainers"
        ]),
        misconception_tags=["extent_of_control_micro_environment"],
    )


def build_03_vision_statement_long_term_dream_and_future_direction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    target_year = 2030 + (seed % 5)
    return make_micro_env_question(
        subskill="03_vision_statement_long_term_dream_and_future_direction",
        title="Formulating and Evaluating a Business Vision Statement",
        prompt=(
            f"{co} formulated the following statement: 'To become the leading Southern African provider of sustainable commercial solutions by {target_year}.' "
            "Which component of the micro environment is exemplified by this statement?"
        ),
        correct="Vision statement, as it describes the long-term dream and future aspiration of the business.",
        distractors=[
            "Mission statement, as it outlines the daily administrative routine and immediate task roster.",
            "Business objective, as it specifies a temporary one-week sales discount percentage.",
            "Organisational culture, as it dictates the required workplace protective clothing.",
        ],
        solution_steps=[
            "Analyze the statement: 'To become the leading Southern African provider... by 2030'.",
            "Identify that this describes where the business sees itself in the distant future — its long-term dream.",
            "Conclude that a vision statement encapsulates long-term future direction, distinct from the immediate mission.",
        ],
        hints=[
            "Examine whether the statement represents an ultimate future dream or immediate daily activities.",
            "Vision statements focus on long-term horizon aspirations (e.g. by 2030).",
            "The dream of where the enterprise wants to be in the future defines its vision.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Strategic Visionary (CEO)", [
            "Regional Growth", "Product Innovation", "Brand Strategy", "Talent Development"
        ], [
            "Market Analysts", "Design Engineers", "Campaign Officers", "HR Specialists"
        ]),
        misconception_tags=["vision_vs_mission_definition"],
    )


def build_04_mission_statement_purpose_product_and_existence_rationale(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="04_mission_statement_purpose_product_and_existence_rationale",
        title="Purpose and Role of a Business Mission Statement",
        prompt=(
            f"{co} published this statement on its corporate website: 'We manufacture and deliver top-grade commercial goods to local retailers, committed to fair prices, ethical sourcing, and customer satisfaction.' "
            "Why is this classified as a MISSION STATEMENT?"
        ),
        correct="It describes what the business produces, why it exists, and its core operational values in the present.",
        distractors=[
            "It outlines the retirement age and pension fund options for senior factory executives.",
            "It establishes the legal interest rate charged by commercial banks on bank overdrafts.",
            "It specifies an isolated quarterly numerical sales quota for the regional sales team.",
        ],
        solution_steps=[
            "Analyze the contents of the statement: products manufactured, target retail customers, and operating values.",
            "Recall the CAPS definition of a mission statement: explains what the enterprise provides or produces and why it exists.",
            "Confirm that the mission statement defines present business identity and service delivery to customers.",
        ],
        hints=[
            "Look for what the business actually does today and why it exists.",
            "A mission statement addresses current products, services, and values.",
            "Distinguish between the future dream (vision) and current purpose (mission).",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "General Management", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["mission_statement_characteristics"],
    )


def build_05_evaluating_and_differentiating_vision_vs_mission_statements(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="05_evaluating_and_differentiating_vision_vs_mission_statements",
        title="Differentiating Vision Statements from Mission Statements",
        prompt=(
            f"During an executive workshop at {co}, directors debated the difference between their vision and mission statements. "
            "Which summary accurately contrasts a vision statement with a mission statement?"
        ),
        correct="A vision outlines the long-term dream of future achievement, whereas a mission explains what the business currently produces and why it exists.",
        distractors=[
            "A vision outlines the immediate monthly production targets, whereas a mission outlines fifty-year economic forecasts.",
            "A vision describes the legal form of ownership, whereas a mission specifies the annual financial audit fees.",
            "A vision applies strictly to factory workers, whereas a mission applies exclusively to external consumers.",
        ],
        solution_steps=[
            "Compare the temporal horizon of each concept: Vision = future dream/aspiration; Mission = current operational purpose.",
            "Evaluate the scope: Vision answers 'Where do we want to be?'; Mission answers 'Who are we, what do we produce, and why do we exist?'.",
            "Choose the option accurately reflecting this foundational CAPS distinction.",
        ],
        hints=[
            "Think about the timeline: Which one looks into the future dream?",
            "Vision = dream for the future; Mission = reason for existence today.",
            "Eliminate distractors that reverse the timeframes or assign arbitrary administrative rules.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "General Management", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["differentiating_vision_and_mission"],
    )


def build_06_business_goals_long_term_milestones_and_guidelines(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    branches = 3 + (seed % 4)
    years = 3 + (seed % 3)
    return make_micro_env_question(
        subskill="06_business_goals_long_term_milestones_and_guidelines",
        title="Role and Characteristics of Business Goals",
        prompt=(
            f"{co} sets the following target: 'To establish {branches} new regional distribution hubs across South Africa within the next {years} years.' "
            "How does CAPS classify this strategic target?"
        ),
        correct="As a long-term goal that serves as a broad guideline for what the enterprise plans to accomplish.",
        distractors=[
            "As an immediate daily dress-code requirement under corporate culture.",
            "As an involuntary macro-economic constraint imposed by the central bank.",
            "As a routine administrative filing procedure within the secretarial office.",
        ],
        solution_steps=[
            "Examine the nature of the statement: opening branches over several years.",
            "Recognize that goals represent the broad, long-term plans of what the business wants to accomplish.",
            "Distinguish broad goals from the detailed short-term operational steps (objectives) used to achieve them.",
        ],
        hints=[
            "Goals provide the overarching long-term milestones (e.g. over 3–5 years).",
            "Contrast broad milestones with tactical day-to-day steps.",
            "Goals guide the direction of the business toward realizing its vision.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Executive Directorate", [
            "Expansion Division", "Logistics Fleet", "Treasury", "Human Capital"
        ], [
            "Site Surveyors", "Route Controllers", "Credit Officers", "Recruiters"
        ]),
        misconception_tags=["goals_definition_and_role"],
    )


def build_07_business_objectives_short_term_smart_steps(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    pct = 10 + (seed % 15)
    return make_micro_env_question(
        subskill="07_business_objectives_short_term_smart_steps",
        title="Formulating Measurable Business Objectives",
        prompt=(
            f"To achieve its long-term expansion goals, {co} decides to: 'Increase online sales inquiries by {pct}% over the next six months through targeted social media advertising.' "
            "Why is this target classified as an OBJECTIVE rather than a general goal?"
        ),
        correct="It describes specific, measurable, short-term actionable steps detailing exactly how the goal will be achieved.",
        distractors=[
            "It expresses an undefined fifty-year dream with no deadlines or numerical metrics.",
            "It deals exclusively with purchasing heavy manufacturing machinery from foreign suppliers.",
            "It is an unchangeable regulation mandated by the South African Revenue Service (SARS).",
        ],
        solution_steps=[
            "Recall the relationship between goals and objectives: Objectives explain HOW goals will be reached.",
            "Note the specific characteristics: short-term timeframe (six months) and measurable target (percentage increase).",
            "Conclude that specific, short-term tactical steps are designated as objectives.",
        ],
        hints=[
            "Objectives provide the concrete 'how-to' steps to fulfill broader goals.",
            "Notice the short-term timeframe (6 months) and quantitative percentage.",
            "Objectives translate high-level ambitions into tangible measurable tasks.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "General Management", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["objectives_characteristics_smart"],
    )


def build_08_differentiating_goals_vs_objectives_from_scenarios(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="08_differentiating_goals_vs_objectives_from_scenarios",
        title="Distinguishing Goals from Objectives in Business Scenarios",
        prompt=(
            f"Review the two statements drafted by {co}'s management:\n"
            "Statement A: 'To expand our retail presence into neighboring provinces over the next four years.'\n"
            "Statement B: 'Train 25 sales representatives in digital customer service by 30 June.'\n"
            "Which classification correctly categorizes Statement A and Statement B?"
        ),
        correct="Statement A is a long-term goal; Statement B is a specific short-term objective.",
        distractors=[
            "Statement A is a short-term objective; Statement B is an overarching corporate vision.",
            "Both Statement A and Statement B are ethical standards of organizational culture.",
            "Statement A is a financial resource; Statement B is a technological resource.",
        ],
        solution_steps=[
            "Analyze Statement A: multi-year timeline (4 years) stating a broad plan -> Goal.",
            "Analyze Statement B: precise headcount (25 staff), exact deadline (30 June), specific action (train) -> Objective.",
            "Conclude that Statement A provides the destination (goal), and Statement B provides the measurable step (objective).",
        ],
        hints=[
            "Identify which statement is the broad multi-year plan and which is the immediate tactical step.",
            "Statement A spans 4 years (long-term plan = goal).",
            "Statement B has a specific deadline and staff target (short-term step = objective).",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "General Manager", [
            "Training Division", "Retail Operations", "E-Commerce", "Finance"
        ], [
            "Lead Facilitators", "Store Managers", "Web Coordinators", "Cashiers"
        ]),
        misconception_tags=["contrasting_goals_and_objectives"],
    )


def build_09_organisational_culture_meaning_and_shared_norms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="09_organisational_culture_meaning_and_shared_norms",
        title="Meaning and Scope of Organisational Culture",
        prompt=(
            f"New employees joining {co} attend an induction session explaining 'how we do things around here,' including the dress code, values, and shared beliefs. "
            "Which component of the micro environment does this describe?"
        ),
        correct="Organisational culture, reflecting the shared norms, values, beliefs, and expectations within the business.",
        distractors=[
            "Technological resources, representing computerized accounting software packages.",
            "Physical resources, encompassing factory premises and heavy industrial delivery vehicles.",
            "Macro-economic indicators, reflecting national consumer price index fluctuations.",
        ],
        solution_steps=[
            "Recall the definition of organisational culture in CAPS: refers to the way the business goes about doing business.",
            "Recognize key elements: shared values, norms, beliefs, administration policies, communication patterns, and dress codes.",
            "Select organisational culture as the component defining internal behavioral identity.",
        ],
        hints=[
            "Look for the phrase describing 'the way we do things around here'.",
            "Values, norms, beliefs, and dress codes constitute the social fabric of the firm.",
            "This internal shared identity is called organisational culture.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "General Management", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["organisational_culture_definition"],
    )


def build_10_organisational_culture_purpose_identity_and_ambassadorship(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="10_organisational_culture_purpose_identity_and_ambassadorship",
        title="Strategic Purpose of a Positive Organisational Culture",
        prompt=(
            f"{co} invests in team-building, transparent communication, and integrity recognition. "
            "According to the curriculum, what is a primary BENEFIT or purpose of fostering a strong organisational culture?"
        ),
        correct="It defines the internal and external identity of the business and turns employees into proud ambassadors.",
        distractors=[
            "It eliminates the legal obligation to register for Value Added Tax with SARS.",
            "It guarantees that the prime lending interest rate will remain fixed forever.",
            "It converts all physical machinery into liquid bank deposits overnight.",
        ],
        solution_steps=[
            "Review the curriculum purposes of organisational culture: defines identity and core values, retains staff, improves teamwork.",
            "Identify the key textbook benefit: a strong culture has the power to turn employees into passionate brand ambassadors.",
            "Eliminate nonsensical distractors relating to tax exemption or bank interest rates.",
        ],
        hints=[
            "How does shared culture affect employee attitude and brand reputation?",
            "Employees who embrace corporate values actively promote and protect the business.",
            "A strong culture builds internal cohesion and transforms staff into ambassadors.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "General Management", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["purpose_of_organisational_culture"],
    )


# ---------------------------------------------------------------------------
# Subskills 11–20: Culture Elements, Resources (4 Types), Management vs Leadership
# ---------------------------------------------------------------------------

def build_11_organisational_culture_core_elements_values_beliefs_standards(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="11_organisational_culture_core_elements_values_beliefs_standards",
        title="Core Elements of Organisational Culture: Values, Beliefs, Standards",
        prompt=(
            f"At {co}, employees abide by strict punctuality rules, follow safety expectations, and uphold mutual respect. "
            "Which cultural element specifically represents the enforced rules and expectations governing employee behavior?"
        ),
        correct="Norms, which are the accepted rules and behavioral expectations enforced by the organization.",
        distractors=[
            "Capital reserves, which represent retained earnings deposited in a fixed savings account.",
            "Organogram, which specifies the line of authority between top and lower management.",
            "Vision statement, which encapsulates the long-term fifty-year expansion dream.",
        ],
        solution_steps=[
            "Recall the definitions of cultural elements: Values = morals shared by employees; Beliefs = what the business feels is true.",
            "Norms = rules or expectations enforced by the business; Standards = benchmarks used as models.",
            "Identify that enforced behavioral expectations and rules are defined as organizational norms.",
        ],
        hints=[
            "Differentiate between values (morals), beliefs (convictions), and norms (enforced behavioral rules).",
            "Rules and expectations enforced in the workplace are known as norms.",
            "Standards act as models, while norms regulate everyday conduct.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "General Management", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["elements_of_organisational_culture"],
    )


def build_12_human_resources_workforce_skills_and_competencies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    staff_count = 15 + (seed % 35)
    return make_micro_env_question(
        subskill="12_human_resources_workforce_skills_and_competencies",
        title="Human Resources as an Organisational Resource",
        prompt=(
            f"{co} employs {staff_count} skilled artisans, qualified managers, and dedicated service staff. "
            "How does CAPS define the HUMAN RESOURCES component of organisational resources?"
        ),
        correct="The people who make up the workforce, contributing diverse skills, labour, and expertise to produce goods or services.",
        distractors=[
            "The physical fleet of transport delivery bakkies and factory buildings owned by the business.",
            "The monetary capital borrowed from financial institutions repayable with monthly interest.",
            "The computer hardware and proprietary software licences used in the administrative office.",
        ],
        solution_steps=[
            "Identify the four main categories of organizational resources: Human, Physical, Financial, Technological.",
            "Define Human Resources: the workforce consisting of employees, managers, and specialized personnel.",
            "Confirm that human capital provides the labor, intellect, and skills necessary for operations.",
        ],
        hints=[
            "Human resources refers specifically to the people employed by the business.",
            "It includes all personnel from top management to shop floor workers.",
            "Physical assets are machinery and buildings; human assets are the workforce.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, f"{staff_count} skilled employees & supervisors", "Factory premises & plant machinery", "Commercial overdraft & equity capital", "Enterprise resource planning (ERP) software"),
        misconception_tags=["human_resources_definition"],
    )


def build_13_physical_resources_tangible_operating_assets(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="13_physical_resources_tangible_operating_assets",
        title="Physical Resources: Tangible Operating Assets",
        prompt=(
            f"The asset register of {co} lists factory premises, packaging machinery, raw material inventories, and delivery trucks. "
            "Which category of organisational resources do these tangible assets represent?"
        ),
        correct="Physical resources, which include all tangible items utilized in the operations and manufacturing of the business.",
        distractors=[
            "Financial resources, representing liquid capital reserves and long-term bank debentures.",
            "Technological resources, representing intangible software copyright and patent documentation.",
            "Human resources, representing employee motivation and workplace trade union membership.",
        ],
        solution_steps=[
            "Evaluate the listed items: premises, packaging machines, raw materials, delivery trucks.",
            "Recognize that these are tangible, physical operating assets used in business production.",
            "Classify them under Physical Resources under standard South African principles micro-environment standards.",
        ],
        hints=[
            "Are these assets tangible physical objects you can touch and see?",
            "Buildings, equipment, machinery, and vehicles are physical resources.",
            "Do not confuse physical equipment with financial loans or technological software.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Qualified artisans & plant engineers", "Factory premises, packaging plant & delivery trucks", "Bank facilities & credit accounts", "Automated manufacturing control systems"),
        misconception_tags=["physical_resources_classification"],
    )


def build_14_financial_resources_equity_capital_and_credit_facilities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    loan_val = 150_000 + (seed % 10) * 50_000
    return make_micro_env_question(
        subskill="14_financial_resources_equity_capital_and_credit_facilities",
        title="Financial Resources: Capital, Loans, and Credit Facilities",
        prompt=(
            f"{co} financed its operations using R{num_fmt(loan_val)} of owner's equity capital, supplemented by a commercial bank overdraft. "
            "Which category of organisational resources does this funding represent?"
        ),
        correct="Financial resources, encompassing all capital, borrowed funds, credit facilities, and liquid assets available to the firm.",
        distractors=[
            "Technological resources, including automated robotic assembly arms and network servers.",
            "Physical resources, such as warehouse land and heavy commercial diesel generators.",
            "Human resources, comprising machine operators and human resource recruitment officers.",
        ],
        solution_steps=[
            "Identify the nature of the assets: owner's capital, bank overdrafts, and credit lines.",
            "Recall that financial resources refer to the money and funds available to the business (both owned and borrowed).",
            "Distinguish between long-term financing (bonds/loans) and short-term facilities (overdraft/credit cards).",
        ],
        hints=[
            "Capital, bank loans, and overdrafts represent the money available to run the business.",
            "Financial resources supply the funding needed to acquire all other business assets.",
            "Identify this as the financial resources category.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Finance director & credit clerks", "Office buildings & warehouse storage", f"R{num_fmt(loan_val)} equity & commercial bank overdraft", "Cloud accounting & invoicing platforms"),
        misconception_tags=["financial_resources_scope"],
    )


def build_15_technological_resources_software_patents_and_digital_infrastructure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="15_technological_resources_software_patents_and_digital_infrastructure",
        title="Technological Resources: Software, Patents, and Digital Infrastructure",
        prompt=(
            f"{co} relies on an automated e-commerce web portal, registered patents, and specialized inventory tracking software. "
            "How does CAPS classify these resources, and what primary benefit do they offer the business?"
        ),
        correct="Technological resources, which provide a competitive advantage by streamlining operations and improving efficiency.",
        distractors=[
            "Human resources, which represent the unionized factory workforce and their collective wage bargaining council.",
            "Physical resources, which represent immovable land property and raw lumber timber supplies.",
            "Financial resources, which represent cash float stored inside the sales counter cash register.",
        ],
        solution_steps=[
            "Identify the resources: e-commerce portal, patents, software licences.",
            "Classify them as Technological Resources (both intangible digital assets and supporting IT hardware).",
            "Recall the strategic advantage: modern technology grants businesses a distinct competitive edge over rivals.",
        ],
        hints=[
            "Software licences, patents, and web platforms are technological resources.",
            "Using state-of-the-art technology provides an enterprise with a competitive advantage.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "IT systems administrator & developers", "Computer servers & networked workstations", "Digital budget & venture funding", "Automated e-commerce portal & patented software"),
        misconception_tags=["technological_resources_competitive_advantage"],
    )


def build_16_classifying_organisational_resources_from_scenarios(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="16_classifying_organisational_resources_from_scenarios",
        title="Classifying Four Resource Categories from a Comprehensive Scenario",
        prompt=(
            f"Read the profile of {co}:\n"
            "1. Sarah employs eight certified technicians.\n"
            "2. She purchased an industrial baking oven and delivery van.\n"
            "3. She obtained a R250 000 mortgage bond from FastBank.\n"
            "4. She operates a cloud-based point-of-sale ordering application.\n"
            "Which sequence correctly identifies the FOUR resource categories in order (1 to 4)?"
        ),
        correct="1: Human; 2: Physical; 3: Financial; 4: Technological.",
        distractors=[
            "1: Physical; 2: Human; 3: Technological; 4: Financial.",
            "1: Human; 2: Technological; 3: Physical; 4: Financial.",
            "1: Financial; 2: Physical; 3: Human; 4: Technological.",
        ],
        solution_steps=[
            "Item 1: 8 certified technicians = workforce -> Human resources.",
            "Item 2: Industrial oven and delivery van = tangible equipment -> Physical resources.",
            "Item 3: R250 000 mortgage bond = borrowed capital -> Financial resources.",
            "Item 4: Cloud-based ordering app = digital software system -> Technological resources.",
            "Confirm the sequence: Human -> Physical -> Financial -> Technological.",
        ],
        hints=[
            "Match each numbered scenario item to its resource category in exact sequence.",
            "Technicians = Human; Oven/Van = Physical; Bank mortgage = Financial; Cloud app = Technological.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "8 certified technicians", "Industrial baking oven & delivery van", "R250 000 mortgage bond facility", "Cloud-based point-of-sale software"),
        misconception_tags=["resource_classification_scenario"],
    )


def build_17_organisational_resources_creating_competitive_advantage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="17_organisational_resources_creating_competitive_advantage",
        title="How Resource Synergies Create Competitive Advantage",
        prompt=(
            f"{co} outperforms local rivals by combining highly trained staff (Human), modern machinery (Physical), healthy cash reserves (Financial), and cutting-edge software (Technological). "
            "In business studies, what term describes this superior edge over market competitors?"
        ),
        correct="Competitive advantage, allowing the business to produce goods cheaper, faster, or with higher quality than rivals.",
        distractors=[
            "Macro-environmental threat, resulting in immediate liquidation under insolvency legislation.",
            "Subordinate delegation, requiring senior managers to surrender all executive authority.",
            "Organogram restructuring, forcing all four management levels to merge into a single desk.",
        ],
        solution_steps=[
            "Analyze the outcome of combining the four organizational resources effectively.",
            "Recall the CAPS term: Competitive Advantage — factors that allow a business to produce goods/services better or cheaper than competitors.",
            "Select competitive advantage as the business concept resulting from optimal resource deployment.",
        ],
        hints=[
            "What term denotes performing better or producing goods cheaper than rivals?",
            "Effective use of the 4 organizational resources generates a competitive advantage.",
            "This concept is central to business success and market leadership.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Highly skilled & motivated workforce", "Advanced high-yield production line", "Substantial positive working capital", "Proprietary algorithmic logistics software"),
        misconception_tags=["competitive_advantage_definition"],
    )


def build_18_management_definition_and_four_fundamental_polc_tasks(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="18_management_definition_and_four_fundamental_polc_tasks",
        title="Definition of Management and the Four Fundamental Tasks (POLC)",
        prompt=(
            f"The general manager of {co} guides and coordinates internal operations. "
            "Which FOUR fundamental managerial tasks must a competent manager execute under standard South African principles?"
        ),
        correct="Planning, Organising, Leading, and Controlling (POLC).",
        distractors=[
            "Purchasing, Advertising, Borrowing, and Depreciating.",
            "Auditing, Taxation, Litigation, and Liquidating.",
            "Manufacturing, Retailing, Wholesaling, and Exporting.",
        ],
        solution_steps=[
            "Recall the four classic fundamental management tasks established in CAPS: Planning, Organising, Leading, Controlling.",
            "Planning: determining objectives and strategies; Organising: allocating tasks and resources.",
            "Leading: guiding and motivating staff; Controlling: monitoring performance against benchmarks.",
            "Confirm the POLC acronym as the definitive management framework.",
        ],
        hints=[
            "Think of the famous management acronym: POLC.",
            "P = Planning, O = Organising, L = Leading, C = Controlling.",
            "Do not confuse fundamental management tasks with specific departmental business functions.",
        ],
        seed=seed,
        diagram_type="wheel",
        wheel_vals=(co, "General Management (POLC)", [
            "General Management", "Purchasing", "Production", "Marketing",
            "Public Relations", "Human Resources", "Administration", "Financial",
        ]),
        misconception_tags=["management_polc_tasks"],
    )


def build_19_leadership_definition_inspiration_and_influence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="19_leadership_definition_inspiration_and_influence",
        title="Definition and Scope of Leadership in Business",
        prompt=(
            f"The founder of {co} is admired for inspiring team members, building trust, and motivating employees to exceed performance targets. "
            "How does CAPS define the concept of LEADERSHIP?"
        ),
        correct="The ability of an individual to influence, inspire, and motivate others towards achieving the goals of the business.",
        distractors=[
            "The legal authority to levy fines and issue civil court summonses against dissatisfied customers.",
            "The clerical process of cataloguing and filing duplicate paper carbon invoices in filing cabinets.",
            "The act of securing short-term bank loans at the lowest available prime overdraft interest rate.",
        ],
        solution_steps=[
            "Review the curriculum definition: Leadership is the ability of an individual to inspire, influence, or motivate subordinates.",
            "Contrast with formal management: Management is about systems, structures, and order; Leadership is about influence and inspiration.",
            "Select the statement emphasizing interpersonal motivation and voluntary followership.",
        ],
        hints=[
            "Focus on the interpersonal capability to inspire and motivate people.",
            "Leadership relies on influence rather than mere administrative enforcement.",
            "The CAPS definition emphasizes motivating others towards business goals.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Inspirational Leader (MD)", [
            "Culture & Values", "Team Empowerment", "Brand Vision", "Strategic Growth"
        ], [
            "Brand Champions", "Team Mentors", "Creative Leads", "Project Drivers"
        ]),
        misconception_tags=["leadership_definition_concept"],
    )


def build_20_differentiating_management_vs_leadership_roles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="20_differentiating_management_vs_leadership_roles",
        title="Differentiating Management from Leadership in an Enterprise",
        prompt=(
            f"{co} is training junior supervisors on the distinction between managing and leading. "
            "Which comparison accurately differentiates management from leadership?"
        ),
        correct="Management focuses on planning, systems, structures, and controlling resources, while leadership focuses on inspiring, influencing, and motivating people.",
        distractors=[
            "Management is exercised exclusively by trade unions, whereas leadership is exercised exclusively by government inspectors.",
            "Management deals only with external customers, whereas leadership deals only with foreign suppliers.",
            "Management requires zero communication, whereas leadership requires signing financial balance sheets.",
        ],
        solution_steps=[
            "Contrast the roles: Managers maintain order, plan budgets, organize workflows, and enforce control.",
            "Leaders establish direction, communicate vision, align people, and motivate commitment.",
            "Confirm that management focuses on systems/tasks, while leadership centers on inspiring people.",
        ],
        hints=[
            "Managers manage processes, resources, and structures (POLC).",
            "Leaders inspire, motivate, and influence people.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Executive Leadership & Management", [
            "Planning & Systems", "Operations Control", "People Leadership", "Visionary Strategy"
        ], [
            "Process Analysts", "Quality Officers", "Team Motivators", "Brand Builders"
        ]),
        misconception_tags=["differentiating_management_leadership"],
    )


# ---------------------------------------------------------------------------
# Subskills 21–25: Organisational Structure, Organogram Levels, Authority
# ---------------------------------------------------------------------------

def build_21_organisational_structure_purpose_and_functional_coordination(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="21_organisational_structure_purpose_and_functional_coordination",
        title="Purpose of an Organisational Structure (Organogram)",
        prompt=(
            f"{co} designed a visual organogram to clarify internal reporting channels. "
            "Which of the following is a key PURPOSE of having a formal organisational structure?"
        ),
        correct="To show levels of authority, clarify reporting relationships, and ensure precise departmental coordination with minimum resource wastage.",
        distractors=[
            "To prevent customers from returning defective merchandise to the retail storefront.",
            "To automatically file annual company income tax returns directly with the revenue service.",
            "To eliminate the need for general management and remove all operational supervision.",
        ],
        solution_steps=[
            "Recall the purposes of an organogram: shows hierarchy, levels of authority, reporting channels, and tasks.",
            "Identifies how work happens with precise coordination and minimum wastage of resources.",
            "Eliminate options that suggest replacing tax filings or stopping customer returns.",
        ],
        hints=[
            "What does a company chart/organogram actually display?",
            "It outlines who reports to whom and how departments coordinate.",
            "Precise coordination and minimal wastage are key textbook benefits.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Chief Executive Officer (CEO)", [
            "Marketing Dept", "Production Dept", "Financial Dept", "Human Resources"
        ], [
            "Sales Officers", "Plant Foremen", "Accounting Clerks", "HR Assistants"
        ]),
        misconception_tags=["purpose_of_organisational_structure"],
    )


def build_22_organogram_hierarchy_levels_and_lines_of_authority(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="22_organogram_hierarchy_levels_and_lines_of_authority",
        title="Interpreting Hierarchy and Lines of Authority on an Organogram",
        prompt=(
            f"Refer to the organogram for {co}. Solid vertical lines connecting top management down to lower management indicate …"
        ),
        correct="Lines of formal authority and reporting responsibility through the hierarchical chain of command.",
        distractors=[
            "Informal friendships between employees outside of working hours.",
            "The delivery routes taken by third-party courier delivery trucks.",
            "Fluctuating bank exchange rates between the Rand and foreign currencies.",
        ],
        solution_steps=[
            "Analyze the visual features of an organogram: vertical lines connect supervisory levels.",
            "Understand that vertical connecting lines demonstrate lines of authority and accountability.",
            "The top of the line represents the superior; the bottom represents the subordinate reporting upwards.",
        ],
        hints=[
            "Lines on an organizational chart represent formal authority and reporting lines.",
            "They show who holds authority over whom in the company hierarchy.",
            "This structural flow is called the chain of command.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Managing Director", [
            "Commercial Dept", "Manufacturing", "Treasury", "Personnel Dept"
        ], [
            "Field Agents", "Shift Supervisors", "Bookkeepers", "Welfare Officers"
        ]),
        misconception_tags=["lines_of_authority_organogram"],
    )


def build_23_top_level_management_strategic_roles_and_ceo_responsibilities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="23_top_level_management_strategic_roles_and_ceo_responsibilities",
        title="Top-Level Management: Strategic Roles and Executive Responsibilities",
        prompt=(
            f"The Chief Executive Officer (CEO) and Board of Directors at {co} operate at the TOP LEVEL of management. "
            "What is the PRIMARY responsibility of top-level management?"
        ),
        correct="Formulating long-term vision, mission, corporate policies, and strategic plans for the entire business.",
        distractors=[
            "Overseeing daily machine maintenance schedules on the factory floor.",
            "Issuing till receipts directly to individual retail supermarket shoppers.",
            "Filing routine paper invoices in the alphabetical administrative registry.",
        ],
        solution_steps=[
            "Identify the three levels of management: Top, Middle, Lower.",
            "Top-level management (CEO, MD, Board): responsible for strategic decisions, vision, mission, and overarching policy.",
            "Middle-level: tactical departmental execution; Lower-level: day-to-day operational supervision.",
            "Select strategic policy formulation as top management's primary responsibility.",
        ],
        hints=[
            "Top management looks at the big picture and long-term future direction.",
            "They set corporate strategy, mission, and high-level policies.",
            "Operational shop-floor tasks belong to lower-level supervisors.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Chief Executive Officer & Board", [
            "Strategic Marketing", "Global Operations", "Corporate Finance", "Legal & HR"
        ], [
            "Brand Leads", "Facility Heads", "Internal Auditors", "Compliance Officers"
        ]),
        misconception_tags=["top_level_management_roles"],
    )


def build_24_middle_level_management_departmental_coordination(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="24_middle_level_management_departmental_coordination",
        title="Middle-Level Management: Departmental Coordination and Execution",
        prompt=(
            f"At {co}, the Marketing Manager, Financial Manager, and Production Manager operate at the MIDDLE LEVEL of management. "
            "What is the primary role of middle-level managers?"
        ),
        correct="Translating top-management strategic plans into tactical departmental action and coordinating lower-level supervisors.",
        distractors=[
            "Setting the 20-year corporate vision and distributing dividends to company shareholders.",
            "Physically loading shipping pallets onto delivery vans at the loading bay.",
            "Adjudicating external industrial dispute court cases between rival competitors.",
        ],
        solution_steps=[
            "Identify middle-level positions: Departmental heads (Marketing, Production, Finance, HR managers).",
            "Understand their role: Acts as the bridge between top-level strategy and shop-floor execution.",
            "They translate top management's strategic plans into functional, departmental objectives and supervise supervisors.",
        ],
        hints=[
            "Middle managers head specific functional departments (e.g. Marketing, Production, Finance).",
            "They turn top-level broad strategies into specific departmental plans.",
            "They bridge the gap between strategic directors and operational supervisors.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Managing Director", [
            "Production Manager", "Marketing Manager", "Financial Manager", "HR Manager"
        ], [
            "Shift Foremen", "Sales Reps", "Ledger Clerks", "Recruitment Staff"
        ]),
        misconception_tags=["middle_level_management_roles"],
    )


def build_25_lower_level_management_operational_supervision_and_teams(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_micro_env_question(
        subskill="25_lower_level_management_operational_supervision_and_teams",
        title="Lower-Level Management: Operational Supervision and Daily Execution",
        prompt=(
            f"The shift supervisors, sales team leaders, and quality control foremen at {co} represent LOWER-LEVEL management. "
            "What is the primary responsibility of lower-level management?"
        ),
        correct="Directing, supervising, and monitoring daily operational tasks performed by non-managerial workers.",
        distractors=[
            "Negotiating multi-billion Rand international corporate merger agreements.",
            "Deciding the corporate identity and designing the ten-year strategic vision.",
            "Authorizing the dissolution and liquidation of the entire enterprise.",
        ],
        solution_steps=[
            "Identify lower-level management roles: Supervisors, foremen, team leaders, chargehands.",
            "Define their scope: Operational execution on a daily and weekly basis.",
            "Their primary responsibility is direct supervision of workers carrying out routine tasks.",
        ],
        hints=[
            "Lower-level managers work directly with the operational workforce.",
            "They supervise daily shifts, assign tasks, and maintain work quality.",
            "They do not formulate long-term corporate mergers or multi-year visions.",
        ],
        seed=seed,
        diagram_type="organogram",
        organogram_vals=(co, "Chief Operations Officer", [
            "Assembly Division", "Quality Assurance", "Warehouse Dispatch", "Customer Care"
        ], [
            "Shift Supervisors", "Quality Foremen", "Dispatch Clerks", "Helpdesk Leads"
        ]),
        misconception_tags=["lower_level_management_roles"],
    )


# ---------------------------------------------------------------------------
# Master Builders Map for Subskills 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_micro_environment_definition_and_internal_operating_system": build_01_micro_environment_definition_and_internal_operating_system,
    "02_micro_environment_full_control_concept_and_scope": build_02_micro_environment_full_control_concept_and_scope,
    "03_vision_statement_long_term_dream_and_future_direction": build_03_vision_statement_long_term_dream_and_future_direction,
    "04_mission_statement_purpose_product_and_existence_rationale": build_04_mission_statement_purpose_product_and_existence_rationale,
    "05_evaluating_and_differentiating_vision_vs_mission_statements": build_05_evaluating_and_differentiating_vision_vs_mission_statements,
    "06_business_goals_long_term_milestones_and_guidelines": build_06_business_goals_long_term_milestones_and_guidelines,
    "07_business_objectives_short_term_smart_steps": build_07_business_objectives_short_term_smart_steps,
    "08_differentiating_goals_vs_objectives_from_scenarios": build_08_differentiating_goals_vs_objectives_from_scenarios,
    "09_organisational_culture_meaning_and_shared_norms": build_09_organisational_culture_meaning_and_shared_norms,
    "10_organisational_culture_purpose_identity_and_ambassadorship": build_10_organisational_culture_purpose_identity_and_ambassadorship,
    "11_organisational_culture_core_elements_values_beliefs_standards": build_11_organisational_culture_core_elements_values_beliefs_standards,
    "12_human_resources_workforce_skills_and_competencies": build_12_human_resources_workforce_skills_and_competencies,
    "13_physical_resources_tangible_operating_assets": build_13_physical_resources_tangible_operating_assets,
    "14_financial_resources_equity_capital_and_credit_facilities": build_14_financial_resources_equity_capital_and_credit_facilities,
    "15_technological_resources_software_patents_and_digital_infrastructure": build_15_technological_resources_software_patents_and_digital_infrastructure,
    "16_classifying_organisational_resources_from_scenarios": build_16_classifying_organisational_resources_from_scenarios,
    "17_organisational_resources_creating_competitive_advantage": build_17_organisational_resources_creating_competitive_advantage,
    "18_management_definition_and_four_fundamental_polc_tasks": build_18_management_definition_and_four_fundamental_polc_tasks,
    "19_leadership_definition_inspiration_and_influence": build_19_leadership_definition_inspiration_and_influence,
    "20_differentiating_management_vs_leadership_roles": build_20_differentiating_management_vs_leadership_roles,
    "21_organisational_structure_purpose_and_functional_coordination": build_21_organisational_structure_purpose_and_functional_coordination,
    "22_organogram_hierarchy_levels_and_lines_of_authority": build_22_organogram_hierarchy_levels_and_lines_of_authority,
    "23_top_level_management_strategic_roles_and_ceo_responsibilities": build_23_top_level_management_strategic_roles_and_ceo_responsibilities,
    "24_middle_level_management_departmental_coordination": build_24_middle_level_management_departmental_coordination,
    "25_lower_level_management_operational_supervision_and_teams": build_25_lower_level_management_operational_supervision_and_teams,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

"""Grade 11 Business Studies Term 1 Topic 1: Influences on business environments.
Archetypes 01 to 25 (Micro & Market Environments, Components, Functions, and Degrees of Control).

Complies strictly with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_business_studies.term_1.influences_on_business_environments_common import (
    ENTERPRISE_ENVIRONMENTS_BANK,
    build_concentric_environments_svg,
    build_eight_functions_matrix_svg,
    make_6pillar_question,
)


def build_01_meaning_and_scope_of_micro_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"Consider {enterprise['name']}, an enterprise located in {enterprise['city']} operating within the "
        f"{enterprise['sector']} sector. Which statement most accurately defines the micro environment and its "
        f"governance in a business enterprise?"
    )
    correct = (
        "The internal business environment comprising all internal affairs and operating systems directly "
        "managed and directed by the owners or executive management."
    )
    d1 = "The immediate external arena consisting solely of direct competitors and active consumer demographics."
    d2 = "The broad national economy governed exclusively by statutory government legislation and central bank rates."
    d3 = "The collective network of trade unions, supply chain intermediaries, and community advocacy groups."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="01_meaning_and_scope_of_micro_environment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The micro environment represents the internal operating system of a business. It encompasses all elements "
            "inside the organisation that are under the direct management and control of owners or executive leadership."
        ),
        hints=[
            "Focus on whether the micro environment is internal or external to the enterprise.",
            "Recall who exercises authority over internal business systems and departmental workflows.",
            "The micro environment includes everything inside the enterprise managed by its leaders.",
        ],
        misconception_tags=["confusing_micro_with_market_environment", "external_governance_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_02_components_of_micro_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"The executive board of {enterprise['name']} is conducting an internal audit of their operational systems. "
        f"Which of the following groupings contains ONLY components belonging strictly to the micro environment?"
    )
    correct = "Vision and mission statements, organisational structure, organisational culture, and the eight business functions."
    d1 = "Consumers, raw material suppliers, direct industry competitors, and trade unions."
    d2 = "Inflation rates, national taxation policies, consumer protection legislation, and environmental weather patterns."
    d3 = "Wholesale intermediaries, statutory industry regulators, local community forums, and foreign exchange rates."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="02_components_of_micro_environment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The components of the micro environment are strictly internal: vision, mission, goals and objectives; "
            "organisational structure; organisational resources; organisational culture; management/leadership; and the "
            "eight business functions."
        ),
        hints=[
            "Distinguish between internal organisational features and external industry participants.",
            "Suppliers and competitors belong to the market environment, not the micro environment.",
            "Vision, internal hierarchy, workplace culture, and internal departments form the micro environment.",
        ],
        misconception_tags=["misclassifying_market_components_as_micro", "environmental_boundary_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_03_vision_mission_goals_objectives_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"{enterprise['name']} is revising its long-term strategic plans. Why is an enterprise's vision and mission "
        f"statement considered a foundational internal steering mechanism within the micro environment?"
    )
    correct = (
        "It defines the core purpose, long-term aspirations, and ethical roadmap that guide every internal functional "
        "decision and align employee efforts towards shared goals."
    )
    d1 = "It functions as an enforceable legal contract that prevents external competitors from entering the local market."
    d2 = "It guarantees automatic annual profit growth and shields the business from macro-economic inflation."
    d3 = "It establishes statutory municipal zoning rights and eliminates the requirement to adhere to tax regulations."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="03_vision_mission_goals_objectives_role",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The vision and mission articulate where the business aims to go and why it exists. It serves as an internal "
            "compass, aligning operational policies, resource allocation, and departmental objectives."
        ),
        hints=[
            "Consider the internal purpose of vision and mission statements for employees and leadership.",
            "Does a mission statement control external competitors or guide internal operations?",
            "Vision and mission guide internal strategic direction and align organizational efforts.",
        ],
        misconception_tags=["overestimating_vision_external_control", "strategic_intent_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_04_organisational_structure_types_and_roles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"As {enterprise['name']} expands its workforce across {enterprise['city']}, management designs a clear "
        f"organisational organogram. What is the primary operational role of organisational structure in the micro environment?"
    )
    correct = (
        "It defines the formal hierarchy, lines of authority, reporting relationships, and division of departmental "
        "responsibilities to ensure orderly accountability."
    )
    d1 = "It dictates the market retail price that external retailers must charge end-consumers."
    d2 = "It monitors the interest rate decisions announced by the South African Reserve Bank."
    d3 = "It acts as a public relations campaign to attract overseas equity investment."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="04_organisational_structure_types_and_roles",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Organisational structure outlines the chain of command, span of control, and departmental breakdown, "
            "clarifying who reports to whom and ensuring coordinated workflow execution."
        ),
        hints=[
            "Think about what an organogram chart visualises within a company.",
            "Focus on internal workflow, authority, and accountability.",
            "Organisational structure establishes lines of communication and operational hierarchy.",
        ],
        misconception_tags=["confusing_structure_with_marketing", "organogram_role_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_05_organisational_resources_quadrant(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"During a capital review at {enterprise['name']}, directors categorize all internal productive assets. "
        f"Which category correctly pairs an internal resource type with its authentic operational example?"
    )
    correct = "Physical resources: factory machinery, cold-storage warehouses, and delivery vehicles."
    d1 = "Human resources: bank overdraft facilities and accumulated retained earnings."
    d2 = "Financial resources: patents, trade secret algorithms, and trademark licenses."
    d3 = "Technological resources: full-time warehouse logistics supervisors and machine operators."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="05_organisational_resources_quadrant",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Organisational resources are classified into human (personnel, skills), financial (capital, cash flow), "
            "physical/material (equipment, premises, inventory), and technological/information (software, data, patents)."
        ),
        hints=[
            "Identify which assets are tangible physical tools versus money or personnel.",
            "Machinery and vehicles are tangible physical capital goods.",
            "Physical resources encompass tools, factory equipment, and physical facilities.",
        ],
        misconception_tags=["misclassifying_enterprise_resources", "capital_vs_labour_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_06_organisational_culture_and_shared_values(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"The managing director at {enterprise['name']} frequently emphasizes 'the way we do things around here'. "
        f"Which statement best explains how organisational culture impacts employee productivity in the micro environment?"
    )
    correct = (
        "Shared internal values, behavioral norms, and ethical standards foster mutual trust, boost employee morale, "
        "and establish consistent standards for quality and service."
    )
    d1 = "Culture immediately forces external suppliers to reduce their wholesale raw material prices by half."
    d2 = "Workplace culture eliminates the business's legal obligation to pay corporate income tax to SARS."
    d3 = "Organisational culture dictates consumer buying patterns during macroeconomic economic recessions."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="06_organisational_culture_and_shared_values",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Organisational culture represents the collective personality of the enterprise—its values, customs, rituals, "
            "and expectations. A positive culture strengthens teamwork, loyalty, and consistent operational standards."
        ),
        hints=[
            "Consider how shared beliefs and workplace norms influence internal teamwork.",
            "Culture operates inside the company on employee attitudes and conduct.",
            "Culture sets the behavioral expectations and workplace atmosphere for internal staff.",
        ],
        misconception_tags=["culture_as_external_regulator", "internal_climate_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_07_management_and_leadership_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"Senior executives at {enterprise['name']} exercise direct control over internal operations using the POLC "
        f"management framework. Which managerial task represents the 'Controlling' function in the micro environment?"
    )
    correct = (
        "Comparing actual production output and financial results against predetermined benchmarks to implement corrective "
        "remedies for any variances."
    )
    d1 = "Formulating the initial ten-year visionary blueprint for entering regional export markets."
    d2 = "Allocating workstations, assigning duties, and grouping personnel into specialized departmental teams."
    d3 = "Inspiring and motivating team members through charismatic speeches and performance incentives."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="07_management_and_leadership_functions",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Controlling involves measuring actual performance against planned targets, identifying deviations, and "
            "taking corrective action. Planning sets goals, Organising structures tasks, and Leading guides people."
        ),
        hints=[
            "Recall the 4 management tasks: Planning, Organising, Leading, and Controlling.",
            "Which task specifically measures performance outcomes against set targets?",
            "Controlling verifies that actual operational progress aligns with planned standards.",
        ],
        misconception_tags=["confusing_planning_with_controlling", "polc_framework_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_08_eight_business_functions_overview(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"To achieve operational excellence, {enterprise['name']} coordinates its eight internal business functions. "
        f"Why is inter-functional coordination between these eight departments essential for commercial success?"
    )
    correct = (
        "Each function depends on inputs and data from the others; for instance, marketing cannot fulfill sales orders "
        "if purchasing fails to secure materials or production fails to manufacture goods."
    )
    d1 = "All eight functions are legally required to report directly to statutory competition tribunals every month."
    d2 = "Functions operate in complete isolation to ensure that trade secrets never leak between internal departments."
    d3 = "Combining functions eliminates the need to maintain accounting records or file statutory tax returns."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="08_eight_business_functions_overview",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The eight business functions (General Management, Purchasing, Production, Marketing, PR, HR, Finance, "
            "Administration) are deeply interdependent. Disruption in one department creates bottlenecks across the entire firm."
        ),
        hints=[
            "Think about how production relies on purchasing, or how finance funds human resources.",
            "Interdependence means internal departments must communicate and support each other.",
            "A breakdown in purchasing or production paralyzes marketing and sales delivery.",
        ],
        misconception_tags=["departmental_silo_fallacy", "functional_interdependence_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_eight_functions_matrix_svg(seed), "diagram_role": "context"},
    )


def build_09_general_management_and_administration_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"At {enterprise['name']}, the administration department works closely with general management. Which statement "
        f"correctly contrasts their primary internal responsibilities?"
    )
    correct = (
        "General management focuses on strategic leadership, overall direction, and policy formulation, whereas "
        "administration manages information systems, documentation, record-keeping, and internal communication flow."
    )
    d1 = "General management handles factory machine maintenance, while administration designs creative advertising billboards."
    d2 = "General management negotiates bulk supplier discounts, while administration conducts labour dispute mediation."
    d3 = "General management packages finished goods, while administration audits raw material agricultural yields."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="09_general_management_and_administration_functions",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "General management provides overall vision, coordinates all other departments, and sets enterprise policy. "
            "The administration function handles the collection, processing, storage, and retrieval of information and records."
        ),
        hints=[
            "Think about administrative tasks: filing, data processing, office communication.",
            "General management is about strategic leadership and governance.",
            "Administration supports general management with accurate documentation and information management.",
        ],
        misconception_tags=["confusing_general_management_with_administration", "functional_boundary_overlap"],
        diagram_spec={"kind": "inline_svg", "svg": build_eight_functions_matrix_svg(seed), "diagram_role": "context"},
    )


def build_10_purchasing_and_production_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"In {enterprise['name']}'s manufacturing facility, how does the purchasing department directly support "
        f"the efficiency of the production department?"
    )
    correct = (
        "By procuring the correct quality and quantity of raw materials at competitive prices and ensuring timely "
        "delivery to prevent production line stoppages."
    )
    d1 = "By creating promotional social media marketing campaigns aimed at end-user teenagers."
    d2 = "By recruiting and screening short-listed managerial candidates for corporate head office."
    d3 = "By compiling the audited balance sheet and cash flow statement for annual shareholder reporting."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="10_purchasing_and_production_functions",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Purchasing procures raw materials, components, and equipment required by production. Reliable, cost-effective "
            "purchasing ensures that production lines maintain continuous operation without stockouts."
        ),
        hints=[
            "What inputs does a factory production line need to assemble finished products?",
            "Purchasing secures right quality, right quantity, right time, right place, and right price.",
            "Without timely material delivery by purchasing, factory production grinds to a halt.",
        ],
        misconception_tags=["misidentifying_purchasing_role", "supply_chain_handoff_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_eight_functions_matrix_svg(seed), "diagram_role": "context"},
    )


def build_11_marketing_and_public_relations_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"{enterprise['name']} is releasing an innovative product line. Which statement accurately distinguishes the "
        f"marketing function from the public relations (PR) function?"
    )
    correct = (
        "Marketing focuses on identifying customer needs and driving product sales via the 4Ps (product, price, place, promotion), "
        "while PR builds and protects the overall image, goodwill, and reputation of the business with all stakeholders."
    )
    d1 = "Marketing handles employee wage negotiations, while PR oversees technical equipment maintenance."
    d2 = "Marketing audits financial ledger entries, while PR purchases raw materials from commercial wholesalers."
    d3 = "Marketing issues government tax certificates, while PR calculates factory unit production costs."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="11_marketing_and_public_relations_functions",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Marketing drives product sales, pricing, and distribution to satisfy consumer needs. Public relations maintains "
            "a favourable public image, manages crisis communications, and fosters goodwill with the community and media."
        ),
        hints=[
            "Marketing is focused on generating sales revenue and customer transactions.",
            "PR is focused on overall corporate reputation, stakeholder goodwill, and media relations.",
            "PR manages the enterprise image, while marketing sells the goods and services.",
        ],
        misconception_tags=["confusing_marketing_with_public_relations", "promotion_vs_goodwill_conflation"],
        diagram_spec={"kind": "inline_svg", "svg": build_eight_functions_matrix_svg(seed), "diagram_role": "context"},
    )


def build_12_human_resources_and_financial_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"During annual budgeting at {enterprise['name']}, the human resources and financial functions collaborate closely. "
        f"What is the primary role of the financial function in supporting human resource operations?"
    )
    correct = (
        "Allocating and monitoring budgets for employee salaries, statutory benefits, skills development levies, "
        "and health and safety investments."
    )
    d1 = "Conducting performance appraisal interviews for newly recruited machine operators."
    d2 = "Drafting employment contracts and verifying compliance with the Basic Conditions of Employment Act."
    d3 = "Resolving shop-floor interpersonal grievances between assembly line team leaders."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="12_human_resources_and_financial_functions",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Finance manages the enterprise's capital, prepares budgets, and ensures liquidity to fund payroll and training. "
            "Human resources manages talent recruitment, employee relations, and employment equity."
        ),
        hints=[
            "Which department controls the funding, payroll cash flow, and departmental capital allocations?",
            "Finance provides the capital and budgets required to employ and train personnel.",
            "HR manages people and labour compliance, while finance provides the budgetary backing.",
        ],
        misconception_tags=["confusing_hr_with_financial_duties", "budgeting_vs_personnel_management"],
        diagram_spec={"kind": "inline_svg", "svg": build_eight_functions_matrix_svg(seed), "diagram_role": "context"},
    )


def build_13_extent_of_control_over_micro_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"When evaluating internal operational disruptions, why does {enterprise['name']} have FULL CONTROL over "
        f"its micro environment?"
    )
    correct = (
        "Because management owns the internal resources, determines operational policies, appoints personnel, and "
        "can directly restructure internal systems to address deficiencies."
    )
    d1 = "Because businesses possess statutory authority to regulate competitors and determine national tax brackets."
    d2 = "Because consumer demand and supplier raw material prices are legally determined by the enterprise CEO."
    d3 = "Because macroeconomic interest rates and inflation indices must obey corporate management directives."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="13_extent_of_control_over_micro_environment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Management has full control over the micro environment because all elements reside inside the organization. "
            "Management can change goals, restructure departments, adjust pricing, redeploy capital, and revise staff policies."
        ),
        hints=[
            "Who makes decisions about internal company policies, staffing, and machinery?",
            "Full control exists because internal resources belong completely to the enterprise.",
            "Management can directly hire, fire, purchase equipment, and set internal rules.",
        ],
        misconception_tags=["confusing_degree_of_control", "internal_sovereignty_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_14_meaning_and_scope_of_market_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"In strategic analysis at {enterprise['name']}, leadership examines external relationships. What accurately "
        f"describes the nature and boundary of the market environment?"
    )
    correct = (
        "The immediate external operating environment where the business actively interacts with buyers, competitors, "
        "suppliers, intermediaries, and industry regulators."
    )
    d1 = "The internal realm of employee performance reviews, company policies, and factory floor maintenance."
    d2 = "The worldwide climatic and planetary sphere governing global seasonal weather and tectonic activity."
    d3 = "The sovereign legislative assembly responsible for debating national constitutional amendments."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="14_meaning_and_scope_of_market_environment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The market environment is the immediate external operating environment where the business conducts commercial "
            "transactions. It includes customers, suppliers, competitors, intermediaries, and civil society."
        ),
        hints=[
            "Is the market environment inside the business or just outside its operational doors?",
            "Look for external parties that the enterprise directly trades with or competes against.",
            "The market environment comprises the immediate external forces in the industry marketplace.",
        ],
        misconception_tags=["misidentifying_market_scope", "internal_vs_external_market_conflation"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_15_components_of_market_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"A consultant reviews the commercial landscape for {enterprise['name']}. Which list contains ONLY components "
        f"of the market environment?"
    )
    correct = "Consumers/customers, suppliers, intermediaries, competitors, trade unions, and statutory regulators."
    d1 = "Vision statement, administrative records, factory machinery, and human resource policies."
    d2 = "National inflation rate, corporate tax legislation, exchange rates, and climate change patterns."
    d3 = "Organisational structure, company culture, executive boardroom, and internal financial ledgers."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="15_components_of_market_environment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The market environment includes: customers, suppliers, intermediaries (wholesalers, retailers, agents), "
            "competitors, other organisations (CBOs, NGOs, industry forums), regulators, and trade unions."
        ),
        hints=[
            "Exclude internal company components (like vision and organizational structure).",
            "Exclude broad macroeconomic forces (like national inflation and tax laws).",
            "Focus on the market players: buyers, sellers, rivals, middle-men, and regulators.",
        ],
        misconception_tags=["mixing_micro_and_market_components", "pestle_vs_market_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_16_customers_and_consumers_market_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"Why are consumers and customers considered the most influential component within {enterprise['name']}'s "
        f"market environment?"
    )
    correct = (
        "Their purchasing decisions and preferences generate the revenue required for commercial viability, and "
        "their changing needs dictate product development."
    )
    d1 = "They are legally accountable for managing the internal employee disciplinary hearings of the business."
    d2 = "They set the statutory corporate income tax percentage collected annually by the South African Revenue Service."
    d3 = "They provide long-term bank financing and underwrite commercial credit guarantees for the enterprise."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="16_customers_and_consumers_market_role",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Without customers purchasing goods or services, a business cannot generate income or survive. Understanding "
            "customer needs, purchasing power, and preferences is central to marketing success."
        ),
        hints=[
            "Where does a business derive its cash flow and revenue from?",
            "Customers hold purchasing power and determine whether a product succeeds or fails in the market.",
            "Customer demand drives business production, sales volume, and profitability.",
        ],
        misconception_tags=["underestimating_consumer_sovereignty", "revenue_source_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_17_suppliers_and_supply_chain_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"{enterprise['name']} relies on external suppliers for vital operational inputs. How can unreliable supplier "
        f"performance in the market environment threaten the business's commercial viability?"
    )
    correct = (
        "Late deliveries, inflated prices, or inferior material quality directly delay production schedules, escalate "
        "unit costs, and damage customer satisfaction."
    )
    d1 = "Unreliable suppliers automatically dissolve the registered founding memorandum of incorporation of the firm."
    d2 = "Suppliers have the statutory right to repossess private personal assets of individual customer households."
    d3 = "Suppliers determine the national minimum wage rate enforced by the Department of Employment and Labour."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="17_suppliers_and_supply_chain_role",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Suppliers provide raw materials, inventory, and equipment. Poor supplier reliability causes stockouts, "
            "missed production deadlines, inflated manufacturing costs, and compromised product quality."
        ),
        hints=[
            "What happens if raw materials arrive late or are defective?",
            "Production halts, unit costs spike, and customers receive delayed orders.",
            "Suppliers control the cost, timing, and quality of vital production inputs.",
        ],
        misconception_tags=["downplaying_supply_chain_risk", "supplier_power_underestimation"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_18_intermediaries_and_distribution_channels(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"{enterprise['name']} distributes its goods through regional wholesalers, retail stores, and commercial agents. "
        f"What is the primary role of intermediaries in the market environment?"
    )
    correct = (
        "They bridge the geographical and logistical gap between manufacturers and end-consumers by storing, "
        "transporting, and retailing products to convenient points of sale."
    )
    d1 = "They enact municipal bylaws and perform statutory safety audits on factory machinery."
    d2 = "They formulate the internal mission statement and allocate executive equity shares among founding partners."
    d3 = "They print national banknotes and regulate prime interest rates across commercial banking institutions."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="18_intermediaries_and_distribution_channels",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Intermediaries (wholesalers, retailers, agents, brokers) distribute goods from producers to consumers. "
            "They provide storage, bulk-breaking, transport, and convenient consumer access."
        ),
        hints=[
            "Think about wholesalers, supermarket retailers, and transport logistics agents.",
            "How does a product travel from a remote factory to a neighborhood consumer shelf?",
            "Intermediaries provide the physical distribution and retail network connecting producers to buyers.",
        ],
        misconception_tags=["misidentifying_intermediary_role", "distribution_channel_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_19_competitors_and_market_rivalry(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"A new direct competitor establishes operations near {enterprise['name']} in {enterprise['city']}. How does "
        f"heightened competitive rivalry in the market environment directly influence business decision-making?"
    )
    correct = (
        "It compels the business to differentiate its offerings, enhance customer service, innovate products, and "
        "price competitively to protect its market share."
    )
    d1 = "It grants the established business the legal privilege to seize the rival's inventory without compensation."
    d2 = "It forces the South African government to shut down the new enterprise to preserve existing business profits."
    d3 = "It exempts the business from complying with the Consumer Protection Act and the National Credit Act."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="19_competitors_and_market_rivalry",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Competitors contest for the same customer wallet share. High rivalry forces businesses to improve quality, "
            "refine customer service, optimize pricing, and develop unique value propositions."
        ),
        hints=[
            "What must a business do when customers have other attractive options to choose from?",
            "Competition stimulates innovation, quality improvement, and competitive pricing.",
            "To survive competition, businesses must deliver superior value to retain customer loyalty.",
        ],
        misconception_tags=["monopoly_complacency_mindset", "competitive_dynamics_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_20_civil_society_regulators_and_unions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"In managing relationships within the market environment, {enterprise['name']} regularly interacts with trade "
        f"unions and statutory industry regulators. What is the fundamental difference between their roles?"
    )
    correct = (
        "Trade unions represent and protect the workplace rights and wage interests of workers, whereas statutory regulators "
        "enforce government rules and standards to protect public safety and fair market conduct."
    )
    d1 = "Trade unions manage the internal corporate bank accounts, while regulators recruit factory floor interns."
    d2 = "Trade unions set national import tariffs, while regulators negotiate employee retirement annuity payouts."
    d3 = "Trade unions design product branding logos, while regulators determine the retail selling price of consumer goods."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="20_civil_society_regulators_and_unions",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Trade unions represent employees in collective bargaining to secure fair wages and safe working conditions. "
            "Regulators (e.g. Competition Commission, SABS, NERSA) ensure adherence to statutory standards and consumer protection."
        ),
        hints=[
            "Whose interests do trade unions defend in collective bargaining?",
            "What do government watchdogs and regulatory bodies enforce?",
            "Unions protect worker welfare, whereas statutory regulators enforce legal and industry standards.",
        ],
        misconception_tags=["confusing_unions_with_statutory_regulators", "regulatory_mandate_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_21_extent_of_control_over_market_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"Why does {enterprise['name']} have only LIMITED CONTROL (or influence) over its market environment?"
    )
    correct = (
        "Because external market actors (such as independent consumers, competitors, and suppliers) make autonomous "
        "decisions that the enterprise cannot directly command, though it can influence them via strategy."
    )
    d1 = "Because the South African Constitution explicitly prohibits businesses from communicating with external suppliers."
    d2 = "Because enterprises have 100% full sovereign control over consumer spending habits and competitor investments."
    d3 = "Because the market environment does not exist until an enterprise is listed on the Johannesburg Stock Exchange."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="21_extent_of_control_over_market_environment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A business cannot dictate customer choices or competitor actions; those parties are independent. "
            "However, through marketing campaigns, competitive pricing, contracts, and partnerships, the business can influence them."
        ),
        hints=[
            "Can a manager order a consumer to buy their product, or order a rival to close down?",
            "No, external market actors act independently.",
            "The business can persuade or influence market actors, but has limited direct control.",
        ],
        misconception_tags=["overestimating_market_control", "autonomy_of_market_actors_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_22_influencing_customers_through_marketing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"To stimulate sluggish sales in {enterprise['city']}, {enterprise['name']} aims to influence customer purchasing "
        f"behavior in the market environment. Which strategic marketing approach is most effective?"
    )
    correct = (
        "Conducting market research to identify unmet needs, launching promotional loyalty discounts, and advertising "
        "superior quality through targeted digital campaigns."
    )
    d1 = "Issuing formal legal summonses compelling residents in the municipality to visit the retail premises."
    d2 = "Appealing to municipal law enforcement to confiscate all alternative goods sold by competitors."
    d3 = "Suspending all customer service lines and demanding upfront non-refundable cash deposits before providing product specs."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="22_influencing_customers_through_marketing",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Businesses influence customers by understanding their needs via market research, delivering high-quality goods, "
            "offering competitive pricing, providing excellent service, and running persuasive promotional campaigns."
        ),
        hints=[
            "How do successful companies attract and persuade potential buyers?",
            "Look for customer-centric strategies: market research, competitive pricing, and promotion.",
            "Persuasive advertising, quality assurance, and promotional discounts influence consumer choice.",
        ],
        misconception_tags=["coercion_vs_marketing_persuasion", "consumer_influence_mechanism_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_23_influencing_suppliers_contracts_and_alliances(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"Facing erratic raw material availability, how can {enterprise['name']} strategically influence its suppliers "
        f"within the market environment?"
    )
    correct = (
        "Negotiating long-term procurement contracts with agreed fixed prices, committing to bulk orders for discounts, "
        "and maintaining prompt payment records to become a preferred client."
    )
    d1 = "Unilaterally canceling all purchase agreements and demanding free samples from international manufacturers."
    d2 = "Reporting the supplier to the South African Police Service for charging standard market commercial prices."
    d3 = "Refusing to pay outstanding invoices until the supplier agrees to transfer company shares to the buyer."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="23_influencing_suppliers_contracts_and_alliances",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Businesses influence suppliers through mutually beneficial arrangements: long-term supply contracts, bulk purchasing, "
            "prompt payment terms, and forming strategic alliances to guarantee steady input delivery."
        ),
        hints=[
            "How can a business motivate a supplier to prioritize its orders and offer discounts?",
            "Long-term contracts, bulk buying, and reliable payment terms build supplier loyalty.",
            "Strategic partnerships and reliable order volumes influence supplier cooperation.",
        ],
        misconception_tags=["antagonistic_supplier_relations", "contractual_influence_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_24_influencing_competitors_forums_and_alliances(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"Although competitors operate outside {enterprise['name']}'s direct control, how can businesses legitimately "
        f"influence the competitive environment?"
    )
    correct = (
        "Joining local business chambers, forming industry consortiums to tackle shared infrastructure challenges, "
        "and benchmarking standards to elevate overall industry quality."
    )
    d1 = "Entering into illegal secret cartel price-fixing agreements to exploit end-consumers."
    d2 = "Deploying private security operatives to vandalize competitor shopfronts and delivery fleets."
    d3 = "Filing fraudulent trademark infringement lawsuits to drain competitors' financial reserves."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="24_influencing_competitors_forums_and_alliances",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Businesses can legitimately influence their competitive environment by participating in business chambers, "
            "collaborating in export clusters, and engaging in constructive industry forums. Collusion and price-fixing are illegal."
        ),
        hints=[
            "Identify ethical, legal ways businesses collaborate on shared industry issues.",
            "Cartels and collusion violate the Competition Act.",
            "Business chambers, industry forums, and consortiums allow legitimate collaboration.",
        ],
        misconception_tags=["cartel_collusion_fallacy", "ethical_industry_collaboration_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_25_influencing_regulators_and_unions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"A single small business often lacks the bargaining power to influence statutory regulators or national trade "
        f"unions. What is the most effective way for {enterprise['name']} to influence these market environment forces?"
    )
    correct = (
        "Joining organized employer associations (such as BUSA) to participate in collective bargaining sessions and "
        "jointly lobby statutory bodies for balanced policy regulations."
    )
    d1 = "Offering private cash bribes to union shop stewards to suppress legitimate worker wage demands."
    d2 = "Refusing to allow any union representation on company property in violation of the Labour Relations Act."
    d3 = "Unilaterally declaring the business exempt from all national labour laws and occupational health standards."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="25_influencing_regulators_and_unions",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Individual businesses join employer associations (e.g. Business Unity South Africa, chambers of commerce) to gain "
            "collective bargaining power. They engage with unions in bargaining councils and lobby government regulators constructively."
        ),
        hints=[
            "How do employers gain collective representation in labour negotiations?",
            "Employer organisations participate in collective bargaining and statutory policy liaison.",
            "Collective lobbying through recognized employer bodies gives businesses unified influence.",
        ],
        misconception_tags=["illegal_suppression_tactics", "collective_bargaining_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


# ---------------------------------------------------------------------------
# Master Registry for Subskills 01 to 25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_meaning_and_scope_of_micro_environment": build_01_meaning_and_scope_of_micro_environment,
    "02_components_of_micro_environment": build_02_components_of_micro_environment,
    "03_vision_mission_goals_objectives_role": build_03_vision_mission_goals_objectives_role,
    "04_organisational_structure_types_and_roles": build_04_organisational_structure_types_and_roles,
    "05_organisational_resources_quadrant": build_05_organisational_resources_quadrant,
    "06_organisational_culture_and_shared_values": build_06_organisational_culture_and_shared_values,
    "07_management_and_leadership_functions": build_07_management_and_leadership_functions,
    "08_eight_business_functions_overview": build_08_eight_business_functions_overview,
    "09_general_management_and_administration_functions": build_09_general_management_and_administration_functions,
    "10_purchasing_and_production_functions": build_10_purchasing_and_production_functions,
    "11_marketing_and_public_relations_functions": build_11_marketing_and_public_relations_functions,
    "12_human_resources_and_financial_functions": build_12_human_resources_and_financial_functions,
    "13_extent_of_control_over_micro_environment": build_13_extent_of_control_over_micro_environment,
    "14_meaning_and_scope_of_market_environment": build_14_meaning_and_scope_of_market_environment,
    "15_components_of_market_environment": build_15_components_of_market_environment,
    "16_customers_and_consumers_market_role": build_16_customers_and_consumers_market_role,
    "17_suppliers_and_supply_chain_role": build_17_suppliers_and_supply_chain_role,
    "18_intermediaries_and_distribution_channels": build_18_intermediaries_and_distribution_channels,
    "19_competitors_and_market_rivalry": build_19_competitors_and_market_rivalry,
    "20_civil_society_regulators_and_unions": build_20_civil_society_regulators_and_unions,
    "21_extent_of_control_over_market_environment": build_21_extent_of_control_over_market_environment,
    "22_influencing_customers_through_marketing": build_22_influencing_customers_through_marketing,
    "23_influencing_suppliers_contracts_and_alliances": build_23_influencing_suppliers_contracts_and_alliances,
    "24_influencing_competitors_forums_and_alliances": build_24_influencing_competitors_forums_and_alliances,
    "25_influencing_regulators_and_unions": build_25_influencing_regulators_and_unions,
}

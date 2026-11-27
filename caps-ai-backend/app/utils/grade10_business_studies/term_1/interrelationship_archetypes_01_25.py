"""Grade 10 Business Studies - Term 1 - Topic 4: The interrelationship of the micro market & macro environments.
Archetypes 01 through 25.

Strictly adhering to:
- 6-Pillar Generator Contract
- Subskills 01–25: Micro internal interrelationships, 8 functions radial coordination, and Micro-Market interfaces
- Dynamic seed-varied vector 2D SVGs
- Zero diagram description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict

from app.utils.grade10_business_studies.term_1.interrelationship_common import (
    build_concentric_environments_svg,
    build_radial_micro_functions_svg,
    build_three_environments_ripple_chain_svg,
    make_interrelationship_question,
    pick_enterprise,
)


# ---------------------------------------------------------------------------
# Archetypes 01–25
# ---------------------------------------------------------------------------

def build_subskill_01(seed: int) -> Dict[str, Any]:
    """01_micro_internal_interdependence_concept: Concept of interrelatedness within the internal enterprise boundary."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "01_micro_internal_interdependence_concept"

    prompt = (
        f"At {ent['name']}, management emphasizes that no single internal department functions in isolation. "
        "Referring to the concentric environments diagram, what does the concept of INTERRELATEDNESS signify within "
        "the micro environment?"
    )

    options = [
        "All internal components and departments depend on and influence one another, so that a change in one function impacts all others.",
        "The enterprise has the power to unilaterally dictate prime interest rates to national commercial banks.",
        "Internal staff are legally forbidden from communicating with colleagues in other operational departments.",
        "The business is completely independent of external market suppliers and consumer purchasing patterns.",
    ]
    correct_index = 0

    explanation = (
        "under standard South African principles Section 5.1, interrelatedness within the micro environment means that all features and functions "
        "depend on and influence each other. A disruption or enhancement in one function triggers knock-on effects across all departments."
    )
    marking_points = [
        "Defines interrelatedness as mutual dependence and influence among internal departments (1 mark).",
        "Explains that a change or operational failure in one function impacts other functions (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MICRO")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="internal_interdependence_concept",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_02(seed: int) -> Dict[str, Any]:
    """02_micro_functions_interdependence_radial: The 8 business functions radial coordination."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "02_micro_functions_interdependence_radial"

    prompt = (
        f"Referring to the eight business functions radial diagram, which function occupies the central coordinating role "
        f"to harmonize operations across all departments at {ent['name']}?"
    )

    options = [
        "General Management, which oversees, leads, and coordinates all seven operational departments to achieve company vision.",
        "The Purchasing function, which exclusively dictates all corporate legal and public relations policies.",
        "The Public Relations function, which directly manufactures physical finished goods on the factory floor.",
        "The Administration function, which independently hires executive directors without board consultation.",
    ]
    correct_index = 0

    explanation = (
        "In South African National Curriculum Standards diagrams, General Management is positioned at the hub of the radial model. It coordinates, plans, "
        "leads, and controls the other seven operational functions to align enterprise activities toward its goals."
    )
    marking_points = [
        "Identifies General Management as the central coordinating hub of the eight business functions (1 mark).",
        "Explains its role in harmonising planning, leadership, and control across departments (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="General Management")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="radial_functions_hub",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_03(seed: int) -> Dict[str, Any]:
    """03_micro_general_management_administration_link: General management consulting administration for information."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "03_micro_general_management_administration_link"

    prompt = (
        f"When formulating annual expansion plans for {ent['name']}, the managing director consults the administration "
        "department. What is the fundamental interrelationship between General Management and Administration?"
    )

    options = [
        "General management relies on administration to handle, record, store, and provide accurate business information and data needed for strategic decision making.",
        "Administration personally fabricates finished goods on the assembly line when production lines experience backlogs.",
        "General management receives all corporate sales revenue directly into the personal bank accounts of administrative clerks.",
        "Administration determines the statutory value-added tax rates promulgated by the Minister of Finance.",
    ]
    correct_index = 0

    explanation = (
        "The administration function gathers, records, processes, and stores information. General management depends on administration "
        "for accurate, timely data and management reports to make informed strategic decisions."
    )
    marking_points = [
        "Explains that General Management relies on Administration for accurate records and data reports (1 mark).",
        "Links administrative information processing to sound executive decision making (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Administration")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="management_admin_interface",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_04(seed: int) -> Dict[str, Any]:
    """04_micro_production_purchasing_coordination: Production specifying quality, quantity, and timing to purchasing."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "04_micro_production_purchasing_coordination"

    prompt = (
        f"The production manager at {ent['name']} urgently submits detailed technical specifications to the purchasing officer. "
        "How does the interrelationship between Production and Purchasing ensure uninterrupted operations?"
    )

    options = [
        "Production specifies the exact quality, quantity, and delivery schedule of raw materials required, while Purchasing procures them from approved suppliers at the best price.",
        "Purchasing manufactures finished prototypes while Production negotiates commercial trade credit with local banks.",
        "Production handles external customer marketing while Purchasing delivers finished goods to supermarket shelves.",
        "Purchasing sets the selling price of goods while Production determines statutory company tax deductions.",
    ]
    correct_index = 0

    explanation = (
        "Production cannot manufacture goods without raw materials. It must inform Purchasing about the specific material "
        "standards, quantities, and delivery times needed. Purchasing then negotiates and orders from reliable suppliers to prevent stockouts."
    )
    marking_points = [
        "Explains that Production specifies material quality, quantity, and timing requirements (1 mark).",
        "Identifies Purchasing's role in procuring specified inputs on time from suppliers (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Purchasing")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="production_purchasing_interface",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_05(seed: int) -> Dict[str, Any]:
    """05_micro_marketing_production_feedback_loop: Marketing relaying customer needs and feedback to production."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "05_micro_marketing_production_feedback_loop"

    prompt = (
        f"Customer focus groups reveal complaints regarding the packaging durability of goods manufactured by {ent['name']}. "
        "How does the interrelationship between the Marketing and Production departments resolve this issue?"
    )

    options = [
        "Marketing gathers consumer market feedback and transmits product design specifications to Production, enabling the factory to adjust manufacturing and packaging.",
        "Marketing files a civil damages lawsuit against Production in the High Court of South Africa.",
        "Production stops manufacturing all goods permanently and discharges all factory line workers.",
        "Marketing instructs commercial bank managers to freeze the company's operational savings account.",
    ]
    correct_index = 0

    explanation = (
        "Marketing serves as the voice of the customer. By relaying consumer preferences, complaints, and market research back to "
        "Production, the factory can refine product features and packaging to meet consumer expectations and protect sales."
    )
    marking_points = [
        "Identifies Marketing's role in conveying consumer feedback and market research to Production (1 mark).",
        "Explains Production's operational adaptation to meet market quality and design standards (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Marketing")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="marketing_production_feedback",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_06(seed: int) -> Dict[str, Any]:
    """06_micro_human_resources_departmental_staffing: HR consulting departmental heads to determine staffing needs."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "06_micro_human_resources_departmental_staffing"

    prompt = (
        f"To introduce automated robotic equipment at {ent['name']}, the Human Resources (HR) department meets with technical supervisors. "
        "What is the nature of the interrelationship between HR and other operational departments?"
    )

    options = [
        "HR consults departmental heads to determine exact job descriptions, required skills, and staff numbers before conducting recruitment and training.",
        "HR unilaterally decides the wholesale retail pricing of all consumer products manufactured by the enterprise.",
        "Departmental supervisors hire workers off the street without notifying HR or signing formal employment contracts.",
        "HR independently designs the structural engineering blueprints for factory machinery.",
    ]
    correct_index = 0

    explanation = (
        "HR serves all departments by recruiting, selecting, onboarding, and training personnel. It must consult departmental managers "
        "to understand precise job specifications and technical competencies needed to perform the required duties."
    )
    marking_points = [
        "Explains HR consulting with departmental heads to identify staffing needs and job specifications (1 mark).",
        "Identifies HR's role in recruiting and training competent workers for operational units (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Human Resources")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="hr_departmental_staffing_link",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_07(seed: int) -> Dict[str, Any]:
    """07_micro_financial_function_capital_allocation: Financial function budgeting and capital allocation."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "07_micro_financial_function_capital_allocation"

    prompt = (
        f"Every department at {ent['name']} submits an annual operational expenditure estimate to the Chief Financial Officer. "
        "How does the Financial function interrelate with other business functions within the micro environment?"
    )

    options = [
        "It allocates budgets, manages cash flow, ensures liquidity, and releases funds so that purchasing, production, and marketing can execute their duties.",
        "It personally delivers retail orders to consumer homes using company delivery vans.",
        "It establishes the statutory minimum wage rates published in the Government Gazette.",
        "It negotiates exclusive retail supply agreements with foreign international airlines.",
    ]
    correct_index = 0

    explanation = (
        "The financial function acts as the monetary lifeblood of the enterprise. It budgets, controls expenditures, manages working "
        "capital, and allocates funds to all departments so they can purchase materials, pay wages, and conduct marketing."
    )
    marking_points = [
        "Explains financial function's role in capital budgeting, cash flow management, and resource allocation (1 mark).",
        "Identifies departmental dependency on financial allocations to carry out operational duties (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Financial")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="financial_allocation_interface",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_08(seed: int) -> Dict[str, Any]:
    """08_micro_public_relations_marketing_alignment: PR maintaining corporate brand goodwill to support marketing."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "08_micro_public_relations_marketing_alignment"

    prompt = (
        f"Ahead of launching a major new product line, {ent['name']} coordinates its Public Relations (PR) and Marketing teams. "
        "What is the strategic interrelationship between Public Relations and Marketing?"
    )

    options = [
        "PR builds and protects positive brand reputation and stakeholder goodwill, creating a receptive environment for Marketing promotions to drive sales.",
        "PR directly fabricates finished consumer units on the factory assembly line while Marketing manages tax audits.",
        "PR and Marketing operate in total secrecy and are strictly prohibited from sharing advertising schedules.",
        "Marketing enforces municipal health bylaws while PR determines bank prime interest lending rates.",
    ]
    correct_index = 0

    explanation = (
        "While Marketing focuses on promoting and selling specific products to consumers, Public Relations builds a favourable public "
        "image and ethical reputation for the whole business, enhancing customer trust and magnifying marketing campaign success."
    )
    marking_points = [
        "Distinguishes PR's reputation-building role from Marketing's direct sales promotion focus (1 mark).",
        "Explains how positive corporate image built by PR directly enhances marketing effectiveness (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Public Relations")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="pr_marketing_synergy",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_09(seed: int) -> Dict[str, Any]:
    """09_micro_employer_employee_reciprocal_relationship: Reciprocal duties between employer and employee."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "09_micro_employer_employee_reciprocal_relationship"

    prompt = (
        f"At {ent['name']}, management and staff operate under formal employment agreements. In standard South African practice, what defines "
        "the reciprocal interrelationship between EMPLOYER and EMPLOYEE in the micro environment?"
    )

    options = [
        "Employees depend on the employer for fair remuneration, safe working conditions, and training, while the employer depends on employees to perform duties diligently to achieve enterprise goals.",
        "Employees have full unilateral authority to dissolve the company without the consent of registered shareholders.",
        "Employers are legally exempt from paying salaries whenever monthly weather conditions are rainy.",
        "Employees are permitted to confiscate factory equipment for personal domestic use without managerial approval.",
    ]
    correct_index = 0

    explanation = (
        "The employer-employee relationship is reciprocal: workers provide labour, skills, and dedication to produce goods and services, "
        "while employers provide agreed remuneration, statutory safety protections, respectful treatment, and skills development."
    )
    marking_points = [
        "Identifies employee provision of productive labour and performance of duties (1 mark).",
        "Identifies employer obligations: remuneration, safe conditions, and training (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MICRO")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="employer_employee_reciprocity",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_10(seed: int) -> Dict[str, Any]:
    """10_micro_employee_consultation_strategy: Management consulting employees when formulating operational strategies."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "10_micro_employee_consultation_strategy"

    prompt = (
        f"Before introducing automated inventory tracking, the general manager at {ent['name']} holds consultative workshops with shop-floor operators. "
        "Why is consulting employees during operational strategy formulation vital for enterprise success?"
    )

    options = [
        "It harnesses valuable front-line operational insights, reduces worker resistance to change, and boosts employee motivation and commitment.",
        "It allows employees to vote to abolish all customer invoicing and credit control policies.",
        "It transfers all legal liability for corporate tax evasion directly onto junior factory workers.",
        "It eliminates the need for management to maintain formal accounting records.",
    ]
    correct_index = 0

    explanation = (
        "Consulting employees taps into their practical front-line knowledge of production bottlenecks. It fosters a culture of trust, "
        "reduces workplace anxiety toward new technologies, and increases worker commitment to achieving business objectives."
    )
    marking_points = [
        "Explains that employee consultation leverages shop-floor insights (1 mark).",
        "Identifies benefits: reduced resistance to change and higher morale and buy-in (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MICRO")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="employee_consultation_value",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_11(seed: int) -> Dict[str, Any]:
    """11_micro_organisational_culture_shared_values: Organisational culture and shared ethical values driving engagement."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "11_micro_organisational_culture_shared_values"

    prompt = (
        f"{ent['name']} promotes an organisational culture grounded in teamwork, integrity, and client responsiveness. "
        "How does a positive organisational culture influence the interrelationship among internal staff?"
    )

    options = [
        "It establishes shared values, ethical standards, and behavioral norms that guide staff interactions, foster collaboration, and minimize friction.",
        "It legally compels all retail competitors in the province to immediately cease trading operations.",
        "It allows administrative staff to set personal hourly wage rates without executive authorization.",
        "It automatically exempts the business from complying with national environmental protection laws.",
    ]
    correct_index = 0

    explanation = (
        "Organisational culture consists of the shared values, beliefs, and norms of an enterprise. A strong, positive culture "
        "aligns staff behavior across departments, promotes cooperative teamwork, and builds high morale and performance."
    )
    marking_points = [
        "Defines organisational culture as shared values, beliefs, and behavioral norms (1 mark).",
        "Explains its role in harmonising interdepartmental collaboration and reducing conflict (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MICRO")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="organisational_culture_role",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_12(seed: int) -> Dict[str, Any]:
    """12_micro_vision_mission_alignment_departments: Cascading vision and mission into departmental objectives."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "12_micro_vision_mission_alignment_departments"

    prompt = (
        f"The board of {ent['name']} updates its corporate vision to become 'South Africa's most eco-friendly manufacturer'. "
        "How should this vision statement interrelate with individual operational departments?"
    )

    options = [
        "Each department must translate the overarching vision into specific operational targets (e.g. Purchasing sources recycled inputs, Production cuts waste).",
        "Only the General Management office needs to know the vision, while other departments ignore corporate direction.",
        "The vision statement automatically replaces all employee employment contracts and wage agreements.",
        "The vision requires the immediate shutdown of all marketing and advertising operations.",
    ]
    correct_index = 0

    explanation = (
        "The vision and mission provide overarching purpose. To be effective, they must cascade into actionable, aligned departmental goals: "
        "Purchasing buys sustainable raw materials, Production adopts lean waste reduction, and Marketing highlights eco-friendly credentials."
    )
    marking_points = [
        "Explains cascading corporate vision and mission into departmental operational goals (1 mark).",
        "Gives practical examples across functions (purchasing sustainable inputs, reducing production waste) (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="General Management")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="vision_mission_cascading",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_13(seed: int) -> Dict[str, Any]:
    """13_micro_interdepartmental_friction_resolution: Mitigating friction between departments (e.g. sales vs credit control)."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "13_micro_interdepartmental_friction_resolution"

    prompt = (
        f"At {ent['name']}, the Marketing sales team wants to grant credit to all new customers to boost sales volume, "
        "while the Financial credit control team blocks accounts due to high default risks. How should management resolve this interdepartmental friction?"
    )

    options = [
        "Establish joint credit-risk criteria and clear communication channels to balance revenue growth with liquidity and bad debt protection.",
        "Permanently shut down the marketing department so that no new customer orders can be placed.",
        "Instruct the financial department to eliminate all credit checking procedures and approve 100% of applications.",
        "Allow sales staff to physically seize factory raw materials and sell them directly on street corners.",
    ]
    correct_index = 0

    explanation = (
        "Interdepartmental friction is common between aggressive sales targets and prudent credit risk management. "
        "Management must align both functions through balanced credit-vetting guidelines that maximize sales without compromising enterprise liquidity."
    )
    marking_points = [
        "Identifies conflicting departmental objectives (sales growth vs credit risk mitigation) (1 mark).",
        "Recommends joint policy alignment and clear communication to balance growth and cash solvency (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Financial")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="interdepartmental_conflict_resolution",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analysing",
    )


def build_subskill_14(seed: int) -> Dict[str, Any]:
    """14_micro_resource_allocation_synergy: Synergistic deployment of human, physical, financial, and tech resources."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "14_micro_resource_allocation_synergy"

    prompt = (
        f"{ent['leader']}, general manager of {ent['name']}, balances human, physical, financial, and technological resources. "
        "What does resource SYNERGY in the micro environment mean for enterprise productivity?"
    )

    options = [
        "Combining diverse resources in a coordinated manner produces greater total output and efficiency than operating resources in isolation.",
        "Investing 100% of company capital in office furniture while terminating all employee salaries.",
        "Allowing machines to operate without human operators, maintenance funding, or electricity.",
        "Operating with zero financial working capital by relying exclusively on employee personal bank accounts.",
    ]
    correct_index = 0

    explanation = (
        "Synergy occurs when the whole is greater than the sum of its parts ('2 + 2 = 5'). Combining skilled employees (human), "
        "modern machinery (physical/technological), and sound budgeting (financial) maximizes operational productivity."
    )
    marking_points = [
        "Defines synergy as coordinated resource deployment producing greater combined output (1 mark).",
        "Explains the interdependency of human, physical, financial, and tech resources (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MICRO")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="resource_synergy_concept",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_15(seed: int) -> Dict[str, Any]:
    """15_micro_assembly_sequential_workflow_handoff: Sequential workflow handoffs in manufacturing."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "15_micro_assembly_sequential_workflow_handoff"

    prompt = (
        f"In the factory workshops of {ent['name']}, raw metal parts are cut, then transferred to welding, painting, "
        "and finally quality testing. How does this sequential workflow demonstrate internal interrelationship?"
    )

    options = [
        "Each stage in the production workflow depends entirely on the timely delivery and quality of the preceding stage's output.",
        "The painting section can complete finished products before raw metal parts are cut or welded.",
        "Quality testing is conducted before raw materials are purchased or delivered to the factory.",
        "Assembly stages operate completely independently with zero physical connection between workstations.",
    ]
    correct_index = 0

    explanation = (
        "Manufacturing workflows are sequential: errors, delays, or defects at an early stage (cutting, welding) cascade down the "
        "line, halting subsequent operations (painting, testing) and causing overall production bottlenecks."
    )
    marking_points = [
        "Explains sequential dependency where subsequent stages rely on outputs of earlier stages (1 mark).",
        "Identifies risk of bottlenecks and defect transmission along the assembly line (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Production")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="workflow_dependency_handoff",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_16(seed: int) -> Dict[str, Any]:
    """16_micro_market_boundary_extent_of_control: Extent of control over micro vs limited influence over market."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "16_micro_market_boundary_extent_of_control"

    prompt = (
        f"Referring to the concentric environments diagram, compare the extent of control {ent['name']} has over the "
        "MICRO environment versus the MARKET environment."
    )

    options = [
        "The business exercises full operational control (100%) over the micro environment, but has only limited control or influence over the market environment.",
        "The business has zero control over its internal departments, but exercises 100% absolute control over market competitors and consumer choices.",
        "The business has exactly the same degree of full control over both internal employees and external wholesale suppliers.",
        "The business has no control over either environment, being entirely powerless to hire staff or advertise goods.",
    ]
    correct_index = 0

    explanation = (
        "A foundational principle in CAPS Business Studies: an enterprise has full control over internal micro features "
        "(management, business functions, budgets), but only limited control/influence over market elements (suppliers, customers, competitors)."
    )
    marking_points = [
        "Identifies full control (100%) over internal micro environment (1 mark).",
        "Identifies limited control / influence over market environment role-players (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="extent_of_control_distinction",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_17(seed: int) -> Dict[str, Any]:
    """17_business_consumer_reciprocal_dependence: Reciprocal dependence between business and consumers."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "17_business_consumer_reciprocal_dependence"

    prompt = (
        f"under standard South African principles Section 5.2, what is the core RECIPROCAL relationship between {ent['name']} "
        "and its consumers in the market environment?"
    )

    options = [
        "Consumers depend on the business to provide quality goods and services to satisfy their needs, while the business depends on consumers for sales revenue to survive.",
        "Consumers work full-time on the factory assembly line without pay, while the business provides free housing.",
        "The business has statutory authority to fine consumers who choose to buy from competitor retail stores.",
        "Consumers determine statutory national repo interest rates for commercial banking institutions.",
    ]
    correct_index = 0

    explanation = (
        "Businesses and consumers depend reciprocally on each other: consumers rely on business output to satisfy their needs and wants, "
        "while businesses rely on consumer patronage and purchases for revenue, cash flow, and commercial survival."
    )
    marking_points = [
        "Explains consumer reliance on business for goods and services satisfying needs (1 mark).",
        "Explains business reliance on consumer purchases for revenue and survival (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="consumer_business_reciprocity",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_18(seed: int) -> Dict[str, Any]:
    """18_consumer_quality_expectations_customer_base: Producing high quality to maintain and expand customer base."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "18_consumer_quality_expectations_customer_base"

    prompt = (
        f"To retain retail market share against competitors, {ent['name']} institutes stringent quality audits on its product line. "
        "Why is delivering consistently high product quality critical in the market environment?"
    )

    options = [
        "High quality satisfies consumer expectations, builds brand loyalty, prevents costly customer returns, and protects enterprise market share.",
        "Delivering high quality guarantees that municipal councils will permanently waive all factory property taxes.",
        "Consistently high quality allows businesses to trade without registering with the South African Revenue Service.",
        "High quality forces competitors to automatically shut down their factories within thirty days.",
    ]
    correct_index = 0

    explanation = (
        "Without consumers, a business cannot survive. Consistently high quality meets or exceeds consumer expectations, "
        "builds repeat brand loyalty, generates positive word-of-mouth, and protects the customer base against rival products."
    )
    marking_points = [
        "Explains consistent quality as the foundation of customer retention and brand loyalty (1 mark).",
        "Links quality satisfaction to defense of market share and revenue continuity (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="quality_customer_base_link",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_19(seed: int) -> Dict[str, Any]:
    """19_marketing_continuous_market_research: Continuous market research identifying shifting customer preferences."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "19_marketing_continuous_market_research"

    prompt = (
        f"Consumer purchasing preferences are constantly shifting toward eco-friendly products. Why must the Marketing "
        f"department at {ent['name']} conduct continuous market research in the market environment?"
    )

    options = [
        "To systematically identify changing consumer needs and competitor trends, allowing the enterprise to adapt product offerings before losing market share.",
        "To gather confidential credit card PIN codes from unsuspecting shoppers in retail malls.",
        "To determine the corporate income tax rates payable to National Treasury.",
        "To force wholesale suppliers to provide raw materials free of charge.",
    ]
    correct_index = 0

    explanation = (
        "Consumer tastes, spending power, and lifestyle habits evolve continuously. Regular market research tracks these trends, "
        "enabling management to adjust product designs, packaging, and marketing strategies ahead of competitors."
    )
    marking_points = [
        "Explains purpose of continuous market research: identifying shifting needs and trends (1 mark).",
        "Links market research to proactive product adaptation and competitive preservation (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Marketing")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="market_research_strategic_role",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_20(seed: int) -> Dict[str, Any]:
    """20_public_relations_customer_retention_goodwill: PR preserving brand image, ethical credibility, and customer loyalty."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "20_public_relations_customer_retention_goodwill"

    prompt = (
        f"A viral social media rumour falsely claims that {ent['name']} uses toxic chemicals in its products. "
        "How does the Public Relations function manage this crisis to protect customer loyalty in the market environment?"
    )

    options = [
        "PR issues verified independent laboratory safety certificates, communicates transparently via media releases, and restores stakeholder brand trust.",
        "PR hires private security guards to confiscate mobile phones from all members of the general public.",
        "PR ignores all public inquiries and deletes the company's official registered website permanently.",
        "PR files criminal charges against the Minister of Employment and Labour in the International Criminal Court.",
    ]
    correct_index = 0

    explanation = (
        "PR protects brand equity during crises. Transparent communication, third-party laboratory evidence, and prompt stakeholder "
        "engagement reassure loyal consumers, dispel rumours, and safeguard long-term enterprise reputation."
    )
    marking_points = [
        "Identifies PR's role in transparent communication and stakeholder reassurance during crises (1 mark).",
        "Explains restoration of public brand trust to maintain customer loyalty and market share (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Public Relations")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="pr_crisis_brand_protection",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_21(seed: int) -> Dict[str, Any]:
    """21_business_supplier_supply_chain_dependence: Dependency on suppliers for raw materials and inputs."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "21_business_supplier_supply_chain_dependence"

    prompt = (
        f"{ent['name']} depends on {ent['supplier']} for raw material inputs. What is the commercial consequence "
        "if an enterprise fails to maintain a dependable relationship with its suppliers in the market environment?"
    )

    options = [
        "Supply shortages and delivery delays occur, causing factory shutdowns, missed customer order deadlines, and lost sales revenue.",
        "The South African Reserve Bank immediately raises repo interest rates by five percentage points.",
        "The enterprise is automatically exempted from paying company tax to the South African Revenue Service.",
        "Competitors are legally compelled to supply raw materials to the business free of charge.",
    ]
    correct_index = 0

    explanation = (
        "Without raw materials from suppliers, an enterprise cannot manufacture goods. Strained supplier relationships lead to "
        "supply shortages, factory downtime, unfulfilled customer orders, and severe brand damage."
    )
    marking_points = [
        "Explains dependency on suppliers for essential manufacturing inputs (1 mark).",
        "Identifies negative outcomes of supplier breakdown: stockouts, idle factories, lost sales (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="supplier_dependence_vulnerability",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_22(seed: int) -> Dict[str, Any]:
    """22_supplier_reliability_criteria_four_rights: Criteria for reliable suppliers (right quality, quantity, price, time)."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "22_supplier_reliability_criteria_four_rights"

    prompt = (
        f"When evaluating procurement tenders for {ent['name']}, the purchasing officer applies CAPS supplier reliability criteria. "
        "Which combination correctly identifies the 'Four Rights' of a reliable supplier?"
    )

    options = [
        "Supplying inputs of the right quality, in the right quantity, at the right price, delivered at the right time.",
        "Supplying inputs on the right weekday, to the right political party, under the right weather, with the right logo.",
        "Providing goods with the right discount, to the right municipal councillor, using the right currency, on credit.",
        "Delivering goods with the right packaging, to the right competitor, with the right warranty, without invoices.",
    ]
    correct_index = 0

    explanation = (
        "under standard South African principles Section 5.2, a reliable supplier is one that consistently delivers raw materials of the right quality, "
        "in the right quantity, at the right price, and delivered at the right time."
    )
    marking_points = [
        "Identifies all four CAPS supplier criteria: right quality, quantity, price, and time (2 marks).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Purchasing")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="four_rights_supplier_criteria",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_23(seed: int) -> Dict[str, Any]:
    """23_supplier_relationship_prompt_payment_trust: Honoring prompt payment terms to preserve supplier goodwill."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "23_supplier_relationship_prompt_payment_trust"

    prompt = (
        f"{ent['name']} ensures that all monthly invoices from {ent['supplier']} are paid strictly within agreed 30-day terms. "
        "What strategic advantage does prompt invoice settlement secure for the enterprise?"
    )

    options = [
        "It builds mutual trust, secures preferential delivery scheduling during supply shortages, and preserves valuable credit terms.",
        "It eliminates the enterprise's legal obligation to submit annual financial tax returns to SARS.",
        "It allows the enterprise to legally confiscate the supplier's delivery fleet without compensation.",
        "It forces the supplier to sell its manufacturing assets to the enterprise at book value.",
    ]
    correct_index = 0

    explanation = (
        "Honoring payment commitments builds credibility and goodwill. Suppliers prioritize reliable payers when raw materials "
        "are scarce, offer early settlement cash discounts, and grant extended commercial credit lines."
    )
    marking_points = [
        "Explains that prompt payment fosters supplier trust and loyalty (1 mark).",
        "Identifies benefits: priority delivery during shortages, cash discounts, trade credit (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="prompt_payment_supplier_goodwill",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_24(seed: int) -> Dict[str, Any]:
    """24_supplier_long_term_contracts_bulk_discount: Long-term supply contracts and bulk purchasing discounts."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "24_supplier_long_term_contracts_bulk_discount"

    prompt = (
        f"To hedge against volatile commodity price fluctuations, {ent['name']} signs a two-year bulk supply agreement with {ent['supplier']}. "
        "How does entering into long-term bulk supply contracts benefit both parties in the market environment?"
    )

    options = [
        "It guarantees fixed input prices and volume discounts for the buyer while providing guaranteed sales volume and cash flow stability for the supplier.",
        "It completely dissolves both companies into a single state-owned national monopoly.",
        "It prevents all other businesses in the country from ever purchasing similar raw materials.",
        "It eliminates all transport and shipping expenses across international ocean waters.",
    ]
    correct_index = 0

    explanation = (
        "Long-term bulk contracts provide a win-win relationship: the buyer locks in bulk discounts and predictable raw material "
        "costs, while the supplier gains guaranteed demand, production stability, and predictable forward cash flows."
    )
    marking_points = [
        "Explains buyer benefits: price stability, cost predictability, bulk purchase discounts (1 mark).",
        "Explains supplier benefits: guaranteed sales volume, production scheduling, forward cash flow (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="long_term_contract_synergy",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_25(seed: int) -> Dict[str, Any]:
    """25_business_intermediary_role_distribution_link: Intermediaries as the link between producer and consumer."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "25_business_intermediary_role_distribution_link"

    prompt = (
        f"{ent['name']} utilizes the distribution services of {ent['intermediary']} to deliver products across South Africa. "
        "Under CAPS Section 5.2, what is the primary role of INTERMEDIARIES in the market environment?"
    )

    options = [
        "They bridge the physical, geographic, and temporal gap between producers and consumers by storing, transporting, and selling goods to end-users.",
        "They set national statutory company taxation rates and collect customs import tariffs for SARS.",
        "They directly assemble components on the manufacturing factory floor when production lines run behind schedule.",
        "They formulate national educational curricula for public secondary schools.",
    ]
    correct_index = 0

    explanation = (
        "Intermediaries (wholesalers, retailers, transport freight services, agents, brokers) serve as the essential distribution "
        "channel linking manufacturers with end consumers across diverse geographic locations."
    )
    marking_points = [
        "Defines intermediaries as the vital distribution link connecting producers and consumers (1 mark).",
        "Lists examples: wholesalers, retailers, transport logistics providers, commission agents (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="intermediary_distribution_role",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


# Master registry mapping for Archetypes 01–25
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_micro_internal_interdependence_concept": build_subskill_01,
    "02_micro_functions_interdependence_radial": build_subskill_02,
    "03_micro_general_management_administration_link": build_subskill_03,
    "04_micro_production_purchasing_coordination": build_subskill_04,
    "05_micro_marketing_production_feedback_loop": build_subskill_05,
    "06_micro_human_resources_departmental_staffing": build_subskill_06,
    "07_micro_financial_function_capital_allocation": build_subskill_07,
    "08_micro_public_relations_marketing_alignment": build_subskill_08,
    "09_micro_employer_employee_reciprocal_relationship": build_subskill_09,
    "10_micro_employee_consultation_strategy": build_subskill_10,
    "11_micro_organisational_culture_shared_values": build_subskill_11,
    "12_micro_vision_mission_alignment_departments": build_subskill_12,
    "13_micro_interdepartmental_friction_resolution": build_subskill_13,
    "14_micro_resource_allocation_synergy": build_subskill_14,
    "15_micro_assembly_sequential_workflow_handoff": build_subskill_15,
    "16_micro_market_boundary_extent_of_control": build_subskill_16,
    "17_business_consumer_reciprocal_dependence": build_subskill_17,
    "18_consumer_quality_expectations_customer_base": build_subskill_18,
    "19_marketing_continuous_market_research": build_subskill_19,
    "20_public_relations_customer_retention_goodwill": build_subskill_20,
    "21_business_supplier_supply_chain_dependence": build_subskill_21,
    "22_supplier_reliability_criteria_four_rights": build_subskill_22,
    "23_supplier_relationship_prompt_payment_trust": build_subskill_23,
    "24_supplier_long_term_contracts_bulk_discount": build_subskill_24,
    "25_business_intermediary_role_distribution_link": build_subskill_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

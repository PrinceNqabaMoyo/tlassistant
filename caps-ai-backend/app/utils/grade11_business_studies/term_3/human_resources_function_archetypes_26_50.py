"""Grade 11 Business Studies - Term 3 - Topic 14: Introduction to the human resources function.
Archetypes 26–50: Induction, placement, salary determination, statutory deductions, fringe benefits, legislation (LRA, BCEA, EEA, COIDA), and synthesis.

Strictly compliant with:
- 6-Pillar Generator Contract
- 25 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
- 100% Deterministic execution via random.Random(seed)
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_business_studies.term_3.human_resources_function_common import (
    ENTERPRISE_HR_BANK,
    build_job_analysis_split_svg,
    build_recruitment_and_selection_funnel_svg,
    build_salary_deductions_waterfall_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 26–50
# ---------------------------------------------------------------------------

def build_26_meaning_and_objectives_of_employee_induction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"{company} conducts a formal induction program for all newly appointed employees. "
        "Which statement correctly defines employee induction and highlights its primary objective?"
    )
    correct = "The structured orientation process of welcoming and integrating new employees into the organization, familiarizing them with policies, culture, facilities, and colleagues."
    distractors = [
        "The unilateral termination of employment contracts due to misconduct or poor operational performance.",
        "A formal disciplinary hearing held at the CCMA to resolve collective bargaining disputes.",
        "An annual calculation of corporate income tax submitted to the South African Revenue Service.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="26_meaning_and_objectives_of_employee_induction",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Induction is the formal orientation process where new employees are introduced to their work environment, colleagues, "
            "organizational culture, safety regulations, and operational procedures to help them settle in comfortably and quickly."
        ),
        hints=[
            "Induction is an orientation and welcoming process for new recruits.",
            "It familiarizes newcomers with the workspace, culture, safety rules, and colleagues.",
            "It is not a disciplinary hearing or financial audit.",
        ],
        misconception_tags=["confuses_induction_with_dismissal", "confuses_induction_with_disciplinary_hearing"],
        svg_diagram=svg,
    )


def build_27_components_of_effective_induction_program(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"When structuring an effective induction program at {company}, which combination of activities should HR include?"
    )
    correct = "Tour of facilities, introduction to team members and mentors, briefing on safety and emergency procedures, review of employment conditions and company policies, and role-specific training."
    distractors = [
        "Demanding immediate payment of recruitment agency fees from the employee's personal bank account.",
        "Requiring the new employee to work unassisted on high-voltage machinery without any safety briefing.",
        "Conducting an exit interview and requesting immediate surrender of company identification badges.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="27_components_of_effective_induction_program",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A comprehensive induction covers a physical tour of facilities, introductions to supervisors and team members, "
            "clarification of safety procedures, review of company values and policies, and initial job expectations."
        ),
        hints=[
            "Induction should cover physical surroundings, team introductions, safety rules, and policies.",
            "It prepares the newcomer safely and socially for their new job.",
            "Exit interviews occur at the end of employment, not during induction.",
        ],
        misconception_tags=["omits_safety_training_from_induction", "confuses_induction_with_exit_interviews"],
        svg_diagram=svg,
    )


def build_28_benefits_of_induction_for_business_and_employee(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"How does an effective induction program benefit both {company} and the newly appointed employee?"
    )
    correct = "It reduces anxiety and confusion for the employee, accelerates productivity, minimizes costly early resignations, and builds long-term organizational commitment."
    distractors = [
        "It eliminates the need for the enterprise to ever pay salaries or provide medical aid.",
        "It guarantees that the employee will never require any further professional skills training.",
        "It transfers all operational legal liabilities directly onto the new employee's personal estate.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="28_benefits_of_induction_for_business_and_employee",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Induction benefits employees by relieving initial workplace stress and clarifying expectations. "
            "It benefits the employer by lowering early turnover, avoiding preventable mistakes, and speeding up time-to-productivity."
        ),
        hints=[
            "Think about how feeling welcomed reduces a newcomer's stress.",
            "Proper orientation reduces mistakes and early staff turnover.",
            "It accelerates the learning curve so employees become productive faster.",
        ],
        misconception_tags=["assumes_induction_replaces_continuous_training", "underestimates_retention_benefits"],
        svg_diagram=svg,
    )


def build_29_meaning_and_principles_of_employee_placement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"Following selection and induction, {company} carries out employee placement. "
        "What is the definition and core principle of employee placement?"
    )
    correct = "Assigning the appointed individual to a specific job position and work team where their qualifications, skills, and personality match the requirements of the role."
    distractors = [
        "Transferring an employee randomly across ten different departments each week without training.",
        "Submitting an insurance claim for damaged manufacturing tools under corporate insurance policies.",
        "Dismissing existing personnel to ensure vacant workstations remain empty.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="29_meaning_and_principles_of_employee_placement",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Placement is the process of matching the appointed candidate's skills, qualifications, and personality to the specific "
            "operational demands and work culture of the designated post, ensuring maximum job satisfaction and performance."
        ),
        hints=[
            "Placement matches the right person to the right job.",
            "It aligns candidate capabilities with role demands and team dynamics.",
            "It ensures skills are fully utilized where they add the most value.",
        ],
        misconception_tags=["confuses_placement_with_arbitrary_rotation", "underestimates_skill_matching_importance"],
        svg_diagram=svg,
    )


def build_30_placement_procedure_matching_skills_to_roles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    hr_manager = sc["hr_manager"]
    company = sc["company"]

    prompt = (
        f"When executing the placement procedure at {company}, which action should {hr_manager} take to ensure optimal placement?"
    )
    correct = "Outline specific responsibilities clearly, explain performance expectations and KPIs, assign a supportive mentor or supervisor, and monitor initial adjustment."
    distractors = [
        "Leave the new employee unassisted in an empty office without any explanation of their duties.",
        "Demand that the employee immediately draft the company's 10-year corporate investment strategy on day one.",
        "Instruct the employee to secretly report on colleagues' private conversations to executive management.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="30_placement_procedure_matching_skills_to_roles",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The placement procedure requires communicating exact job duties, clarifying performance metrics (KPIs), "
            "partnering the employee with a supervisor or mentor, and providing ongoing support during initial settling-in."
        ),
        hints=[
            "Effective placement provides role clarity, performance expectations, and mentor guidance.",
            "New employees need clear expectations to thrive.",
            "Monitoring adjustment helps identify early training needs.",
        ],
        misconception_tags=["assumes_placement_requires_no_managerial_support", "neglects_role_clarification"],
        svg_diagram=svg,
    )


def build_31_piecemeal_salary_determination_system(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"In certain production divisions at {company}, workers are remunerated according to a piecemeal salary determination system. "
        "Which statement accurately explains how piecemeal remuneration functions?"
    )
    correct = "Workers are paid according to the number of acceptable units or items produced, directly linking earnings to individual productivity."
    distractors = [
        "Workers receive a fixed monthly salary regardless of how many units they produce or whether they report to work.",
        "Workers are compensated exclusively with company equity shares that cannot be cashed out for fifty years.",
        "Workers are paid strictly according to the number of hours they spend sitting in the factory canteen.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_salary_deductions_waterfall_svg(seed)
    return make_6pillar_question(
        subskill_id="31_piecemeal_salary_determination_system",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Under a piecemeal (piece-rate) system, remuneration is directly tied to output volume: employees earn a predetermined "
            "rate per finished item or unit produced, incentivizing higher productivity and speed."
        ),
        hints=[
            "Piecemeal means pay per piece or unit produced.",
            "Earnings depend directly on the volume of output completed.",
            "It is common in manufacturing, agriculture, and garment production.",
        ],
        misconception_tags=["confuses_piecemeal_with_fixed_monthly_salary", "confuses_output_pay_with_hours_worked"],
        svg_diagram=svg,
    )


def build_32_time_related_salary_determination_system(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"Administrative and technical personnel at {company} are compensated using a time-related salary determination system. "
        "How is remuneration calculated under a time-related system?"
    )
    correct = "Remuneration is calculated based on the amount of time worked (per hour, day, week, or month), regardless of the exact number of units produced."
    distractors = [
        "Remuneration is determined solely by rolling dice at the end of each calendar month.",
        "Workers receive payment only if total factory output exceeds 100,000 units per shift.",
        "Payment is calculated based on the physical weight of manufactured steel scrap generated.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_salary_deductions_waterfall_svg(seed)
    return make_6pillar_question(
        subskill_id="32_time_related_salary_determination_system",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "In a time-related system (wages or monthly salaries), employees are remunerated for the duration of time spent on duty "
            "(e.g., R50 per hour or R25,000 per month), providing stable and predictable income."
        ),
        hints=[
            "Time-related remuneration is based on hours, days, or months worked.",
            "It is the standard model for salaried staff, administrative personnel, and professionals.",
            "It provides steady, predictable income rather than fluctuating with unit output.",
        ],
        misconception_tags=["confuses_time_related_with_piecemeal", "assumes_salaried_staff_are_paid_per_unit"],
        svg_diagram=svg,
    )


def build_33_distinguishing_piecemeal_vs_time_related_remuneration(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"Management at {company} evaluates the trade-offs between piecemeal and time-related remuneration systems. "
        "Which statement correctly compares the practical characteristics of these two salary systems?"
    )
    correct = "Piecemeal directly motivates volume of output but may compromise product quality, while time-related provides income security and supports careful quality work but may lack direct speed incentives."
    distractors = [
        "Piecemeal is illegal under all circumstances in South Africa, while time-related is voluntary.",
        "Piecemeal pays workers for sleeping on duty, while time-related pays only for items sold in retail shops.",
        "Both systems calculate remuneration using the exact same mathematical formula based solely on company profits.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_salary_deductions_waterfall_svg(seed)
    return make_6pillar_question(
        subskill_id="33_distinguishing_piecemeal_vs_time_related_remuneration",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Piecemeal incentivizes high output speed, but workers might rush and compromise quality. "
            "Time-related systems emphasize quality, thoroughness, and steady service, but require supervision to ensure consistent productivity."
        ),
        hints=[
            "Piecemeal focuses on output volume; workers might sacrifice quality for quantity.",
            "Time-related focuses on hours on the job, offering income stability.",
            "Consider the impact of each on worker speed versus craftsmanship quality.",
        ],
        misconception_tags=["assumes_piecemeal_always_guarantees_high_quality", "overlooks_supervisory_needs_in_time_related"],
        svg_diagram=svg,
    )


def build_34_gross_salary_vs_net_take_home_salary(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"A new employee at {company} reviews their first monthly payslip. "
        "Which statement correctly distinguishes between Gross Salary and Net Salary?"
    )
    correct = "Gross salary is the total remuneration earned before any deductions are subtracted, while net salary is the actual take-home pay deposited after statutory and voluntary deductions."
    distractors = [
        "Gross salary is the money left over after taxes, while net salary is the total company revenue before payroll expenses.",
        "Gross salary applies only to casual workers, while net salary applies only to company directors.",
        "Gross salary and net salary are always identical because deductions are prohibited in South Africa.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_salary_deductions_waterfall_svg(seed)
    return make_6pillar_question(
        subskill_id="34_gross_salary_vs_net_take_home_salary",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Gross salary represents the total compensation package (basic pay, allowances, overtime) before deductions. "
            "Net salary (take-home pay) is what remains after subtracting statutory taxes (PAYE, UIF) and voluntary deductions (medical aid, pension)."
        ),
        hints=[
            "Gross is the total earnings before anything is taken off.",
            "Net is the actual cash that lands in the worker's bank account.",
            "Formula: Net Salary = Gross Salary - Total Deductions.",
        ],
        misconception_tags=["inverts_gross_and_net_salary", "believes_deductions_are_optional_for_employers"],
        svg_diagram=svg,
    )


def build_35_statutory_deductions_paye_income_tax(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"The payroll department at {company} deducts Pay-As-You-Earn (PAYE) from employee remuneration each month. "
        "What is the statutory nature and legal purpose of the PAYE deduction in South Africa?"
    )
    correct = "It is a mandatory statutory personal income tax deducted by the employer from employee earnings and paid directly to SARS based on progressive tax tables."
    distractors = [
        "It is a voluntary tip paid to the employer to thank them for providing workplace facilities.",
        "It is an optional insurance policy that pays out when an employee buys a private residential home.",
        "It is an illegal deduction that employers use to fund executive overseas holiday trips.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_salary_deductions_waterfall_svg(seed)
    return make_6pillar_question(
        subskill_id="35_statutory_deductions_paye_income_tax",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "PAYE is a statutory deduction mandated by the Income Tax Act. Employers are legally obligated to deduct personal income tax "
            "from employees' monthly taxable remuneration and remit it directly to the South African Revenue Service (SARS)."
        ),
        hints=[
            "PAYE stands for Pay-As-You-Earn.",
            "It is personal income tax collected by employers on behalf of SARS.",
            "It is compulsory by law (statutory), not voluntary.",
        ],
        misconception_tags=["treats_paye_as_voluntary_deduction", "confuses_paye_with_employer_profit"],
        svg_diagram=svg,
    )


def build_36_statutory_deductions_uif_unemployment_insurance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"Under South African labour legislation, how is the Unemployment Insurance Fund (UIF) contribution calculated and paid by {company}?"
    )
    correct = "A total contribution of 2% of the employee's remuneration, split equally: 1% deducted from the employee's salary and 1% contributed by the employer."
    distractors = [
        "A 15% flat deduction taken entirely from the employee's salary with zero employer contribution.",
        "A voluntary annual donation of R500 paid only if the employee chooses to participate in union activities.",
        "A 50% deduction paid directly into the personal bank accounts of company directors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_salary_deductions_waterfall_svg(seed)
    return make_6pillar_question(
        subskill_id="36_statutory_deductions_uif_unemployment_insurance",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "UIF requires a mandatory 2% monthly contribution: 1% is deducted from the employee's gross remuneration, "
            "and 1% is contributed by the employer, up to the statutory earnings threshold. It provides short-term relief during unemployment, maternity, or illness."
        ),
        hints=[
            "UIF totals 2% of remuneration.",
            "It is shared equally: 1% from the worker, 1% from the company.",
            "It provides social security safety nets during unemployment, maternity, and illness.",
        ],
        misconception_tags=["assumes_employee_pays_full_2_percent", "confuses_uif_with_provident_fund"],
        svg_diagram=svg,
    )


def build_37_statutory_deductions_sdl_skills_development_levy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"Which statement correctly describes the Skills Development Levy (SDL) paid by {company} to SARS?"
    )
    correct = "A 1% levy calculated on the total payroll, paid entirely by the employer to fund national SETA skills development programs, and NEVER deducted from employee salaries."
    distractors = [
        "A 5% deduction subtracted directly from every employee's monthly basic pay to build public schools.",
        "A voluntary lottery ticket purchased monthly by workers to win industrial machinery prizes.",
        "An annual fine imposed only on businesses that fail to export manufactured goods overseas.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_salary_deductions_waterfall_svg(seed)
    return make_6pillar_question(
        subskill_id="37_statutory_deductions_sdl_skills_development_levy",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Skills Development Levy (SDL) is paid 100% by the employer (1% of total payroll for qualifying employers). "
            "It is never deducted from employee salaries and funds sectoral education and training authorities (SETAs)."
        ),
        hints=[
            "SDL is an employer contribution, not an employee deduction.",
            "It is 1% of total payroll paid to SARS for SETA training programs.",
            "Deducting SDL from an employee's payslip is illegal.",
        ],
        misconception_tags=["believes_sdl_is_deducted_from_employee_pay", "confuses_sdl_with_personal_income_tax"],
        svg_diagram=svg,
    )


def build_38_non_statutory_voluntary_deductions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"A worker at {company} examines their payslip and notices deductions for medical aid and pension fund contributions. "
        "What characterizes these non-statutory deductions?"
    )
    correct = "They are voluntary deductions that require the employee's explicit written consent, such as medical scheme contributions, retirement annuities, and trade union subscriptions."
    distractors = [
        "They are statutory taxes mandated by SARS that must be deducted regardless of employee agreement.",
        "They are illegal under all circumstances in South Africa and will result in the immediate arrest of the HR manager.",
        "They represent penalty fines imposed by the Department of Labour for arriving late at work.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_salary_deductions_waterfall_svg(seed)
    return make_6pillar_question(
        subskill_id="38_non_statutory_voluntary_deductions",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Non-statutory deductions are voluntary or contractual deductions that cannot be made without the employee's prior written permission. "
            "Examples include medical aid schemes, pension/provident funds, staff store accounts, and union dues."
        ),
        hints=[
            "Non-statutory deductions require written consent from the employee.",
            "They include medical aid, retirement funds, staff loans, and union subscriptions.",
            "Unlike PAYE and UIF, they are not mandatory government taxes.",
        ],
        misconception_tags=["confuses_voluntary_deductions_with_statutory_taxes", "assumes_employers_can_deduct_without_consent"],
        svg_diagram=svg,
    )


def build_39_employee_fringe_benefits_types_and_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"To attract scarce technical talent, {company} offers an attractive fringe benefits package. "
        "Which of the following represents authentic fringe benefits offered to employees?"
    )
    correct = "Pension and provident fund contributions, medical aid subsidies, company car/travel allowances, housing subsidies, and performance incentive bonuses."
    distractors = [
        "Deducting 50% of the employee's salary to finance the CEO's personal residential property.",
        "Mandatory 24-hour unpaid factory shifts during public holidays.",
        "Withholding all salary payments until the employee completes ten years of service.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_salary_deductions_waterfall_svg(seed)
    return make_6pillar_question(
        subskill_id="39_employee_fringe_benefits_types_and_purpose",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Fringe benefits are additional forms of compensation provided beyond basic wages, including employer contributions "
            "to retirement funds, medical schemes, housing allowances, motor vehicle subsidies, and wellness programs."
        ),
        hints=[
            "Fringe benefits supplement basic salary to increase total value for the employee.",
            "Common examples: medical aid subsidies, pension contributions, car allowances, and bonuses.",
            "They help attract and retain top performers.",
        ],
        misconception_tags=["confuses_fringe_benefits_with_wage_deductions", "assumes_fringe_benefits_are_unlawful"],
        svg_diagram=svg,
    )


def build_40_impact_of_fringe_benefits_on_motivation_and_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"The board of directors at {company} evaluates the business impact of expanding employee fringe benefits. "
        "What is the balanced strategic impact of offering comprehensive fringe benefits?"
    )
    correct = "It boosts employee loyalty, improves morale, and reduces staff turnover, but significantly increases operational wage costs and long-term financial liabilities."
    distractors = [
        "It eliminates all operational expenditure and enables the business to operate completely free of labour costs.",
        "It instantly triggers immediate factory strikes because employees resent receiving additional compensation.",
        "It automatically exempts the enterprise from all South African workplace safety regulations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_salary_deductions_waterfall_svg(seed)
    return make_6pillar_question(
        subskill_id="40_impact_of_fringe_benefits_on_motivation_and_costs",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Fringe benefits provide strong advantages (higher staff retention, enhanced motivation, competitive employer branding), "
            "balanced against the disadvantage of significantly increased enterprise overhead and continuous financial commitments."
        ),
        hints=[
            "Benefits raise morale and reduce expensive employee turnover.",
            "However, they represent significant ongoing costs for the business.",
            "Management must weigh recruitment appeal against budget sustainability.",
        ],
        misconception_tags=["overlooks_cost_liabilities_of_fringe_benefits", "assumes_benefits_cause_labour_strikes"],
        svg_diagram=svg,
    )


def build_41_implications_of_lra_labour_relations_act_on_hr(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"How does the Labour Relations Act (LRA No. 66 of 1995) directly impact human resources practices at {company}?"
    )
    correct = "It protects workers' constitutional rights to join trade unions, establishes collective bargaining frameworks, mandates fair dismissal procedures, and governs CCMA dispute resolution."
    distractors = [
        "It gives employers the legal right to ban all labour unions and lock workers inside factories during disputes.",
        "It determines the national price of consumer goods and regulates international exchange rates.",
        "It forces businesses to dismiss all permanent employees and replace them exclusively with foreign contract workers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="41_implications_of_lra_labour_relations_act_on_hr",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The LRA promotes economic development, social justice, and labour peace. For HR, it protects freedom of association, "
            "regulates trade union recognition, mandates workplace forums, and sets strict procedural and substantive fairness standards for dismissals."
        ),
        hints=[
            "The LRA governs collective labour relations, trade unions, and dispute resolution.",
            "It establishes the Commission for Conciliation, Mediation and Arbitration (CCMA).",
            "It enforces fair dismissal procedures (substantive and procedural fairness).",
        ],
        misconception_tags=["assumes_lra_allows_anti_union_blacklists", "confuses_lra_with_bcea"],
        svg_diagram=svg,
    )


def build_42_implications_of_bcea_basic_conditions_of_employment_act_on_hr(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"What is the core purpose and operational implication of the Basic Conditions of Employment Act (BCEA No. 75 of 1997) for {company}?"
    )
    correct = "It establishes mandatory minimum conditions of employment regarding working hours, overtime, meal intervals, leave entitlements, notice periods, and child labour prohibitions."
    distractors = [
        "It allows employers to negotiate sub-minimum contracts that pay workers below the national minimum wage.",
        "It sets corporate income tax rates for JSE-listed manufacturing corporations.",
        "It requires businesses to provide luxury company motor vehicles to all part-time casual workers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="42_implications_of_bcea_basic_conditions_of_employment_act_on_hr",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The BCEA sets the statutory baseline floor for employment conditions in South Africa. Contracts can offer better terms, "
            "but never less favourable conditions than those mandated by the BCEA regarding hours, leave, overtime, and termination."
        ),
        hints=[
            "The BCEA creates the legal safety net of minimum employment standards.",
            "It covers hours, leave, overtime, rest breaks, and termination notice.",
            "No employment contract can legally fall below BCEA minimums.",
        ],
        misconception_tags=["assumes_bcea_can_be_contractually_waived", "confuses_bcea_with_corporate_tax_law"],
        svg_diagram=svg,
    )


def build_43_bcea_regulation_of_working_hours_and_overtime(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"Under the BCEA, what statutory limits must {company} observe regarding maximum ordinary working hours and overtime work?"
    )
    correct = "A maximum of 45 ordinary hours per week (9 hours/day for 5-day week, 8 hours/day for 6-day week), with overtime strictly voluntary and capped at 10 hours per week paid at 1.5 times normal wage."
    distractors = [
        "A maximum of 80 ordinary hours per week with mandatory unpaid overtime whenever the manager demands it.",
        "Working hours are unlimited, and overtime must be compensated solely with free canteen beverages.",
        "Employees cannot work more than 10 hours per week under any circumstances in the manufacturing sector.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="43_bcea_regulation_of_working_hours_and_overtime",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Section 9 of the BCEA limits ordinary work to 45 hours weekly. Overtime must be agreed upon by mutual consent, "
            "cannot exceed 10 hours per week, and must be paid at 1.5 times normal wage rate (or double on Sundays/public holidays)."
        ),
        hints=[
            "BCEA ordinary hours limit: 45 hours per week.",
            "Overtime limit: 10 hours per week, paid at 1.5 times the normal rate.",
            "Sunday work must be compensated at double time unless it is part of ordinary scheduled shifts.",
        ],
        misconception_tags=["believes_overtime_can_be_mandatory_and_unpaid", "ignores_45_hour_statutory_threshold"],
        svg_diagram=svg,
    )


def build_44_bcea_leave_provisions_annual_sick_maternity_family(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"Which summary correctly reflects the minimum leave entitlements mandated by the BCEA for permanent employees at {company}?"
    )
    correct = "Annual leave of 21 consecutive days (or 1 day per 17 days worked), 30 or 36 days paid sick leave over a 3-year cycle, 4 consecutive months maternity leave, and 10 days parental leave."
    distractors = [
        "Employees are entitled to 90 days paid vacation leave annually and 12 months fully paid sick leave each year.",
        "Leave is prohibited during the first seven years of employment under South African labour law.",
        "Female workers forfeit their employment immediately upon becoming pregnant.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="44_bcea_leave_provisions_annual_sick_maternity_family",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "BCEA leave provisions include: 21 consecutive days of paid annual leave, sick leave equaling hours worked in a 6-week period "
            "over a 36-month cycle, at least 4 consecutive months of maternity leave, and parental leave."
        ),
        hints=[
            "Annual leave: 21 consecutive days per annual leave cycle.",
            "Sick leave: 30 days (for 5-day workers) or 36 days (for 6-day workers) per 3-year cycle.",
            "Maternity leave: at least 4 consecutive months.",
        ],
        misconception_tags=["confuses_sick_leave_cycle_with_annual_allowance", "believes_pregnant_workers_can_be_fired"],
        svg_diagram=svg,
    )


def build_45_implications_of_eea_employment_equity_act_on_hr(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"What are the primary operational requirements of the Employment Equity Act (EEA No. 55 of 1998) for {company}?"
    )
    correct = "Eliminate unfair discrimination in recruitment, pay, and promotion, and implement affirmative action measures to ensure equitable representation of designated groups."
    distractors = [
        "Terminate all male employees immediately and transfer corporate ownership to foreign conglomerates.",
        "Eliminate all qualifications requirements so that applicants can be selected purely by drawing lots.",
        "Refuse to hire people with disabilities under any circumstances to minimize workplace insurance costs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_job_analysis_split_svg(seed)
    return make_6pillar_question(
        subskill_id="45_implications_of_eea_employment_equity_act_on_hr",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The EEA aims to achieve equity in the workplace by promoting equal opportunity and fair treatment through the elimination "
            "of unfair discrimination, and implementing affirmative action measures to redress past disadvantages."
        ),
        hints=[
            "The EEA has two main pillars: eliminating unfair discrimination and implementing affirmative action.",
            "It requires equal pay for equal work of equal value.",
            "Designated employers must submit annual employment equity reports to the Department of Employment and Labour.",
        ],
        misconception_tags=["believes_eea_bans_all_qualifications", "confuses_affirmative_action_with_arbitrary_firing"],
        svg_diagram=svg,
    )


def build_46_eea_affirmative_action_and_designated_groups(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"Under the Employment Equity Act, which population categories constitute 'designated groups' entitled to affirmative action measures at {company}?"
    )
    correct = "Black people (Africans, Coloureds, and Indians), women of all races, and persons with disabilities."
    distractors = [
        "Foreign expatriates holding temporary work visas and international consultants.",
        "Only senior executives earning above R2 million per annum regardless of gender.",
        "Solely company shareholders who own more than 10% of voting equity.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_job_analysis_split_svg(seed)
    return make_6pillar_question(
        subskill_id="46_eea_affirmative_action_and_designated_groups",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Section 1 of the EEA defines designated groups as Black people (a generic term encompassing Africans, Coloureds, and Indians), "
            "women, and persons with disabilities who are South African citizens."
        ),
        hints=[
            "Designated groups under the EEA: Black people (Africans, Coloureds, Indians), women, and people with disabilities.",
            "They are groups historically disadvantaged in South Africa's labour market.",
            "Foreign workers on temporary permits are not part of South African designated groups.",
        ],
        misconception_tags=["omits_people_with_disabilities_from_designated_groups", "includes_foreign_workers_in_designated_groups"],
        svg_diagram=svg,
    )


def build_47_implications_of_coida_injuries_and_diseases_act_on_hr(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"How does the Compensation for Occupational Injuries and Diseases Act (COIDA No. 61 of 1997) impact {company}'s HR and safety management?"
    )
    correct = "The employer must register with the Compensation Fund, pay annual assessments, report workplace accidents promptly, and protect workers from bearing medical costs for work-related injuries."
    distractors = [
        "The employer forces injured workers to pay all medical expenses personally and dismisses them within 24 hours.",
        "The employer is exempt from reporting fatal factory accidents to the Department of Labour.",
        "COIDA forces employers to pay workers double salary whenever they catch a seasonal winter cold at home.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="47_implications_of_coida_injuries_and_diseases_act_on_hr",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "COIDA establishes a no-fault compensation system for employees injured, disabled, or contracting diseases during the course of employment. "
            "Employers must register, submit annual payroll declarations, contribute assessments, and report all injuries on duty promptly."
        ),
        hints=[
            "COIDA provides compensation for workplace injuries, industrial diseases, and fatalities.",
            "Employers fund the Compensation Fund through annual assessments.",
            "Employees cannot sue employers in civil court for damages covered by the Fund.",
        ],
        misconception_tags=["assumes_employees_pay_for_coida_coverage", "believes_employers_can_hide_workplace_injuries"],
        svg_diagram=svg,
    )


def build_48_scenario_identification_recruitment_and_selection_defects(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]
    hr_manager = sc["hr_manager"]

    prompt = (
        f"At {company}, {hr_manager} advertised a managerial post with an advert that specified: 'Only unmarried male candidates under age 35 may apply', "
        "and hired the CEO's nephew without conducting reference checks or shortlisting. Which diagnosis correctly identifies the violations?"
    )
    correct = "Unlawful discrimination based on gender, marital status, and age under the EEA, combined with nepotism and failure to conduct objective reference checks."
    distractors = [
        "Flawless application of internal recruitment and exemplary adherence to the BCEA leave provisions.",
        "Appropriate implementation of piecemeal salary determination and successful COIDA registration.",
        "Best practice compliance with the Skills Development Act and transparent collective bargaining under the LRA.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_job_analysis_split_svg(seed)
    return make_6pillar_question(
        subskill_id="48_scenario_identification_recruitment_and_selection_defects",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Restricting vacancies by marital status, gender, and age violates Section 6 of the EEA prohibiting unfair discrimination. "
            "Appointing relatives without objective shortlisting or credential verification represents nepotism and defective selection."
        ),
        hints=[
            "Advertising restrictions on gender, age, and marital status violate the EEA.",
            "Bypassing selection procedures to appoint family members is nepotism.",
            "Failing to verify credentials leaves the business vulnerable to fraud.",
        ],
        misconception_tags=["fails_to_identify_eea_discrimination", "condones_nepotistic_appointments"],
        svg_diagram=svg,
    )


def build_49_scenario_identification_statutory_compliance_breaches(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"A factory supervisor at {company} forced workers to complete 65 hours per week without overtime pay, refused paid sick leave, "
        "and dismissed a shop steward for attending a registered union meeting. Which statutes were directly breached?"
    )
    correct = "Breach of the BCEA regarding maximum working hours, overtime compensation, and sick leave; and breach of the LRA regarding freedom of association and unfair dismissal."
    distractors = [
        "Breach of the National Credit Act and the South African Reserve Bank Currency Exchange Regulations.",
        "Breach of the Consumer Protection Act regarding product return policies and retail warranties.",
        "Breach of the Companies Act regarding annual general meeting proxy voting procedures.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_salary_deductions_waterfall_svg(seed)
    return make_6pillar_question(
        subskill_id="49_scenario_identification_statutory_compliance_breaches",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Forcing workers to work 65 hours without overtime pay and denying paid sick leave violates the BCEA. "
            "Dismissing a union representative for lawful trade union activities violates the LRA and constitutes automatically unfair dismissal."
        ),
        hints=[
            "Working hours and sick leave fall under the Basic Conditions of Employment Act (BCEA).",
            "Trade union rights, freedom of association, and dismissal fall under the Labour Relations Act (LRA).",
            "Dismissing an employee for union participation is an automatically unfair dismissal.",
        ],
        misconception_tags=["misidentifies_statutory_breaches_as_consumer_issues", "confuses_bcea_and_lra_domains"],
        svg_diagram=svg,
    )


def build_50_master_human_resources_function_strategic_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]
    hr_manager = sc["hr_manager"]

    prompt = (
        f"To achieve long-term competitive excellence, {hr_manager} formulates an integrated human resources strategy for {company}. "
        "Which model BEST illustrates comprehensive, legally compliant human resources management?"
    )
    correct = "Grounding recruitment in rigorous job analysis, applying objective non-discriminatory selection, providing structured induction, offering equitable remuneration with compliant statutory deductions, and maintaining strict adherence to labour legislation."
    distractors = [
        "Outsourcing all decision-making to unaccredited foreign agencies while refusing to issue employment contracts to South African workers.",
        "Eliminating all formal HR procedures and letting supervisors hire and fire workers daily based on personal preference.",
        "Deducting 60% of all employee salaries into an unmonitored slush fund while refusing to recognize trade unions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="50_master_human_resources_function_strategic_synthesis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "World-class HR management integrates the complete employee lifecycle: job analysis, fair recruitment and selection, "
            "meaningful induction and placement, competitive and compliant remuneration (BCEA/SARS), and strict adherence to labour laws (LRA, EEA, COIDA)."
        ),
        hints=[
            "Look for the comprehensive lifecycle strategy that unites recruitment, selection, induction, remuneration, and statutory compliance.",
            "Effective HR aligns talent acquisition with legal requirements and employee development.",
            "Arbitrary hiring and informal systems lead to workplace conflict and legal penalties.",
        ],
        misconception_tags=["advocates_informal_arbitrary_management", "neglects_comprehensive_hr_integration"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Dictionary of Archetype Builders 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_meaning_and_objectives_of_employee_induction": build_26_meaning_and_objectives_of_employee_induction,
    "27_components_of_effective_induction_program": build_27_components_of_effective_induction_program,
    "28_benefits_of_induction_for_business_and_employee": build_28_benefits_of_induction_for_business_and_employee,
    "29_meaning_and_principles_of_employee_placement": build_29_meaning_and_principles_of_employee_placement,
    "30_placement_procedure_matching_skills_to_roles": build_30_placement_procedure_matching_skills_to_roles,
    "31_piecemeal_salary_determination_system": build_31_piecemeal_salary_determination_system,
    "32_time_related_salary_determination_system": build_32_time_related_salary_determination_system,
    "33_distinguishing_piecemeal_vs_time_related_remuneration": build_33_distinguishing_piecemeal_vs_time_related_remuneration,
    "34_gross_salary_vs_net_take_home_salary": build_34_gross_salary_vs_net_take_home_salary,
    "35_statutory_deductions_paye_income_tax": build_35_statutory_deductions_paye_income_tax,
    "36_statutory_deductions_uif_unemployment_insurance": build_36_statutory_deductions_uif_unemployment_insurance,
    "37_statutory_deductions_sdl_skills_development_levy": build_37_statutory_deductions_sdl_skills_development_levy,
    "38_non_statutory_voluntary_deductions": build_38_non_statutory_voluntary_deductions,
    "39_employee_fringe_benefits_types_and_purpose": build_39_employee_fringe_benefits_types_and_purpose,
    "40_impact_of_fringe_benefits_on_motivation_and_costs": build_40_impact_of_fringe_benefits_on_motivation_and_costs,
    "41_implications_of_lra_labour_relations_act_on_hr": build_41_implications_of_lra_labour_relations_act_on_hr,
    "42_implications_of_bcea_basic_conditions_of_employment_act_on_hr": build_42_implications_of_bcea_basic_conditions_of_employment_act_on_hr,
    "43_bcea_regulation_of_working_hours_and_overtime": build_43_bcea_regulation_of_working_hours_and_overtime,
    "44_bcea_leave_provisions_annual_sick_maternity_family": build_44_bcea_leave_provisions_annual_sick_maternity_family,
    "45_implications_of_eea_employment_equity_act_on_hr": build_45_implications_of_eea_employment_equity_act_on_hr,
    "46_eea_affirmative_action_and_designated_groups": build_46_eea_affirmative_action_and_designated_groups,
    "47_implications_of_coida_injuries_and_diseases_act_on_hr": build_47_implications_of_coida_injuries_and_diseases_act_on_hr,
    "48_scenario_identification_recruitment_and_selection_defects": build_48_scenario_identification_recruitment_and_selection_defects,
    "49_scenario_identification_statutory_compliance_breaches": build_49_scenario_identification_statutory_compliance_breaches,
    "50_master_human_resources_function_strategic_synthesis": build_50_master_human_resources_function_strategic_synthesis,
}

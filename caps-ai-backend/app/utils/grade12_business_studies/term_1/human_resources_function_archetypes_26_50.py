"""Grade 12 Business Studies Term 3 Topic 14: The human resources function.
Subskill Archetypes 26 through 50.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict, List

from .human_resources_function_common import (
    ENTERPRISE_HR_BANK,
    build_hr_recruitment_selection_pipeline_svg,
    build_job_description_vs_specification_matrix_svg,
    build_sa_labour_legislation_compliance_shield_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetypes 26 - 50
# ---------------------------------------------------------------------------

def generate_26_induction_programme_components_and_activities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[seed % len(ENTERPRISE_HR_BANK)]
    diag = build_hr_recruitment_selection_pipeline_svg(seed, active_stage_idx=6)

    prompt = (
        f"In designing the formal induction schedule for newly appointed staff at {sc['company']}, "
        f"{sc['hr_director']} lists core onboarding activities. Which combination represents essential "
        f"components that MUST be included in a comprehensive workplace induction programme?"
    )
    correct = (
        "Overview of business vision and culture, tour of facilities, occupational health and safety rules, introduction to colleagues and management, and explanation of conditions of service"
    )
    distractors = [
        "Immediate placement on solitary disciplinary probation, withholding all identity access cards, and denying toilet breaks",
        "Instructing the employee to conduct complete annual financial audits of all executive expenditure accounts",
        "Signing legal waivers forfeiting all protections guaranteed by the Basic Conditions of Employment Act",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "A structured induction programme includes: introducing the business overview and culture, touring facilities, "
            "reviewing health and safety procedures, meeting team members and supervisors, and clarifying duties, policies, "
            "and conditions of service."
        ),
        marking_guide=[
            "Outline aspects that must be included in an induction programme [2 marks]",
        ],
        hints=[
            "What critical information does a new employee need on their first week?",
            "They need safety rules, facility tours, meeting colleagues, and understanding company expectations.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["omitting_health_and_safety_from_induction"],
        diagram_spec=diag,
        difficulty="easy",
    )


def generate_27_induction_benefits_for_employee_and_business(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 1) % len(ENTERPRISE_HR_BANK)]
    diag = build_hr_recruitment_selection_pipeline_svg(seed, active_stage_idx=6)

    prompt = (
        f"{sc['company']} evaluates the organizational return on investment of its structured induction programme. "
        f"Which statement accurately explains a primary benefit of induction for both the business and the employee?"
    )
    correct = (
        "Reduces new employee anxiety and early turnover, accelerates time-to-full-productivity, and fosters positive workplace commitment"
    )
    distractors = [
        "Completely eliminates all future payroll tax and Skills Development Levy liabilities",
        "Allows the enterprise to avoid registering workers for Unemployment Insurance Fund (UIF) contributions",
        "Guarantees that the employee will never require further skills development or training during their career",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Effective induction relieves newcomer anxiety, communicates clear expectations, builds immediate engagement, "
            "minimizes early resignations, and helps new hires become productive and self-sufficient much faster."
        ),
        marking_guide=[
            "Discuss benefits of induction for businesses and employees [2 marks]",
        ],
        hints=[
            "How does helping someone settle into a new job help both the person and the firm?",
            "It lowers stress, prevents early quits, and speeds up productivity.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["viewing_induction_as_unproductive_time_waster"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_28_placement_matching_candidate_to_position(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 2) % len(ENTERPRISE_HR_BANK)]
    diag = build_hr_recruitment_selection_pipeline_svg(seed, active_stage_idx=6)

    prompt = (
        f"Following the completion of initial onboarding for {sc['job_title']} at {sc['company']}, "
        f"{sc['hr_director']} allocates the employee to their workstation and designated project unit. "
        f"What is the definition and core principle of employee PLACEMENT?"
    )
    correct = (
        "Matching the employee's specific competencies, qualifications, and personality traits to the right position and responsibilities where they function optimally"
    )
    distractors = [
        "Transferring an employee to an arbitrary department without considering their qualifications or job requirements",
        "Demoting senior artisans to general cleaners whenever company profit margins experience temporary drops",
        "Renting out company staff to external competitor firms on short-term uncompensated assignments",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Placement is the process of positioning a selected candidate in the specific job role, department, "
            "and team where their competencies, interests, and potential can be utilized most effectively to add enterprise value."
        ),
        marking_guide=[
            "Explain the meaning and principle of placement [2 marks]",
        ],
        hints=[
            "Think of the phrase: 'the right person in the right job'.",
            "Placement matches skills and personality to the specific role.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["confusing_placement_with_arbitrary_relocation"],
        diagram_spec=diag,
        difficulty="easy",
    )


def generate_29_salary_determination_piecemeal_vs_time_related(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 3) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="BCEA")

    prompt = (
        f"In reviewing remuneration structures across different divisions at {sc['company']}, "
        f"the HR department contrasts piecemeal and time-related salary determination methods. "
        f"Which statement correctly distinguishes between these two remuneration approaches?"
    )
    correct = (
        "Piecemeal pays workers based on the number of acceptable units produced, whereas time-related pays workers based on the hours, days, or months worked"
    )
    distractors = [
        "Piecemeal pays fixed annual executive salaries, while time-related pays cash bonuses only after company liquidation",
        "Piecemeal is illegal under the BCEA, whereas time-related is voluntary and unpaid",
        "Piecemeal is based on employee age, while time-related is determined exclusively by the employee's academic degrees",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Piecemeal (piece-rate) remuneration compensates workers according to physical output (units produced), "
            "incentivizing volume. Time-related remuneration compensates workers for time spent on the job (hourly, weekly, "
            "or monthly rates), common in office, technical, and management roles."
        ),
        marking_guide=[
            "Differentiate between piecemeal and time-related salary determination [2 marks]",
        ],
        hints=[
            "Consider 'piece' versus 'time'.",
            "Piece means pay per unit made; time means pay per hour or month worked.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["confusing_piece_rate_with_fixed_salary"],
        diagram_spec=diag,
        difficulty="easy",
    )


def generate_30_fringe_benefits_types_pension_medical_aid_housing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 4) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="ALL")

    prompt = (
        f"As part of its total rewards package for the {sc['job_title']} role, {sc['company']} offers several "
        f"fringe benefits beyond basic cash remuneration. Which combination illustrates recognized employee fringe benefits?"
    )
    correct = (
        "Employer pension/provident fund contributions, medical aid subsidies, housing/car allowances, and performance incentive bonuses"
    )
    distractors = [
        "Basic monthly gross salary before tax and compulsory PAYE income tax deductions",
        "Deduction of employee UIF contributions and payment of municipal company property rates",
        "Purchasing commercial inventory and machinery for enterprise production lines",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Fringe benefits are non-wage compensations provided to employees in addition to normal salaries, "
            "such as retirement fund contributions, healthcare/medical aid subsidies, travel allowances, staff discounts, "
            "and life insurance."
        ),
        marking_guide=[
            "Identify examples of employee fringe benefits [2 marks]",
        ],
        hints=[
            "What benefits does a business provide on top of the regular base salary?",
            "Pension, medical aid, housing subsidies, and car allowances are standard examples.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["confusing_basic_salary_with_fringe_benefits"],
        diagram_spec=diag,
        difficulty="easy",
    )


def generate_31_fringe_benefits_advantages_for_business(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 5) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="ALL")

    prompt = (
        f"{sc['company']} provides generous fringe benefits to retain skilled specialists in {sc['department']}. "
        f"Which statement best explains how providing attractive fringe benefits benefits the enterprise?"
    )
    correct = (
        "Attracts high-calibre skilled talent, increases staff loyalty and retention, and boosts workplace motivation and productivity"
    )
    distractors = [
        "Exempts the enterprise from all occupational health and safety inspections and environmental laws",
        "Allows the company to unilaterally terminate contracts without following LRA fair dismissal procedures",
        "Eliminates the requirement for the employer to make annual corporate tax submissions to SARS",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Offering competitive fringe benefits attracts top-tier applicants, lowers expensive employee turnover, "
            "fosters organizational loyalty, enhances worker security, and improves overall morale and performance."
        ),
        marking_guide=[
            "Discuss positive impact/advantages of fringe benefits on business [2 marks]",
        ],
        hints=[
            "Why do top South African employers offer medical aid and pension plans?",
            "It helps them recruit the best people and keep them happy and committed.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["believing_fringe_benefits_only_benefit_the_worker"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_32_fringe_benefits_disadvantages_and_cost_burden(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 6) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="ALL")

    prompt = (
        f"The financial director at {sc['company']} expresses concern regarding escalating employee costs. "
        f"What is a recognized disadvantage or operational risk of offering extensive fringe benefits for a business?"
    )
    correct = (
        "Substantially increases overall payroll overheads, requires complex administrative tracking, and can create employee conflict if distributed unfairly"
    )
    distractors = [
        "Causes an immediate ban by the Department of Employment and Labour on hiring new apprentices",
        "Forces all trade unions to resign from representing employees in collective bargaining",
        "Automatically disqualifies the enterprise from receiving SETA skills development grant refunds",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Extensive fringe benefits escalate operating costs and payroll liabilities, impose heavy administrative "
            "burdens on HR, and can create workplace jealousy or grievances if perceived as unequal or unfair."
        ),
        marking_guide=[
            "Discuss negative impact/disadvantages of fringe benefits for business [2 marks]",
        ],
        hints=[
            "What happens to company expenses when fringe benefits are offered?",
            "Expenses rise, administration gets complicated, and inequity can spark disputes.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["fringe_benefits_cost_the_company_nothing"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_33_compulsory_benefits_uif_contributions_and_levies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 7) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="BCEA")

    prompt = (
        f"Under South African labour law, certain employee benefits are legally compulsory. "
        f"How are contributions to the Unemployment Insurance Fund (UIF) legally structured for employees at {sc['company']}?"
    )
    correct = (
        "The employer deducts 1% from the employee's gross remuneration, contributes a matching 1% from enterprise funds (total 2%), and remits it monthly to SARS/UIF"
    )
    distractors = [
        "The employer deducts 15% from the employee's salary with zero employer matching contribution",
        "The employee pays 100% of the contribution directly to the CCMA on an annual basis",
        "UIF is completely voluntary and only applies to enterprises with more than 1,000 workers",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Under the Unemployment Insurance Act and Unemployment Insurance Contributions Act, the statutory UIF contribution "
            "is 2% of the employee's earnings: 1% deducted from the employee's gross wage, matched by 1% paid by the employer, "
            "payable monthly to SARS."
        ),
        marking_guide=[
            "Explain UIF contribution breakdown required by South African law [2 marks]",
        ],
        hints=[
            "Remember the 1% + 1% split for UIF in South Africa.",
            "1% comes from the employee, and the employer matches with 1%.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["thinking_uif_is_optional", "incorrect_uif_percentage_split"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_34_labour_legislation_impact_on_hr_labour_relations_act_lra(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 8) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="LRA")

    prompt = (
        f"In managing employer-employee relations at {sc['company']}, {sc['hr_director']} must comply with the "
        f"Labour Relations Act (LRA) (No. 66 of 1995). Which statement describes a key impact of the LRA on HR operations?"
    )
    correct = (
        "Mandates fair labour practices, institutionalizes collective bargaining with trade unions, and requires strict adherence to substantive and procedural fairness in dismissals"
    )
    distractors = [
        "Empowers employers to dismiss unionized shop stewards without any disciplinary hearing or notice",
        "Abolishes the Commission for Conciliation, Mediation and Arbitration (CCMA) and workplace forums",
        "Sets the maximum price that enterprises can charge consumers for manufactured consumer products",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "The LRA governs collective bargaining, protects worker freedom of association, regulates trade unions and "
            "workplace forums, provides dispute resolution via the CCMA, and enforces fair procedures (Schedule 8) for dismissals."
        ),
        marking_guide=[
            "Discuss the implications/impact of the LRA on the HR function [2 marks]",
        ],
        hints=[
            "What does the Labour Relations Act protect in the workplace?",
            "It protects collective bargaining, trade unions, and fair dismissal procedures.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["confusing_lra_with_consumer_protection"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_35_labour_legislation_impact_on_hr_basic_conditions_bcea(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 9) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="BCEA")

    prompt = (
        f"{sc['company']} reviews its employment contracts against the Basic Conditions of Employment Act (BCEA) "
        f"(No. 75 of 1997). Which HR operational requirement is strictly imposed by the BCEA?"
    )
    correct = (
        "Regulating maximum ordinary working hours (45 hours per week), mandatory overtime pay rates, and statutory leave provisions"
    )
    distractors = [
        "Requiring employers to transfer 51% of equity shareholding to employee cooperatives without compensation",
        "Mandating that every candidate must be given psychological hypnosis tests before appointment",
        "Prohibiting employees from ever resigning or changing careers once appointed",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "The BCEA establishes minimum terms of employment that HR must uphold: 45 hours maximum ordinary work per week, "
            "overtime at 1.5x normal wage (or 2x on Sundays/public holidays), 21 consecutive days annual leave, sick leave, and written contracts."
        ),
        marking_guide=[
            "Discuss the implications/impact of the BCEA on the HR function [2 marks]",
        ],
        hints=[
            "What core working terms does the BCEA enforce?",
            "Working hours (45 hrs), overtime rates, leave, and notice periods.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["assuming_bcea_regulates_company_ownership"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_36_labour_legislation_impact_on_hr_employment_equity_act_eea(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 10) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="EEA")

    prompt = (
        f"{sc['company']} is classified as a designated employer under the Employment Equity Act (EEA) (No. 55 of 1998). "
        f"Which operational mandate must the HR department implement to comply with the EEA?"
    )
    correct = (
        "Eliminating unfair discrimination in all recruitment and remuneration practices, and implementing affirmative action measures for designated groups"
    )
    distractors = [
        "Advertising vacancies exclusively to family members of executive board members and directors",
        "Refusing to employ qualified individuals who have physical or sensory disabilities",
        "Paying male and female specialists different salaries for identical work of equal value",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "The EEA prohibits unfair discrimination (race, gender, disability, etc.), mandates equal pay for work of equal "
            "value, and requires designated employers to prepare and implement Employment Equity plans with affirmative action "
            "targets for designated groups (black people, women, and people with disabilities)."
        ),
        marking_guide=[
            "Discuss the implications/impact of the EEA on the HR function [2 marks]",
        ],
        hints=[
            "What is the dual goal of the Employment Equity Act?",
            "To ban unfair discrimination and promote transformation for designated groups.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["believing_eea_permits_arbitrary_favouritism"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_37_labour_legislation_impact_on_hr_skills_development_act_sda(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 11) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="SDA")

    prompt = (
        f"To comply with the Skills Development Act (SDA) (No. 97 of 1998), {sc['company']} pays an annual "
        f"Skills Development Levy (SDL) to SARS. What HR initiative allows the enterprise to reclaim mandatory "
        f"training grants from its Sector Education and Training Authority (SETA)?"
    )
    correct = (
        "Appointing a Skills Development Facilitator (SDF) and submitting an approved Workplace Skills Plan (WSP) and Annual Training Report (ATR)"
    )
    distractors = [
        "Withholding all skills training from workers and keeping all training budgets in cash reserves",
        "Replacing all junior employees with automated overseas artificial intelligence systems",
        "Deregistering the business from the South African Revenue Service (SARS) database",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Under the SDA and Skills Development Levies Act, businesses paying the 1% SDL can claim back mandatory "
            "grants (typically 20%) by appointing an SDF and annually submitting an approved Workplace Skills Plan (WSP) "
            "and Annual Training Report (ATR) to their relevant SETA."
        ),
        marking_guide=[
            "Discuss the implications/impact of the SDA on the HR function [2 marks]",
        ],
        hints=[
            "How does an enterprise recover grant funds from SETAs under the Skills Development Act?",
            "They must submit a Workplace Skills Plan (WSP) and Annual Training Report (ATR).",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["confusing_skills_levy_with_corporate_income_tax"],
        diagram_spec=diag,
        difficulty="hard",
    )


def generate_38_labour_legislation_impact_on_hr_compensation_act_coida(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 12) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="COIDA")

    prompt = (
        f"In operating its facilities in {sc['city']}, {sc['company']} is registered under the Compensation for "
        f"Occupational Injuries and Diseases Act (COIDA) (No. 130 of 1993). What is the primary benefit and legal protection "
        f"provided by COIDA to both employers and employees?"
    )
    correct = (
        "Provides statutory financial compensation and medical aid to workers injured on duty, while protecting employers from civil lawsuits for damages"
    )
    distractors = [
        "Forces employees to pay out-of-pocket for all emergency workplace injury hospitalisation costs",
        "Allows employers to deduct 10% from employee monthly salaries to fund executive health retreats",
        "Requires injured employees to lodge private civil lawsuits against their direct shift supervisors",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "COIDA establishes a collective no-fault compensation fund for workers disabled, injured, or contracting diseases "
            "arising out of their employment. In exchange, employers paying annual assessments are shielded from direct common-law civil damage claims."
        ),
        marking_guide=[
            "Explain the implications and legal protection of COIDA for business and employees [2 marks]",
        ],
        hints=[
            "What happens if a worker gets injured on duty?",
            "COIDA fund pays medical costs and disability compensation, shielding the company from direct lawsuits.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["believing_employees_fund_coida_through_salary_deductions"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_39_scenario_diagnosis_job_description_vs_specification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 13) % len(ENTERPRISE_HR_BANK)]
    diag = build_job_description_vs_specification_matrix_svg(seed, highlight_col="both")

    prompt = (
        f"Scenario Analysis at {sc['company']}:\n"
        f"Statement A: 'Must supervise eight plant technicians, manage inventory audits, and submit weekly safety logs.'\n"
        f"Statement B: 'Must possess a National Diploma in Engineering and a minimum of three years relevant field experience.'\n"
        f"Identify the correct classification of Statement A and Statement B in job analysis taxonomy."
    )
    correct = "Statement A is a Job Description; Statement B is a Job Specification"
    distractors = [
        "Statement A is a Job Specification; Statement B is a Job Description",
        "Both Statement A and Statement B are Job Specifications",
        "Both Statement A and Statement B are Disciplinary Sanctions",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Statement A outlines work duties, supervisory responsibilities, and tasks (Job Description). "
            "Statement B specifies minimum academic credentials and years of experience required of the applicant (Job Specification)."
        ),
        marking_guide=[
            "Correctly identify Job Description vs Job Specification from scenario statements [2 marks]",
        ],
        hints=[
            "Look at what each statement specifies: duties/tasks versus credentials/experience.",
            "Statement A describes tasks (Description); Statement B describes human criteria (Specification).",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["inverting_job_description_and_specification"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_40_scenario_diagnosis_internal_vs_external_recruitment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 14) % len(ENTERPRISE_HR_BANK)]
    diag = build_hr_recruitment_selection_pipeline_svg(seed, active_stage_idx=1)

    prompt = (
        f"Scenario Analysis: {sc['company']} needs a creative turnaround in {sc['department']} because existing staff "
        f"have become complacent and lack expertise in modern automated digital workflows. Which recruitment strategy "
        f"should {sc['hr_director']} recommend to solve this specific organizational bottleneck?"
    )
    correct = (
        "External recruitment, because it injects fresh ideas, innovative technical expertise, and modern industry methodologies from outside"
    )
    distractors = [
        "Internal recruitment, because it ensures only existing long-serving workers without digital skills are promoted",
        "Immediately retrenching all 500 company employees without consultation or severance pay",
        "Freezing all recruitment indefinitely and abandoning the enterprise digital transformation goals",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "When an organization faces complacency, lack of modern skills, and groupthink, external recruitment "
            "is the recommended strategy to bring in fresh talent, creative energy, and specialized new capabilities."
        ),
        marking_guide=[
            "Recommend and justify external recruitment for corporate turnaround [2 marks]",
        ],
        hints=[
            "Why would a company recruit from outside when existing staff lack modern digital skills?",
            "Outside talent brings new knowledge, modern industry techniques, and fresh perspectives.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["assuming_internal_recruitment_can_solve_skills_deficits"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_41_scenario_diagnosis_fair_vs_unfair_selection_practices(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 15) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="EEA")

    prompt = (
        f"Scenario Analysis: During an interview for {sc['job_title']} at {sc['company']}, an interviewer asks a "
        f"highly qualified female applicant: 'Are you planning to get married or have children within the next two years?' "
        f"and subsequently rejects her on those grounds. How is this practice classified under South African labour law?"
    )
    correct = (
        "Unfair discrimination in breach of Section 6 of the Employment Equity Act (EEA), exposing the enterprise to CCMA arbitration and Labour Court damages"
    )
    distractors = [
        "Lawful operational inquiry fully authorized by the Basic Conditions of Employment Act",
        "Standard psychometric profiling required by the South African Qualifications Authority (SAQA)",
        "Mandatory due diligence inquiry under the Companies Act of 2008",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Inquiring about marital plans, pregnancy, or family planning during selection constitutes direct unfair discrimination "
            "on the grounds of gender and family responsibility under Section 6 of the Employment Equity Act, which is strictly prohibited."
        ),
        marking_guide=[
            "Identify unfair discrimination under the EEA in selection scenario [2 marks]",
        ],
        hints=[
            "Can an interviewer ask about marriage or pregnancy plans?",
            "No, this violates the Employment Equity Act.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["believing_employers_have_a_right_to_ask_personal_family_questions"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_42_scenario_diagnosis_employment_contract_dispute(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 16) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="BCEA")

    prompt = (
        f"Scenario Analysis: An employee at {sc['company']} discovers their written contract stipulates only 10 days of annual leave "
        f"per annum and requires 50 hours of ordinary work per week without overtime pay. "
        f"What is the legal status and remedy for these contractual terms under the BCEA?"
    )
    correct = (
        "The clauses are illegal and invalid; the BCEA statutory minimums (21 consecutive days leave, max 45 ordinary hours) automatically supersede inferior contract terms"
    )
    distractors = [
        "The contract is 100% enforceable because the employee signed the document freely",
        "The employee must pay a financial penalty to the employer for questioning the company contract",
        "The contract is valid provided the company is registered as a private company (Pty Ltd)",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Under Section 4 of the BCEA, statutory minimum standards form an automatic floor in all employment contracts. "
            "Any contractual term providing conditions less favourable than the BCEA is null and void, and the statutory minimums prevail."
        ),
        marking_guide=[
            "Apply BCEA minimum standards to invalidate illegal employment contract terms [2 marks]",
        ],
        hints=[
            "Can a contract offer fewer leave days or longer hours than the law allows?",
            "No, statutory labour standards override illegal contract clauses automatically.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["signed_contracts_always_override_statutory_laws"],
        diagram_spec=diag,
        difficulty="hard",
    )


def generate_43_scenario_diagnosis_evaluating_induction_effectiveness(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 17) % len(ENTERPRISE_HR_BANK)]
    diag = build_hr_recruitment_selection_pipeline_svg(seed, active_stage_idx=6)

    prompt = (
        f"Scenario Analysis: At {sc['company']}, three newly hired specialists in {sc['department']} resigned within their first "
        f"two months. Exit interviews revealed they were never introduced to colleagues, received no safety briefing, and were left "
        f"to figure out company software on their own. What strategic HR intervention is urgently required?"
    )
    correct = (
        "Implement a structured induction programme with assigned mentors, formal safety training, and scheduled role orientation milestones"
    )
    distractors = [
        "Settle all future disputes through CCMA arbitration without conducting any onboarding",
        "Increase employee disciplinary fines and lock exit gates to prevent future resignations",
        "Abolish job descriptions and terminate all remaining departmental supervisors",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "High early employee turnover and disorientation directly indicate the absence of an effective onboarding process. "
            "The remedy is establishing a formal, structured induction programme with mentorship, role clarity, and safety orientation."
        ),
        marking_guide=[
            "Evaluate induction failure in scenario and recommend structured onboarding reforms [2 marks]",
        ],
        hints=[
            "What causes new hires to leave when they feel ignored and disoriented on day one?",
            "A lack of structured induction; they need mentorship, safety briefings, and orientation.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["attributing_early_turnover_solely_to_salary_dissatisfaction"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_44_scenario_diagnosis_fringe_benefit_selection_for_retention(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 18) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="ALL")

    prompt = (
        f"Scenario Analysis: {sc['company']} is losing scarce {sc['job_title']} professionals to rival international firms. "
        f"To retain these high-performing specialists without bankrupting operational cash flow, which balanced fringe benefit "
        f"strategy should {sc['hr_director']} recommend?"
    )
    correct = (
        "Offer a competitive total rewards mix including comprehensive medical aid subsidies, performance bonuses, study bursaries, and flexible remote work allowances"
    )
    distractors = [
        "Offer unmonitored cash advances funded by withholding statutory UIF payments to the government",
        "Promise employees lifetime employment contracts with zero performance accountability or KPIs",
        "Provide no fringe benefits at all and threaten employees with legal action if they speak to recruiters",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "To retain scarce skills effectively, enterprises structure holistic total rewards combining healthcare security "
            "(medical aid), professional development (bursaries), performative upside (bonuses), and work-life flexibility."
        ),
        marking_guide=[
            "Recommend a balanced fringe benefit package for talent retention [2 marks]",
        ],
        hints=[
            "What motivates skilled modern professionals to stay at an enterprise?",
            "Healthcare, professional growth opportunities, performance incentives, and work-life balance.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["retention_only_depends_on_basic_cash_salary"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_45_overcoming_workplace_bias_in_interviews_and_selection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 19) % len(ENTERPRISE_HR_BANK)]
    diag = build_hr_recruitment_selection_pipeline_svg(seed, active_stage_idx=3)

    prompt = (
        f"To ensure objectivity and eliminate unconscious bias (such as the halo effect or personal favoritism) in "
        f"interviewing candidates for {sc['job_title']} at {sc['company']}, which standardized HR procedure should be enforced?"
    )
    correct = (
        "Utilizing standardized scoring rubrics, asking identical job-related questions to all candidates, and using a diverse, multi-member interview panel"
    )
    distractors = [
        "Allowing a single executive to make hiring decisions based on personal intuition and social club membership",
        "Selecting candidates based strictly on their physical appearance and personal wealth",
        "Conducting informal unrecorded telephone conversations without any predetermined assessment criteria",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Interviewer bias is mitigated by standardized structured interview processes: asking consistent job-related questions, "
            "evaluating responses against predetermined competency rubrics, and using diverse interview panels."
        ),
        marking_guide=[
            "Identify strategies to eliminate interviewer bias during selection [2 marks]",
        ],
        hints=[
            "How do professional HR teams prevent unfair personal bias during interviews?",
            "They use standard questions, objective scorecards, and multi-person diverse panels.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["intuition_and_gut_feel_are_superior_to_rubrics"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_46_handling_employee_grievances_and_disciplinary_processes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 20) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="LRA")

    prompt = (
        f"In handling workplace discipline under the LRA (Schedule 8 Code of Good Practice), {sc['company']} must ensure "
        f"both substantive fairness and procedural fairness. What does PROCEDURAL FAIRNESS require before dismissing an employee?"
    )
    correct = (
        "Giving written notice of charges, allowing reasonable time to prepare, holding a formal hearing, and permitting representation by a colleague or shop steward"
    )
    distractors = [
        "Sending an immediate dismissal SMS message while the employee is asleep at home",
        "Prohibiting the employee from speaking, presenting evidence, or having any representative present",
        "Transferring the employee to another company without their knowledge or consent",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Procedural fairness under the LRA requires: clear written notification of charges, adequate preparation time, "
            "an impartial hearing, the right to state one's case and call witnesses, and the right to representation by a fellow employee or trade union shop steward."
        ),
        marking_guide=[
            "Define requirements of procedural fairness under LRA Schedule 8 [2 marks]",
        ],
        hints=[
            "What makes a disciplinary hearing procedurally fair?",
            "Notice, time to prepare, a hearing to present your defense, and having a representative.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["confusing_substantive_fairness_with_procedural_fairness"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_47_skills_development_levy_sdl_and_seta_workplace_skills_plans(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 21) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="SDA")

    prompt = (
        f"{sc['company']} has an annual payroll exceeding R500,000 and is subject to the Skills Development Levies Act. "
        f"What percentage of its leviable payroll must the enterprise pay monthly as a Skills Development Levy (SDL) to SARS?"
    )
    correct = "1% of total leviable payroll"
    distractors = [
        "15% of gross enterprise sales turnover",
        "5% of net profit after corporate taxation",
        "25% of executive management remuneration",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Under South African law, employers with an annual payroll exceeding R500,000 must contribute 1% of their "
            "total leviable payroll every month as the Skills Development Levy (SDL) via SARS to fund SETA initiatives."
        ),
        marking_guide=[
            "State statutory percentage for the Skills Development Levy (SDL) [2 marks]",
        ],
        hints=[
            "What is the statutory rate for the Skills Development Levy in South Africa?",
            "It is exactly 1% of total payroll.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["confusing_sdl_with_vat_or_corporate_tax"],
        diagram_spec=diag,
        difficulty="easy",
    )


def generate_48_employment_equity_targets_and_affirmative_action_plans(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 22) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="EEA")

    prompt = (
        f"Under the Employment Equity Act, designated employers like {sc['company']} must prepare and implement "
        f"an Employment Equity Plan. Which groups constitute 'designated groups' entitled to affirmative action measures?"
    )
    correct = "Black people (Africans, Coloureds, and Indians), women, and people with disabilities"
    distractors = [
        "Foreign expatriate directors, temporary international interns, and external consultants",
        "Executive board members with more than twenty years of commercial banking experience",
        "Sole proprietors and partners in registered professional accounting partnerships",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Under Section 1 of the Employment Equity Act, designated groups are defined specifically as black people "
            "(a generic term referring to Africans, Coloureds, and Indians), women, and people with disabilities."
        ),
        marking_guide=[
            "Identify the three designated groups under the Employment Equity Act [2 marks]",
        ],
        hints=[
            "Who does affirmative action in South Africa specifically target to redress past inequalities?",
            "Black people (Africans, Coloureds, Indians), women, and people with disabilities.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["excluding_women_or_people_with_disabilities_from_designated_groups"],
        diagram_spec=diag,
        difficulty="easy",
    )


def generate_49_strategic_human_capital_alignment_with_corporate_goals(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 23) % len(ENTERPRISE_HR_BANK)]
    diag = build_hr_recruitment_selection_pipeline_svg(seed, active_stage_idx=0)

    prompt = (
        f"At {sc['company']}, {sc['hr_director']} presents a five-year Human Capital Master Strategy to the Board of Directors. "
        f"How does strategic human capital planning directly enhance corporate long-term sustainability?"
    )
    correct = (
        "By anticipating future talent shortages, building robust internal succession pipelines, and developing workforce competencies that execute the enterprise vision"
    )
    distractors = [
        "By eliminating all formal employee performance metrics and allowing staff to determine their own working hours",
        "By outsourcing all core business intellectual property to unvetted temporary labour brokers",
        "By withholding mandatory medical and retirement benefits to temporarily inflate quarterly earnings",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Strategic human capital management aligns talent acquisition, training, and succession planning with future "
            "business demands, ensuring the enterprise has the right skills at the right time to achieve long-term competitive success."
        ),
        marking_guide=[
            "Explain strategic alignment of human capital planning with enterprise goals [2 marks]",
        ],
        hints=[
            "How does looking ahead at workforce needs protect the enterprise?",
            "It anticipates talent gaps, grooms future leaders, and aligns skills with business goals.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["hr_planning_is_purely_reactive"],
        diagram_spec=diag,
        difficulty="medium",
    )


def generate_50_master_human_resources_function_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = ENTERPRISE_HR_BANK[(seed + 24) % len(ENTERPRISE_HR_BANK)]
    diag = build_sa_labour_legislation_compliance_shield_svg(seed, focus_law="ALL")

    prompt = (
        f"Comprehensive Synthesis: {sc['company']} in {sc['city']} is completing an end-to-end audit of its human resources "
        f"operations. Which holistic framework demonstrates full alignment across all human resource functions and statutory mandates?"
    )
    correct = (
        "Job analysis (description & specification) -> fair recruitment & screening -> structured panel interview & vetting -> BCEA-compliant contract -> thorough induction -> equitable salary & fringe benefits -> full compliance with LRA, EEA, SDA & COIDA"
    )
    distractors = [
        "Arbitrary appointment -> immediate probation dismissal -> verbal salary promises -> non-compliance with BCEA hours -> ignoring SETA skills plans",
        "Advertising without job analysis -> selecting candidates by personal favoritism -> signing contracts that waive leave -> skipping induction entirely",
        "Relying solely on external labour brokers -> deducting 15% UIF without employer matching -> refusing to implement Employment Equity plans",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        prompt=prompt,
        answer=correct,
        options=options,
        explanation=(
            "Master human resources management integrates every phase seamlessly: rigorous job analysis, fair recruitment, "
            "objective selection, compliant contracting, structured induction, equitable total rewards, and comprehensive compliance "
            "with South African labour statutes (BCEA, LRA, EEA, SDA, and COIDA)."
        ),
        marking_guide=[
            "Synthesize end-to-end human resources function and legislative compliance [2 marks]",
        ],
        hints=[
            "Trace the entire life cycle of human resources from start to finish.",
            "Job analysis -> fair hiring -> contracting -> induction -> compensation -> complete statutory compliance.",
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
        ],
        misconceptions=["viewing_hr_activities_as_disconnected_silos"],
        diagram_spec=diag,
        difficulty="hard",
    )


SUBSKILLS_26_50 = [
    ("26_induction_programme_components_and_activities", generate_26_induction_programme_components_and_activities),
    ("27_induction_benefits_for_employee_and_business", generate_27_induction_benefits_for_employee_and_business),
    ("28_placement_matching_candidate_to_position", generate_28_placement_matching_candidate_to_position),
    ("29_salary_determination_piecemeal_vs_time_related", generate_29_salary_determination_piecemeal_vs_time_related),
    ("30_fringe_benefits_types_pension_medical_aid_housing", generate_30_fringe_benefits_types_pension_medical_aid_housing),
    ("31_fringe_benefits_advantages_for_business", generate_31_fringe_benefits_advantages_for_business),
    ("32_fringe_benefits_disadvantages_and_cost_burden", generate_32_fringe_benefits_disadvantages_and_cost_burden),
    ("33_compulsory_benefits_uif_contributions_and_levies", generate_33_compulsory_benefits_uif_contributions_and_levies),
    ("34_labour_legislation_impact_on_hr_labour_relations_act_lra", generate_34_labour_legislation_impact_on_hr_labour_relations_act_lra),
    ("35_labour_legislation_impact_on_hr_basic_conditions_bcea", generate_35_labour_legislation_impact_on_hr_basic_conditions_bcea),
    ("36_labour_legislation_impact_on_hr_employment_equity_act_eea", generate_36_labour_legislation_impact_on_hr_employment_equity_act_eea),
    ("37_labour_legislation_impact_on_hr_skills_development_act_sda", generate_37_labour_legislation_impact_on_hr_skills_development_act_sda),
    ("38_labour_legislation_impact_on_hr_compensation_act_coida", generate_38_labour_legislation_impact_on_hr_compensation_act_coida),
    ("39_scenario_diagnosis_job_description_vs_specification", generate_39_scenario_diagnosis_job_description_vs_specification),
    ("40_scenario_diagnosis_internal_vs_external_recruitment", generate_40_scenario_diagnosis_internal_vs_external_recruitment),
    ("41_scenario_diagnosis_fair_vs_unfair_selection_practices", generate_41_scenario_diagnosis_fair_vs_unfair_selection_practices),
    ("42_scenario_diagnosis_employment_contract_dispute", generate_42_scenario_diagnosis_employment_contract_dispute),
    ("43_scenario_diagnosis_evaluating_induction_effectiveness", generate_43_scenario_diagnosis_evaluating_induction_effectiveness),
    ("44_scenario_diagnosis_fringe_benefit_selection_for_retention", generate_44_scenario_diagnosis_fringe_benefit_selection_for_retention),
    ("45_overcoming_workplace_bias_in_interviews_and_selection", generate_45_overcoming_workplace_bias_in_interviews_and_selection),
    ("46_handling_employee_grievances_and_disciplinary_processes", generate_46_handling_employee_grievances_and_disciplinary_processes),
    ("47_skills_development_levy_sdl_and_seta_workplace_skills_plans", generate_47_skills_development_levy_sdl_and_seta_workplace_skills_plans),
    ("48_employment_equity_targets_and_affirmative_action_plans", generate_48_employment_equity_targets_and_affirmative_action_plans),
    ("49_strategic_human_capital_alignment_with_corporate_goals", generate_49_strategic_human_capital_alignment_with_corporate_goals),
    ("50_master_human_resources_function_synthesis", generate_50_master_human_resources_function_synthesis),
]


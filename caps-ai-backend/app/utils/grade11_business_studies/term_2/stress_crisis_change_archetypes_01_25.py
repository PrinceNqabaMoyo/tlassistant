"""Grade 11 Business Studies Term 2 Topic 9: Stress, crisis and change management.
Archetypes 01 to 25: Workplace Stress Causes, Effects, Employee Stress Coping, and Crisis Response.

Complies strictly with:
- 6-Pillar Generator Contract
- Strict deterministic seed logic (seed-varied questions & vector SVGs)
- Pure deterministic Python
- Zero meta-curriculum phrasing
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .stress_crisis_change_common import (
    ENTERPRISE_CRISIS_BANK,
    build_crisis_management_lifecycle_funnel_svg,
    build_kotters_8_steps_change_ladder_svg,
    build_stress_performance_yerkes_dodson_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Subskills 01 - 25
# ---------------------------------------------------------------------------

def q01_meaning_of_workplace_stress(seed: int) -> Dict[str, Any]:
    """01: Defines and explains the core meaning of stress in the workplace."""
    rng = random.Random(seed)
    subskill_id = "01_meaning_of_workplace_stress"

    correct = "A state of mental or emotional strain or tension resulting from adverse or demanding circumstances that exceed an employee's coping capacity."
    distractors = [
        "A formal disciplinary hearing where an employee is dismissed for severe insubordination.",
        "An annual paid holiday trip organized by trade unions to celebrate productivity milestones.",
        "A statutory municipal tax levied on companies that exceed standard carbon emission limits.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which statement correctly defines the meaning of 'stress' within a modern business workplace?"
    )
    explanation = (
        "In business studies, stress is defined as a state of emotional strain or mental tension resulting from adverse "
        "or demanding workplace circumstances. It represents the body's physical and psychological response when work demands "
        "outweigh an individual's ability to cope, negatively affecting memory, concentration, and performance."
    )
    hints = [
        "What psychological and physical state results when work pressure exceeds a person's coping abilities?",
        "Is stress a disciplinary hearing or an emotional/mental strain under demanding conditions?",
        "Stress is a state of mental or emotional strain resulting from adverse or demanding circumstances.",
    ]
    misconceptions = [
        "confusing_stress_with_routine_disciplinary_procedures",
        "believing_stress_is_purely_physical_with_no_psychological_component",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q02_causes_of_stress_heavy_workload_and_deadlines(seed: int) -> Dict[str, Any]:
    """02: Analyzes heavy workloads, unrealistic targets, and tight deadlines as workplace stressors."""
    rng = random.Random(seed)
    subskill_id = "02_causes_of_stress_heavy_workload_and_deadlines"
    scenario = rng.choice(ENTERPRISE_CRISIS_BANK)

    correct = "Assigning excessive volume of tasks with compressed delivery deadlines, creating time pressure that exhausts employee coping mechanisms."
    distractors = [
        "Providing ergonomic desks, fresh drinking water, and structured 15-minute relaxation intervals.",
        "Distributing workloads evenly across trained staff members with realistic buffer delivery dates.",
        "Eliminating all daily sales targets and allowing workers to set their own voluntary completion schedules.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"At {scenario['company']} in {scenario['city']}, {scenario['stressor']}. "
        f"How does an excessive workload combined with tight deadlines cause acute stress among employees?"
    )
    explanation = (
        "When employees are assigned disproportionate workloads under aggressive time pressure and unrealistic targets, "
        "they experience cognitive overload and chronic anxiety. The inability to complete assigned work within standard "
        "working hours leads to mental exhaustion, declining accuracy, and physical fatigue."
    )
    hints = [
        "What happens when employees are given far more tasks than can be realistically completed in the allocated time?",
        "How do unrealistic deadlines affect an employee's mental anxiety and fatigue levels?",
        "Excessive task volumes combined with tight time pressure overwhelm coping mechanisms.",
    ]
    misconceptions = [
        "believing_heavy_workloads_always_lead_to_higher_productivity",
        "confusing_reasonable_time_management_with_workload_overload",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q03_causes_of_stress_long_hours_and_shift_work(seed: int) -> Dict[str, Any]:
    """03: Evaluates long working hours and poorly coordinated shift systems as causes of workplace stress."""
    rng = random.Random(seed)
    subskill_id = "03_causes_of_stress_long_hours_and_shift_work"
    scenario = ENTERPRISE_CRISIS_BANK[0]

    correct = "Disrupting natural sleep cycles and recovery periods through consecutive double shifts, causing chronic physical fatigue and cognitive lapses."
    distractors = [
        "Adhering strictly to the 45-hour weekly limit under the Basic Conditions of Employment Act (BCEA).",
        "Providing transport allowances and hot balanced meals during standard daylight working hours.",
        "Allowing flexible remote work schedules that empower employees to choose their preferred working hours.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"Operators at {scenario['company']} work consecutive double 12-hour shifts to clear backlogs. "
        f"Why do poorly designed shift systems and extended working hours trigger severe workplace stress?"
    )
    explanation = (
        "Working excessive hours without adequate rest intervals disrupts circadian rhythms and deprives the human body "
        "of necessary physical and mental recovery. Chronic sleep deprivation impairs memory, increases error rates on machinery, "
        "and causes severe physiological stress and burnout."
    )
    hints = [
        "How do double shifts and night work affect sleep patterns and physical health?",
        "What happens to employee concentration when rest intervals are insufficient?",
        "Extended hours and erratic shift systems disrupt natural sleep and cause chronic fatigue.",
    ]
    misconceptions = [
        "assuming_employees_can_adapt_to_indefinite_overtime_without_health_consequences",
        "confusing_overtime_remuneration_with_adequate_physical_rest",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q04_causes_of_stress_incompetent_management(seed: int) -> Dict[str, Any]:
    """04: Examines how incompetent, authoritarian, or disorganized management generates workplace stress."""
    rng = random.Random(seed)
    subskill_id = "04_causes_of_stress_incompetent_management"

    correct = "Issuing contradictory instructions, failing to delegate authority, lacking technical empathy, and blaming subordinates for managerial planning failures."
    distractors = [
        "Providing clear job descriptions, regular performance feedback, and empathetic managerial mentorship.",
        "Delegating tasks transparently with necessary resources and measurable quality milestones.",
        "Encouraging open-door communication where employees freely share operational bottlenecks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How does incompetent or ineffective management directly induce chronic stress among subordinate employees?"
    )
    explanation = (
        "Incompetent managers create a chaotic and unpredictable work environment through conflicting directives, "
        "micromanagement, poor resource allocation, lack of accountability, and unfair scapegoating of employees. This "
        "leaves workers feeling helpless, frustrated, and in constant fear of reprimand."
    )
    hints = [
        "How do workers feel when their supervisor gives contradictory instructions and blames them for mistakes?",
        "Does micromanagement and lack of managerial direction increase or decrease employee anxiety?",
        "Contradictory instructions, poor planning, and unfair blame create chronic workplace anxiety.",
    ]
    misconceptions = [
        "believing_harsh_managerial_criticism_motivates_workers_without_inducing_stress",
        "assuming_subordinates_are_solely_responsible_for_workplace_dysfunction",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q05_causes_of_stress_job_insecurity_and_bullying(seed: int) -> Dict[str, Any]:
    """05: Analyzes job insecurity, corporate restructuring rumours, bullying, and harassment as stressors."""
    rng = random.Random(seed)
    subskill_id = "05_causes_of_stress_job_insecurity_and_bullying"
    scenario = ENTERPRISE_CRISIS_BANK[4]

    correct = "Fear of sudden retrenchment combined with hostile workplace harassment undermines psychological safety, keeping employees in constant dread."
    distractors = [
        "Signing permanent employment contracts with guaranteed retirement annuities and medical aid contributions.",
        "Undergoing constructive annual performance appraisals linked to transparent merit-based promotions.",
        "Participating in collaborative team-building retreats that foster mutual respect and cross-departmental trust.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"At {scenario['company']}, {scenario['change_context']}. "
        f"How does widespread job insecurity and interpersonal bullying aggravate workplace stress levels?"
    )
    explanation = (
        "Job insecurity—fuelled by rumours of imminent layoffs or retrenchments—threatens an employee's financial livelihood "
        "and basic survival needs. When compounded by verbal harassment, intimidation, or exclusion, psychological safety "
        "collapses, inducing severe anxiety, clinical depression, and reduced cognitive engagement."
    )
    hints = [
        "What happens to an employee's mental state when they fear losing their livelihood every day?",
        "How does bullying from supervisors or peers affect workplace morale and psychological well-being?",
        "Constant fear of retrenchment and hostile harassment destroys psychological safety and creates chronic dread.",
    ]
    misconceptions = [
        "thinking_job_insecurity_acts_as_a_healthy_incentive_for_higher_output",
        "confusing_constructive_performance_feedback_with_toxic_bullying",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q06_causes_of_stress_technological_advancement(seed: int) -> Dict[str, Any]:
    """06: Evaluates technostress: adapting to 4IR automation, new software, and fear of obsolescence."""
    rng = random.Random(seed)
    subskill_id = "06_causes_of_stress_technological_advancement"
    scenario = ENTERPRISE_CRISIS_BANK[0]

    correct = "Rapid technological upgrades without adequate user onboarding, creating anxiety over potential job redundancy and incompetence."
    distractors = [
        "Providing comprehensive digital skills workshops, step-by-step user manuals, and technical helpdesks.",
        "Using proven manual paper registers that all veteran employees have operated comfortably for 30 years.",
        "Automating hazardous repetitive lifting tasks to protect factory floor workers from physical injury.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"As {scenario['company']} embarks on {scenario['change_context']}, why do rapid technological changes "
        f"cause technostress among veteran employees?"
    )
    explanation = (
        "Technostress arises when businesses introduce complex software or automated systems without adequate training. "
        "Employees struggle to keep pace with new digital workflows, feel overwhelmed by information overload, and live in "
        "constant fear that their manual skills will be rendered redundant by machines."
    )
    hints = [
        "Why do older or less tech-savvy workers feel stressed when new digital systems are rolled out overnight?",
        "What fear arises when machines take over tasks previously done by human hands?",
        "Rapid tech changes without training cause anxiety over digital competence and job redundancy.",
    ]
    misconceptions = [
        "assuming_all_employees_embrace_new_technology_instantly_without_anxiety",
        "believing_technological_stress_only_affects_it_department_engineers",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q07_causes_of_stress_inadequate_training_and_resources(seed: int) -> Dict[str, Any]:
    """07: Analyzes stress caused by inadequate tools, insufficient budget, and lack of training."""
    rng = random.Random(seed)
    subskill_id = "07_causes_of_stress_inadequate_training_and_resources"

    correct = "Expecting employees to deliver high-quality outputs while depriving them of necessary tools, functional equipment, and skills training."
    distractors = [
        "Supplying high-speed computers, specialized diagnostic software, and accredited external coaching courses.",
        "Setting reasonable output targets aligned with the capacity of existing operational machinery.",
        "Providing continuous professional development (CPD) points and paid study leave for employees.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Why does a lack of operational resources and inadequate skills training generate severe stress in the workplace?"
    )
    explanation = (
        "When management demands high performance targets but fails to provide the required machinery, budget, raw materials, "
        "or technical training, employees are placed in a double-bind. They are held accountable for outcomes they lack the tools "
        "to deliver, resulting in intense frustration and chronic stress."
    )
    hints = [
        "How would an employee feel if expected to repair complex machinery without tools or training?",
        "What happens when responsibility is given without the resources to execute the job?",
        "Demanding results while denying tools and training creates helplessness and chronic frustration.",
    ]
    misconceptions = [
        "believing_enthusiastic_employees_can_overcome_resource_starvation_without_stress",
        "confusing_resource_constraints_with_personal_laziness",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q08_causes_of_stress_poor_working_conditions(seed: int) -> Dict[str, Any]:
    """08: Evaluates environmental stressors: extreme noise, poor ventilation, lighting, and safety hazards."""
    rng = random.Random(seed)
    subskill_id = "08_causes_of_stress_poor_working_conditions"
    scenario = ENTERPRISE_CRISIS_BANK[4]

    correct = "Physical discomfort from extreme heat, toxic fumes, deafening noise levels, and unhygienic facilities that drain human stamina."
    distractors = [
        "Well-ventilated, climate-controlled offices equipped with noise-cancelling acoustic baffles.",
        "Strict compliance with the Occupational Health and Safety Act (OHSA) and routine safety audits.",
        "Clean, sanitized dining halls offering fresh drinking water and ergonomic seating.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"Technicians at {scenario['company']} in {scenario['city']} work under {scenario['stressor']}. "
        f"How do adverse physical working conditions directly contribute to employee stress?"
    )
    explanation = (
        "Substandard physical environments—such as excessive industrial noise, poor lighting, extreme heat, foul air, "
        "or hazardous machinery—place continuous biological stress on the human body. The physical discomfort and safety "
        "risks accelerate fatigue, trigger headaches, and reduce cognitive endurance."
    )
    hints = [
        "How does working in excessive noise, extreme heat, or hazardous air affect a person's physical body?",
        "What does the Occupational Health and Safety Act mandate to prevent physical environmental stress?",
        "Unfavourable physical environments drain bodily energy and create continuous biological stress.",
    ]
    misconceptions = [
        "thinking_environmental_hazards_only_cause_physical_injuries_without_mental_stress",
        "assuming_workers_can_ignore_toxic_fumes_or_deafening_noise",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q09_causes_of_stress_interpersonal_conflict_and_values(seed: int) -> Dict[str, Any]:
    """09: Analyzes interpersonal clash, clashing cultural values, and lack of teamwork as workplace stressors."""
    rng = random.Random(seed)
    subskill_id = "09_causes_of_stress_interpersonal_conflict_and_values"

    correct = "Ongoing personality clashes, unaddressed grievances, and conflicting cultural beliefs among colleagues that poison the daily working atmosphere."
    distractors = [
        "Constructive brainstorming sessions where diverse cultural viewpoints are synthesized to solve business problems.",
        "A clear company dispute resolution policy administered impartially by an accredited human resource manager.",
        "Collaborative cross-functional task teams that celebrate individual differences and share workload burdens.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How do unmanaged interpersonal conflicts and clashing employee belief systems generate workplace stress?"
    )
    explanation = (
        "When colleagues experience chronic friction, toxic gossip, or cultural intolerance without managerial mediation, "
        "team cohesion breaks down. Employees spend emotional energy navigating office politics and interpersonal hostility "
        "rather than executing their duties, producing deep emotional strain."
    )
    hints = [
        "What happens when team members refuse to cooperate and engage in constant petty arguments?",
        "How does a toxic, hostile peer atmosphere affect an individual's desire to come to work?",
        "Ongoing friction, toxic politics, and cultural intolerance undermine team morale and cause emotional strain.",
    ]
    misconceptions = [
        "confusing_constructive_debate_with_destructive_personal_hostility",
        "believing_managers_should_ignore_toxic_peer_conflict_until_it_solves_itself",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q10_effects_of_stress_absenteeism_and_turnover(seed: int) -> Dict[str, Any]:
    """10: Evaluates absenteeism, frequent sick leave, and high staff turnover as direct business costs of stress."""
    rng = random.Random(seed)
    subskill_id = "10_effects_of_stress_absenteeism_and_turnover"
    scenario = rng.choice(ENTERPRISE_CRISIS_BANK)

    correct = "Stressed employees take frequent sick leave to avoid demanding work conditions, and talented staff resign, driving up recruitment and onboarding costs."
    distractors = [
        "Employees arrive two hours early every morning and voluntarily forfeit their annual leave entitlements.",
        "Staff turnover drops to zero percent because employees refuse to surrender their challenging workstations.",
        "The company's expenditure on job recruitment advertisements and onboarding workshops is permanently eliminated.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"If unmanaged stress persists across {scenario['company']}, how does it translate into costly absenteeism "
        f"and high employee turnover for the enterprise?"
    )
    explanation = (
        "Chronic stress weakens immune systems, leading to genuine physical illnesses (hypertension, migraines, ulcers) "
        "and psychological avoidance (absenteeism). When employees can no longer cope, they quit, forcing the business "
        "to spend extensive funds recruiting, vetting, and training replacements."
    )
    hints = [
        "Why do stressed employees call in sick more frequently?",
        "What do talented employees do when a company environment becomes chronically stressful?",
        "Stress causes illness and avoidance, resulting in high absenteeism and costly employee resignations.",
    ]
    misconceptions = [
        "assuming_absenteeism_is_purely_a_sign_of_employee_dishonesty_rather_than_illness",
        "underestimating_the_financial_cost_of_replacing_staff_who_resign_from_burnout",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q11_effects_of_stress_productivity_and_morale(seed: int) -> Dict[str, Any]:
    """11: Analyzes how chronic workplace stress depresses productivity, quality standards, and staff morale."""
    rng = random.Random(seed)
    subskill_id = "11_effects_of_stress_productivity_and_morale"

    correct = "Exhausted workers suffer from impaired concentration, leading to lower output volumes, high defect rates, and a negative, demotivated atmosphere."
    distractors = [
        "Chronic stress boosts cognitive recall and enables workers to assemble flaw-free products at triple speed.",
        "Workplace morale surges because stressed employees enjoy proving their resilience under extreme pressure.",
        "Customer satisfaction ratings reach record highs because stressed employees become exceptionally patient.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How does widespread workplace stress directly impact business productivity levels and overall employee morale?"
    )
    explanation = (
        "Stress depletes emotional and physical energy, leading to poor concentration, slower working pace, and higher "
        "defect/scrap rates. Low morale spreads across teams, causing disillusionment, disengagement, and substandard customer "
        "service that damages the company's market reputation."
    )
    hints = [
        "What happens to output quality when employees are mentally and physically exhausted?",
        "Does stress improve or destroy enthusiasm, teamwork, and employee morale?",
        "Exhaustion causes poor concentration, higher error rates, and widespread team demotivation.",
    ]
    misconceptions = [
        "believing_extreme_stress_creates_peak_performance_over_sustained_periods",
        "ignoring_the_link_between_employee_morale_and_customer_service_quality",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q12_effects_of_stress_decision_making_errors(seed: int) -> Dict[str, Any]:
    """12: Evaluates cognitive impairment from stress leading to poor judgement, accidents, and financial losses."""
    rng = random.Random(seed)
    subskill_id = "12_effects_of_stress_decision_making_errors"
    scenario = ENTERPRISE_CRISIS_BANK[1]

    correct = "Impaired cognitive processing causes managers and technicians to overlook critical safety signals, miscalculate risk, and trigger operational accidents."
    distractors = [
        "Stress eliminates all human error by forcing the brain into a state of permanent infallible logic.",
        "Stressed dispatchers make faster, more profitable logistics routing decisions than well-rested planners.",
        "Emergency decisions made under extreme panic are statistically superior to structured risk management plans.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"At {scenario['company']}, dispatchers face {scenario['stressor']}. "
        f"Why are employees operating under severe acute stress prone to disastrous decision-making errors?"
    )
    explanation = (
        "Under acute stress, the brain's prefrontal cortex experiences cognitive narrowing ('tunnel vision'). Workers "
        "struggle to analyze complex information, fail to weigh alternative solutions, ignore warning signals, and react "
        "impulsively, resulting in expensive logistical blunders or dangerous physical accidents."
    )
    hints = [
        "How does panic and exhaustion affect a person's ability to evaluate complex financial or safety risks?",
        "What is cognitive tunnel vision under acute pressure?",
        "Stress impairs rational evaluation, leading to impulsive reactions, overlooked risks, and costly errors.",
    ]
    misconceptions = [
        "believing_high_pressure_automatically_sharpens_long_term_strategic_judgement",
        "confusing_hasty_impulsive_reactions_with_decisive_leadership",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q13_importance_of_stress_management_in_workplace(seed: int) -> Dict[str, Any]:
    """13: Analyzes why effective stress management is vital for sustained corporate viability and employee health."""
    rng = random.Random(seed)
    subskill_id = "13_importance_of_stress_management_in_workplace"

    correct = "It curtails absenteeism, sustains consistent productivity, minimizes workplace conflict, and prevents costly employee turnover."
    distractors = [
        "It guarantees that employees will willingly work 80-hour workweeks without requiring overtime compensation.",
        "It eliminates the need for businesses to comply with South African labour legislation or health regulations.",
        "It allows companies to abolish human resource departments and replace all managers with surveillance cameras.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Why is systematic stress management regarded as a vital strategic investment for contemporary South African businesses?"
    )
    explanation = (
        "Proactive workplace stress management preserves organizational health: it curtails absenteeism, prevents burnout, "
        "sustains consistent operational output, fosters positive team dynamics, and reduces the immense financial expense "
        "of employee medical claims and high staff turnover."
    )
    hints = [
        "How does keeping workforce stress under control protect a business's bottom-line profitability?",
        "Does stress management reduce absenteeism and maintain high productivity?",
        "Effective stress management maintains productivity, limits sick leave, and avoids high turnover costs.",
    ]
    misconceptions = [
        "viewing_stress_management_as_an_unnecessary_luxury_expense",
        "believing_stress_is_solely_an_individual_problem_that_businesses_should_ignore",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q14_employee_stress_management_time_management(seed: int) -> Dict[str, Any]:
    """14: Evaluates time management strategies: prioritizing tasks, scheduling, and setting boundaries."""
    rng = random.Random(seed)
    subskill_id = "14_employee_stress_management_time_management"

    correct = "Consulting daily work schedules to prioritize urgent vs important tasks, setting realistic milestones, and delegating non-core duties."
    distractors = [
        "Accepting every additional request from colleagues without question, leading to triple-booked afternoon meetings.",
        "Procrastinating on difficult assignments until one hour before the final deadline to generate adrenaline.",
        "Answering personal social media notifications continuously throughout critical financial auditing tasks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which practical time management strategy should an employee implement to regain control and minimize "
        "workplace stress?"
    )
    explanation = (
        "Disciplined time management reduces anxiety by structuring the workday. An employee should evaluate tasks "
        "using priority matrices, allocate dedicated time blocks for demanding work, set realistic completion milestones, "
        "and avoid taking on excessive unmanageable commitments."
    )
    hints = [
        "How does organizing tasks into 'urgent and important' help lower workplace panic?",
        "Does planning the day ahead in a work schedule reduce last-minute deadline stress?",
        "Prioritizing tasks, scheduling focused blocks, and setting realistic milestones restores control.",
    ]
    misconceptions = [
        "thinking_multitasking_ten_things_at_once_reduces_stress_more_than_prioritizing",
        "confusing_busyness_with_effective_prioritization",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q15_employee_stress_management_balanced_lifestyle(seed: int) -> Dict[str, Any]:
    """15: Identifies balanced lifestyle habits: nutrition, regular exercise, quality sleep, and relaxation."""
    rng = random.Random(seed)
    subskill_id = "15_employee_stress_management_balanced_lifestyle"

    correct = "Eating wholesome nutritious meals, engaging in regular physical exercise, getting 7-8 hours of restful sleep, and pursuing relaxing hobbies."
    distractors = [
        "Consuming high-caffeine energy drinks all night while skipping breakfast and lunch to meet deadlines.",
        "Eliminating all weekend family activities and working 16 hours every Saturday and Sunday from home.",
        "Relying entirely on over-the-counter sedatives to sleep while never engaging in physical exercise.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How does maintaining a balanced lifestyle outside of working hours build an employee's resilience "
        "against workplace stress?"
    )
    explanation = (
        "Physical and mental resilience requires biological maintenance: nutritious food stabilizes blood sugar, physical "
        "exercise burns off cortisol and releases mood-lifting endorphins, and adequate sleep repairs neural pathways. "
        "A healthy body can withstand demanding work pressures far better than an exhausted one."
    )
    hints = [
        "What physical lifestyle habits help the body recover from intense mental pressure at work?",
        "Does exercise, healthy nutrition, and sufficient sleep increase or decrease stress resilience?",
        "Nutritious meals, regular physical exercise, and adequate sleep provide the biological foundation for coping.",
    ]
    misconceptions = [
        "believing_caffeine_and_skipping_sleep_are_effective_long_term_stress_coping_mechanisms",
        "assuming_lifestyle_habits_have_zero_bearing_on_workplace_mental_stamina",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q16_employee_stress_management_self_awareness_and_breaks(seed: int) -> Dict[str, Any]:
    """16: Analyzes self-awareness, recognizing early burnout symptoms, and taking micro-breaks."""
    rng = random.Random(seed)
    subskill_id = "16_employee_stress_management_self_awareness_and_breaks"

    correct = "Recognizing personal bodily warning signs of tension (tight neck, irritability) and taking brief recharge breaks to clear mental fatigue."
    distractors = [
        "Ignoring physical exhaustion completely and continuing to stare at computer screens for 10 straight hours.",
        "Walking off the job permanently without informing managers whenever a challenging assignment is delivered.",
        "Blaming junior coworkers in loud confrontational outbursts whenever personal fatigue sets in.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Why is emotional self-awareness and taking scheduled short breaks essential for personal stress management?"
    )
    explanation = (
        "Self-awareness allows an individual to detect physical and psychological warning signs (such as jaw clenching, "
        "headaches, irritability) before reaching full burnout. Taking short micro-breaks (stretching, deep breathing, a brief walk) "
        "resets cognitive attention spans and dissipates acute physiological tension."
    )
    hints = [
        "What should a worker do when they notice their shoulders tensing up and their patience wearing thin?",
        "Do short 5-minute mental breaks help or hinder sustained concentration during long workdays?",
        "Recognizing early physical tension signals and taking brief recovery breaks restores cognitive focus.",
    ]
    misconceptions = [
        "thinking_taking_a_5_minute_stretch_break_is_a_waste_of_company_time",
        "believing_burnout_happens_instantly_without_any_prior_warning_symptoms",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q17_business_interventions_wellness_programs(seed: int) -> Dict[str, Any]:
    """17: Evaluates enterprise-level stress interventions: Employee Assistance Programs (EAPs) and wellness days."""
    rng = random.Random(seed)
    subskill_id = "17_business_interventions_wellness_programs"
    scenario = rng.choice(ENTERPRISE_CRISIS_BANK)

    correct = "Providing confidential Employee Assistance Programs (EAP), psychological counselling, ergonomic workstations, and wellness screening days."
    distractors = [
        "Installing hidden surveillance microphones above bathroom stalls to detect stressed employees.",
        "Firing any employee who reports feeling overwhelmed and replacing them with temporary casual labourers.",
        "Cutting lunch breaks in half to ensure workers remain occupied and have no time to think about stress.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"What enterprise-level wellness intervention can {scenario['company']} implement to systematically support "
        f"employees suffering from workplace stress?"
    )
    explanation = (
        "Forward-thinking employers introduce Employee Assistance Programs (EAPs) providing confidential professional "
        "counselling for mental health, debt, and substance abuse. They also offer ergonomic workplace assessments, "
        "wellness health screening days, and stress inoculation training for supervisors."
    )
    hints = [
        "What does an Employee Assistance Program (EAP) provide to stressed staff members?",
        "Can a company offer confidential psychological counselling and wellness screenings?",
        "EAPs, confidential professional counselling, and ergonomic improvements support stressed employees.",
    ]
    misconceptions = [
        "assuming_wellness_programs_are_purely_cosmetic_with_no_measurable_health_impact",
        "believing_employees_who_access_eap_counselling_should_face_career_penalties",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q18_meaning_and_nature_of_workplace_crisis(seed: int) -> Dict[str, Any]:
    """18: Defines a workplace crisis: unforeseen emergency, sudden disruption, and threat to survival."""
    rng = random.Random(seed)
    subskill_id = "18_meaning_and_nature_of_workplace_crisis"

    correct = "An unforeseen, sudden, or disastrous event that severely disrupts normal operations and poses an acute threat to people, assets, or business survival."
    distractors = [
        "A routine monthly inventory stock-take scheduled six months in advance by the procurement department.",
        "A planned public holiday where the factory closes according to the official national calendar.",
        "An annual general meeting where shareholders vote on standard auditor reappointments.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which statement correctly defines the meaning and nature of a 'crisis' in the business environment?"
    )
    explanation = (
        "A business crisis is an unforeseen, abrupt, or potentially catastrophic event that disrupts daily operations, "
        "threatens the physical safety of employees or customers, endangers company assets, and jeopardizes the organization's "
        "financial survival and public reputation."
    )
    hints = [
        "Is a crisis a planned scheduled event or an unexpected emergency that threatens operations?",
        "What distinguishes a routine operational challenge from a full-blown business crisis?",
        "A crisis is an unforeseen, sudden emergency that disrupts operations and threatens business survival.",
    ]
    misconceptions = [
        "confusing_routine_operational_planning_with_an_unforeseen_crisis",
        "assuming_all_business_problems_constitute_a_true_crisis",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_crisis_management_lifecycle_funnel_svg(seed), "diagram_role": "context"},
    )


def q19_crisis_examples_fire_flood_and_property_loss(seed: int) -> Dict[str, Any]:
    """19: Analyzes workplace crises from natural disasters, warehouse fires, and flash flooding."""
    rng = random.Random(seed)
    subskill_id = "19_crisis_examples_fire_flood_and_property_loss"
    scenario = ENTERPRISE_CRISIS_BANK[1]

    correct = "Sudden physical destruction of capital assets, inventory loss, and infrastructure submergence requiring immediate emergency evacuation and asset salvaging."
    distractors = [
        "Standard seasonal rainfall that gently waters municipal landscaping around the administrative office park.",
        "Routine fire drill rehearsals conducted with municipal emergency services with advance employee notice.",
        "A planned replacement of old warehouse lightbulbs with energy-efficient LED luminaires.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['company']} experiences {scenario['crisis_event']}. "
        f"What operational characteristics define this physical disaster as a severe corporate crisis?"
    )
    explanation = (
        "Disasters like flash flooding or industrial fires represent severe crises because they strike without warning, "
        "destroy expensive equipment and stored goods, endanger worker lives, and halt commercial cash generation immediately, "
        "necessitating emergency containment and insurance recovery protocols."
    )
    hints = [
        "What happens when floodwaters or fires destroy a company's main storage depot?",
        "Why is sudden property destruction classified as a high-severity crisis?",
        "It involves sudden physical destruction of assets and an immediate halt to operations.",
    ]
    misconceptions = [
        "believing_routine_fire_drills_are_identical_to_an_actual_emergency_crisis",
        "assuming_insurance_coverage_eliminates_the_immediate_operational_disruption_of_a_flood",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_crisis_management_lifecycle_funnel_svg(seed), "diagram_role": "context"},
    )


def q20_crisis_examples_power_outages_and_load_shedding(seed: int) -> Dict[str, Any]:
    """20: Evaluates sudden power failures, substation explosions, and unannounced blackouts as business crises."""
    rng = random.Random(seed)
    subskill_id = "20_crisis_examples_power_outages_and_load_shedding"
    scenario = ENTERPRISE_CRISIS_BANK[0]

    correct = "Sudden interruption of manufacturing lines, potential machinery damage, ruined work-in-progress, and complete digital communication blackout."
    distractors = [
        "Scheduled switching off of office lights during the international Earth Hour awareness event.",
        "Installing rooftop solar photovoltaic panels over the weekend while the factory is routinely closed.",
        "A 5% reduction in monthly electricity tariffs negotiated with the municipal energy department.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"At {scenario['company']} in {scenario['city']}, {scenario['crisis_event']}. "
        f"Why does a sudden unannounced electrical blackout trigger an acute operational crisis for a manufacturer?"
    )
    explanation = (
        "Sudden loss of high-voltage industrial power brings assembly lines to an abrupt halt, risks damaging delicate "
        "robotic circuitry, traps raw materials inside smelting furnaces, cuts security and IT networks, and creates heavy "
        "financial losses unless standby backup diesel generators engage immediately."
    )
    hints = [
        "What happens to heavy industrial machinery when electricity abruptly cuts out during operation?",
        "Can a modern factory produce goods or communicate without electrical power?",
        "Sudden blackouts halt production lines, ruin work-in-progress, and disrupt digital systems.",
    ]
    misconceptions = [
        "thinking_power_outages_only_cause_minor_inconveniences_like_dim_lights",
        "underestimating_the_financial_loss_of_spoiled_materials_trapped_in_halted_machinery",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_crisis_management_lifecycle_funnel_svg(seed), "diagram_role": "context"},
    )


def q21_crisis_examples_machinery_breakdown_and_supply_chain(seed: int) -> Dict[str, Any]:
    """21: Analyzes critical machinery breakdown and key supplier bottlenecks as operational crises."""
    rng = random.Random(seed)
    subskill_id = "21_crisis_examples_machinery_breakdown_and_supply_chain"
    scenario = ENTERPRISE_CRISIS_BANK[4]

    correct = "A catastrophic breakdown of primary processing apparatus halting all production and jeopardizing contracted delivery dates."
    distractors = [
        "Routine oil changes and scheduled filter replacements performed by technicians during quiet holiday breaks.",
        "Purchasing an extra spare fan belt to store in the maintenance tools cupboard for future use.",
        "Signing a 3-year guaranteed supply agreement with an alternative backup fertilizer distributor.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['company']} faces {scenario['crisis_event']}. "
        f"Why does a sudden catastrophic equipment or supply failure constitute a severe business crisis?"
    )
    explanation = (
        "When key machinery suffers a sudden breakdown or primary inputs are severed, production stops dead. The firm "
        "cannot fulfil client purchase orders, breaches delivery SLAs, faces penalty clauses, and risks losing major "
        "export clients to competitors unless emergency repairs or alternative sourcing are activated instantly."
    )
    hints = [
        "What happens when the single machine responsible for packaging all products suddenly breaks down?",
        "How does a supply breakdown impact client contracts and commercial cash flow?",
        "Catastrophic equipment breakdown halts output and threatens contractual breach with clients.",
    ]
    misconceptions = [
        "confusing_routine_preventative_maintenance_with_catastrophic_breakdowns",
        "believing_clients_will_excuse_delayed_deliveries_indefinitely_without_penalties",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_crisis_management_lifecycle_funnel_svg(seed), "diagram_role": "context"},
    )


def q22_crisis_examples_strikes_and_labour_unrest(seed: int) -> Dict[str, Any]:
    """22: Evaluates wildcat strikes, industrial action, and labour unrest as workplace crises."""
    rng = random.Random(seed)
    subskill_id = "22_crisis_examples_strikes_and_labour_unrest"
    scenario = ENTERPRISE_CRISIS_BANK[3]

    correct = "An unannounced work stoppage paralyzing output, accompanied by picketing, potential intimidation, and severe dispute impasses."
    distractors = [
        "Annual collective bargaining negotiations concluded peacefully with a signed two-year wage agreement.",
        "A quarterly workplace forum meeting where shop stewards discuss health and safety improvements with management.",
        "Voluntary participation by workers in an off-site community charity marathon on a public holiday.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"At {scenario['company']} in {scenario['city']}, {scenario['crisis_event']}. "
        f"What makes an unprotected strike or sudden labour unrest a dangerous business crisis?"
    )
    explanation = (
        "An unprotected strike causes an immediate, hostile shutdown of operational bays. Beyond daily revenue losses, "
        "labour unrest risks asset vandalism, intimidates non-striking staff, inflames employee-management distrust, and "
        "requires careful legal and dispute containment to avoid violent escalation."
    )
    hints = [
        "What happens when hundreds of workers down tools without warning and block factory gates?",
        "Why is an unprotected wildcat strike considered a volatile emergency situation?",
        "It causes an immediate operational shutdown, potential asset damage, and severe dispute escalation.",
    ]
    misconceptions = [
        "confusing_orderly_protected_bargaining_with_volatile_wildcat_strikes",
        "assuming_management_can_simply_ignore_striking_workforces_without_consequence",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_crisis_management_lifecycle_funnel_svg(seed), "diagram_role": "context"},
    )


def q23_crisis_examples_theft_fraud_and_cyberattacks(seed: int) -> Dict[str, Any]:
    """23: Analyzes internal fraud, syndicate theft, ransomware, and cyberattacks as modern enterprise crises."""
    rng = random.Random(seed)
    subskill_id = "23_crisis_examples_theft_fraud_and_cyberattacks"
    scenario = ENTERPRISE_CRISIS_BANK[2]

    correct = "Malicious encryption of mission-critical databases, data extortion, customer privacy breaches, and paralyzed transaction systems."
    distractors = [
        "A routine software security update installed automatically at midnight by verified network administrators.",
        "Upgrading checkout counter barcode scanners with newer models during the annual store revamp.",
        "Sending an email newsletter to registered loyalty club members informing them of weekly grocery discounts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['company']} suffers {scenario['crisis_event']}. "
        f"Why is a ransomware cyberattack classified as a high-stakes corporate crisis under POPIA and common law?"
    )
    explanation = (
        "Ransomware halts business immediately: cash registers and order processing freeze, financial records are held hostage, "
        "and confidential consumer information may be leaked. Under the Protection of Personal Information Act (POPIA), "
        "data breaches trigger severe legal liability, heavy fines, and catastrophic reputational damage."
    )
    hints = [
        "What happens when hackers lock a retail supermarket's entire cash register and inventory database?",
        "What legal responsibilities arise under POPIA when customer data is breached?",
        "Ransomware paralyzes transaction systems, extorts data, and exposes the firm to severe legal liability.",
    ]
    misconceptions = [
        "believing_cyberattacks_are_minor_it_glitches_that_do_not_threaten_core_business",
        "thinking_paying_hackers_a_ransom_guarantees_immediate_safe_data_recovery",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_crisis_management_lifecycle_funnel_svg(seed), "diagram_role": "context"},
    )


def q24_crisis_management_pre_crisis_planning_and_contingency(seed: int) -> Dict[str, Any]:
    """24: Evaluates pre-crisis risk audits, emergency contingency plans, and standard operating procedures (SOPs)."""
    rng = random.Random(seed)
    subskill_id = "24_crisis_management_pre_crisis_planning_and_contingency"

    correct = "Conducting proactive risk audits, formulating emergency contingency protocols, and training dedicated response teams before disaster strikes."
    distractors = [
        "Waiting until a disaster destroys the facility before considering how to respond or evacuate staff.",
        "Assuming that modern insurance contracts eliminate the need for fire extinguishers or emergency exit signs.",
        "Keeping all emergency telephone numbers secret so employees do not call municipal fire departments unnecessarily.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What is the primary objective of formulating proactive contingency plans and conducting pre-crisis risk audits?"
    )
    explanation = (
        "Pre-crisis planning identifies foreseeable operational hazards (fires, IT collapse, power outages) and establishes "
        "clear action plans, evacuation procedures, backup systems, and chain-of-command responsibilities before an emergency occurs, "
        "dramatically reducing response times and saving lives and assets."
    )
    hints = [
        "Why do smart businesses prepare for disasters before they actually happen?",
        "What is the purpose of having written emergency Standard Operating Procedures (SOPs)?",
        "Pre-crisis planning establishes hazard audits, contingency protocols, and response teams before disaster occurs.",
    ]
    misconceptions = [
        "assuming_crises_are_completely_unpredictable_making_advance_planning_useless",
        "believing_written_contingency_plans_never_need_to_be_practiced_or_updated",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_crisis_management_lifecycle_funnel_svg(seed), "diagram_role": "context"},
    )


def q25_crisis_management_immediate_calm_containment(seed: int) -> Dict[str, Any]:
    """25: Analyzes immediate crisis response: calm assessment, containment, safety first, and damage control."""
    rng = random.Random(seed)
    subskill_id = "25_crisis_management_immediate_calm_containment"
    scenario = rng.choice(ENTERPRISE_CRISIS_BANK)

    correct = "Responding calmly, assessing the hazard immediately, prioritizing human safety, and isolating the danger to prevent cascading damage."
    distractors = [
        "Panicking, shouting contradictory orders across factory loudspeakers, and running out of the facility alone.",
        "Ignoring the emergency sirens and ordering factory technicians to remain on the production floor regardless of danger.",
        "Hiding the disaster from municipal authorities and instructing injured employees to continue working.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"When {scenario['crisis_event']} occurs at {scenario['company']}, what is the mandatory first operational "
        f"step the crisis management team must execute?"
    )
    explanation = (
        "At the onset of any emergency, leaders must remain calm, rapidly evaluate the severity of the crisis, prioritize "
        "human life through emergency evacuations, activate the response team, and isolate the source of danger (containment) "
        "to prevent wider damage to personnel and infrastructure."
    )
    hints = [
        "What is the golden rule when an emergency suddenly breaks out: panic or calm assessment?",
        "Whose safety comes first in any workplace emergency: human lives or company machinery?",
        "Leaders must remain calm, evaluate the hazard, prioritize human safety, and isolate the danger.",
    ]
    misconceptions = [
        "believing_saving_company_inventory_takes_priority_over_evacuating_human_workers",
        "thinking_aggressive_panicked_shouting_is_a_sign_of_effective_emergency_leadership",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_crisis_management_lifecycle_funnel_svg(seed), "diagram_role": "context"},
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_meaning_of_workplace_stress": q01_meaning_of_workplace_stress,
    "02_causes_of_stress_heavy_workload_and_deadlines": q02_causes_of_stress_heavy_workload_and_deadlines,
    "03_causes_of_stress_long_hours_and_shift_work": q03_causes_of_stress_long_hours_and_shift_work,
    "04_causes_of_stress_incompetent_management": q04_causes_of_stress_incompetent_management,
    "05_causes_of_stress_job_insecurity_and_bullying": q05_causes_of_stress_job_insecurity_and_bullying,
    "06_causes_of_stress_technological_advancement": q06_causes_of_stress_technological_advancement,
    "07_causes_of_stress_inadequate_training_and_resources": q07_causes_of_stress_inadequate_training_and_resources,
    "08_causes_of_stress_poor_working_conditions": q08_causes_of_stress_poor_working_conditions,
    "09_causes_of_stress_interpersonal_conflict_and_values": q09_causes_of_stress_interpersonal_conflict_and_values,
    "10_effects_of_stress_absenteeism_and_turnover": q10_effects_of_stress_absenteeism_and_turnover,
    "11_effects_of_stress_productivity_and_morale": q11_effects_of_stress_productivity_and_morale,
    "12_effects_of_stress_decision_making_errors": q12_effects_of_stress_decision_making_errors,
    "13_importance_of_stress_management_in_workplace": q13_importance_of_stress_management_in_workplace,
    "14_employee_stress_management_time_management": q14_employee_stress_management_time_management,
    "15_employee_stress_management_balanced_lifestyle": q15_employee_stress_management_balanced_lifestyle,
    "16_employee_stress_management_self_awareness_and_breaks": q16_employee_stress_management_self_awareness_and_breaks,
    "17_business_interventions_wellness_programs": q17_business_interventions_wellness_programs,
    "18_meaning_and_nature_of_workplace_crisis": q18_meaning_and_nature_of_workplace_crisis,
    "19_crisis_examples_fire_flood_and_property_loss": q19_crisis_examples_fire_flood_and_property_loss,
    "20_crisis_examples_power_outages_and_load_shedding": q20_crisis_examples_power_outages_and_load_shedding,
    "21_crisis_examples_machinery_breakdown_and_supply_chain": q21_crisis_examples_machinery_breakdown_and_supply_chain,
    "22_crisis_examples_strikes_and_labour_unrest": q22_crisis_examples_strikes_and_labour_unrest,
    "23_crisis_examples_theft_fraud_and_cyberattacks": q23_crisis_examples_theft_fraud_and_cyberattacks,
    "24_crisis_management_pre_crisis_planning_and_contingency": q24_crisis_management_pre_crisis_planning_and_contingency,
    "25_crisis_management_immediate_calm_containment": q25_crisis_management_immediate_calm_containment,
}

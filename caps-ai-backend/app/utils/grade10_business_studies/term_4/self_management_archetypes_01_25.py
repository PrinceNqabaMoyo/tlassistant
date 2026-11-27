"""Grade 10 Business Studies Term 4 Topic 17: Self Management.
Archetypes 01 to 25.

Subskills:
01_self_management_concept_and_business_impact
02_personal_strengths_and_weaknesses_audit
03_personal_swot_analysis_framework
04_emotional_intelligence_self_awareness
05_emotional_intelligence_self_regulation
06_emotional_intelligence_empathy_and_social_skills
07_smart_goal_setting_framework
08_short_medium_and_long_term_career_goals
09_time_management_principles_and_benefits
10_eisenhower_matrix_urgent_vs_important
11_eisenhower_quadrant_1_crisis_management
12_eisenhower_quadrant_2_strategic_growth
13_eisenhower_quadrant_3_delegating_distractions
14_eisenhower_quadrant_4_eliminating_time_wasters
15_pareto_eighty_twenty_principle_in_productivity
16_daily_to_do_lists_and_task_prioritisation
17_overcoming_procrastination_strategies
18_managing_workplace_interruptions
19_delegation_techniques_for_efficiency
20_stress_definition_eustress_vs_distress
21_workplace_stressors_and_workload_pressures
22_physical_and_emotional_symptoms_of_stress
23_yerkes_dodson_stress_performance_curve
24_coping_strategies_for_workplace_stress
25_burnout_prevention_and_resilience_building
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .self_management_common import (
    PROFESSIONALS_BANK,
    build_eisenhower_matrix_svg,
    build_personal_swot_radar_svg,
    build_yerkes_dodson_stress_curve_svg,
    make_6pillar_question,
)


def archetype_01_self_management_concept_and_business_impact(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 2", seed=seed)

    question_text = (
        f"{prof['name']}, a {prof['role']} at {prof['company']} in {prof['location']}, is participating in personal mastery training. "
        f"Which statement best defines the concept of self-management in a commercial business context?"
    )
    correct = (
        "The ability to take personal responsibility for one's own actions, manage time, regulate stress, set goals, and direct personal productivity without constant external supervision."
    )
    distractors = [
        "The legal right of junior employees to unilaterally dismiss their department managers without CCMA arbitration.",
        "A system where employees work zero hours per week while receiving 100% of executive board bonuses.",
        "A corporate structure where an enterprise operates without any customers, products, or financial revenue.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="01_self_management_concept_and_business_impact",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Self-management refers to personal accountability and self-regulation: planning one's schedule, managing stress, "
            "controlling impulses, meeting commitments, and driving professional growth independently, making the employee dependable and productive."
        ),
        diagram_svg=svg,
        hints=[
            "Self-management begins with taking personal responsibility.",
            "Consider managing one's own time, stress, and goals without needing micromanagement.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["confusing_self_management_with_anarchy", "assuming_self_management_eliminates_managerial_oversight"],
        difficulty="easy",
    )


def archetype_02_personal_strengths_and_weaknesses_audit(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"{prof['name']} conducts a personal skills audit to plan career advancement. "
        f"Why is identifying personal strengths and weaknesses essential for effective self-management?"
    )
    correct = (
        "It provides realistic self-awareness, allowing an individual to maximize their distinctive talents while taking targeted action to remedy developmental blind spots."
    )
    distractors = [
        "It guarantees that an employee will never make a single mistake throughout their entire career.",
        "It legally forces the employer to double the worker's salary every month automatically.",
        "It serves to prove that the employee has zero flaws and requires no further education or training.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="02_personal_strengths_and_weaknesses_audit",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Self-awareness is the foundation of personal development. Recognizing what one does well (strengths) allows strategic contribution, "
            "while acknowledging developmental areas (weaknesses) guides training and prevents costly career mistakes."
        ),
        diagram_svg=svg,
        hints=[
            "Knowing what you excel at and where you need improvement builds self-awareness.",
            "Strengths can be leveraged; weaknesses can be addressed through training.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["believing_self_audit_guarantees_perfection", "ignoring_developmental_weaknesses_due_to_pride"],
        difficulty="easy",
    )


def archetype_03_personal_swot_analysis_framework(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("SWOT Quadrant", seed=seed)

    question_text = (
        f"{prof['name']} applies a personal SWOT analysis. Which example correctly classifies an internal factor "
        f"versus an external factor in personal career planning?"
    )
    correct = (
        "Internal: High analytical discipline (Strength) or procrastination (Weakness); External: A new company bursary (Opportunity) or economic retrenchments (Threat)."
    )
    distractors = [
        "Internal: Nationwide electrical load-shedding; External: Personal handwriting neatness.",
        "Internal: South African national interest rate increases; External: Personal ability to speak three languages.",
        "All four SWOT quadrants represent external factors governed entirely by municipal legislation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="03_personal_swot_analysis_framework",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "In personal SWOT, Strengths and Weaknesses are internal (under personal control: habits, skills, attitude, discipline). "
            "Opportunities and Threats are external (originating from the business environment: market trends, bursaries, economic conditions, restructuring)."
        ),
        diagram_svg=svg,
        hints=[
            "Internal = personal habits and abilities under your control.",
            "External = broader environment and market conditions outside your direct control.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["inverted_swot_locus_of_control", "confusing_external_threats_with_internal_habits"],
        difficulty="medium",
    )


def archetype_04_emotional_intelligence_self_awareness(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"In Daniel Goleman's Emotional Intelligence (EQ) framework, self-awareness is the foundational pillar. "
        f"How does self-awareness manifest in {prof['name']}'s daily workplace interactions?"
    )
    correct = (
        "Recognizing one's emotional triggers, understanding how one's moods affect colleagues, and accurately assessing personal capabilities and limits."
    )
    distractors = [
        "Imposing personal emotional outbursts on subordinate workers to intimidate them into obedience.",
        "Pretending that human beings possess zero feelings or emotions in commercial business settings.",
        "Refusing to speak with colleagues who hold different religious or philosophical beliefs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="04_emotional_intelligence_self_awareness",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Self-awareness involves conscious reflection on one's emotional state, values, strengths, and behavioral blind spots. "
            "A self-aware professional recognizes emotional triggers early before they negatively affect interpersonal relationships or decisions."
        ),
        diagram_svg=svg,
        hints=[
            "Self-awareness is knowing yourself: your moods, reactions, and triggers.",
            "Think about understanding how your behavior impacts those around you.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["confusing_self_awareness_with_emotional_suppression", "ignoring_interpersonal_impact_of_personal_moods"],
        difficulty="easy",
    )


def archetype_05_emotional_intelligence_self_regulation(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Weaknesses", seed=seed)

    question_text = (
        f"When an unexpected shipment delay disrupts operations, {prof['name']} demonstrates emotional self-regulation. "
        f"Which behavior exemplifies effective self-regulation?"
    )
    correct = (
        "Pausing to remain calm, controlling impulsive frustration, adapting flexibly to changes, and responding with constructive problem-solving."
    )
    distractors = [
        "Screaming insults at delivery drivers and kicking warehouse storage containers in front of clients.",
        "Refusing to communicate with anyone for two weeks while sulking under the office desk.",
        "Blaming the South African Reserve Bank for the late arrival of local postal parcels.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="05_emotional_intelligence_self_regulation",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Self-regulation (self-control) is the ability to govern destructive impulses and moods. It allows a professional to think before acting, "
            "remain poised during workplace crises, and channel emotional energy productively toward constructive solutions."
        ),
        diagram_svg=svg,
        hints=[
            "Self-regulation is self-control: managing impulsive emotional reactions.",
            "Staying calm under pressure and focusing on solutions demonstrates self-regulation.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["equating_self_regulation_with_explosive_venting", "confusing_poise_with_passivity"],
        difficulty="easy",
    )


def archetype_06_emotional_intelligence_empathy_and_social_skills(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Opportunities", seed=seed)

    question_text = (
        f"In working with diverse project teams at {prof['company']}, {prof['name']} applies interpersonal empathy. "
        f"What is the business value of empathy in workplace self-management?"
    )
    correct = (
        "Understanding and appreciating the perspectives, feelings, and needs of colleagues, which resolves conflicts and fosters collaborative trust."
    )
    distractors = [
        "Allowing coworkers to take full credit for one's own work while accepting all blame for their errors.",
        "Forcing all team members to share their personal bank account PINs during team meetings.",
        "Treating all colleagues with contempt to establish an aura of superior corporate authority.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="06_emotional_intelligence_empathy_and_social_skills",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Empathy is the capacity to understand another person's emotional reality and viewpoint. In business, empathetic professionals "
            "communicate more effectively, anticipate customer and colleague concerns, navigate cultural diversity, and build high-trust teams."
        ),
        diagram_svg=svg,
        hints=[
            "Empathy means putting yourself in someone else's shoes.",
            "It enhances teamwork, defuses tension, and strengthens workplace relationships.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["confusing_empathy_with_martyrdom_or_weakness", "overlooking_the_commercial_benefits_of_empathetic_collaboration"],
        difficulty="easy",
    )


def archetype_07_smart_goal_setting_framework(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 2", seed=seed)

    question_text = (
        f"{prof['name']} formulates personal career targets using the SMART goal framework. "
        f"Which career objective satisfies all five SMART criteria?"
    )
    correct = (
        "Complete an accredited introductory project management certificate with a pass mark of >=75% within six months."
    )
    distractors = [
        "Become very wealthy and successful someday whenever good luck happens.",
        "Do some unspecified work at some point in the distant future if not too busy.",
        "Single-handedly cure all global economic recessions before lunchtime tomorrow.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="07_smart_goal_setting_framework",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "SMART goals are Specific (clear outcome), Measurable (quantifiable metric like >=75%), Achievable (realistic), "
            "Relevant (advances career), and Time-bound (clear deadline like within six months). Vague wishes lack actionable focus."
        ),
        diagram_svg=svg,
        hints=[
            "SMART = Specific, Measurable, Achievable, Relevant, Time-bound.",
            "Look for a specific course, measurable score (75%), and clear timeframe (6 months).",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["confusing_vague_wishes_with_smart_goals", "setting_unrealistic_or_unmeasurable_targets"],
        difficulty="easy",
    )


def archetype_08_short_medium_and_long_term_career_goals(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 2", seed=seed)

    question_text = (
        f"{prof['name']} categorizes career goals into time horizons. Which grouping correctly pairs "
        f"goal classifications with standard corporate timeframes?"
    )
    correct = (
        "Short-term goals: days to 1 year; Medium-term goals: 1 to 3 years; Long-term goals: 3 to 5+ years."
    )
    distractors = [
        "Short-term goals: 50 to 100 years; Medium-term goals: 10 minutes; Long-term goals: 24 hours.",
        "Short-term goals: until the next coffee break; Long-term goals: until sunset today.",
        "All goals must be achieved within 60 seconds under South African corporate labour laws.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="08_short_medium_and_long_term_career_goals",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Strategic career planning uses three temporal tiers: Short-term goals (daily habits, completing immediate projects up to 1 year); "
            "Medium-term goals (achieving professional promotion, certifications within 1-3 years); Long-term goals (executive leadership, venture ownership 3-5+ years)."
        ),
        diagram_svg=svg,
        hints=[
            "Short-term = up to 1 year.",
            "Medium-term = 1 to 3 years.",
            "Long-term = 3 to 5+ years.",
        ],
        misconception_tags=["inverted_temporal_horizons", "conflating_daily_routines_with_long_term_career_visions"],
        difficulty="easy",
    )


def archetype_09_time_management_principles_and_benefits(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 2", seed=seed)

    question_text = (
        f"{prof['name']} implements structured time management at {prof['company']}. "
        f"What is the primary business and personal benefit of effective time management?"
    )
    correct = (
        "It increases productivity, reduces stress, ensures critical deadlines are met, and improves overall work-life balance."
    )
    distractors = [
        "It adds extra hours to the 24-hour solar day by altering the Earth's rotational speed.",
        "It guarantees that an employee never has to complete any work assignments ever again.",
        "It allows workers to claim overtime pay for hours they spent sleeping at home.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="09_time_management_principles_and_benefits",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Time is an inelastic, non-renewable resource. Managing it effectively through planning, prioritisation, and discipline "
            "maximizes high-value output, eliminates rush-induced errors, prevents chronic stress, and protects personal well-being."
        ),
        diagram_svg=svg,
        hints=[
            "Managing time well leads to higher output with less anxiety.",
            "Think about meeting deadlines and enjoying a balanced lifestyle.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["assuming_time_management_means_working_24_hours_a_day", "overlooking_stress_reduction_benefits_of_planning"],
        difficulty="easy",
    )


def archetype_10_eisenhower_matrix_urgent_vs_important(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 1", seed=seed)

    question_text = (
        f"In Stephen Covey and Dwight Eisenhower's time matrix, tasks are classified across two dimensions: urgency and importance. "
        f"What is the fundamental difference between an urgent task and an important task?"
    )
    correct = (
        "Urgent tasks demand immediate attention and react to immediate pressure; important tasks contribute significantly to long-term goals and values."
    )
    distractors = [
        "Urgent tasks are always trivial fun activities; important tasks are always boring administrative paperwork.",
        "Important tasks must always be completed within 10 seconds; urgent tasks can be delayed for several decades.",
        "There is no difference, as the two words have identical legal definitions under South African commercial law.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="10_eisenhower_matrix_urgent_vs_important",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Urgency is about time sensitivity (now! ringing phone, deadline). Importance is about value and impact (strategic contribution to long-term goals). "
            "Ineffective professionals let urgency dominate their day, neglecting vital but non-urgent activities like planning and health."
        ),
        diagram_svg=svg,
        hints=[
            "Urgent = requires immediate reaction (screams for attention).",
            "Important = makes a meaningful difference to your long-term success.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["conflating_urgency_with_importance", "assuming_all_urgent_tasks_are_automatically_important"],
        difficulty="medium",
    )


def archetype_11_eisenhower_quadrant_1_crisis_management(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Q1: DO FIRST", seed=seed)

    question_text = (
        f"At {prof['company']}, {prof['name']} faces a critical server failure during month-end billing. "
        f"In which Eisenhower Matrix quadrant does this activity fall, and what action should be taken?"
    )
    correct = (
        "Quadrant 1 (Urgent & Important): Must be handled immediately (Do First) to prevent severe operational disruption."
    )
    distractors = [
        "Quadrant 4 (Not Urgent & Not Important): Should be ignored permanently while playing computer games.",
        "Quadrant 3 (Urgent & Not Important): Should be delegated to an unpaid high school intern without supervision.",
        "Quadrant 2 (Not Urgent & Important): Should be scheduled for review in five years' time.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="11_eisenhower_quadrant_1_crisis_management",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Quadrant 1 encompasses crises, emergencies, and pressing deadlines (both urgent and highly important). "
            "They cannot be deferred or delegated; they demand immediate, focused execution (Do First)."
        ),
        diagram_svg=svg,
        hints=[
            "A server crash during billing is both an immediate emergency (urgent) and critical to revenue (important).",
            "Urgent and Important = Quadrant 1 (Do First).",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["misclassifying_crises_as_quadrant_4_trivia", "delaying_immediate_operational_emergencies"],
        difficulty="easy",
    )


def archetype_12_eisenhower_quadrant_2_strategic_growth(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Q2: SCHEDULE", seed=seed)

    question_text = (
        f"{prof['name']} sets aside three hours every Tuesday morning for proactive strategic planning, relationship building, "
        f"and professional skills development. Which Eisenhower quadrant is this, and why is it vital?"
    )
    correct = (
        "Quadrant 2 (Not Urgent & Important): It represents proactive high-value growth activities that prevent future crises and drive career success."
    )
    distractors = [
        "Quadrant 3 (Urgent & Not Important): It represents time-wasting interruptions that should be eliminated immediately.",
        "Quadrant 4 (Not Urgent & Not Important): It consists of mindless social media scrolling that destroys productivity.",
        "Quadrant 1 (Urgent & Important): It consists exclusively of uncontrollable factory fire emergencies.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="12_eisenhower_quadrant_2_strategic_growth",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Quadrant 2 is the 'Quadrant of Quality and Personal Leadership'. Because these tasks are not screaming for immediate attention (not urgent), "
            "they are easily postponed. Yet investing regular time here builds capability, reduces stress, and prevents Q1 crises."
        ),
        diagram_svg=svg,
        hints=[
            "Strategic planning, learning, and self-care are important, but rarely scream with urgency.",
            "This is Quadrant 2: Schedule dedicated time for it.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["neglecting_quadrant_2_because_it_lacks_urgency", "misclassifying_proactive_planning_as_quadrant_3"],
        difficulty="medium",
    )


def archetype_13_eisenhower_quadrant_3_delegating_distractions(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Q3: DELEGATE", seed=seed)

    question_text = (
        f"While working on an important proposal, {prof['name']} is constantly interrupted by non-essential phone queries "
        f"and routine administrative document filing that others could easily perform. Which quadrant does this represent?"
    )
    correct = (
        "Quadrant 3 (Urgent & Not Important): Tasks that demand immediate attention but add little personal strategic value, and should ideally be delegated or minimized."
    )
    distractors = [
        "Quadrant 1 (Urgent & Important): Critical existential crises that require the CEO's personal intervention.",
        "Quadrant 2 (Not Urgent & Important): Transformative long-term professional development milestones.",
        "Quadrant 5 (Statutory & Unavoidable): Mandatory tax audits conducted by the Department of Labour.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="13_eisenhower_quadrant_3_delegating_distractions",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Quadrant 3 is the 'Quadrant of Deception'. Tasks feel important because they are pressing and urgent (ringing phone, someone knocking), "
            "but they often serve someone else's priorities. Professionals should delegate, automate, or set firm boundaries around Q3 demands."
        ),
        diagram_svg=svg,
        hints=[
            "These tasks feel urgent because someone wants them now, but they don't advance your key goals.",
            "Urgent but Not Important = Quadrant 3 (Delegate).",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["confusing_others_urgency_with_personal_importance", "failing_to_delegate_quadrant_3_tasks"],
        difficulty="medium",
    )


def archetype_14_eisenhower_quadrant_4_eliminating_time_wasters(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Q4: ELIMINATE", seed=seed)

    question_text = (
        f"{prof['name']} notices that hours are lost each week to aimless social media scrolling, reading gossip blogs, "
        f"and sorting old irrelevant digital emails. How does the Eisenhower Matrix treat these activities?"
    )
    correct = (
        "Quadrant 4 (Not Urgent & Not Important): Time wasters and escape mechanisms that produce zero business value and should be eliminated or strictly constrained."
    )
    distractors = [
        "Quadrant 1 (Urgent & Important): High-priority activities essential for company survival.",
        "Quadrant 2 (Not Urgent & Important): Foundational activities required for executive leadership promotion.",
        "Quadrant 3 (Urgent & Not Important): Mandatory legal compliance filings required by SARS.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="14_eisenhower_quadrant_4_eliminating_time_wasters",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Quadrant 4 is the 'Quadrant of Waste'. These activities provide neither urgency nor importance. While brief rest is healthy, "
            "excessive Q4 indulgence drains valuable time, breeds lethargy, and robs individuals of progress toward meaningful goals."
        ),
        diagram_svg=svg,
        hints=[
            "Aimless scrolling and busywork are neither urgent nor important.",
            "Quadrant 4 tasks should be eliminated.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["justifying_chronic_time_wasting_as_strategic_rest", "misclassifying_distraction_as_quadrant_2_renewal"],
        difficulty="easy",
    )


def archetype_15_pareto_eighty_twenty_principle_in_productivity(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 2", seed=seed)

    question_text = (
        f"{prof['name']} applies Vilfredo Pareto's 80/20 Rule to daily business operations. "
        f"What does the Pareto Principle state in the context of personal productivity?"
    )
    correct = (
        "Approximately 80% of valuable business results and outcomes stem from 20% of focused, high-leverage efforts and activities."
    )
    distractors = [
        "80% of workers should be retrenched every 20 days to cut payroll expenditure.",
        "Employees must spend 80 hours per week working and only 20 minutes sleeping.",
        "20% of company revenues must be burned in the factory boiler room to comply with municipal bylaws.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="15_pareto_eighty_twenty_principle_in_productivity",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Pareto Principle (80/20 Rule) asserts an uneven distribution between inputs and outputs: roughly 20% of tasks create 80% of value. "
            "Identifying and prioritizing those critical 20% activities allows professionals to achieve maximum impact with limited time."
        ),
        diagram_svg=svg,
        hints=[
            "Pareto = 80% of results come from 20% of causes/efforts.",
            "Focus on the vital few high-impact activities rather than the trivial many.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["confusing_pareto_with_labor_retrenchment", "assuming_all_activities_produce_equal_business_value"],
        difficulty="easy",
    )


def archetype_16_daily_to_do_lists_and_task_prioritisation(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 1", seed=seed)

    question_text = (
        f"At the start of every working day, {prof['name']} compiles a prioritized to-do list. "
        f"Which method ensures that a daily to-do list remains realistic and effective?"
    )
    correct = (
        "Limiting the list to a small number of critical top-priority tasks (e.g. top 3 must-dos), sequencing them logically, and estimating realistic completion times."
    )
    distractors = [
        "Writing down 300 impossible tasks and feeling like a complete failure when only two are finished.",
        "Refusing to write anything down and relying entirely on random chance to remember deadlines.",
        "Delegating the entire company payroll to a stranger on the street every morning.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="16_daily_to_do_lists_and_task_prioritisation",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "An effective to-do list is selective and sequenced. Overloading lists leads to decision paralysis and demotivation. "
            "Focusing on the top 3-5 priority items (e.g. using the Ivy Lee method or ABCDE ranking) ensures high-impact progress each day."
        ),
        diagram_svg=svg,
        hints=[
            "A 50-item list is overwhelming and unrealistic.",
            "Focus on a core set of top priorities with realistic time estimates.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["overloading_to_do_lists_with_unrealistic_volume", "failing_to_rank_tasks_by_true_importance"],
        difficulty="easy",
    )


def archetype_17_overcoming_procrastination_strategies(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 4", seed=seed)

    question_text = (
        f"{prof['name']} has been postponing a complex financial reconciliation report. "
        f"Which self-management technique effectively overcomes procrastination?"
    )
    correct = (
        "Breaking the complex project into bite-sized micro-tasks, tackling the most difficult task first ('eating the frog'), and committing to a 5-minute starting block."
    )
    distractors = [
        "Waiting until 10 minutes before the deadline while hoping that the entire business miraculously dissolves.",
        "Demanding that the CEO rewrite the report personally on behalf of the junior employee.",
        "Refusing to work until an astrologer predicts that all planetary alignments are completely harmonious.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="17_overcoming_procrastination_strategies",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Procrastination often stems from feeling overwhelmed or fearing imperfection. Proven antidotes include: breaking large tasks into "
            "micro-steps, applying the 5-minute rule (starting for just 5 minutes), removing environmental distractions, and tackling high-resistance tasks first."
        ),
        diagram_svg=svg,
        hints=[
            "Large tasks feel intimidating; break them into smaller manageable chunks.",
            "Taking the first small step creates momentum and beats procrastination.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["waiting_for_perfect_motivation_before_starting", "believing_procrastination_is_incurable_laziness"],
        difficulty="easy",
    )


def archetype_18_managing_workplace_interruptions(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 3", seed=seed)

    question_text = (
        f"Constant unscheduled drop-ins and notifications fragment {prof['name']}'s concentration. "
        f"Which professional boundary management technique restores productive focus?"
    )
    correct = (
        "Scheduling designated 'focus blocks' with closed doors or muted notifications, and batching email responses and phone calls into set time slots."
    )
    distractors = [
        "Throwing a stapler at anyone who walks past the office cubicle.",
        "Deleting all corporate customer email accounts without management authorization.",
        "Submitting an immediate resignation notice whenever someone says good morning.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="18_managing_workplace_interruptions",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Context-switching carries a high cognitive cost: recovering focus after an interruption takes up to 20 minutes. "
            "Professionals protect deep work by establishing clear 'do-not-disturb' focus blocks, muting non-essential pings, and batching communications."
        ),
        diagram_svg=svg,
        hints=[
            "Constantly reacting to notifications breaks focus and lowers productivity.",
            "Protect your focus by time-blocking and batching replies.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["assuming_multitasking_is_more_productive_than_focus", "failing_to_set_diplomatic_workplace_boundaries"],
        difficulty="easy",
    )


def archetype_19_delegation_techniques_for_efficiency(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 3", seed=seed)

    question_text = (
        f"As an assistant supervisor, {prof['name']} must delegate tasks to team members. "
        f"What is a core principle of effective delegation in self-management?"
    )
    correct = (
        "Clearly communicating the desired outcome and deadline, delegating corresponding authority, and providing support while holding the delegate accountable."
    )
    distractors = [
        "Dumping all unpleasant personal chores onto subordinates without explaining what needs to be done.",
        "Micromanaging every single second and intervening every five minutes to redo their work completely.",
        "Refusing to delegate anything because 'nobody on Earth is as talented as I am'.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="19_delegation_techniques_for_efficiency",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Delegation empowers team members while freeing the manager's time for strategic Q2 priorities. Effective delegation requires: "
            "clear briefing of objectives, granting matching authority, agreeing on checkpoints, and trusting the person to execute without micromanagement."
        ),
        diagram_svg=svg,
        hints=[
            "Delegation is not dumping; it is transferring responsibility with authority.",
            "Explain the goal, set deadlines, provide support, and trust the outcome.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["confusing_delegation_with_dumping_blame", "refusing_to_delegate_due_to_perfectionism"],
        difficulty="medium",
    )


def archetype_20_stress_definition_eustress_vs_distress(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_yerkes_dodson_stress_curve_svg("Optimum Stress", seed=seed)

    question_text = (
        f"During an occupational wellness seminar at {prof['company']}, the facilitator distinguishes between eustress and distress. "
        f"Which statement correctly differentiates these two forms of stress?"
    )
    correct = (
        "Eustress is positive, motivating stress that sharpens focus and enhances performance; distress is chronic, overwhelming stress that impairs health and productivity."
    )
    distractors = [
        "Eustress is an illegal chemical substance banned by the Department of Health; distress is a legal tax deduction.",
        "Distress only affects company directors, while eustress is experienced exclusively by part-time cleaners.",
        "There is no difference, as all stress permanently destroys human organ function within 15 minutes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="20_stress_definition_eustress_vs_distress",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Not all stress is harmful. Eustress (good stress) is short-term challenge-driven arousal that boosts energy, motivation, and alertness (e.g. preparing for a presentation). "
            "Distress (bad stress) occurs when demands exceed coping capacity, resulting in anxiety, fatigue, and physical illness."
        ),
        diagram_svg=svg,
        hints=[
            "Eu- means good (eustress = positive motivating stress).",
            "Dis- means negative (distress = debilitating chronic stress).",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["assuming_all_stress_is_intrinsically_harmful", "failing_to_recognize_eustress_as_a_performance_driver"],
        difficulty="easy",
    )


def archetype_21_workplace_stressors_and_workload_pressures(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_yerkes_dodson_stress_curve_svg("Overload", seed=seed)

    question_text = (
        f"An internal health survey at {prof['company']} identifies common workplace stressors. "
        f"Which factor represents a major organizational source of work-related stress?"
    )
    correct = (
        "Unrealistic deadlines, excessive workloads, role ambiguity, poor management communication, and interpersonal workplace conflict."
    )
    distractors = [
        "Receiving annual performance bonuses and positive feedback from satisfied clients.",
        "Having access to fresh filtered drinking water in the staff kitchen.",
        "Working in a clean, ergonomic, well-lit office with fair compensation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="21_workplace_stressors_and_workload_pressures",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Common organizational stressors include: excessive workloads (quantitative overload), lack of role clarity, tight deadlines, "
            "bullying or unsupportive leadership, job insecurity, and lack of control over work pace or decisions."
        ),
        diagram_svg=svg,
        hints=[
            "Think about work conditions that cause anxiety, exhaustion, and tension.",
            "Heavy workloads, unclear roles, bad communication, and conflict are major stressors.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["misidentifying_positive_working_conditions_as_stressors", "ignoring_organizational_causes_of_worker_stress"],
        difficulty="easy",
    )


def archetype_22_physical_and_emotional_symptoms_of_stress(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_yerkes_dodson_stress_curve_svg("Overload", seed=seed)

    question_text = (
        f"{prof['name']} notices that a colleague is suffering from chronic workplace distress. "
        f"Which combination of symptoms signals acute stress overload?"
    )
    correct = (
        "Frequent tension headaches, insomnia, persistent irritability, difficulty concentrating, and social withdrawal."
    )
    distractors = [
        "Uncontrollable joyful laughter and singing operatic arias in the company corridors.",
        "Instantaneous physical transformation into a professional marathon runner.",
        "Ability to work without food, water, or sleep for nine consecutive months.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="22_physical_and_emotional_symptoms_of_stress",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Chronic stress triggers multi-system warning signs: Physical (headaches, muscle tension, sleep disruption, digestive issues), "
            "Emotional (irritability, anxiety, mood swings), and Behavioral (procrastination, absenteeism, withdrawal, impaired focus)."
        ),
        diagram_svg=svg,
        hints=[
            "Stress manifests physically (body) and emotionally (mind).",
            "Headaches, insomnia, irritability, and poor concentration are classic warning signs.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["ignoring_physiological_warning_signs_of_stress", "viewing_stress_symptoms_as_personal_character_flaws"],
        difficulty="easy",
    )


def archetype_23_yerkes_dodson_stress_performance_curve(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_yerkes_dodson_stress_curve_svg("Optimum Stress", seed=seed)

    question_text = (
        f"The Yerkes-Dodson Law illustrates the relationship between stress/arousal and performance. "
        f"What happens to performance when stress levels exceed the optimum midpoint and enter the distress zone?"
    )
    correct = (
        "Performance deteriorates rapidly due to exhaustion, anxiety, cognitive overload, and eventual burnout."
    )
    distractors = [
        "Performance increases exponentially into superhuman mathematical genius.",
        "The employee's physical height permanently increases by 50 centimeters.",
        "The enterprise is automatically granted exempt status from all South African corporate taxes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="23_yerkes_dodson_stress_performance_curve",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Yerkes-Dodson inverted-U curve demonstrates that performance peaks at an optimal level of arousal (eustress). "
            "Beyond that peak, excessive pressure triggers distress: cognitive functioning narrows, errors multiply, and performance plummets toward exhaustion and burnout."
        ),
        diagram_svg=svg,
        hints=[
            "Look at the bell curve: past the peak, the line slopes downward.",
            "Excessive stress harms concentration, causing performance to drop.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["assuming_unlimited_pressure_produces_unlimited_performance", "ignoring_the_inverted_u_performance_curve"],
        difficulty="medium",
    )


def archetype_24_coping_strategies_for_workplace_stress(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_yerkes_dodson_stress_curve_svg("Optimum Stress", seed=seed)

    question_text = (
        f"To manage high project deadlines constructively, {prof['name']} adopts healthy coping mechanisms. "
        f"Which strategy represents an evidence-based, constructive approach to managing workplace stress?"
    )
    correct = (
        "Engaging in regular physical exercise, practicing deep-breathing relaxation, setting realistic boundaries, and seeking peer or counseling support."
    )
    distractors = [
        "Consuming excessive amounts of caffeine and energy drinks while working 36 continuous hours without rest.",
        "Smoking heavily in the workplace bathrooms and venting hostile rage at junior staff.",
        "Ignoring all deadlines completely and deleting company financial databases.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="24_coping_strategies_for_workplace_stress",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Healthy stress coping involves both physiological and psychological strategies: physical activity (lowers cortisol), "
            "mindfulness/breathing, time management, setting firm boundaries, adequate restorative sleep, and leveraging social/EAP support networks."
        ),
        diagram_svg=svg,
        hints=[
            "Constructive coping builds resilience and restores energy.",
            "Exercise, relaxation, boundaries, and seeking support are proven healthy habits.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["adopting_maladaptive_habits_like_substance_abuse", "believing_ignoring_stress_makes_it_disappear"],
        difficulty="easy",
    )


def archetype_25_burnout_prevention_and_resilience_building(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_yerkes_dodson_stress_curve_svg("Overload", seed=seed)

    question_text = (
        f"The human resources director at {prof['company']} introduces a burnout prevention policy. "
        f"What characterizes professional burnout, and how is it prevented?"
    )
    correct = (
        "Burnout is a state of chronic emotional, physical, and mental exhaustion caused by prolonged unmanaged stress; it is prevented through work-life balance, regular rest, and organizational support."
    )
    distractors = [
        "Burnout is an electrical short-circuit in office computers that is prevented by unplugging telephone chargers.",
        "Burnout is a legal punishment imposed by South African courts for filing tax returns late.",
        "Burnout only occurs when temperatures inside factory boiler rooms exceed 500 degrees Celsius.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="25_burnout_prevention_and_resilience_building",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Burnout is a syndrome resulting from chronic workplace stress that has not been successfully managed. "
            "It is marked by exhaustion, cynicism/detachment from work, and a sense of inefficacy. Prevention requires intentional recovery, reasonable workloads, and supportive management."
        ),
        diagram_svg=svg,
        hints=[
            "Burnout is emotional, mental, and physical exhaustion from long-term unmanaged stress.",
            "Prevention involves rest, work-life balance, and support systems.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["confusing_burnout_with_temporary_tiredness", "misidentifying_burnout_as_an_electrical_hazard"],
        difficulty="easy",
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_self_management_concept_and_business_impact": archetype_01_self_management_concept_and_business_impact,
    "02_personal_strengths_and_weaknesses_audit": archetype_02_personal_strengths_and_weaknesses_audit,
    "03_personal_swot_analysis_framework": archetype_03_personal_swot_analysis_framework,
    "04_emotional_intelligence_self_awareness": archetype_04_emotional_intelligence_self_awareness,
    "05_emotional_intelligence_self_regulation": archetype_05_emotional_intelligence_self_regulation,
    "06_emotional_intelligence_empathy_and_social_skills": archetype_06_emotional_intelligence_empathy_and_social_skills,
    "07_smart_goal_setting_framework": archetype_07_smart_goal_setting_framework,
    "08_short_medium_and_long_term_career_goals": archetype_08_short_medium_and_long_term_career_goals,
    "09_time_management_principles_and_benefits": archetype_09_time_management_principles_and_benefits,
    "10_eisenhower_matrix_urgent_vs_important": archetype_10_eisenhower_matrix_urgent_vs_important,
    "11_eisenhower_quadrant_1_crisis_management": archetype_11_eisenhower_quadrant_1_crisis_management,
    "12_eisenhower_quadrant_2_strategic_growth": archetype_12_eisenhower_quadrant_2_strategic_growth,
    "13_eisenhower_quadrant_3_delegating_distractions": archetype_13_eisenhower_quadrant_3_delegating_distractions,
    "14_eisenhower_quadrant_4_eliminating_time_wasters": archetype_14_eisenhower_quadrant_4_eliminating_time_wasters,
    "15_pareto_eighty_twenty_principle_in_productivity": archetype_15_pareto_eighty_twenty_principle_in_productivity,
    "16_daily_to_do_lists_and_task_prioritisation": archetype_16_daily_to_do_lists_and_task_prioritisation,
    "17_overcoming_procrastination_strategies": archetype_17_overcoming_procrastination_strategies,
    "18_managing_workplace_interruptions": archetype_18_managing_workplace_interruptions,
    "19_delegation_techniques_for_efficiency": archetype_19_delegation_techniques_for_efficiency,
    "20_stress_definition_eustress_vs_distress": archetype_20_stress_definition_eustress_vs_distress,
    "21_workplace_stressors_and_workload_pressures": archetype_21_workplace_stressors_and_workload_pressures,
    "22_physical_and_emotional_symptoms_of_stress": archetype_22_physical_and_emotional_symptoms_of_stress,
    "23_yerkes_dodson_stress_performance_curve": archetype_23_yerkes_dodson_stress_performance_curve,
    "24_coping_strategies_for_workplace_stress": archetype_24_coping_strategies_for_workplace_stress,
    "25_burnout_prevention_and_resilience_building": archetype_25_burnout_prevention_and_resilience_building,
}

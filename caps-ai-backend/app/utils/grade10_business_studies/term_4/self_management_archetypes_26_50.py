"""Grade 10 Business Studies Term 4 Topic 17: Self Management.
Archetypes 26 to 50.

Subskills:
26_work_life_balance_strategies_and_boundaries
27_professional_image_grooming_and_dress_code
28_workplace_etiquette_and_courtesy
29_telephone_and_mobile_business_etiquette
30_professional_email_and_digital_communication
31_punctuality_and_attendance_accountability
32_meeting_commitments_and_deadlines
33_personal_ethics_and_integrity_at_work
34_accepting_constructive_feedback_gracefully
35_adaptability_and_navigating_workplace_change
36_continuous_learning_and_skills_development
37_financial_self_management_and_budgeting
38_assertiveness_vs_aggressiveness_communication
39_decision_making_processes_in_self_management
40_problem_solving_under_high_pressure
41_healthy_lifestyle_sleep_and_productivity
42_employee_assistance_programmes_and_wellness
43_conflict_management_in_personal_interactions
44_building_self_confidence_and_agency
45_managing_digital_distractions_and_screen_time
46_organising_physical_and_digital_workspace
47_mentorship_and_career_role_models
48_personal_brand_and_reputation_stewardship
49_aligning_personal_values_with_corporate_mission
50_master_self_management_integration_capstone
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


def archetype_26_work_life_balance_strategies_and_boundaries(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 2", seed=seed)

    question_text = (
        f"{prof['name']} works as a {prof['role']} at {prof['company']} and regularly works late into the evening. "
        f"Which practice demonstrates effective work-life balance in self-management?"
    )
    correct = (
        "Establishing clear psychological and digital boundaries between work hours and personal life, allowing restorative family and rest time."
    )
    distractors = [
        "Sleeping at the office desk permanently and completely abandoning all personal, family, and social relationships.",
        "Refusing to do any work during business hours while demanding 24 hours of overtime pay every weekend.",
        "Relying entirely on prescription sleeping pills without making any adjustments to chronic overwork habits.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="26_work_life_balance_strategies_and_boundaries",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Work-life balance is essential for sustained productivity. Establishing clear boundaries (e.g. not checking work emails during family time, "
            "taking mandatory annual leave, scheduling hobbies) replenishes mental energy and prevents chronic burnout."
        ),
        diagram_svg=svg,
        hints=[
            "Work-life balance requires healthy boundaries between job duties and personal life.",
            "Restorative rest sustains long-term career productivity.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["viewing_workaholism_as_the_only_path_to_success", "neglecting_restorative_personal_recovery"],
        difficulty="easy",
    )


def archetype_27_professional_image_grooming_and_dress_code(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"{prof['name']} prepares to meet an important client representing {prof['company']}. "
        f"Which guideline reflects appropriate standards for professional image and workplace dress code?"
    )
    correct = (
        "Dressing neatly in attire appropriate to company policy and industry norms, maintaining personal grooming, and projecting approachable confidence."
    )
    distractors = [
        "Wearing torn, soiled gym clothes and muddy boots to an executive corporate board presentation.",
        "Wearing full theatrical circus clown costumes to demonstrate playful entrepreneurial creativity.",
        "Demanding that the client pay R10,000 cash before looking at the employee's business suit.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="27_professional_image_grooming_and_dress_code",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Professional image conveys competence and respect. Adhering to the organization's dress code (formal, business casual, or protective PPE), "
            "practicing impeccable personal hygiene, and presenting oneself with neat posture shapes favorable first impressions."
        ),
        diagram_svg=svg,
        hints=[
            "Appearance communicates professional credibility before you even speak.",
            "Neat dress matching company policy and good grooming show respect.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["assuming_appearance_has_zero_influence_on_client_trust", "ignoring_industry_dress_norms"],
        difficulty="easy",
    )


def archetype_28_workplace_etiquette_and_courtesy(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"In shared office spaces at {prof['company']}, {prof['name']} upholds professional workplace etiquette. "
        f"Which conduct exemplifies standard workplace courtesy?"
    )
    correct = (
        "Respecting shared spaces, using polite greetings ('please' and 'thank you'), keeping noise levels reasonable, and respecting colleagues' privacy."
    )
    distractors = [
        "Eavesdropping on private managerial conversations and spreading unverified gossip across social media.",
        "Playing loud heavy metal music on speakerphone while colleagues are conducting client conference calls.",
        "Taking other employees' labeled lunch containers from the shared refrigerator without permission.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="28_workplace_etiquette_and_courtesy",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Workplace etiquette fosters a harmonious, collaborative culture. Courtesy involves basic respect: conversational politeness, "
            "mindfulness of noise in open offices, respecting personal boundaries, and keeping communal facilities clean and tidy."
        ),
        diagram_svg=svg,
        hints=[
            "Etiquette means treating colleagues with consideration and mutual respect.",
            "Polite greetings, low noise, and respecting shared spaces are foundational.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["dismissing_courtesy_as_trivial_niceties", "disregarding_shared_office_etiquette"],
        difficulty="easy",
    )


def archetype_29_telephone_and_mobile_business_etiquette(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"When answering business telephone calls at {prof['company']}, which protocol should {prof['name']} follow?"
    )
    correct = (
        "Answer promptly with a warm greeting, state the company name and personal identity clearly, listen attentively, and note messages accurately."
    )
    distractors = [
        "Shout 'What do you want?!' into the handset and hang up after three seconds.",
        "Let the phone ring 45 times while playing computer solitaire until the caller disconnects in frustration.",
        "Whisper secret banking passwords to random callers without verifying their identity.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="29_telephone_and_mobile_business_etiquette",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Professional telephone etiquette projects the company's brand: answering within 3 rings, identifying the company and oneself, "
            "speaking clearly with a professional tone, taking accurate message details (caller name, number, time), and ending courteously."
        ),
        diagram_svg=svg,
        hints=[
            "The phone is often the first contact a customer has with the business.",
            "Greet warmly, identify company and self, listen well, and note details.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["treating_business_phone_calls_like_casual_teen_chats", "failing_to_record_accurate_caller_messages"],
        difficulty="easy",
    )


def archetype_30_professional_email_and_digital_communication(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"{prof['name']} drafts an email to an external corporate supplier. Which practice adheres to professional email etiquette?"
    )
    correct = (
        "Writing a clear subject line, using a formal greeting and sign-off, stating points concisely, and proofreading before sending."
    )
    distractors = [
        "Typing the entire email in ALL CAPS with no subject line, using emojis, slang, and aggressive demands.",
        "Attaching 500 MB of unrequested personal holiday photographs to an invoice query.",
        "Forwarding confidential company personnel files to competing companies accidentally.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="30_professional_email_and_digital_communication",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Business emails create permanent written records. Professional standards require: informative subject line, formal salutation, "
            "concise paragraphs, professional tone (no texting abbreviations or all-caps shouting), and complete contact details in the signature block."
        ),
        diagram_svg=svg,
        hints=[
            "Email represents your professional brand in writing.",
            "A clear subject line, polite tone, concise text, and proofreading are essential.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["treating_work_emails_like_instant_messaging_chats", "shouting_in_all_caps_in_business_emails"],
        difficulty="easy",
    )


def archetype_31_punctuality_and_attendance_accountability(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Q1: DO FIRST", seed=seed)

    question_text = (
        f"{prof['company']} has core operating hours starting at 08:00. Why is punctuality a vital self-management attribute?"
    )
    correct = (
        "It signals personal reliability, respects colleagues' and clients' time, prevents operational bottlenecks, and builds professional trust."
    )
    distractors = [
        "It proves that the employee is capable of bending the laws of physics and time travel.",
        "It gives the employee the legal right to confiscate the vehicles of late-arriving colleagues.",
        "It guarantees an automatic promotion to managing director within the first 48 hours of employment.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="31_punctuality_and_attendance_accountability",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Punctuality demonstrates self-discipline, integrity, and respect for others. Arriving on time (or slightly early) for shifts and meetings "
            "ensures smooth workflow coordination, builds a reputation for dependability, and avoids costly delays."
        ),
        diagram_svg=svg,
        hints=[
            "Being on time shows respect and personal discipline.",
            "Punctuality builds dependability and trust with coworkers and clients.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["trivializing_chronic_lateness_as_unimportant", "ignoring_the_ripple_effect_of_lateness_on_team_productivity"],
        difficulty="easy",
    )


def archetype_32_meeting_commitments_and_deadlines(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Q1: DO FIRST", seed=seed)

    question_text = (
        f"{prof['name']} realizes 48 hours in advance that an unexpected data corruption may delay a project report. "
        f"What is the most responsible self-management action?"
    )
    correct = (
        "Proactively inform the manager/client immediately, explain the situation, outline corrective steps being taken, and negotiate a realistic revised deadline."
    )
    distractors = [
        "Say nothing, turn off the cellphone, and hide in the bathroom on the day of the deadline.",
        "Blame a junior colleague who was not involved and demand that they be dismissed immediately.",
        "Falsify the entire report using fictional numbers and submit it hoping nobody notices the fraud.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="32_meeting_commitments_and_deadlines",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Meeting commitments is the bedrock of professional credibility. When unforeseen blockers threaten a deadline, "
            "proactive communication ahead of time preserves trust, enables resource reallocation, and allows mutually agreed contingency plans."
        ),
        diagram_svg=svg,
        hints=[
            "Never wait until the deadline passes to mention a problem.",
            "Early warning allows managers to adjust plans and help solve issues.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["concealing_delays_until_after_deadlines_expire", "falsifying_data_to_appear_on_time"],
        difficulty="medium",
    )


def archetype_33_personal_ethics_and_integrity_at_work(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"At {prof['company']}, {prof['name']} accidentally receives an extra R{rng.randint(2, 5) * 1_000} in petty cash reimbursement. "
        f"What action reflects uncompromising personal integrity?"
    )
    correct = (
        "Immediately report the overpayment to the accounts department and return the excess funds with receipt documentation."
    )
    distractors = [
        "Conceal the cash in a personal wallet and spend it on weekend entertainment while boasting to colleagues.",
        "Accuse the finance clerk of financial embezzlement to deflect attention.",
        "Throw the money into the office recycling bin to avoid being implicated in any investigation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="33_personal_ethics_and_integrity_at_work",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Integrity means doing the right thing even when no one is watching. Honesty, truthfulness, and ethical adherence to company policies "
            "safeguard professional reputation and build lasting trust within the enterprise."
        ),
        diagram_svg=svg,
        hints=[
            "Integrity is choosing honesty over personal gain.",
            "Returning overpayments immediately demonstrates ethical character.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["rationalizing_theft_as_victimless_luck", "sacrificing_personal_integrity_for_petty_financial_gain"],
        difficulty="easy",
    )


def archetype_34_accepting_constructive_feedback_gracefully(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Weaknesses", seed=seed)

    question_text = (
        f"During an annual performance appraisal, {prof['name']}'s manager points out areas where report accuracy needs improvement. "
        f"How should an emotionally intelligent professional respond to constructive feedback?"
    )
    correct = (
        "Listen without defensiveness, seek clarification on specific improvement steps, thank the manager for the insight, and formulate an action plan."
    )
    distractors = [
        "Interrupt aggressively, accuse the manager of personal prejudice, and storm out of the office slamming the door.",
        "Burst into tears, refuse to speak for six weeks, and file malicious harassment complaints with the police.",
        "Agree enthusiastically during the meeting and then deliberately make twice as many errors the following day.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="34_accepting_constructive_feedback_gracefully",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Constructive feedback is a gift for growth. Emotionally mature individuals separate self-worth from task critique, "
            "listen actively, ask clarifying questions, and treat feedback as actionable guidance for continuous skill refinement."
        ),
        diagram_svg=svg,
        hints=[
            "Constructive feedback is meant to help you improve, not attack you personally.",
            "Listen open-mindedly, clarify action points, and create an improvement plan.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["taking_constructive_work_feedback_as_a_personal_insult", "defensive_hostile_reactions_to_critique"],
        difficulty="easy",
    )


def archetype_35_adaptability_and_navigating_workplace_change(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Opportunities", seed=seed)

    question_text = (
        f"{prof['company']} introduces new cloud-based ERP software that replaces old paper procedures. "
        f"Which mindset reflects personal adaptability in navigating workplace change?"
    )
    correct = (
        "Embracing the change with an open mind, actively participating in software training, and viewing new tools as opportunities to boost efficiency."
    )
    distractors = [
        "Sabotaging the office computer network cables to force management to bring back manual paper ledgers.",
        "Refusing to turn on the computer and organizing an illegal strike against all forms of digital technology.",
        "Pretending that the software does not exist while continuing to hide paper files under floor tiles.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="35_adaptability_and_navigating_workplace_change",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Change is a constant reality in business. Adaptable professionals demonstrate resilience, curiosity, and flexibility: "
            "learning new systems proactively rather than clinging to obsolete routines, ensuring their skills remain relevant."
        ),
        diagram_svg=svg,
        hints=[
            "Adaptability means embracing change rather than resisting it.",
            "Learning new digital tools keeps skills sharp and helps the business innovate.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["resisting_technological_modernization", "viewing_change_as_an_existential_threat"],
        difficulty="easy",
    )


def archetype_36_continuous_learning_and_skills_development(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Opportunities", seed=seed)

    question_text = (
        f"{prof['name']} commits to lifelong learning by enrolling in online evening short courses. "
        f"Why is continuous professional development vital in modern commercial environments?"
    )
    correct = (
        "It prevents skills obsolescence, enhances employability, prepares individuals for promotional opportunities, and fuels innovation."
    )
    distractors = [
        "It automatically entitles the employee to take over the managing director's private parking bay.",
        "It guarantees that the individual will never have to perform any daily work tasks ever again.",
        "It permanently exempts the employee from all South African labour laws and performance appraisals.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="36_continuous_learning_and_skills_development",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Rapid technological and market shifts mean skills have shorter half-lives. Continuous self-development (upskilling, reskilling) "
            "keeps professionals competitive, versatile, and ready to seize emerging organizational opportunities."
        ),
        diagram_svg=svg,
        hints=[
            "Industries evolve rapidly; static knowledge quickly becomes outdated.",
            "Lifelong learning maintains competitiveness and prepares you for promotions.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["believing_formal_schooling_is_sufficient_for_life", "underestimating_continuous_upskilling"],
        difficulty="easy",
    )


def archetype_37_financial_self_management_and_budgeting(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 2", seed=seed)

    monthly_salary = rng.randint(12, 18) * 1_000
    question_text = (
        f"{prof['name']} earns R{monthly_salary:,} per month and establishes a personal budget. "
        f"Why is financial self-management considered an integral component of personal self-management?"
    )
    correct = (
        "Living within one's means and saving regularly prevents personal debt distress, reducing personal financial anxiety that harms workplace focus."
    )
    distractors = [
        "Spending 200% of income on luxury designer clothing on credit guarantees immediate executive board promotions.",
        "Borrowing from unregulated loan sharks at 50% monthly interest is a recommended strategy to show commercial daring.",
        "Refusing to open a bank account and burying all cash in municipal public parks prevents personal taxation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="37_financial_self_management_and_budgeting",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Personal financial stress severely impairs mental well-being and on-the-job focus. Financial self-management involves budgeting, "
            "living within means, building emergency savings, avoiding reckless debt under the NCA, and planning for long-term independence."
        ),
        diagram_svg=svg,
        hints=[
            "Financial stress distracts employees and affects performance at work.",
            "Budgeting and avoiding debt creates personal stability and peace of mind.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["accumulating_unmanageable_consumer_debt", "divorcing_personal_finance_from_workplace_performance"],
        difficulty="medium",
    )


def archetype_38_assertiveness_vs_aggressiveness_communication(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"In a team meeting, {prof['name']} needs to decline an unreasonable extra task that would jeopardize an existing deadline. "
        f"Which communication style represents healthy assertiveness?"
    )
    correct = (
        "Politely and firmly stating current commitments, explaining the impact on existing deadlines, and offering alternative solutions."
    )
    distractors = [
        "Aggressively shouting insults and throwing chairs across the boardroom table.",
        "Passively saying yes while inwardly harboring bitter resentment and deliberately sabotaging the project.",
        "Passive-aggressively rolling eyes and spreading malicious lies about the supervisor behind their back.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="38_assertiveness_vs_aggressiveness_communication",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Assertiveness is the middle ground between passive surrender and aggressive hostility. An assertive communicator respects both "
            "themselves and others: expressing needs, boundaries, and opinions clearly, calmly, and respectfully without anger or guilt."
        ),
        diagram_svg=svg,
        hints=[
            "Assertive = calm, firm, respectful.",
            "Aggressive attacks others; passive surrenders and stays silent.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["confusing_assertiveness_with_aggressive_hostility", "resorting_to_passive_aggressive_sabotage"],
        difficulty="medium",
    )


def archetype_39_decision_making_processes_in_self_management(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 2", seed=seed)

    question_text = (
        f"{prof['name']} faces a difficult choice between two competing career opportunities. "
        f"Which sequence represents a rational, structured decision-making process?"
    )
    correct = (
        "Define the decision objective -> Gather relevant facts -> Identify alternatives -> Evaluate pros and cons -> Make choice -> Review outcome."
    )
    distractors = [
        "Make choice impulsively -> Throw away all facts -> Deny responsibility -> Complain about the outcome.",
        "Flip a coin in secret -> Blame colleagues for the result -> Resign immediately -> Delete all records.",
        "Wait 15 years in silence -> Refuse to decide -> Let others dictate life choices entirely.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="39_decision_making_processes_in_self_management",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Rational decision-making follows a structured sequence: (1) defining the problem/objective, (2) gathering relevant information, "
            "(3) identifying viable options, (4) analyzing pros/cons and consequences, (5) selecting the optimal choice, and (6) reviewing results."
        ),
        diagram_svg=svg,
        hints=[
            "Rational decisions are based on logic and evidence, not whim.",
            "Notice the sequence: Define -> Gather -> Alternatives -> Evaluate -> Choose -> Review.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["impulsive_unstructured_decision_making", "omitting_outcome_evaluation_from_decision_cycle"],
        difficulty="medium",
    )


def archetype_40_problem_solving_under_high_pressure(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_yerkes_dodson_stress_curve_svg("Optimum Stress", seed=seed)

    question_text = (
        f"During a supply-chain breakdown at {prof['company']}, {prof['name']} must solve the crisis under severe time constraints. "
        f"Which approach demonstrates effective problem-solving under pressure?"
    )
    correct = (
        "Staying calm, diagnosing the root cause, brainstorming practical immediate workarounds, and implementing the most viable remedy decisively."
    )
    distractors = [
        "Panicking, running out of the building, and screaming that the company has been cursed by ancient spirits.",
        "Ignoring the breakdown completely and going out for a three-hour social luncheon with friends.",
        "Falsifying shipping records to pretend that goods were delivered when they are still stranded in transit.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="40_problem_solving_under_high_pressure",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Crisis problem-solving requires composure and methodical action: maintaining emotional calm, isolating the root cause, "
            "evaluating fast contingency solutions, collaborating with team members, and executing corrective action decisively."
        ),
        diagram_svg=svg,
        hints=[
            "When pressure is high, panic makes things worse.",
            "Calmly identify the real problem, explore solutions, and act decisively.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["succumbing_to_panic_during_operational_crises", "treating_symptoms_instead_of_root_causes"],
        difficulty="easy",
    )


def archetype_41_healthy_lifestyle_sleep_and_productivity(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_yerkes_dodson_stress_curve_svg("Optimum Stress", seed=seed)

    question_text = (
        f"Medical science demonstrates a direct link between physical wellness and cognitive performance. "
        f"How does maintaining a healthy lifestyle (balanced nutrition, regular exercise, 7-8 hours of sleep) support {prof['name']}'s self-management?"
    )
    correct = (
        "It optimizes physical energy, sharpens mental focus, strengthens emotional resilience against stress, and reduces illness-related absenteeism."
    )
    distractors = [
        "It guarantees that an employee will automatically become an Olympic gold medalist within three days.",
        "It eliminates all need for the employee to learn business software or communicate with colleagues.",
        "It legally forces the company to grant the employee 300 days of paid vacation per year.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="41_healthy_lifestyle_sleep_and_productivity",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The body and mind are intimately linked. Restorative sleep consolidates memory and restores emotional control; physical exercise "
            "elevates mood and stamina; and proper nutrition maintains sustained daytime glucose levels for peak executive functioning."
        ),
        diagram_svg=svg,
        hints=[
            "You cannot perform at your best on 3 hours of sleep and junk food.",
            "Sleep, nutrition, and exercise power mental focus and resilience.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["sacrificing_sleep_for_fake_productivity", "treating_physical_health_as_unrelated_to_job_performance"],
        difficulty="easy",
    )


def archetype_42_employee_assistance_programmes_and_wellness(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_yerkes_dodson_stress_curve_svg("Overload", seed=seed)

    question_text = (
        f"{prof['company']} offers a confidential Employee Assistance Programme (EAP). "
        f"What is the primary function of an EAP in supporting employee self-management?"
    )
    correct = (
        "Providing professional, confidential counseling and support services to help employees resolve personal, financial, or psychological challenges."
    )
    distractors = [
        "Publishing employees' private medical records on public internet message boards to entertain competitors.",
        "Recording secret audio recordings of employees' private bedrooms to monitor their weekend behavior.",
        "Deducting 95% of employee wages to invest in high-risk cryptocurrency speculation schemes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="42_employee_assistance_programmes_and_wellness",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "An Employee Assistance Programme (EAP) is a work-based intervention programme offering confidential counseling, financial advice, "
            "substance rehabilitation support, and psychological services to assist staff in overcoming personal hurdles before they damage careers."
        ),
        diagram_svg=svg,
        hints=[
            "EAPs provide confidential help for personal or psychological difficulties.",
            "They support employee mental health and well-being.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["viewing_eaps_as_disciplinary_punishments", "assuming_eap_consultations_are_shared_with_management"],
        difficulty="easy",
    )


def archetype_43_conflict_management_in_personal_interactions(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"When a disagreement arises over task allocation between {prof['name']} and a colleague, "
        f"which personal conflict resolution approach is most constructive?"
    )
    correct = (
        "Focusing on the issue rather than attacking the person, listening actively to their perspective, and collaborating on a mutually acceptable compromise."
    )
    distractors = [
        "Spreading malicious personal rumors about the colleague to turn the entire department against them.",
        "Challenging the colleague to a physical duel in the staff parking lot after work.",
        "Refusing to speak with anyone and deleting the team's shared project files in revenge.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="43_conflict_management_in_personal_interactions",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Constructive conflict management depersonalizes disagreements: focusing on facts and common objectives (interests) rather than egos (positions). "
            "Collaborative problem-solving (win-win) preserves relationships and arrives at better business outcomes."
        ),
        diagram_svg=svg,
        hints=[
            "Separate the people from the problem.",
            "Listen, identify common ground, and find a compromise.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["escalating_disagreements_into_toxic_personal_feuds", "confusing_compromise_with_weakness"],
        difficulty="easy",
    )


def archetype_44_building_self_confidence_and_agency(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"{prof['name']} seeks to build professional self-confidence. "
        f"Which habit genuinely fosters authentic self-confidence and personal agency?"
    )
    correct = (
        "Mastering job skills thoroughly, keeping small daily promises made to oneself, acknowledging incremental successes, and maintaining positive self-talk."
    )
    distractors = [
        "Boasting loudly about imagined achievements while belittling the efforts of hard-working coworkers.",
        "Buying expensive designer sunglasses on credit and refusing to make eye contact with junior staff.",
        "Assuming that supreme confidence requires zero preparation or knowledge of any subject matter.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="44_building_self_confidence_and_agency",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Genuine self-confidence is earned through competence and self-trust: acquiring deep skills, meeting commitments, "
            "celebrating incremental growth milestones, and replacing negative self-doubt with grounded, realistic self-efficacy."
        ),
        diagram_svg=svg,
        hints=[
            "Real confidence comes from competence, preparation, and self-trust.",
            "Arrogance boasts; confidence prepares and delivers.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["confusing_superficial_arrogance_with_genuine_confidence", "believing_confidence_exists_without_competence"],
        difficulty="easy",
    )


def archetype_45_managing_digital_distractions_and_screen_time(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 4", seed=seed)

    question_text = (
        f"Smartphone notifications frequently derail {prof['name']}'s analytical work. "
        f"Which digital hygiene strategy best preserves sustained attention?"
    )
    correct = (
        "Disabling non-essential app notifications, placing the phone out of sight during deep work sessions, and using website blocker timers."
    )
    distractors = [
        "Checking social media feeds every 45 seconds to ensure zero messages are missed.",
        "Throwing the smartphone into a municipal river and demanding that clients communicate only via carrier pigeons.",
        "Leaving 100 browser tabs and video streams running simultaneously with volume turned on high.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="45_managing_digital_distractions_and_screen_time",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Digital platforms are designed to capture attention. Professionals maintain cognitive sovereignty by setting friction: "
            "turning off non-critical push notifications, using full-screen focus modes, and keeping devices out of direct line of sight during deep tasks."
        ),
        diagram_svg=svg,
        hints=[
            "Distraction is the enemy of deep work.",
            "Out of sight, out of mind: mute notifications and put the phone away while focusing.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["believing_willpower_alone_beats_addictive_app_algorithms", "normalizing_continuous_digital_distraction"],
        difficulty="easy",
    )


def archetype_46_organising_physical_and_digital_workspace(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 2", seed=seed)

    question_text = (
        f"{prof['name']} reorganizes their physical desk and computer desktop. "
        f"What is the productivity benefit of an orderly, clutter-free physical and digital workspace?"
    )
    correct = (
        "It eliminates time wasted searching for documents, reduces visual stress, improves focus, and projects professional organization."
    )
    distractors = [
        "It guarantees that the computer will never require electrical power to operate.",
        "It eliminates all company operational overheads and doubles the firm's stock price overnight.",
        "It ensures that no customer will ever be allowed to return a defective manufactured product.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="46_organising_physical_and_digital_workspace",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A cluttered environment creates mental friction and visual fatigue. Establishing logical digital folder structures, naming files consistently, "
            "and maintaining a tidy physical desk streamlines workflow, accelerates retrieval, and promotes calm cognitive focus."
        ),
        diagram_svg=svg,
        hints=[
            "A tidy workspace saves time and keeps your mind clear.",
            "You spend less time searching and more time executing.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["romanticizing_chaotic_clutter_as_creative_genius", "neglecting_digital_folder_organization"],
        difficulty="easy",
    )


def archetype_47_mentorship_and_career_role_models(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Opportunities", seed=seed)

    question_text = (
        f"{prof['name']} seeks out an experienced senior executive at {prof['company']} as a career mentor. "
        f"What is the primary value of a mentorship relationship for a developing professional?"
    )
    correct = (
        "Receiving experienced guidance, gaining industry insights, learning from the mentor's mistakes, and expanding professional networks."
    )
    distractors = [
        "Having the mentor write all exam papers and complete all daily job duties on behalf of the mentee.",
        "Demanding that the mentor transfer their personal house and car into the mentee's name.",
        "Using the mentor as a shield to justify breaking South African labour and criminal laws with impunity.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="47_mentorship_and_career_role_models",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Mentorship accelerates professional growth. An experienced mentor offers perspective, acts as a sounding board, "
            "shares tacit organizational knowledge, provides constructive feedback, and helps the mentee navigate career hurdles."
        ),
        diagram_svg=svg,
        hints=[
            "Mentors share hard-won wisdom and guide career decisions.",
            "Learning from someone who has walked the path saves costly trial and error.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["expecting_mentors_to_do_the_mentees_work", "viewing_mentorship_as_unearned_nepotism"],
        difficulty="easy",
    )


def archetype_48_personal_brand_and_reputation_stewardship(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"In today's interconnected business world, {prof['name']} is mindful of their personal brand and online presence. "
        f"Which action safeguards a professional's personal reputation?"
    )
    correct = (
        "Consistently delivering high-quality work, behaving with integrity both online and offline, and maintaining a professional social media footprint."
    )
    distractors = [
        "Posting offensive, unverified company complaints and confidential client data on public social media accounts.",
        "Paying online bots to post millions of fake positive reviews about oneself on social platforms.",
        "Inventing fraudulent tertiary degrees from non-existent foreign universities on employment CVs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="48_personal_brand_and_reputation_stewardship",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Personal brand is what others say about your character and competence when you leave the room. It is built through consistency: "
            "delivering excellence, ethical behavior, respectful communication, and ensuring public digital footprints reflect professional maturity."
        ),
        diagram_svg=svg,
        hints=[
            "Your reputation takes years to build and seconds to ruin online.",
            "Consistency in quality, integrity, and clean social media footprint protects your reputation.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["assuming_social_media_posts_have_no_career_consequences", "falsifying_credentials_to_inflate_brand"],
        difficulty="easy",
    )


def archetype_49_aligning_personal_values_with_corporate_mission(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_personal_swot_radar_svg("Strengths", seed=seed)

    question_text = (
        f"{prof['name']} values environmental sustainability and ethical fairness. "
        f"What happens when an employee's personal values align closely with the enterprise's corporate mission?"
    )
    correct = (
        "Job satisfaction, intrinsic motivation, and emotional commitment increase, leading to higher engagement and fulfilling career longevity."
    )
    distractors = [
        "The employee immediately loses all personal identity and becomes an unthinking biological machine.",
        "The employee is automatically prohibited from receiving any monthly salary or wages under BCEA regulations.",
        "The business is forced to close down immediately because values alignment is illegal in commercial enterprises.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="49_aligning_personal_values_with_corporate_mission",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Values alignment creates deep intrinsic motivation. When employees believe in what the company stands for (integrity, sustainability, customer care), "
            "work feels meaningful, workplace engagement peaks, and personal energy is fueled by authentic purpose."
        ),
        diagram_svg=svg,
        hints=[
            "Working for a company whose values match your own brings purpose and motivation.",
            "Alignment leads to higher job satisfaction and deeper commitment.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["assuming_employees_only_care_about_monetary_paychecks", "dismissing_corporate_values_as_meaningless_slogans"],
        difficulty="easy",
    )


def archetype_50_master_self_management_integration_capstone(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    prof = rng.choice(PROFESSIONALS_BANK)
    svg = build_eisenhower_matrix_svg("Quadrant 2", seed=seed)

    question_text = (
        f"{prof['name']} reflects on their professional trajectory at {prof['company']}. "
        f"Which holistic model best synthesizes the core pillars of self-management for lifelong career excellence?"
    )
    correct = (
        "Grounding action in self-awareness and integrity, prioritizing high-value goals via the Eisenhower matrix, regulating stress constructively, and committing to continuous learning."
    )
    distractors = [
        "Working 24 hours a day until physical collapse, ignoring all ethical standards, and shouting at colleagues to force compliance.",
        "Leaving all career outcomes to pure luck, never setting goals, and blaming everyone else whenever problems arise.",
        "Relying entirely on corporate nepotism and political connections while refusing to develop any personal skills.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="50_master_self_management_integration_capstone",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Master self-management integrates internal character with external discipline: deep self-awareness, ethical integrity, "
            "disciplined time and goal management (Q2 focus), emotional resilience against stress, and a commitment to continuous lifelong development."
        ),
        diagram_svg=svg,
        hints=[
            "Think of the complete self-management picture.",
            "Combine self-awareness, integrity, time prioritization, stress control, and continuous growth.",
            "Separate time-management prioritization, stress-reduction habits, and personal goal-setting strategies to eliminate mismatches.",
        ],
        misconception_tags=["treating_self_management_as_isolated_tricks_rather_than_integrated_discipline", "sacrificing_integrity_for_short_term_gains"],
        difficulty="medium",
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_work_life_balance_strategies_and_boundaries": archetype_26_work_life_balance_strategies_and_boundaries,
    "27_professional_image_grooming_and_dress_code": archetype_27_professional_image_grooming_and_dress_code,
    "28_workplace_etiquette_and_courtesy": archetype_28_workplace_etiquette_and_courtesy,
    "29_telephone_and_mobile_business_etiquette": archetype_29_telephone_and_mobile_business_etiquette,
    "30_professional_email_and_digital_communication": archetype_30_professional_email_and_digital_communication,
    "31_punctuality_and_attendance_accountability": archetype_31_punctuality_and_attendance_accountability,
    "32_meeting_commitments_and_deadlines": archetype_32_meeting_commitments_and_deadlines,
    "33_personal_ethics_and_integrity_at_work": archetype_33_personal_ethics_and_integrity_at_work,
    "34_accepting_constructive_feedback_gracefully": archetype_34_accepting_constructive_feedback_gracefully,
    "35_adaptability_and_navigating_workplace_change": archetype_35_adaptability_and_navigating_workplace_change,
    "36_continuous_learning_and_skills_development": archetype_36_continuous_learning_and_skills_development,
    "37_financial_self_management_and_budgeting": archetype_37_financial_self_management_and_budgeting,
    "38_assertiveness_vs_aggressiveness_communication": archetype_38_assertiveness_vs_aggressiveness_communication,
    "39_decision_making_processes_in_self_management": archetype_39_decision_making_processes_in_self_management,
    "40_problem_solving_under_high_pressure": archetype_40_problem_solving_under_high_pressure,
    "41_healthy_lifestyle_sleep_and_productivity": archetype_41_healthy_lifestyle_sleep_and_productivity,
    "42_employee_assistance_programmes_and_wellness": archetype_42_employee_assistance_programmes_and_wellness,
    "43_conflict_management_in_personal_interactions": archetype_43_conflict_management_in_personal_interactions,
    "44_building_self_confidence_and_agency": archetype_44_building_self_confidence_and_agency,
    "45_managing_digital_distractions_and_screen_time": archetype_45_managing_digital_distractions_and_screen_time,
    "46_organising_physical_and_digital_workspace": archetype_46_organising_physical_and_digital_workspace,
    "47_mentorship_and_career_role_models": archetype_47_mentorship_and_career_role_models,
    "48_personal_brand_and_reputation_stewardship": archetype_48_personal_brand_and_reputation_stewardship,
    "49_aligning_personal_values_with_corporate_mission": archetype_49_aligning_personal_values_with_corporate_mission,
    "50_master_self_management_integration_capstone": archetype_50_master_self_management_integration_capstone,
}

"""Grade 11 Business Studies - Term 4 - Topic 17: Team dynamics & conflict management.
Archetypes 26–50: Conflict theories, Thomas-Kilmann styles, grievance procedure, workplace forums vs trade unions, and synthesis.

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

from app.utils.grade11_business_studies.term_4.team_dynamics_common import (
    ENTERPRISE_TEAM_BANK,
    build_grievance_procedure_flowchart_svg,
    build_thomas_kilmann_conflict_grid_svg,
    build_tuckmans_stages_ladder_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 26–50
# ---------------------------------------------------------------------------

def build_26_conflict_theories_traditional_theory_view(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"A senior supervisor at {company} adheres to the 'Traditional Theory' of conflict management. "
        "Which statement correctly reflects the traditional view of workplace conflict?"
    )
    correct = "Conflict is inherently destructive, harmful, and a symptom of managerial failure, and therefore must be avoided, suppressed, or eliminated immediately."
    distractors = [
        "Conflict is an essential catalyst for innovation and must be actively created in every meeting.",
        "Conflict should be celebrated as the only valid method for determining employee salary increases.",
        "Conflict is completely impossible in South African enterprises due to statutory regulations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="26_conflict_theories_traditional_theory_view",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Traditional (Classical) theory views conflict negatively as a disruptive, dysfunctional force that harms performance, "
            "results from poor communication or leadership, and must be eliminated or suppressed."
        ),
        hints=[
            "The traditional view sees all conflict as bad, destructive, and avoidable.",
            "It associates conflict with breakdown in managerial authority and discipline.",
            "Contemporary theory, by contrast, sees conflict as natural and potentially useful.",
        ],
        misconception_tags=["confuses_traditional_with_contemporary_view", "assumes_traditional_view_promotes_constructive_conflict"],
        svg_diagram=svg,
    )


def build_27_conflict_theories_contemporary_theory_view(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"The human resources director at {company} advocates for the 'Contemporary Theory' (Interactionist view) of conflict. "
        "What is the core premise of contemporary conflict theory in organizational management?"
    )
    correct = "Conflict is an unavoidable, natural outcome of human change and diversity; when managed constructively, it stimulates innovation, prevents complacency, and improves decision-making."
    distractors = [
        "Conflict must be punished with immediate dismissal of all participants without a disciplinary hearing.",
        "Conflict is always a sign of total corporate collapse and warrants immediate liquidation.",
        "Conflict should be ignored until employees physically assault one another.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="27_conflict_theories_contemporary_theory_view",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Contemporary theory recognizes conflict as an inevitable and healthy aspect of dynamic organizations. "
            "Constructive disagreement challenges groupthink, drives creative problem-solving, and spurs positive organizational evolution."
        ),
        hints=[
            "Contemporary theory views conflict as natural, inevitable, and potentially beneficial.",
            "Managed constructively, conflict drives innovation and prevents stagnation.",
            "It distinguishes between constructive functional debate and destructive dysfunctional hostility.",
        ],
        misconception_tags=["assumes_contemporary_view_endorses_destructive_violence", "confuses_contemporary_with_traditional"],
        svg_diagram=svg,
    )


def build_28_comparison_traditional_vs_contemporary_conflict_theories(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"When comparing traditional and contemporary conflict theories at {company}, which contrast accurately captures their core differences?"
    )
    correct = "Traditional theory views conflict as dysfunctional and completely avoidable through top-down control, whereas contemporary theory views conflict as inevitable and capable of driving positive innovation if managed constructively."
    distractors = [
        "Traditional theory encourages regular factory strikes, while contemporary theory makes strikes illegal under all circumstances.",
        "Traditional theory applies only to foreign companies, while contemporary theory applies only to family sole traders.",
        "Both theories advocate for the complete abolition of all management structures in the workplace.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="28_comparison_traditional_vs_contemporary_conflict_theories",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Traditional theory: Conflict = Negative, dysfunctional, preventable, must be suppressed. "
            "Contemporary theory: Conflict = Natural, inevitable, functional if managed, drives creative renewal and critical thinking."
        ),
        hints=[
            "Traditional = Avoid and suppress; Contemporary = Manage and harness.",
            "Traditional views conflict as a breakdown; Contemporary views it as an opportunity for growth.",
            "Compare negative avoidance versus constructive engagement.",
        ],
        misconception_tags=["inverts_traditional_and_contemporary_theories", "assumes_both_theories_are_identical"],
        svg_diagram=svg,
    )


def build_29_thomas_kilmann_competing_forcing_style(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"In the Thomas-Kilmann conflict model, a manager at {company} employs the 'Competing' (Forcing) style. "
        "What defines the competing style, and when is its application appropriate?"
    )
    correct = "High assertiveness and low cooperativeness (a win-lose approach pursuing one's own concerns at others' expense); appropriate during emergencies requiring decisive, quick, unpopular action."
    distractors = [
        "Low assertiveness and high cooperativeness; appropriate when the manager wants to surrender completely to unreasonable demands.",
        "Moderate assertiveness and moderate cooperativeness; appropriate when splitting differences in retail pricing.",
        "Zero assertiveness and zero cooperativeness; appropriate when pretending that a factory fire does not exist.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="29_thomas_kilmann_competing_forcing_style",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Competing style is assertive and uncooperative (win-lose). The individual pursues their own goals using formal authority. "
            "It is justified in vital emergencies, safety crises, or enforcing essential unpopular rules."
        ),
        hints=[
            "Competing is high assertiveness, low cooperation (win-lose).",
            "It uses authority or power to resolve the issue quickly.",
            "It is best used in emergencies, safety issues, or urgent legal compliance.",
        ],
        misconception_tags=["assumes_competing_is_always_unethical", "confuses_competing_with_collaborating"],
        svg_diagram=svg,
    )


def build_30_thomas_kilmann_collaborating_problem_solving_style(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Project directors at {company} adopt the 'Collaborating' style to resolve a complex cross-departmental dispute. "
        "What characterizes the collaborating style in the Thomas-Kilmann framework?"
    )
    correct = "High assertiveness and high cooperativeness (win-win); actively exploring underlying concerns to craft an integrative solution that fully satisfies all parties."
    distractors = [
        "Surrendering completely to the other party's wishes while abandoning one's own goals.",
        "Refusing to communicate with the other party and withdrawing entirely from the workplace.",
        "Forcing the other party to resign through intimidation and disciplinary threats.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="30_thomas_kilmann_collaborating_problem_solving_style",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Collaborating is both assertive and cooperative (win-win). It involves digging into underlying interests, "
            "listening deeply, and developing a creative solution that fully meets the core objectives of both sides."
        ),
        hints=[
            "Collaborating is high assertiveness and high cooperation (win-win).",
            "It seeks a solution that fully satisfies both parties' core concerns.",
            "It takes time and trust, but builds long-term commitment and creative breakthroughs.",
        ],
        misconception_tags=["confuses_collaborating_with_compromising", "treats_collaborating_as_passive_surrender"],
        svg_diagram=svg,
    )


def build_31_thomas_kilmann_compromising_negotiation_style(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"During wage negotiations at {company}, management and union representatives apply the 'Compromising' style. "
        "What defines the compromising style in conflict management?"
    )
    correct = "Moderate assertiveness and moderate cooperativeness; seeking an expedient, mutually acceptable middle ground where both parties give up something to reach a workable agreement."
    distractors = [
        "One party wins 100% of their demands while the other party receives zero compensation.",
        "Both parties walk away and allow the company to be placed in liquidation without negotiating.",
        "Imposing a solution through a binding decree issued unilaterally by the factory security guard.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="31_thomas_kilmann_compromising_negotiation_style",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Compromising occupies the middle ground (moderate assertiveness, moderate cooperativeness). "
            "Both sides make concessions ('split the difference') to reach a rapid, pragmatic settlement when time is pressing."
        ),
        hints=[
            "Compromising involves mutual concessions: give-and-take to find a middle ground.",
            "Neither party gets everything they wanted, but both get something acceptable.",
            "It provides a fast, workable solution when full collaboration is too time-consuming.",
        ],
        misconception_tags=["confuses_compromising_with_collaborating", "assumes_compromise_means_one_sided_defeat"],
        svg_diagram=svg,
    )


def build_32_thomas_kilmann_avoiding_withdrawing_style(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"A team leader at {company} chooses the 'Avoiding' style when two colleagues begin bickering over an inconsequential seating arrangement. "
        "When is the avoiding style considered strategically appropriate?"
    )
    correct = "Low assertiveness and low cooperativeness (withdrawing); appropriate when the issue is trivial, emotions are overheated, or more information is needed before acting."
    distractors = [
        "When an employee is caught stealing company machinery and immediate intervention is required.",
        "When high-stakes wage negotiations must be concluded within thirty minutes to avert a national strike.",
        "When a major safety defect threatens the lives of workers operating factory boilers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="32_thomas_kilmann_avoiding_withdrawing_style",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Avoiding is unassertive and uncooperative (sidestepping or withdrawing). It is useful when the issue is trivial, "
            "the costs of confrontation outweigh potential benefits, or people need time to cool down and regain composure."
        ),
        hints=[
            "Avoiding is low assertiveness and low cooperation (withdrawing).",
            "It is suitable for minor, trivial issues or allowing tempers to cool down.",
            "It is dangerous and inappropriate in safety emergencies or urgent crises.",
        ],
        misconception_tags=["uses_avoidance_during_critical_safety_emergencies", "views_avoiding_as_always_cowardly"],
        svg_diagram=svg,
    )


def build_33_thomas_kilmann_accommodating_smoothing_style(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"In resolving a dispute with an important client, a customer service manager at {company} adopts the 'Accommodating' style. "
        "What characterizes the accommodating style in the Thomas-Kilmann model?"
    )
    correct = "Low assertiveness and high cooperativeness (self-sacrifice); yielding to the other party's viewpoint to preserve goodwill, maintain harmony, or when the issue matters far more to them."
    distractors = [
        "High assertiveness and zero cooperativeness; threatening to sue the client in the Constitutional Court.",
        "Ignoring the client completely and blocking their telephone numbers.",
        "Demanding that the client surrender all their personal assets to the company as compensation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="33_thomas_kilmann_accommodating_smoothing_style",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Accommodating is unassertive and highly cooperative. The individual neglects their own concerns to satisfy the concerns of the other party, "
            "preserving valuable long-term relationships or conceding when they realize they were wrong."
        ),
        hints=[
            "Accommodating is low assertiveness and high cooperation (smoothing).",
            "It prioritizes relationship preservation and customer goodwill over winning a point.",
            "It is appropriate when the issue is minor to you but critical to the other party.",
        ],
        misconception_tags=["confuses_accommodating_with_competing", "views_accommodating_as_weakness_only"],
        svg_diagram=svg,
    )


def build_34_scenario_selection_of_conflict_management_styles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]
    leader = sc["leader"]

    prompt = (
        f"A fire alarm sounds in {company}'s chemical packaging plant. Several workers begin debating whether to finish their packing quota first. "
        f"Which conflict management style must {leader} immediately deploy?"
    )
    correct = "Competing (forcing), because safety emergencies require decisive, rapid, authoritative action without seeking consensus or debate."
    distractors = [
        "Collaborating, by calling a 3-hour committee meeting to listen to everyone's feelings about fire alarms.",
        "Avoiding, by walking out of the building silently without telling anyone that the building is on fire.",
        "Accommodating, by allowing workers to continue packing in the smoke until they feel ready to leave.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="34_scenario_selection_of_conflict_management_styles",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "In life-threatening safety emergencies, there is zero time for consensus or accommodation. "
            "The Competing/Forcing style is essential to enforce immediate, non-negotiable evacuation."
        ),
        hints=[
            "Emergency situations demand fast, authoritative compliance.",
            "Debate, accommodation, or avoidance during a fire alarm risks lives.",
            "Competing uses legitimate managerial authority to protect life and safety.",
        ],
        misconception_tags=["applies_collaborative_debating_during_emergencies", "neglects_authoritative_safety_commands"],
        svg_diagram=svg,
    )


def build_35_conflict_resolution_steps_in_business(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"When mediating an ongoing dispute between two division heads at {company}, which sequence of steps ensures constructive conflict resolution?"
    )
    correct = "Acknowledge the conflict -> listen to all parties impartially -> identify underlying root causes -> brainstorm mutually beneficial solutions -> agree on an action plan and monitor progress."
    distractors = [
        "Ignore the dispute -> wait for physical altercations -> dismiss the injured party -> promote the aggressor.",
        "Declare a winner based on age -> refuse to allow the other party to speak -> close the department permanently.",
        "Refer the dispute immediately to the United Nations without attempting internal management.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="35_conflict_resolution_steps_in_business",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Effective conflict resolution follows a logical progression: acknowledging the issue, impartial fact-finding, "
            "analyzing root causes, collaborative brainstorming of options, agreeing on mutually acceptable commitments, and follow-up review."
        ),
        hints=[
            "First acknowledge the conflict and bring parties together.",
            "Listen impartially to both sides and identify underlying causes.",
            "Agree on actionable commitments and monitor execution.",
        ],
        misconception_tags=["skips_fact_finding_and_root_cause_analysis", "imposes_biased_premature_judgments"],
        svg_diagram=svg,
    )


def build_36_workplace_grievance_procedure_meaning_and_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Why is a formal workplace grievance procedure indispensable for good industrial relations at {company}?"
    )
    correct = "It provides an orderly, fair, and confidential statutory mechanism for employees to resolve complaints regarding unfair treatment, working conditions, or contract breaches without resorting to wildcat strikes."
    distractors = [
        "It provides management with a legal justification to reduce all employee salaries by 50% without notice.",
        "It prevents employees from ever receiving representation from registered trade unions.",
        "It replaces the national criminal justice system for investigating violent offences in society.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_grievance_procedure_flowchart_svg(seed)
    return make_6pillar_question(
        subskill_id="36_workplace_grievance_procedure_meaning_and_purpose",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A grievance procedure ensures that employee dissatisfaction is resolved systematically, fairly, and swiftly within the organization, "
            "upholding natural justice and preventing unresolved tensions from escalating into industrial action or CCMA disputes."
        ),
        hints=[
            "A grievance procedure handles employee complaints about unfair treatment, workload, or conditions.",
            "It protects worker rights and maintains industrial peace.",
            "It provides step-by-step internal escalation before external CCMA involvement.",
        ],
        misconception_tags=["confuses_grievance_procedure_with_disciplinary_hearing", "assumes_grievances_foster_wildcat_strikes"],
        svg_diagram=svg,
    )


def build_37_grievance_procedure_step_1_informal_supervisor_discussion(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"An employee at {company} feels aggrieved regarding shift allocations. "
        "What is the first formal step required by standard South African grievance procedures?"
    )
    correct = "Step 1: The employee raises the issue verbally in an informal discussion with their immediate supervisor, giving the supervisor an opportunity to resolve it promptly."
    distractors = [
        "Step 1: Immediately file an urgent interdict application in the Labour Appeals Court.",
        "Step 1: Lead an unannounced industrial strike that halts all factory operations across the province.",
        "Step 1: Publish defamatory statements about the company on national television news broadcasts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_grievance_procedure_flowchart_svg(seed)
    return make_6pillar_question(
        subskill_id="37_grievance_procedure_step_1_informal_supervisor_discussion",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Step 1 of a standard grievance procedure emphasizes local, informal resolution: the employee talks directly "
            "with their immediate line manager or supervisor, who attempts to resolve the complaint within a defined timeframe (e.g., 3 to 5 working days)."
        ),
        hints=[
            "Step 1 is always an informal verbal discussion with the immediate supervisor.",
            "Most minor misunderstandings are resolved quickly at this level.",
            "Formal written submissions occur only if informal discussion fails.",
        ],
        misconception_tags=["escalates_immediately_to_court_without_supervisor_talk", "assumes_grievances_must_start_with_strikes"],
        svg_diagram=svg,
    )


def build_38_grievance_procedure_step_2_formal_written_grievance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"If the immediate supervisor at {company} fails to resolve the employee's complaint within the allocated timeframe, "
        "what action constitutes Step 2 of the grievance procedure?"
    )
    correct = "Step 2: The employee submits a formal written grievance form detailing the complaint and desired remedy to the departmental manager and human resources department."
    distractors = [
        "Step 2: The employee sets fire to the factory warehouse to express dissatisfaction.",
        "Step 2: The employee forfeits all statutory labour rights and can never raise the issue again.",
        "Step 2: The employee resigns immediately and forfeits all pension and severance benefits.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_grievance_procedure_flowchart_svg(seed)
    return make_6pillar_question(
        subskill_id="38_grievance_procedure_step_2_formal_written_grievance",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "If unresolved informally, Step 2 formalizes the grievance in writing: the employee completes a standardized grievance form, "
            "specifying the nature of the complaint, supporting facts, and the specific remedy sought, escalating to middle management/HR."
        ),
        hints=[
            "Step 2 transitions from verbal dialogue to formal written documentation.",
            "The employee states the facts, evidence, and the specific solution requested.",
            "It is submitted to the departmental manager and HR.",
        ],
        misconception_tags=["believes_unresolved_grievances_must_be_abandoned", "advocates_arson_or_sabotage"],
        svg_diagram=svg,
    )


def build_39_grievance_procedure_step_3_investigation_and_hearing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Following the written submission of a grievance at {company}, what occurs during Step 3 of the procedure?"
    )
    correct = "Step 3: A formal grievance hearing is convened where management, HR, the employee, and their trade union representative examine facts and attempt resolution."
    distractors = [
        "Step 3: Management locks the employee out of the building permanently without any hearing.",
        "Step 3: The employee is automatically promoted to Chief Executive Officer with triple salary.",
        "Step 3: All management records are shredded to prevent any investigation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_grievance_procedure_flowchart_svg(seed)
    return make_6pillar_question(
        subskill_id="39_grievance_procedure_step_3_investigation_and_hearing",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Step 3 involves a formal hearing or investigation facilitated by HR and departmental management. "
            "The employee has the statutory right to be represented by a shop steward or colleague while evidence is reviewed."
        ),
        hints=[
            "Step 3 is the formal grievance investigation and hearing.",
            "The employee is entitled to trade union representation or assistance from a colleague.",
            "Management reviews the evidence and issues a formal written outcome.",
        ],
        misconception_tags=["denies_representation_rights_during_grievance_hearing", "assumes_hearings_are_unilateral"],
        svg_diagram=svg,
    )


def build_40_grievance_procedure_step_4_internal_appeal_and_escalation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"If the employee at {company} is dissatisfied with the outcome of the Step 3 grievance hearing, "
        "what internal remedy remains available under Step 4?"
    )
    correct = "Step 4: The employee lodges a formal internal appeal to the executive director or Chief Executive Officer for a final internal review."
    distractors = [
        "Step 4: The employee must pay a cash penalty of R50,000 to the human resources manager.",
        "Step 4: Management is permitted to physically detain the employee in a holding cell.",
        "Step 4: The grievance is automatically declared invalid by the Department of Transport.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_grievance_procedure_flowchart_svg(seed)
    return make_6pillar_question(
        subskill_id="40_grievance_procedure_step_4_internal_appeal_and_escalation",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Step 4 represents the highest level of internal company appeal: escalating the matter to senior executive leadership or the CEO, "
            "who conducts a final executive review of the grievance before internal procedures are deemed exhausted."
        ),
        hints=[
            "Step 4 is the internal appeal to top management or executive leadership.",
            "It exhausts all internal company mechanisms before going outside.",
            "Top management makes the final company decision.",
        ],
        misconception_tags=["skips_internal_appeal_mechanisms", "assumes_hr_decision_cannot_be_internally_appealed"],
        svg_diagram=svg,
    )


def build_41_grievance_procedure_step_5_ccma_dispute_referral(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"When all internal grievance steps at {company} have been fully exhausted without resolving the dispute, "
        "what external statutory recourse is available under Step 5?"
    )
    correct = "Step 5: Refer the dispute externally to the Commission for Conciliation, Mediation and Arbitration (CCMA) or relevant Bargaining Council for conciliation/arbitration."
    distractors = [
        "Step 5: Call for an armed insurrection to seize control of the provincial municipal offices.",
        "Step 5: Hand the dispute over to an international credit rating agency to downgrade the company.",
        "Step 5: The employee must accept that South African law provides zero external remedies.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_grievance_procedure_flowchart_svg(seed)
    return make_6pillar_question(
        subskill_id="41_grievance_procedure_step_5_ccma_dispute_referral",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Once internal grievance avenues are exhausted, the dispute can be referred externally under the Labour Relations Act (LRA) "
            "to the CCMA or a statutory Bargaining Council for conciliation, and if unresolved, to binding arbitration or the Labour Court."
        ),
        hints=[
            "Step 5 is external dispute resolution: referring to the CCMA or Bargaining Council.",
            "The CCMA first attempts conciliation, then binding arbitration if required.",
            "This provides neutral, independent statutory justice under the LRA.",
        ],
        misconception_tags=["assumes_ccma_referral_can_happen_before_internal_steps", "ignores_ccma_statutory_role"],
        svg_diagram=svg,
    )


def build_42_workplace_forums_meaning_and_establishment_under_lra(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Under Section 78 to 80 of the Labour Relations Act, what are the legal requirements for establishing a Workplace Forum at {company}?"
    )
    correct = "The workplace must employ at least 100 employees, and an application must be made by a representative registered trade union representing the majority of employees."
    distractors = [
        "The workplace must employ at least 5 casual workers, and the forum must be established by the local municipal mayor.",
        "Any employer with 2 employees can establish a forum unilaterally without trade union involvement.",
        "Workplace forums can only be established in state-owned enterprises that operate at a financial loss.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_grievance_procedure_flowchart_svg(seed)
    return make_6pillar_question(
        subskill_id="42_workplace_forums_meaning_and_establishment_under_lra",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Under the LRA, a Workplace Forum can only be established in workplaces with 100 or more employees upon formal application "
            "by a registered trade union representing the majority of employees. Employers cannot create them unilaterally."
        ),
        hints=[
            "Statutory threshold: 100 or more employees.",
            "Only a majority representative registered trade union can initiate a Workplace Forum.",
            "Employers cannot impose a workplace forum without union application.",
        ],
        misconception_tags=["believes_employers_can_unilaterally_create_workplace_forums", "misstates_100_employee_threshold"],
        svg_diagram=svg,
    )


def build_43_workplace_forums_functions_and_consultation_matters(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Which operational matters require mandatory consultation between management and the Workplace Forum at {company}?"
    )
    correct = "Restructuring of the workplace, plant closures, mergers and transfers of ownership, retrenchment of employees, and exemptions from collective agreements."
    distractors = [
        "Determining the daily retail price of milk in local grocery supermarkets.",
        "Deciding which political party employees must vote for in general national elections.",
        "Selecting the colour of clothing that employees wear in their private homes on weekends.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_grievance_procedure_flowchart_svg(seed)
    return make_6pillar_question(
        subskill_id="43_workplace_forums_functions_and_consultation_matters",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Section 84 of the LRA specifies consultation matters: restructuring, introduction of new technology, partial or total plant closures, "
            "mergers and ownership transfers, retrenchments, and job grading systems."
        ),
        hints=[
            "Consultation matters under LRA Section 84: restructuring, technology changes, closures, retrenchments.",
            "Management must consult and consider forum proposals before making final decisions.",
            "Consultation is dialogue to reach consensus, but not full joint veto power.",
        ],
        misconception_tags=["confuses_consultation_with_unilateral_decree", "overlooks_lra_section_84_statutory_topics"],
        svg_diagram=svg,
    )


def build_44_workplace_forums_joint_decision_making_matters(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Under Section 86 of the LRA, on which specific workplace matters does a Workplace Forum have joint decision-making powers at {company}?"
    )
    correct = "Disciplinary codes and procedures, workplace rules not related to worker conduct, affirmative action measures, and rules for operating social benefit schemes (e.g., medical aids/pensions)."
    distractors = [
        "Setting the enterprise's corporate dividend payouts and issuing new debentures on the JSE.",
        "Determining national interest rates set by the South African Reserve Bank Monetary Policy Committee.",
        "Signing bilateral trade agreements with foreign sovereign governments.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_grievance_procedure_flowchart_svg(seed)
    return make_6pillar_question(
        subskill_id="44_workplace_forums_joint_decision_making_matters",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Joint decision-making gives the forum co-determination power: management cannot implement policies regarding disciplinary codes, "
            "workplace conduct rules, affirmative action plans, or social benefit schemes without forum agreement or arbitration."
        ),
        hints=[
            "Joint decision-making matters (LRA Section 86): disciplinary codes, workplace rules, affirmative action, and social benefit schemes.",
            "Management cannot act unilaterally on these specific areas without forum consent.",
            "If they disagree, the matter must be referred to arbitration.",
        ],
        misconception_tags=["confuses_joint_decision_making_with_consultation", "assumes_forums_decide_macroeconomic_policy"],
        svg_diagram=svg,
    )


def build_45_differences_between_workplace_forums_and_trade_unions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"What is the fundamental legal and functional difference between a Trade Union and a Workplace Forum at {company}?"
    )
    correct = "Trade unions negotiate wages and terms of employment (collective bargaining) and can organize protected strikes; whereas workplace forums focus on in-house consultation and joint decision-making on operational matters and CANNOT negotiate wages or call strikes."
    distractors = [
        "Trade unions represent executive directors exclusively in boardroom remuneration talks, while workplace forums represent external JSE shareholders during annual general meetings and dividend declarations.",
        "Trade unions operate solely inside a single factory to schedule shift rosters and tea breaks, while workplace forums are binding international labour treaties ratified by the Department of Foreign Affairs.",
        "There is zero legal or functional difference between the two structures; both bodies are identical under the Companies Act and possess equal authority to declare protected wage strikes across industries.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_grievance_procedure_flowchart_svg(seed)
    return make_6pillar_question(
        subskill_id="45_differences_between_workplace_forums_and_trade_unions",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The key difference: Trade unions engage in adversarial collective bargaining (wages, benefits) and possess the constitutional right to strike. "
            "Workplace forums are collaborative in-house bodies focusing on productivity and operational policies; they are barred from negotiating wages or calling strikes."
        ),
        hints=[
            "Trade unions handle collective bargaining (wages and salaries) and strike action.",
            "Workplace forums focus on operational consultation and joint decision-making (non-wage issues).",
            "Workplace forums cannot call strikes or negotiate wages under the LRA.",
        ],
        misconception_tags=["believes_workplace_forums_can_call_strikes", "confuses_wage_bargaining_with_forum_consultation"],
        svg_diagram=svg,
    )


def build_46_evaluating_team_performance_criteria(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]
    team_name = sc["team_name"]

    prompt = (
        f"When evaluating the effectiveness of the {team_name} at {company}, which set of criteria reflects comprehensive team performance appraisal?"
    )
    correct = "Clear shared goals, mutual accountability, open communication, balanced team roles, high trust, effective conflict resolution, and consistent on-time deliverable achievement."
    distractors = [
        "Identical physical appearance of team members, total silence during meetings, and blind obedience to an autocratic boss.",
        "The ability to hide all product defects from external quality inspectors and customers.",
        "Ensuring that no team member ever questions or critiques proposals put forward by senior managers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="46_evaluating_team_performance_criteria",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Criteria for successful team performance include clear common goals, commitment to shared targets, mutual accountability, "
            "constructive conflict resolution, effective role allocation, transparent communication, and tangible output quality."
        ),
        hints=[
            "Effective teams demonstrate clear goals, open communication, high trust, and shared accountability.",
            "Healthy teams embrace constructive feedback rather than blind obedience.",
            "Deliverable quality and deadline adherence are tangible proof of performance.",
        ],
        misconception_tags=["equates_blind_obedience_with_effective_teamwork", "ignores_trust_and_open_communication"],
        svg_diagram=svg,
    )


def build_47_scenario_diagnosis_team_dysfunction_and_remedies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    team_name = sc["team_name"]
    leader = sc["leader"]

    prompt = (
        f"In {team_name}, {leader} discovers that team members are withholding crucial data from each other, "
        "blaming other divisions for project delays, and displaying low morale. What remediation strategy will MOST effectively restore team functionality?"
    )
    correct = "Re-establish psychological safety, clarify role definitions, facilitate transparent problem-solving scrums, address underlying grievances, and conduct targeted team-building alignment."
    distractors = [
        "Publicly humiliate all team members on social media and deduct 80% of their monthly salaries.",
        "Cancel all future team meetings and instruct everyone to work completely alone in soundproof rooms.",
        "Dismiss the entire team immediately and replace them with unvetted casual workers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="47_scenario_diagnosis_team_dysfunction_and_remedies",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Overcoming dysfunction requires rebuilding trust and psychological safety, re-clarifying individual roles and expectations, "
            "facilitating open dialogue to surface grievances, and aligning members around shared enterprise milestones."
        ),
        hints=[
            "Dysfunction (blaming, hoarding information) indicates a breakdown in trust and psychological safety.",
            "Hostile punishment deepens dysfunction; leadership must rebuild safety and role clarity.",
            "Structured facilitation and alignment sessions restore collaboration.",
        ],
        misconception_tags=["advocates_hostile_public_humiliation", "assumes_isolating_workers_cures_dysfunction"],
        svg_diagram=svg,
    )


def build_48_scenario_diagnosis_conflict_escalation_and_intervention(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"At {company}, a petty disagreement over workstation ventilation has escalated into personal shouting matches, "
        "interrupted assembly line shifts, and threats of union action. What level of intervention is required?"
    )
    correct = "Immediate managerial mediation: separate the disputants temporarily, conduct objective fact-finding, convene a formal problem-solving meeting, and address root workplace grievances."
    distractors = [
        "Allow the employees to engage in a physical fight on the factory floor so the strongest worker wins.",
        "Ignore the shouting completely and pretend that nothing unusual is happening in the plant.",
        "Shut down the entire manufacturing enterprise permanently and sell all equipment for scrap.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="48_scenario_diagnosis_conflict_escalation_and_intervention",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "When conflict escalates to operational disruption and shouting, passive avoidance is unacceptable. "
            "Management must intervene immediately: de-escalate tension, separate parties if necessary, investigate facts impartially, and resolve underlying issues."
        ),
        hints=[
            "Escalated conflict demands swift managerial intervention to prevent disruption and violence.",
            "De-escalate tempers, investigate underlying root causes, and facilitate mediation.",
            "Passive avoidance allows small disputes to explode into major strikes.",
        ],
        misconception_tags=["tolerates_physical_altercations_in_workplace", "advocates_passive_neglect_of_escalated_conflict"],
        svg_diagram=svg,
    )


def build_49_strategic_integration_of_team_theories_and_conflict_resolution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"How does combining team dynamic theories (e.g., Belbin/MTR-I) with conflict management frameworks (e.g., Thomas-Kilmann) "
        f"benefit executive leadership at {company}?"
    )
    correct = "It enables leaders to design balanced teams proactively, understand behavioral triggers that spark friction, and choose the most effective conflict resolution style for each specific operational situation."
    distractors = [
        "It eliminates all payroll obligations and guarantees that the company will never pay corporate tax.",
        "It forces employees to abandon all personal identity and adopt robotic behavioral mannerisms.",
        "It proves that human communication is completely irrelevant in commercial business operations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="49_strategic_integration_of_team_theories_and_conflict_resolution",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Integrating team theories with conflict frameworks gives managers powerful predictive and diagnostic tools: "
            "assembling balanced complementary skills, anticipating natural friction points, and deploying the right conflict resolution strategy."
        ),
        hints=[
            "Understanding role preferences helps anticipate and prevent predictable clashes.",
            "Matching conflict styles (e.g., collaborating vs competing) to situational context improves outcomes.",
            "This integration creates resilient, high-performing organizational culture.",
        ],
        misconception_tags=["assumes_team_theories_are_isolated_from_conflict", "underestimates_diagnostic_leadership_tools"],
        svg_diagram=svg,
    )


def build_50_master_team_dynamics_and_conflict_management_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]
    leader = sc["leader"]

    prompt = (
        f"To achieve sustained operational excellence at {company}, {leader} synthesizes team development, role theories, "
        "and statutory dispute resolution into a unified policy. Which framework BEST demonstrates comprehensive mastery of team dynamics and conflict management?"
    )
    correct = "Guiding teams through Tuckman's developmental stages, balancing Belbin/Jungian role preferences, fostering constructive contemporary debate, utilizing appropriate conflict styles, and upholding fair statutory grievance procedures."
    distractors = [
        "Outlawing all forms of employee discussion, banning trade unions, and operating under tyrannical unilateral decree.",
        "Allowing workers to resolve grievances through continuous unannounced factory strikes without ever talking to managers.",
        "Eliminating all performance reviews and promoting employees based solely on lottery ticket draws.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="50_master_team_dynamics_and_conflict_management_synthesis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Mastery unites team dynamics and conflict resolution: guiding groups through developmental phases (Tuckman), "
            "harmonizing psychological diversity (Belbin/Jung), leveraging constructive conflict (contemporary theory/Thomas-Kilmann), "
            "and ensuring procedural justice through compliant grievance workflows (LRA)."
        ),
        hints=[
            "Look for the comprehensive model that integrates development stages, team role balance, constructive conflict, and statutory grievance mechanisms.",
            "High performance requires both proactive team design and reactive dispute resolution procedures.",
            "This holistic synthesis drives sustainable business competitiveness.",
        ],
        misconception_tags=["advocates_tyrannical_autocratic_suppression", "neglects_statutory_lra_grievance_compliance"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Dictionary of Archetype Builders 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_conflict_theories_traditional_theory_view": build_26_conflict_theories_traditional_theory_view,
    "27_conflict_theories_contemporary_theory_view": build_27_conflict_theories_contemporary_theory_view,
    "28_comparison_traditional_vs_contemporary_conflict_theories": build_28_comparison_traditional_vs_contemporary_conflict_theories,
    "29_thomas_kilmann_competing_forcing_style": build_29_thomas_kilmann_competing_forcing_style,
    "30_thomas_kilmann_collaborating_problem_solving_style": build_30_thomas_kilmann_collaborating_problem_solving_style,
    "31_thomas_kilmann_compromising_negotiation_style": build_31_thomas_kilmann_compromising_negotiation_style,
    "32_thomas_kilmann_avoiding_withdrawing_style": build_32_thomas_kilmann_avoiding_withdrawing_style,
    "33_thomas_kilmann_accommodating_smoothing_style": build_33_thomas_kilmann_accommodating_smoothing_style,
    "34_scenario_selection_of_conflict_management_styles": build_34_scenario_selection_of_conflict_management_styles,
    "35_conflict_resolution_steps_in_business": build_35_conflict_resolution_steps_in_business,
    "36_workplace_grievance_procedure_meaning_and_purpose": build_36_workplace_grievance_procedure_meaning_and_purpose,
    "37_grievance_procedure_step_1_informal_supervisor_discussion": build_37_grievance_procedure_step_1_informal_supervisor_discussion,
    "38_grievance_procedure_step_2_formal_written_grievance": build_38_grievance_procedure_step_2_formal_written_grievance,
    "39_grievance_procedure_step_3_investigation_and_hearing": build_39_grievance_procedure_step_3_investigation_and_hearing,
    "40_grievance_procedure_step_4_internal_appeal_and_escalation": build_40_grievance_procedure_step_4_internal_appeal_and_escalation,
    "41_grievance_procedure_step_5_ccma_dispute_referral": build_41_grievance_procedure_step_5_ccma_dispute_referral,
    "42_workplace_forums_meaning_and_establishment_under_lra": build_42_workplace_forums_meaning_and_establishment_under_lra,
    "43_workplace_forums_functions_and_consultation_matters": build_43_workplace_forums_functions_and_consultation_matters,
    "44_workplace_forums_joint_decision_making_matters": build_44_workplace_forums_joint_decision_making_matters,
    "45_differences_between_workplace_forums_and_trade_unions": build_45_differences_between_workplace_forums_and_trade_unions,
    "46_evaluating_team_performance_criteria": build_46_evaluating_team_performance_criteria,
    "47_scenario_diagnosis_team_dysfunction_and_remedies": build_47_scenario_diagnosis_team_dysfunction_and_remedies,
    "48_scenario_diagnosis_conflict_escalation_and_intervention": build_48_scenario_diagnosis_conflict_escalation_and_intervention,
    "49_strategic_integration_of_team_theories_and_conflict_resolution": build_49_strategic_integration_of_team_theories_and_conflict_resolution,
    "50_master_team_dynamics_and_conflict_management_synthesis": build_50_master_team_dynamics_and_conflict_management_synthesis,
}

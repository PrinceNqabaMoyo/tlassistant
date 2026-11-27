"""Grade 12 Business Studies - Term 2 - Topic 15: Team perfomance assessment and conflict management.
Archetype Builders 26 to 50.

Strictly compliant with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy with kind: inline_svg
- Zero description leaks
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_business_studies.term_2.team_performance_conflict_common import (
    TEAM_SCENARIOS,
    build_conflict_resolution_workflow_flowchart_svg,
    build_team_performance_four_criteria_radar_svg,
    build_tuckmans_stages_development_ladder_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetypes 26 to 50 Builders
# ---------------------------------------------------------------------------

def build_26_causes_of_conflict_resource_scarcity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=1)

    prompt = (
        f"At {sc['company_name']}, two project teams clash heatedly over who gets to utilize the specialized testing "
        f"laboratory and prototype machinery during final delivery week. What cause of workplace conflict does this represent?"
    )
    options = [
        "Competition over scarce resources, where limited equipment, budget, or facilities trigger friction among interdependent departments.",
        "Unfair consumer labeling practices prohibited under the Consumer Protection Act.",
        "Violating environmental water pollution quotas enforced by the Department of Water and Sanitation.",
        "A mandatory national holiday proclaimed by the Head of State.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="26_causes_of_conflict_resource_scarcity",
        title="Causes of Conflict: Competition for Scarce Resources",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "When essential tools, facilities, budget allocations, or staff members are limited, competing departments or teams "
            "often experience conflict over priority and access. Transparent allocation policies and joint scheduling are needed to resolve "
            "resource scarcity friction."
        ),
        hints=[
            "Testing labs, machinery, and facilities are scarce operational resources.",
            "Competition for limited equipment triggers organizational conflict.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["resource_scarcity_conflict_error", "equipment_scheduling_friction"],
        difficulty="easy",
    )


def build_27_causes_of_conflict_communication_breakdown(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=1)

    prompt = (
        f"A major design modification in {sc['project']} was agreed upon verbally by senior supervisors but never "
        f"communicated in writing to the fabrication floor, resulting in 200 scrapped components and intense finger-pointing. "
        f"What is the underlying cause of this workplace conflict?"
    )
    options = [
        "Communication breakdown and poor information flow, leading to misunderstandings, costly rework, and reciprocal blame.",
        "Macroeconomic fluctuations in the South African rand exchange rate.",
        "Statutory retirement annuity fund contribution requirements under SARS regulations.",
        "Registering patent infringements with the World Intellectual Property Organization.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="27_causes_of_conflict_communication_breakdown",
        title="Causes of Conflict: Communication Breakdown and Poor Information Flow",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Ineffective communication channels, withholding critical updates, ambiguous verbal instructions, and failure to document "
            "operational changes create misunderstandings. When mistakes occur as a result, team members blame one another, sparking intense conflict."
        ),
        hints=[
            "Verbal agreement not communicated in writing caused costly errors.",
            "Failure to transmit information is a communication breakdown.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["communication_breakdown_cause", "information_flow_failure"],
        difficulty="easy",
    )


def build_28_causes_of_conflict_cultural_diversity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=1)

    prompt = (
        f"In a diverse South African team at {sc['company_name']}, team members misinterpret differing cultural communication "
        f"norms (such as eye contact, directness of speech, and deference to seniority) as disrespect. What is the root cause of this conflict?"
    )
    options = [
        "Cultural differences and lack of diversity sensitivity, where diverse cultural practices and communication codes are misunderstood.",
        "Non-compliance with the Basic Conditions of Employment Act overtime limits.",
        "Physical theft of commercial inventory by organized syndicate criminals.",
        "Failure to submit corporate tax returns via SARS eFiling on time.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="28_causes_of_conflict_cultural_diversity",
        title="Causes of Conflict: Cultural Diversity and Communication Norms",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "South Africa's multicultural workplace brings diverse communication habits, cultural values, and traditions. "
            "Without diversity training and intercultural empathy, differing body language or conversational styles can be perceived as "
            "rudeness or insubordination, causing avoidable team friction."
        ),
        hints=[
            "Differing cultural norms, directness, and eye contact relate to diversity.",
            "Lack of cultural understanding triggers interpersonal misunderstandings.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["cultural_diversity_conflict", "diversity_misunderstanding_error"],
        difficulty="medium",
    )


def build_29_scenario_diagnosis_conflict_causes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=1)

    prompt = (
        f"Identify the causes of workplace conflict exemplified in these two situations at {sc['company_name']}:\n"
        f"1. Team members dispute who must complete tedious paperwork because no operational procedure manual exists.\n"
        f"2. Two departments argue bitterly over the allocation of the single company transport truck for deliveries.\n"
        f"Which pair correctly identifies the causes for 1 and 2?"
    )
    options = [
        "1: Unclear roles and responsibilities; 2: Resource scarcity / competition for equipment.",
        "1: Personality clash; 2: Breach of employment contract.",
        "1: Grievance against employer; 2: Trade union wage dispute.",
        "1: Unfair labor practice; 2: Intellectual property theft.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="29_scenario_diagnosis_conflict_causes",
        title="Scenario Diagnosis: Categorizing Causes of Workplace Conflict",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Situation 1 represents Unclear roles/responsibilities (lack of procedure manual creates boundary confusion). "
            "Situation 2 represents Resource scarcity (competing over a single shared company transport vehicle)."
        ),
        hints=[
            "No procedure manual = unclear roles.",
            "Single truck for two departments = resource scarcity.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["conflict_cause_categorization", "scenario_matching_error"],
        difficulty="medium",
    )


def build_30_conflict_resolution_step1_acknowledge_identify(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=1)

    prompt = (
        f"When interpersonal friction begins eroding morale in {sc['team_name']}, what is the crucial first step "
        f"{sc['leader']} must take under standard South African principles conflict resolution framework?"
    )
    options = [
        "Acknowledge that conflict exists and define the real underlying problem promptly rather than ignoring it.",
        "Pretend the dispute does not exist and hope it disappears without intervention.",
        "Issue immediate dismissal notices to both employees without asking any questions.",
        "Publicly ridicule the disputing employees during a general staff assembly.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="30_conflict_resolution_step1_acknowledge_identify",
        title="Conflict Resolution: Step 1 — Acknowledge Conflict and Define the Problem",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The first step in conflict resolution is acknowledging that a conflict exists. Ignoring conflict or hoping it resolves "
            "itself allows bitterness to fester. The leader must identify the core dispute objectively before it escalates."
        ),
        hints=[
            "Step 1 is facing reality: acknowledging that a conflict exists.",
            "Ignoring conflict allows it to escalate.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["step1_conflict_resolution_error", "conflict_avoidance_fallacy"],
        difficulty="easy",
    )


def build_31_conflict_resolution_step2_gather_facts_listen(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=2)

    prompt = (
        f"In Step 2 of the conflict resolution process at {sc['company_name']}, how should {sc['leader']} gather "
        f"information regarding a dispute between two project specialists?"
    )
    options = [
        "Investigate the facts objectively, listen attentively and impartially to all parties' viewpoints, and separate facts from emotional opinions.",
        "Take the side of the employee who has the highest formal academic qualification without hearing the other side.",
        "Rely strictly on office gossip heard in the company cafeteria.",
        "Threaten to reduce both employees' salaries unless they withdraw their dispute immediately.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="31_conflict_resolution_step2_gather_facts_listen",
        title="Conflict Resolution: Step 2 — Gathering Facts and Active Listening",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Step 2 involves comprehensive fact-finding. The mediator must listen actively to both sides, remain neutral, "
            "distinguish verifiable facts from emotional perceptions, and understand the core interests and feelings of each party."
        ),
        hints=[
            "Step 2 requires neutral investigation and listening to all perspectives.",
            "Separate objective evidence from emotions and rumors.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["fact_gathering_neutrality_error", "partiality_in_investigation"],
        difficulty="medium",
    )


def build_32_conflict_resolution_step3_arrange_dialogue(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=3)

    prompt = (
        f"Why is arranging a neutral, face-to-face joint meeting (Step 3) vital in resolving a deadlock between "
        f"members of {sc['team_name']}?"
    )
    options = [
        "It provides a safe, controlled environment where parties can articulate their viewpoints directly, clarify misunderstandings, and hear the human impact of the dispute.",
        "It allows the mediator to lock the door until employees physically wrestle for supremacy.",
        "It provides an opportunity to record the conversation secretly for commercial social media broadcasting.",
        "It eliminates the need for any subsequent implementation or follow-up.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="32_conflict_resolution_step3_arrange_dialogue",
        title="Conflict Resolution: Step 3 — Arranging Neutral Joint Dialogue",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A facilitated face-to-face dialogue in a neutral, confidential setting breaks down communication silos. "
            "It humanizes the dispute, enables parties to clear up false assumptions directly, and shifts the dynamic from "
            "accusation to mutual problem-solving."
        ),
        hints=[
            "Direct dialogue in a neutral setting clarifies assumptions.",
            "It creates psychological safety to hear and be heard.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["joint_dialogue_purpose_error", "neutral_setting_importance"],
        difficulty="medium",
    )


def build_33_conflict_resolution_step4_generate_win_win_options(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=4)

    prompt = (
        f"During Step 4 of conflict resolution, {sc['leader']} encourages the disputing teammates to brainstorm "
        f"collaborative solutions. Why is a 'win-win' approach superior to a 'win-lose' outcome?"
    )
    options = [
        "Win-win solutions satisfy the core interests of both parties, preserving long-term relationships and securing genuine commitment to the outcome without lingering resentment.",
        "Win-lose outcomes are preferred because they punish one employee to teach fear to the rest of the team.",
        "Win-win approaches force the company to declare bankruptcy within thirty days.",
        "A win-lose outcome guarantees 100% compliance with international ISO standards.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="33_conflict_resolution_step4_generate_win_win_options",
        title="Conflict Resolution: Step 4 — Generating Collaborative Win-Win Solutions",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A win-win solution satisfies the legitimate concerns of all disputants. Unlike win-lose compromises—where one party "
            "feels humiliated and harbors covert resentment—win-win outcomes build mutual trust, repair working relationships, "
            "and ensure enthusiastic implementation."
        ),
        hints=[
            "Win-win addresses both parties' needs.",
            "Win-lose leaves lingering resentment and damages team cohesion.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["win_win_vs_win_lose_confusion", "sustainable_conflict_outcomes"],
        difficulty="medium",
    )


def build_34_conflict_resolution_step5_agree_action_plan(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=5)

    prompt = (
        f"What must be included in the agreed plan of action (Step 5) to ensure a conflict resolution agreement "
        f"in {sc['team_name']} is successfully executed?"
    )
    options = [
        "Clear operational commitments, specific responsibilities assigned to each party, concrete time frames, and agreed measurable behavioral standards.",
        "A formal clause forbidding the employees from taking annual leave for five years.",
        "A requirement that both employees surrender 50% of their personal pension savings to the team leader.",
        "An agreement that all future project mistakes will be blamed on external clients.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="34_conflict_resolution_step5_agree_action_plan",
        title="Conflict Resolution: Step 5 — Agreeing on a Concrete Action Plan",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "An effective agreement must be specific and actionable. It details what actions each party will take, who is responsible "
            "for specific tasks, timelines for completion, and explicit behavioral expectations, ensuring accountability and preventing ambiguity."
        ),
        hints=[
            "Action plans need who, what, when, and measurable expectations.",
            "Vague verbal agreements fail quickly.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["action_plan_specification_error", "vague_resolution_failure"],
        difficulty="medium",
    )


def build_35_conflict_resolution_step6_monitor_followup(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=6)

    prompt = (
        f"Why is Step 6 (monitoring, evaluation, and follow-up) essential after an agreement has been reached "
        f"in {sc['team_name']}?"
    )
    options = [
        "It ensures that agreed commitments are adhered to, prevents old conflict habits from recurring, and allows timely adjustments if new friction arises.",
        "It gives the manager an excuse to conduct unexpected late-night home inspections of employees.",
        "It automatically proves that the employees are guilty of criminal misconduct.",
        "It allows the company to deduct conflict mediation fees from employees' basic wages.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="35_conflict_resolution_step6_monitor_followup",
        title="Conflict Resolution: Step 6 — Monitoring, Evaluation, and Follow-up",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Conflict resolution is an ongoing process. Without follow-up review meetings, employees may slip back into old "
            "adversarial patterns. Monitoring ensures accountability, reinforces positive behavioral changes, and catches emerging "
            "misunderstandings early."
        ),
        hints=[
            "Follow-up prevents sliding back into old habits.",
            "It checks that commitments are honored and adjusts solutions if needed.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["monitoring_followup_importance", "resolution_durability_error"],
        difficulty="medium",
    )


def build_36_conflict_vs_grievance_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed)

    prompt = (
        f"In South African Business Studies and labor law, how is a grievance fundamentally distinguished from "
        f"general workplace conflict?"
    )
    options = [
        "A grievance is a formal individual complaint lodged by an employee against management or unfair working conditions; conflict is a broader disagreement between two or more parties regarding work, opinions, or goals.",
        "A grievance refers exclusively to violent physical assaults, while conflict refers only to verbal greetings.",
        "A grievance can only be submitted by registered employers against trade union federation bosses.",
        "Conflict is handled through statutory CCMA arbitration, whereas grievances are resolved by municipal police.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="36_conflict_vs_grievance_distinction",
        title="Distinction: Grievance vs Workplace Conflict",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A grievance is a formal complaint by an individual employee who feels wronged by management or working conditions "
            "(e.g., unpaid overtime, unfair treatment, safety violations) and is processed via the company's internal Grievance Procedure. "
            "Conflict is a wider interpersonal or intergroup disagreement arising from differing ideas, personalities, or resource disputes."
        ),
        hints=[
            "Grievance = formal individual complaint against employer/working conditions.",
            "Conflict = disagreement between two or more parties.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["grievance_vs_conflict_confusion", "formal_complaint_definition"],
        difficulty="easy",
    )


def build_37_workplace_grievance_procedure_steps(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed)

    prompt = (
        f"An employee at {sc['company_name']} feels aggrieved regarding unfair allocation of overtime pay. "
        f"What is the correct sequential procedure to resolve an internal workplace grievance?"
    )
    options = [
        "1. Raise verbally with immediate supervisor -> 2. If unresolved, submit formal written grievance to higher management -> 3. Convene a formal grievance hearing with a representative -> 4. Escalate to senior executive / HR.",
        "1. Immediately call an unnotified national strike -> 2. Block company delivery trucks -> 3. Speak to the supervisor.",
        "1. Resign immediately without notice -> 2. File a civil lawsuit in the High Court -> 3. Submit a written letter.",
        "1. Post defamatory statements on social media -> 2. Refuse to perform daily duties -> 3. Demand a cash refund.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="37_workplace_grievance_procedure_steps",
        title="Grievance Procedure: Sequential Steps in the Workplace",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The standard workplace grievance procedure follows progressive internal steps:\n"
            "1. Verbal discussion with the immediate supervisor.\n"
            "2. Formal written grievance lodged with middle/departmental management if unresolved within a set timeframe.\n"
            "3. Formal grievance hearing attended by the employee and their chosen trade union representative or colleague.\n"
            "4. Escalation to executive HR or top management."
        ),
        hints=[
            "Start informally with the immediate supervisor.",
            "Then formal written grievance, hearing with representation, and escalation to top HR.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["grievance_steps_sequence_error", "procedural_fairness_in_grievance"],
        difficulty="medium",
    )


def build_38_grievance_escalation_to_ccma(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed)

    prompt = (
        f"If an internal grievance regarding alleged unfair discrimination or breach of employment conditions at "
        f"{sc['company_name']} remains deadlocked after exhausting all internal procedures, what statutory recourse is available?"
    )
    options = [
        "Refer the dispute to the Commission for Conciliation, Mediation and Arbitration (CCMA) or statutory Bargaining Council for external conciliation and arbitration.",
        "Stage an armed takeover of the corporate headquarters building.",
        "Appeal directly to the United Nations Security Council for financial compensation.",
        "Forbid all other employees in the company from receiving their monthly salaries.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="38_grievance_escalation_to_ccma",
        title="Dispute Resolution: Escalation to the CCMA or Bargaining Council",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "When internal dispute resolution fails, South Africa's Labor Relations Act provides statutory external recourse: "
            "lodging an official dispute with the CCMA or industry Bargaining Council. A commissioner first attempts conciliation; "
            "if unresolved, the matter proceeds to binding arbitration or the Labor Court."
        ),
        hints=[
            "External dispute body in South Africa is the CCMA.",
            "The CCMA conducts conciliation and arbitration.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["ccma_statutory_role_error", "external_dispute_escalation"],
        difficulty="medium",
    )


def build_39_difficult_personality_complainer(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"A team member in {sc['team_name']} is a chronic 'complainer', constantly grumbling about project tools, "
        f"weather, and management decisions without offering any positive alternatives. How should {sc['leader']} handle this personality?"
    )
    options = [
        "Listen actively without validating false or exaggerated blame, document valid issues, and firmly challenge them to formulate concrete, actionable solutions.",
        "Agree enthusiastically with all complaints to make the complainer feel appreciated.",
        "Scream at the complainer during every group meeting to silence them through intimidation.",
        "Immediately shut down the entire department and cancel the project.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="39_difficult_personality_complainer",
        title="Difficult Personalities: Managing the Chronic Complainer",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "When dealing with a complainer, leaders should listen attentively to extract any legitimate underlying issues, "
            "refuse to agree with or validate general cynicism, and pivot the conversation by asking: 'What specific solution do you propose?' "
            "This turns negative grumbling into constructive problem-solving."
        ),
        hints=[
            "Don't validate general complaining.",
            "Listen for legitimate issues, then require them to propose solutions.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["complainer_management_error", "validating_negativity_fallacy"],
        difficulty="medium",
    )


def build_40_difficult_personality_indecisive(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"An indecisive employee in {sc['team_name']} repeatedly postpones making critical technical choices for fear "
        f"of being blamed for mistakes. What is the most effective managerial strategy to assist this employee?"
    )
    options = [
        "Guide them step-by-step through alternative outcomes, limit options to structured choices, offer supportive reassurance, and establish firm decision deadlines.",
        "Take away all responsibilities and make all decisions without their knowledge.",
        "Publicly mock their hesitation to force them to guess impulsively.",
        "Threaten them with immediate disciplinary dismissal for every minute of delay.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="40_difficult_personality_indecisive",
        title="Difficult Personalities: Assisting the Indecisive Employee",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Indecisive employees often suffer from fear of failure. Managers should provide structured decision frameworks, "
            "help them weigh pros and cons, limit overwhelming options, create a supportive climate where mistakes are learning opportunities, "
            "and set clear, non-negotiable time limits."
        ),
        hints=[
            "Indecision stems from anxiety about making the wrong choice.",
            "Provide structure, fewer choices, support, and firm deadlines.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["indecisive_employee_coaching", "decision_paralysis_management"],
        difficulty="medium",
    )


def build_41_difficult_personality_over_agreeable(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"An over-agreeable team member in {sc['team_name']} enthusiastically promises to complete every requested task, "
        f"even when overloaded, leading to missed deadlines and burnout. How should {sc['leader']} handle this behavior?"
    )
    options = [
        "Cultivate a safe environment where they feel comfortable saying 'no', emphasize that honesty is valued over false agreement, and avoid letting them make unrealistic commitments.",
        "Double their assigned workload because they never complain about extra tasks.",
        "Reprimand them for being polite and cooperative.",
        "Exclude them from all future project communications.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="41_difficult_personality_over_agreeable",
        title="Difficult Personalities: Managing the Over-Agreeable Employee",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Over-agreeable individuals have a high need for approval and fear rejection, leading them to over-promise. "
            "Leaders must assure them that pushing back and setting boundaries is respected, monitor their actual workload, "
            "and actively check capacity before assigning tasks."
        ),
        hints=[
            "Over-agreeable people agree out of fear of disapproval.",
            "Create a safe environment where saying 'no' is accepted.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["over_agreeable_personality_risk", "false_consensus_management"],
        difficulty="medium",
    )


def build_42_difficult_personality_negativity_pessimist(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"Whenever {sc['team_name']} discusses innovation for {sc['project']}, one member habitually insists that "
        f"'this will never work in South Africa' and 'management will reject it anyway'. How should {sc['leader']} address this persistent negativity?"
    )
    options = [
        "Acknowledge valid risks calmly, refuse to be dragged into endless pessimism, and direct the conversation toward realistic solutions and past success stories.",
        "Immediately adopt the pessimistic outlook and cancel the innovation initiative.",
        "Ban the member from entering the company premises permanently without notice.",
        "Argue aggressively until the pessimist breaks down in tears.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="42_difficult_personality_negativity_pessimist",
        title="Difficult Personalities: Addressing Chronic Negativity and Cynicism",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Pessimists can drain team energy. The leader should remain optimistic yet realistic, acknowledge any genuine risks "
            "identified by the pessimist, avoid getting trapped in argumentative debates, and ask pragmatic questions: "
            "'What is the worst-case scenario, and how can we mitigate it?'"
        ),
        hints=[
            "Don't argue with cynicism or ignore real risks.",
            "Acknowledge valid risks calmly and pivot to solutions.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["negativity_management_error", "pessimism_containment_strategy"],
        difficulty="medium",
    )


def build_43_difficult_personality_expert_know_it_all(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"A senior technical specialist in {sc['team_name']} acts as an arrogant 'know-it-all', dismissing all other "
        f"colleagues' suggestions with condescending sarcasm. What is the recommended strategy for handling this personality?"
    )
    options = [
        "Prepare thoroughly with verifiable facts, acknowledge their genuine expertise respectfully, question their ideas constructively without aggression, and present alternative evidence objectively.",
        "Pretend the expert is always right even when their calculations are dangerous.",
        "Physically delete all of the expert's technical files from the corporate server.",
        "Encourage junior employees to heckle the expert during public presentations.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="43_difficult_personality_expert_know_it_all",
        title="Difficult Personalities: Interacting with the 'Know-it-All' Expert",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "When dealing with know-it-all personalities, leaders and peers must ensure their own facts and documentation are watertight. "
            "Acknowledge their valuable knowledge so their ego is not threatened, then present alternative facts gently and objectively, "
            "inviting them to consider other perspectives without backing them into a corner."
        ),
        hints=[
            "Know-it-alls respect competence and hard facts.",
            "Acknowledge expertise, prepare thoroughly, and present alternative evidence objectively.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["expert_personality_management", "confrontation_vs_factual_persuasion"],
        difficulty="medium",
    )


def build_44_difficult_personality_quiet_withdrawn(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"An introverted team member in {sc['team_name']} rarely speaks during fast-paced brainstorming meetings, "
        f"despite having exceptional technical insight. How should {sc['leader']} effectively engage this quiet employee?"
    )
    options = [
        "Ask open-ended questions, provide agenda items in advance to allow preparation, wait patiently for responses, and offer written channels for feedback.",
        "Put the employee on the spot with sudden aggressive interrogation in front of executive directors.",
        "Assume the quiet employee has no intelligence and assign them to cleaning duties.",
        "Exclude the employee from all future project strategy discussions.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="44_difficult_personality_quiet_withdrawn",
        title="Difficult Personalities: Engaging the Quiet and Withdrawn Employee",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Quiet or introverted employees often process information internally before speaking. Leaders should provide meeting "
            "topics in advance, ask warm open-ended questions, allow comfortable silence for them to articulate thoughts, and use "
            "written collaboration tools to capture their valuable insights."
        ),
        hints=[
            "Quiet people need time to process and prepare.",
            "Advance agendas, open questions, patience, and written channels empower them.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["introvert_engagement_strategy", "silence_misinterpretation"],
        difficulty="easy",
    )


def build_45_difficult_personality_aggressive_bully(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"An aggressive team member in {sc['team_name']} intimidates junior colleagues by shouting, interrupting, and "
        f"making personal insults during project debates. What is the most appropriate way for {sc['leader']} to respond?"
    )
    options = [
        "Remain calm and composed, maintain direct eye contact, firmly call out the unacceptable behavior, establish strict professional boundaries, and enforce the company code of conduct.",
        "Shout back louder and challenge the aggressor to a physical altercation.",
        "Cower submissively and apologize for upsetting the aggressive individual.",
        "Pretend nothing happened and ask the junior employees to endure the abuse.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="45_difficult_personality_aggressive_bully",
        title="Difficult Personalities: Managing Aggressive and Bullying Behavior",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Aggressive bullies rely on intimidation and emotional reactivity. The leader must stay calm, avoid shouting back, "
            "hold eye contact, state clearly that abusive language will not be tolerated, establish firm professional boundaries, "
            "and apply progressive disciplinary procedures if the behavior persists."
        ),
        hints=[
            "Never mirror aggression or submit to intimidation.",
            "Stay calm, hold eye contact, set firm boundaries, and enforce the code of conduct.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["aggressive_behavior_management", "workplace_bullying_boundaries"],
        difficulty="medium",
    )


def build_46_scenario_diagnosis_difficult_personalities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"Identify the difficult personality types exemplified in these two scenarios at {sc['company_name']}:\n"
        f"• Person X: Constantly delays signing approval forms because they fear making any mistake.\n"
        f"• Person Y: Dismisses all team proposals, claiming their overseas university degree makes them the only qualified thinker.\n"
        f"Which personality types match Person X and Person Y?"
    )
    options = [
        "Person X: Indecisive; Person Y: Expert / Know-it-all.",
        "Person X: Complainer; Person Y: Over-agreeable.",
        "Person X: Aggressive; Person Y: Quiet/withdrawn.",
        "Person X: Negativity; Person Y: Complainer.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="46_scenario_diagnosis_difficult_personalities",
        title="Scenario Diagnosis: Identifying Difficult Personalities",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Person X is Indecisive (paralyzed by fear of making mistakes and postponing decisions). "
            "Person Y is an Expert / Know-it-all (condescendingly dismissing others based on superior credentials)."
        ),
        hints=[
            "Fear of mistakes leading to postponement = Indecisive.",
            "Dismissing others based on claims of superior knowledge = Expert / Know-it-all.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["personality_type_diagnosis_error", "scenario_matching_personalities"],
        difficulty="medium",
    )


def build_47_strategies_dealing_with_difficult_employees(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed)

    prompt = (
        f"Beyond individual personality coaching, what systemic strategies should {sc['company_name']} establish "
        f"to manage difficult employees effectively across all operational departments?"
    )
    options = [
        "Clear codes of conduct, regular performance feedback, private counseling, well-communicated job descriptions, and consistent, fair disciplinary mechanisms.",
        "Installing hidden surveillance microphones in staff lunchrooms without employee consent.",
        "Forbidding trade union membership across all commercial operations.",
        "Mandating that difficult employees pay monthly behavioral fines to executive managers.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="47_strategies_dealing_with_difficult_employees",
        title="Organizational Strategies for Managing Difficult Employees",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Managing difficult employees requires an objective organizational framework: published codes of conduct, "
            "regular constructive feedback, confidential employee assistance and counseling, clear expectations, and progressive "
            "discipline administered fairly under South African labor law."
        ),
        hints=[
            "Systemic strategies involve clear rules, fair feedback, counseling, and consistent discipline.",
            "Avoid unlawful or punitive measures like hidden surveillance or illegal fines.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["difficult_employee_management_systemic", "hr_policy_framework"],
        difficulty="medium",
    )


def build_48_progressive_discipline_and_lra_fairness(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed)

    prompt = (
        f"Under Schedule 8 (Code of Good Practice: Dismissal) of the South African Labor Relations Act, what two "
        f"fundamental pillars of fairness must {sc['company_name']} satisfy when disciplining an employee for persistent misconduct?"
    )
    options = [
        "Substantive fairness (a valid, fair, and proven commercial reason for discipline) and Procedural fairness (following a fair, step-by-step hearing process with notice and representation).",
        "Economic fairness (the company must be profitable) and Emotional fairness (the manager must feel satisfied).",
        "Political fairness (trade union approval of all board decisions) and Geographic fairness (living within 5km of the factory).",
        "Financial fairness (repaying all past company travel expenses in cash).",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="48_progressive_discipline_and_lra_fairness",
        title="Labor Relations: Substantive and Procedural Fairness in Progressive Discipline",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The Labor Relations Act mandates two pillars for disciplinary fairness:\n"
            "1. Substantive fairness: There must be a valid, proven, and fair reason for discipline (e.g., misconduct or incapacity).\n"
            "2. Procedural fairness: The employer must follow fair procedure (investigation, written notice with clear charges, reasonable time to prepare, right to representation, and right to state their case)."
        ),
        hints=[
            "The two legal pillars under the LRA are Substantive and Procedural fairness.",
            "Substantive = fair reason; Procedural = fair process.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["substantive_vs_procedural_fairness", "lra_disciplinary_standards"],
        difficulty="hard",
    )


def build_49_mediation_and_alternative_dispute_resolution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=4)

    prompt = (
        f"When an intractable team conflict at {sc['company_name']} threatens to destroy project delivery, "
        f"how does engaging a neutral professional mediator assist the parties in reaching resolution?"
    )
    options = [
        "The mediator facilitates constructive dialogue, de-escalates emotional hostility, helps parties identify underlying common interests, and guides them toward their own mutually acceptable agreement.",
        "The mediator imposes a binding legal prison sentence on the less cooperative employee.",
        "The mediator takes 100% operational ownership of the company's manufacturing machinery.",
        "The mediator forces both employees to sign unread documents in a foreign language.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="49_mediation_and_alternative_dispute_resolution",
        title="Conflict Resolution: Role of Neutral Workplace Mediation",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Unlike a judge or arbitrator who imposes a binding verdict, a mediator is a neutral facilitator who empowers "
            "the disputants to resolve their own dispute. The mediator manages the communication process, diffuses tension, "
            "clarifies misunderstandings, and guides parties to author a consensual win-win solution."
        ),
        hints=[
            "Mediation facilitates dialogue; the mediator does not impose a verdict.",
            "Parties reach their own mutually acceptable agreement.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["mediation_vs_arbitration_confusion", "facilitative_role_of_mediator"],
        difficulty="medium",
    )


def build_50_master_team_performance_conflict_capstone(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"In a comprehensive executive debrief at {sc['company_name']}, {sc['leader']} presents a strategy for sustainable "
        f"team excellence. Which holistic synthesis represents the optimal approach to team performance assessment and conflict management?"
    )
    options = [
        "Nurturing the 4 performance criteria (attitudes, shared values, communication, collaboration), guiding teams constructively through Tuckman's developmental stages, executing a structured 6-step conflict resolution workflow, and managing grievances with procedural and substantive fairness.",
        "Eliminating all weekly team meetings and requiring department employees to communicate solely through formal written legal summonses issued by external labour attorneys.",
        "Immediately terminating every project team that enters Tuckman's Storming stage and replacing the entire department with unvetted temporary casual workers.",
        "Ignoring all formal employee grievances while instructing line supervisors to adopt an aggressive authoritarian demeanor to suppress workplace disagreement.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="50_master_team_performance_conflict_capstone",
        title="Capstone Synthesis: Holistic Team Performance Assessment and Conflict Management",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The Grade 12 Business Studies master standard integrates all dimensions:\n"
            "• Assessing performance against the 4 core criteria (interpersonal attitudes, shared values, communication, collaboration).\n"
            "• Navigating Tuckman's 5 stages (Forming -> Storming -> Norming -> Performing -> Adjourning).\n"
            "• Resolving workplace conflict via the 6-step collaborative model (acknowledge, gather facts, dialogue, win-win options, plan, follow-up).\n"
            "• Managing grievances and difficult personalities with emotional intelligence and LRA procedural fairness."
        ),
        hints=[
            "A master approach integrates criteria, Tuckman's model, conflict resolution steps, and grievance fairness.",
            "It builds synergy, handles storming constructively, and maintains trust.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["master_team_capstone_error", "holistic_conflict_management_synthesis"],
        difficulty="hard",
    )


# ---------------------------------------------------------------------------
# Registry Map 26 to 50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_causes_of_conflict_resource_scarcity": build_26_causes_of_conflict_resource_scarcity,
    "27_causes_of_conflict_communication_breakdown": build_27_causes_of_conflict_communication_breakdown,
    "28_causes_of_conflict_cultural_diversity": build_28_causes_of_conflict_cultural_diversity,
    "29_scenario_diagnosis_conflict_causes": build_29_scenario_diagnosis_conflict_causes,
    "30_conflict_resolution_step1_acknowledge_identify": build_30_conflict_resolution_step1_acknowledge_identify,
    "31_conflict_resolution_step2_gather_facts_listen": build_31_conflict_resolution_step2_gather_facts_listen,
    "32_conflict_resolution_step3_arrange_dialogue": build_32_conflict_resolution_step3_arrange_dialogue,
    "33_conflict_resolution_step4_generate_win_win_options": build_33_conflict_resolution_step4_generate_win_win_options,
    "34_conflict_resolution_step5_agree_action_plan": build_34_conflict_resolution_step5_agree_action_plan,
    "35_conflict_resolution_step6_monitor_followup": build_35_conflict_resolution_step6_monitor_followup,
    "36_conflict_vs_grievance_distinction": build_36_conflict_vs_grievance_distinction,
    "37_workplace_grievance_procedure_steps": build_37_workplace_grievance_procedure_steps,
    "38_grievance_escalation_to_ccma": build_38_grievance_escalation_to_ccma,
    "39_difficult_personality_complainer": build_39_difficult_personality_complainer,
    "40_difficult_personality_indecisive": build_40_difficult_personality_indecisive,
    "41_difficult_personality_over_agreeable": build_41_difficult_personality_over_agreeable,
    "42_difficult_personality_negativity_pessimist": build_42_difficult_personality_negativity_pessimist,
    "43_difficult_personality_expert_know_it_all": build_43_difficult_personality_expert_know_it_all,
    "44_difficult_personality_quiet_withdrawn": build_44_difficult_personality_quiet_withdrawn,
    "45_difficult_personality_aggressive_bully": build_45_difficult_personality_aggressive_bully,
    "46_scenario_diagnosis_difficult_personalities": build_46_scenario_diagnosis_difficult_personalities,
    "47_strategies_dealing_with_difficult_employees": build_47_strategies_dealing_with_difficult_employees,
    "48_progressive_discipline_and_lra_fairness": build_48_progressive_discipline_and_lra_fairness,
    "49_mediation_and_alternative_dispute_resolution": build_49_mediation_and_alternative_dispute_resolution,
    "50_master_team_performance_conflict_capstone": build_50_master_team_performance_conflict_capstone,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

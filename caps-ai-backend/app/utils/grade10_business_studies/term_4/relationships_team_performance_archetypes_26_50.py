"""Grade 10 Business Studies Term 4 Topic 18: Relationships & Team Performance.
Archetypes 26 to 50.

Subskills:
26_criteria_for_successful_teams_mutual_trust_and_psychological_safety
27_criteria_for_successful_teams_mutual_respect_and_listening
28_criteria_for_successful_teams_open_communication_and_feedback
29_criteria_for_successful_teams_collaboration_and_balanced_skills
30_reviewing_team_processes_and_continuous_improvement
31_tuckman_model_overview_five_stages_of_development
32_tuckman_stage_forming_orientation_and_ground_rules
33_tuckman_stage_storming_conflict_and_power_struggles
34_navigating_storming_conflict_resolution_strategies
35_tuckman_stage_norming_consensus_and_cohesion
36_tuckman_stage_performing_autonomous_high_productivity
37_tuckman_stage_adjourning_closure_and_reflection
38_team_roles_belbin_complementary_contributions
39_causes_of_team_conflict_competing_resources_and_styles
40_constructive_vs_destructive_conflict_in_teams
41_conflict_resolution_process_collaborative_problem_solving
42_mediation_and_third_party_dispute_resolution_in_teams
43_teambuilding_interventions_and_social_cohesion
44_accountability_and_preventing_social_loafing
45_cross_functional_team_dynamics_in_enterprise
46_virtual_and_remote_team_performance_management
47_celebrating_team_milestones_and_shared_recognition
48_ethical_conduct_and_whistleblower_protection_in_teams
49_evaluating_flawed_team_dynamics_case_scenario
50_master_team_performance_synthesis_capstone
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .relationships_team_performance_common import (
    ENTERPRISE_TEAMS_BANK,
    build_team_effectiveness_radar_svg,
    build_tuckman_progression_flowchart_svg,
    build_workplace_relationships_matrix_svg,
    make_6pillar_question,
)


def archetype_26_criteria_for_successful_teams_mutual_trust_and_psychological_safety(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Mutual Trust & Safety", seed=seed)

    question_text = (
        f"In the {team_data['team']} at {team_data['name']}, {team_data['leader']} fosters an environment of mutual trust. "
        f"What is the operational definition and benefit of 'mutual trust and psychological safety' in team performance?"
    )
    correct = (
        "A culture where members feel safe to express ideas, ask questions, and admit mistakes without fear of ridicule, rejection, or punishment."
    )
    distractors = [
        "A formal requirement that all team members must co-sign personal residential mortgage bonds together.",
        "An agreement that team members will conceal all financial theft from corporate internal auditors.",
        "A legal rule prohibiting team members from ever disagreeing with the eldest employee in the room.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="26_criteria_for_successful_teams_mutual_trust_and_psychological_safety",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Psychological safety enables candid communication, early detection of errors, and creative risk-taking. "
            "When team members trust that vulnerability will not be weaponized against them, innovation flourishes and team problem-solving thrives."
        ),
        diagram_svg=svg,
        hints=[
            "Psychological safety means you can speak up and ask questions without fear.",
            "Trust encourages participation and candid communication.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_trust_with_unethical_collusion", "assuming_high_performance_requires_fear_and_intimidation"],
        difficulty="easy",
    )


def archetype_27_criteria_for_successful_teams_mutual_respect_and_listening(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Mutual Trust & Safety", seed=seed)

    question_text = (
        f"During team discussions in the {team_data['team']}, members practice active listening and mutual respect. "
        f"How does mutual respect manifest in day-to-day team operations?"
    )
    correct = (
        "Listening attentively to all colleagues, valuing diverse expertise, acknowledging contributions, and maintaining personal dignity even during disagreements."
    )
    distractors = [
        "Interrupting colleagues loudly and laughing mockingly whenever a junior coworker speaks.",
        "Appointing a single member to speak while all other members are physically gagged with tape.",
        "Refusing to acknowledge the presence of coworkers who belong to different political parties.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="27_criteria_for_successful_teams_mutual_respect_and_listening",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Mutual respect recognizes the inherent dignity and professional worth of every colleague. "
            "It is demonstrated by active listening, giving credit where due, encouraging quieter members to contribute, and criticizing ideas rather than individuals."
        ),
        diagram_svg=svg,
        hints=[
            "Respect involves listening, valuing expertise, and treating people with dignity.",
            "Notice listening attentively and maintaining dignity during disagreements.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_disagreement_with_disrespect", "allowing_dominant_voices_to_silence_colleagues"],
        difficulty="easy",
    )


def archetype_28_criteria_for_successful_teams_open_communication_and_feedback(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Open Communication", seed=seed)

    question_text = (
        f"{team_data['name']} holds brief daily stand-up meetings for the {team_data['team']}. "
        f"Why is transparent, open communication vital for high team productivity?"
    )
    correct = (
        "It prevents misunderstandings, surfaces operational blockers rapidly, aligns task execution, and facilitates constructive peer feedback."
    )
    distractors = [
        "It ensures that team members spend 100% of their working hours talking instead of manufacturing goods.",
        "It legally forces the company to broadcast all internal employee conversations over public FM radio.",
        "It eliminates the requirement for any written documentation or formal business reports.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="28_criteria_for_successful_teams_open_communication_and_feedback",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Communication is the lifeblood of teamwork. Open, frequent dialogue ensures everyone understands evolving priorities, "
            "identifies operational bottlenecks before they escalate, builds trust, and allows real-time course correction."
        ),
        diagram_svg=svg,
        hints=[
            "Open communication prevents confusion and resolves problems quickly.",
            "Think about spotting bottlenecks early and aligning efforts.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["assuming_infrequent_communication_is_sufficient", "treating_communication_as_a_waste_of_time"],
        difficulty="easy",
    )


def archetype_29_criteria_for_successful_teams_collaboration_and_balanced_skills(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Collaboration & Skills", seed=seed)

    question_text = (
        f"When assembling the {team_data['team']} at {team_data['name']}, leadership ensures a balanced skill mix. "
        f"What is the advantage of assembling a team with complementary skills rather than identical skillsets?"
    )
    correct = (
        "Different technical, analytical, creative, and interpersonal strengths combine to cover all aspects of complex projects, eliminating single points of failure."
    )
    distractors = [
        "It guarantees that every single member can perform open-heart surgery and pilot commercial aircraft.",
        "It ensures that team members will fight continuously over who possesses the superior educational degree.",
        "It eliminates the need for the enterprise to purchase any industrial machinery or office computers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="29_criteria_for_successful_teams_collaboration_and_balanced_skills",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A balanced team combines complementary competencies (e.g. analytical thinkers, creative innovators, technical doers, and diplomatic coordinators). "
            "Teams where everyone has the same profile suffer from blind spots and duplicate efforts."
        ),
        diagram_svg=svg,
        hints=[
            "Complementary skills cover each other's weaknesses.",
            "Different strengths (technical, analytical, creative, interpersonal) make a robust team.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["hiring_homogeneous_mirror_image_teams", "ignoring_interpersonal_roles_in_skill_balancing"],
        difficulty="easy",
    )


def archetype_30_reviewing_team_processes_and_continuous_improvement(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Process Review & Ethics", seed=seed)

    question_text = (
        f"At the conclusion of each production cycle, the {team_data['team']} conducts a process retrospective review. "
        f"What is the primary purpose of regularly reviewing team processes?"
    )
    correct = (
        "Evaluating what worked well, identifying operational inefficiencies, learning from mistakes, and proactively refining workflows for upcoming tasks."
    )
    distractors = [
        "Finding an individual scapegoat to blame, insult, and publicly fire in front of the factory workers.",
        "Deleting all project financial records to avoid auditing by the South African Revenue Service.",
        "Celebrating with an all-day party while refusing to analyze why output quality was defective.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="30_reviewing_team_processes_and_continuous_improvement",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Regular process review (retrospectives) enables continuous improvement (Kaizen). Effective teams reflect on workflow bottlenecks, "
            "communication breakdowns, and resource gaps, institutionalizing lessons learned to elevate future performance."
        ),
        diagram_svg=svg,
        hints=[
            "Retrospectives look back to improve forward.",
            "Examine what worked, what didn't, and how to improve workflows.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["using_team_reviews_as_punitive_blame_sessions", "skipping_process_reviews_due_to_haste"],
        difficulty="easy",
    )


def archetype_31_tuckman_model_overview_five_stages_of_development(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_tuckman_progression_flowchart_svg("Performing", seed=seed)

    question_text = (
        f"Bruce Tuckman's model outlines the developmental lifecycle of working teams. "
        f"Which sequence correctly arranges the five stages of team development in chronological order?"
    )
    correct = (
        "Forming -> Storming -> Norming -> Performing -> Adjourning (Mourning)."
    )
    distractors = [
        "Adjourning -> Performing -> Storming -> Norming -> Forming.",
        "Storming -> Adjourning -> Forming -> Performing -> Retrenchment.",
        "Forming -> Liquidation -> Norming -> Bankruptcy -> Adjourning.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="31_tuckman_model_overview_five_stages_of_development",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Tuckman's model maps the psychological and operational evolution of teams: (1) Forming (orientation), "
            "(2) Storming (conflict and role negotiation), (3) Norming (cohesion and consensus), (4) Performing (peak productivity), and (5) Adjourning (closure and reflection)."
        ),
        diagram_svg=svg,
        hints=[
            "Remember the 5 rhyming stages: Forming, Storming, Norming, Performing, Adjourning.",
            "Teams form first, storm through differences, set norms, perform at peak, and adjourn at the end.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["inverted_tuckman_stages", "omitting_storming_or_norming_from_the_model"],
        difficulty="easy",
    )


def archetype_32_tuckman_stage_forming_orientation_and_ground_rules(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_tuckman_progression_flowchart_svg("1. Forming", seed=seed)

    question_text = (
        f"A new cross-functional team has just been appointed at {team_data['name']}. "
        f"Which behavior is characteristic of the 'Forming' stage of team development?"
    )
    correct = (
        "Members are polite, guarded, and uncertain about their roles, seeking guidance on team objectives, rules, and expectations."
    )
    distractors = [
        "Members work completely autonomously with maximum synergy without needing any leadership direction.",
        "Violent hostile arguments break out continuously over who will take the company's annual profit.",
        "The team disbands permanently because all project milestones have been completed successfully.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="32_tuckman_stage_forming_orientation_and_ground_rules",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "In the Forming stage, anxiety and orientation dominate. Members are polite, test boundaries, look to the leader for clear guidance, "
            "and seek to understand the team's mission, ground rules, and individual responsibilities."
        ),
        diagram_svg=svg,
        hints=[
            "Forming is the initial orientation phase: people are getting acquainted.",
            "Polite behavior, guardedness, and clarifying roles and expectations characterize Forming.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["expecting_peak_synergy_during_the_forming_stage", "confusing_forming_with_adjourning"],
        difficulty="easy",
    )


def archetype_33_tuckman_stage_storming_conflict_and_power_struggles(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_tuckman_progression_flowchart_svg("2. Storming", seed=seed)

    question_text = (
        f"Three weeks into a project, members of the {team_data['team']} begin arguing over differing working methods, "
        f"task allocations, and leadership decisions. Which stage of Tuckman's model is the team experiencing?"
    )
    correct = (
        "Storming (interpersonal friction, resistance to control, and differing opinions as roles and boundaries are contested)."
    )
    distractors = [
        "Adjourning (celebrating project completion and disbanding the working unit).",
        "Performing (frictionless autonomous execution and peak productivity).",
        "Norming (harmonious established consensus and universal adherence to rules).",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="33_tuckman_stage_storming_conflict_and_power_struggles",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Storming is marked by intra-group conflict. As members begin working together, individual working styles clash, "
            "competing ideas surface, and members contest authority and task allocation. While uncomfortable, storming is essential for clarifying roles."
        ),
        diagram_svg=svg,
        hints=[
            "Conflict, friction, and arguing over roles define the storming stage.",
            "Notice the clash of working styles and competing ideas.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["viewing_storming_as_a_sign_of_permanent_team_failure", "misclassifying_conflict_as_norming"],
        difficulty="easy",
    )


def archetype_34_navigating_storming_conflict_resolution_strategies(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_tuckman_progression_flowchart_svg("2. Storming", seed=seed)

    question_text = (
        f"{team_data['leader']} notices rising interpersonal tension during the Storming phase. "
        f"How should a team leader effectively guide a team through the Storming stage?"
    )
    correct = (
        "Facilitate open dialogue, clarify shared goals and individual responsibilities, establish agreed conflict resolution rules, and model patience and impartiality."
    )
    distractors = [
        "Fire half the team members immediately and threaten the remaining survivors with salary cuts.",
        "Pretend the conflict does not exist and hope that the arguing members physically fight it out outside.",
        "Resign as leader and abandon the company premises without handing over project documentation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="34_navigating_storming_conflict_resolution_strategies",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Navigating storming requires strong, empathetic leadership: acknowledging differences without taking sides, steering discussions toward "
            "common objectives, formalizing team norms and decision protocols, and reframing conflict as healthy creative debate."
        ),
        diagram_svg=svg,
        hints=[
            "Leaders must facilitate resolution, not escalate or ignore conflict.",
            "Clarify goals, listen impartially, and establish clear ground rules.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["suppressing_all_disagreement_with_authoritarian_threats", "ignoring_storming_conflicts_hoping_they_vanish"],
        difficulty="medium",
    )


def archetype_35_tuckman_stage_norming_consensus_and_cohesion(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_tuckman_progression_flowchart_svg("3. Norming", seed=seed)

    question_text = (
        f"Following facilitated discussions, the {team_data['team']} establishes mutual ground rules and begins cooperating smoothly. "
        f"Which operational characteristics signify the 'Norming' stage of team development?"
    )
    correct = (
        "Establishment of team cohesion, mutual acceptance of roles, consensus on operational procedures, and a growing sense of shared identity and trust."
    )
    distractors = [
        "Uncontrollable screaming matches and total refusal to cooperate on any assigned tasks.",
        "Initial polite awkwardness where members do not know each other's names or job titles.",
        "Permanent closure of the enterprise and retrenchment of all employees by court order.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="35_tuckman_stage_norming_consensus_and_cohesion",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "In the Norming stage, interpersonal conflict is resolved. Cohesion develops as members accept each other's strengths and weaknesses, "
            "agree on shared standards and norms of behavior, and build genuine mutual trust and team solidarity."
        ),
        diagram_svg=svg,
        hints=[
            "Norming = establishing norms, standards, and cohesion.",
            "Conflict subsides and cooperation and trust take hold.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_norming_with_storming_conflict", "assuming_norming_means_the_project_is_finished"],
        difficulty="easy",
    )


def archetype_36_tuckman_stage_performing_autonomous_high_productivity(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_tuckman_progression_flowchart_svg("4. Performing", seed=seed)

    question_text = (
        f"The {team_data['team']} operates with fluid synergy: members solve complex problems autonomously, "
        f"communicate effortlessly, and exceed production targets. Which Tuckman stage does this illustrate?"
    )
    correct = (
        "Performing (peak operational effectiveness, autonomous self-direction, high synergy, and focused goal achievement)."
    )
    distractors = [
        "Forming (initial guarded orientation and polite introductions).",
        "Storming (interpersonal power struggles and conflict over resources).",
        "Adjourning (disbanding the team and wrapping up final documentation).",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="36_tuckman_stage_performing_autonomous_high_productivity",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Performing is the pinnacle of team maturity. The team has evolved into an effective unit: members understand their roles deeply, "
            "collaborate with seamless synergy, resolve minor friction swiftly, and achieve peak productive output autonomously."
        ),
        diagram_svg=svg,
        hints=[
            "Peak productivity, synergy, and autonomous problem solving = Performing.",
            "This is the stage where the team delivers outstanding results.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["assuming_teams_start_immediately_at_the_performing_stage", "confusing_performing_with_forming"],
        difficulty="easy",
    )


def archetype_37_tuckman_stage_adjourning_closure_and_reflection(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_tuckman_progression_flowchart_svg("5. Adjourning", seed=seed)

    question_text = (
        f"Having delivered the {team_data['team']}'s project successfully on time and under budget, the unit prepares to disband. "
        f"What activities are central to the 'Adjourning' (Mourning) stage of team development?"
    )
    correct = (
        "Wrapping up final deliverables, documenting lessons learned, celebrating collective achievements, and facilitating a smooth transition to new assignments."
    )
    distractors = [
        "Re-starting fierce interpersonal arguments over who should have been elected team leader.",
        "Refusing to leave the project office and locking out all company management permanently.",
        "Filing criminal charges against each other for participating in the project.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="37_tuckman_stage_adjourning_closure_and_reflection",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Adjourning (Mourning) marks project closure. The team documents final outcomes, reflects on experiences (retrospective), "
            "recognizes individual and collective contributions, provides psychological closure, and transitions members into new teams."
        ),
        diagram_svg=svg,
        hints=[
            "Adjourning wraps up the project and closes the team lifecycle.",
            "Final documentation, celebrating success, and transitioning to new roles define Adjourning.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["neglecting_celebration_and_closure_in_project_endings", "confusing_adjourning_with_punitive_dissolution"],
        difficulty="easy",
    )


def archetype_38_team_roles_belbin_complementary_contributions(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Collaboration & Skills", seed=seed)

    question_text = (
        f"In Meredith Belbin's team role theory, balanced teams need diverse functional roles (e.g. Coordinator, Plant, Completer Finisher). "
        f"What does Belbin's theory conclude regarding team composition?"
    )
    correct = (
        "Teams succeed when members fulfill diverse, complementary behavioural roles (creative idea generators, disciplined finishers, supportive coordinators) rather than having identical personalities."
    )
    distractors = [
        "Every team member must possess exactly the same Myers-Briggs personality type to ensure zero disagreement.",
        "All teams must consist exclusively of high-IQ mathematicians who refuse to communicate with non-academics.",
        "Team roles are assigned strictly according to employee physical height and shoe size.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="38_team_roles_belbin_complementary_contributions",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Belbin identified nine complementary team roles categorized into action-oriented, people-oriented, and thought-oriented roles. "
            "High performance requires a balance of roles—having too many idea generators (Plants) without Finishers leads to unfinished projects."
        ),
        diagram_svg=svg,
        hints=[
            "Teams need complementary behavioral roles (creatives, organizers, finishers).",
            "A mix of different roles creates a complete, balanced team.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["assuming_homogeneous_teams_perform_better_than_complementary_ones", "overlooking_the_need_for_completer_finishers"],
        difficulty="medium",
    )


def archetype_39_causes_of_team_conflict_competing_resources_and_styles(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Process Review & Ethics", seed=seed)

    question_text = (
        f"A dispute breaks out in the {team_data['team']} over access to specialized testing machinery. "
        f"Which organizational factor is a primary cause of workplace team conflict?"
    )
    correct = (
        "Competition over scarce organizational resources, overlapping responsibilities, conflicting priorities, and personality clashes."
    )
    distractors = [
        "Having an unlimited operational budget and zero project deadlines.",
        "Working in complete harmony with identical values and unanimous agreement on all issues.",
        "Receiving unanimous praise and generous bonus payments from executive directors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="39_causes_of_team_conflict_competing_resources_and_styles",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Conflict in teams arises from structural and interpersonal friction: scarce resources (tools, budget, time), ambiguous role boundaries, "
            "incompatible deadlines, poor communication, and differing personal values or communication styles."
        ),
        diagram_svg=svg,
        hints=[
            "What causes arguments in workplaces?",
            "Fighting over scarce resources, unclear duties, and clashing priorities.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["assuming_conflict_is_always_caused_by_malicious_intent", "ignoring_structural_resource_scarcity_as_conflict_root"],
        difficulty="easy",
    )


def archetype_40_constructive_vs_destructive_conflict_in_teams(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Open Communication", seed=seed)

    question_text = (
        f"In Business Studies, conflict in teams can be constructive or destructive. "
        f"Which statement correctly differentiates between constructive and destructive team conflict?"
    )
    correct = (
        "Constructive conflict focuses on ideas and problem-solving to improve decisions; destructive conflict attacks individuals personal integrity and erodes trust."
    )
    distractors = [
        "Constructive conflict involves physical violence in the warehouse; destructive conflict involves polite discussion.",
        "Constructive conflict is illegal under South African labour law; destructive conflict is legally mandatory.",
        "There is no difference, as all conflict destroys business productivity with 100% certainty.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="40_constructive_vs_destructive_conflict_in_teams",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Constructive conflict (task conflict) challenges assumptions, prevents groupthink, and stimulates creative solutions. "
            "Destructive conflict (relationship conflict) degrades into personal hostility, resentment, defensiveness, and team paralysis."
        ),
        diagram_svg=svg,
        hints=[
            "Constructive focuses on the problem/idea (task).",
            "Destructive attacks the person (relationship).",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["believing_all_conflict_is_destructive", "failing_to_recognize_the_innovative_value_of_task_debate"],
        difficulty="easy",
    )


def archetype_41_conflict_resolution_process_collaborative_problem_solving(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Open Communication", seed=seed)

    question_text = (
        f"Two senior specialists in the {team_data['team']} disagree on technical implementation. "
        f"Which sequence represents a collaborative problem-solving approach to conflict resolution?"
    )
    correct = (
        "Acknowledge the conflict -> Define the underlying problem collaboratively -> Generate alternative solutions -> Agree on a win-win compromise -> Implement and monitor the solution."
    )
    distractors = [
        "Ignore the problem -> Insult each other's families -> Take the dispute to the High Court -> Retrench the entire department.",
        "Order both specialists to fight in a boxing ring -> Award victory to the winner -> Terminate the loser's pension.",
        "Delete the project computer files -> Pretend the project was never commissioned -> Disband the team in secret.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="41_conflict_resolution_process_collaborative_problem_solving",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Collaborative conflict resolution follows a structured path: (1) acknowledging the issue openly, (2) separating people from the problem, "
            "(3) brainstorming mutually beneficial options, (4) agreeing on an objective criteria-based solution (win-win), and (5) monitoring execution."
        ),
        diagram_svg=svg,
        hints=[
            "Collaborative problem solving aims for win-win, not win-lose.",
            "Notice the sequence: Acknowledge -> Define problem -> Generate alternatives -> Agree win-win -> Monitor.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["inverted_conflict_resolution_sequence", "settling_for_forced_win_lose_outcomes"],
        difficulty="medium",
    )


def archetype_42_mediation_and_third_party_dispute_resolution_in_teams(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_workplace_relationships_matrix_svg("Group", seed=seed)

    question_text = (
        f"When an internal conflict in the {team_data['team']} reaches a deadlock, {team_data['name']} brings in an impartial mediator. "
        f"What is the role of an internal or external mediator in team dispute resolution?"
    )
    correct = (
        "An objective, neutral third party who facilitates open communication, helps the disputing parties identify common ground, and guides them toward their own mutually agreed settlement."
    )
    distractors = [
        "A judge who issues immediate criminal prison sentences to both disputing employees without evidence.",
        "A hired debt collector who seizes the private property of both employees to sell at public auction.",
        "A partisan advocate who takes the side of the most senior employee regardless of facts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="42_mediation_and_third_party_dispute_resolution_in_teams",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A mediator does not impose a ruling. Instead, as an impartial facilitator, the mediator establishes a safe dialogue framework, "
            "defuses emotional heat, uncovers underlying interests, and empowers the conflicting parties to construct their own sustainable resolution."
        ),
        diagram_svg=svg,
        hints=[
            "A mediator is neutral; they do not dictate the answer or take sides.",
            "They facilitate dialogue so the parties reach their own agreement.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_mediation_with_authoritarian_arbitration", "assuming_mediators_take_sides"],
        difficulty="easy",
    )


def archetype_43_teambuilding_interventions_and_social_cohesion(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Mutual Trust & Safety", seed=seed)

    question_text = (
        f"{team_data['name']} organizes an off-site teambuilding retreat for the {team_data['team']}. "
        f"What is the primary business objective of structured teambuilding interventions?"
    )
    correct = (
        "Breaking down interpersonal barriers, strengthening trust, enhancing cross-cultural empathy, and fostering collaborative team spirit."
    )
    distractors = [
        "Subjecting employees to military-style interrogation and hazing to break their personal spirits.",
        "Permanently closing down commercial manufacturing operations and turning the factory into a recreation resort.",
        "Forcing workers to surrender their annual leave entitlements in exchange for attending the retreat.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="43_teambuilding_interventions_and_social_cohesion",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Teambuilding activities take employees out of routine operational hierarchies into neutral, collaborative problem-solving exercises. "
            "This breaks down interpersonal prejudices, fosters mutual empathy, uncovers hidden talents, and strengthens informal social cohesion."
        ),
        diagram_svg=svg,
        hints=[
            "Teambuilding builds social trust, empathy, and cohesion.",
            "It helps coworkers understand each other as human beings beyond job titles.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["dismissing_teambuilding_as_useless_recreation", "confusing_teambuilding_with_hazing_rituals"],
        difficulty="easy",
    )


def archetype_44_accountability_and_preventing_social_loafing(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Collaboration & Skills", seed=seed)

    question_text = (
        f"In a team of eight workers at {team_data['name']}, two individuals contribute very little effort, relying on others to finish the work ('social loafing'). "
        f"How can team leadership prevent social loafing?"
    )
    correct = (
        "Assigning clearly defined individual deliverables, establishing transparent peer accountability, and tracking individual contributions alongside team metrics."
    )
    distractors = [
        "Rewarding the slackers with double salaries while firing the hard-working employees.",
        "Abolishing all individual task assignments and making work entirely anonymous and untracked.",
        "Allowing the entire project to fail and blaming the South African Department of Labour.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="44_accountability_and_preventing_social_loafing",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Social loafing occurs when individual effort diminishes in a group because individual contributions feel invisible. "
            "Preventing it requires individual role clarity, visible tracking of individual milestones, smaller group sizes, and shared peer accountability."
        ),
        diagram_svg=svg,
        hints=[
            "Social loafing happens when individuals hide behind the team.",
            "Clear individual deliverables and transparent tracking keep everyone accountable.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["assuming_teamwork_automatically_guarantees_equal_effort", "failing_to_establish_individual_deliverable_metrics"],
        difficulty="medium",
    )


def archetype_45_cross_functional_team_dynamics_in_enterprise(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_workplace_relationships_matrix_svg("Group", seed=seed)

    question_text = (
        f"{team_data['name']} forms a cross-functional project team bringing together engineers, marketing specialists, and financial accountants. "
        f"What is a primary advantage of cross-functional team structures in modern enterprise?"
    )
    correct = (
        "It breaks down departmental silos, accelerates multidisciplinary problem-solving, and ensures all functional perspectives are integrated from inception."
    )
    distractors = [
        "It guarantees that engineers will take over the accounting books and eliminate double-entry bookkeeping.",
        "It eliminates all need for the enterprise to pay corporate salaries or operational utility costs.",
        "It causes permanent administrative chaos that forces the firm into immediate statutory liquidation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="45_cross_functional_team_dynamics_in_enterprise",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Cross-functional teams break down traditional departmental silos. By incorporating marketing, finance, engineering, and HR perspectives "
            "simultaneously, the enterprise avoids late-stage design flaws, aligns customer demand with production capability, and speeds time to market."
        ),
        diagram_svg=svg,
        hints=[
            "Cross-functional teams combine people from different departments (finance, engineering, marketing).",
            "This breaks down silos and integrates multiple perspectives from the start.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_cross_functional_teams_with_departmental_anarchy", "underestimating_silo_breaking_synergy"],
        difficulty="easy",
    )


def archetype_46_virtual_and_remote_team_performance_management(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Open Communication", seed=seed)

    question_text = (
        f"Members of the {team_data['team']} work remotely across three different provinces in South Africa. "
        f"Which management strategy sustains high performance in virtual or hybrid teams?"
    )
    correct = (
        "Establishing clear digital communication protocols, using collaborative project tracking software, holding regular video check-ins, and measuring output rather than physical desk hours."
    )
    distractors = [
        "Installing intrusive spyware on employees' personal bedroom webcams to monitor their blinking rates.",
        "Refusing to provide computers or internet data allowances to remote staff while demanding 24/7 responsiveness.",
        "Cancelling all team communication and firing any employee who works outside company headquarters.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="46_virtual_and_remote_team_performance_management",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Virtual team success relies on trust and outcome-based management: clear communication norms (response times, platforms), "
            "transparent project boards (e.g. Jira, Trello), structured virtual catchups, and evaluating team members by deliverables rather than physical seat time."
        ),
        diagram_svg=svg,
        hints=[
            "Remote teams need clear digital tools and focus on results (output).",
            "Transparent tracking, regular video catchups, and outcome-based metrics build success.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["equating_presence_at_a_desk_with_actual_productivity", "neglecting_structured_communication_in_remote_teams"],
        difficulty="easy",
    )


def archetype_47_celebrating_team_milestones_and_shared_recognition(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_tuckman_progression_flowchart_svg("5. Adjourning", seed=seed)

    question_text = (
        f"Upon reaching a major safety milestone of 100 days without an incident, {team_data['name']} holds a team recognition event. "
        f"Why is celebrating shared team milestones essential for long-term team performance?"
    )
    correct = (
        "It validates collective effort, reinforces shared team identity, boosts employee morale, and inspires continued commitment to business objectives."
    )
    distractors = [
        "It allows executive directors to secretly deduct R5,000 from the pension funds of all participating employees.",
        "It proves that safety regulations are unnecessary and should be abolished across the factory.",
        "It grants the team legal exemption from paying all South African corporate taxes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="47_celebrating_team_milestones_and_shared_recognition",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Recognition reinforces desired collaborative behaviors. Publicly celebrating team milestones validates individual contributions, "
            "strengthens psychological belonging, elevates pride in work, and renews energy for future operational challenges."
        ),
        diagram_svg=svg,
        hints=[
            "Recognition shows employees that their hard work is valued.",
            "Celebrating milestones builds morale, shared identity, and sustained commitment.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["viewing_team_celebrations_as_unproductive_waste_of_time", "giving_exclusive_credit_to_managers_while_ignoring_the_team"],
        difficulty="easy",
    )


def archetype_48_ethical_conduct_and_whistleblower_protection_in_teams(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Process Review & Ethics", seed=seed)

    question_text = (
        f"A team member discovers that hazardous chemical waste is being secretly dumped near a community river by {team_data['name']}. "
        f"What is the ethical duty of the employee, and what statutory protection applies in South Africa?"
    )
    correct = (
        "Report the unlawful dumping through designated confidential whistleblowing channels under the Protected Disclosures Act (PDA) 26 of 2000, which shields whistleblowers from occupational detriment."
    )
    distractors = [
        "Remain silent in exchange for a cash bribe from the factory shift foreman.",
        "Help the company dump twice as much chemical waste to accelerate production.",
        "Falsify environmental testing reports and destroy all water quality sample vials.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="48_ethical_conduct_and_whistleblower_protection_in_teams",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Team loyalty must never supersede legal and ethical integrity. South Africa's Protected Disclosures Act (PDA) protects employees "
            "who report corrupt or unlawful conduct in good faith from dismissal, demotion, harassment, or other occupational detriment."
        ),
        diagram_svg=svg,
        hints=[
            "Unlawful pollution violates the law and public safety.",
            "The Protected Disclosures Act (PDA) protects whistleblowers from employer retaliation.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_team_loyalty_with_covering_up_crimes", "assuming_whistleblowers_have_zero_legal_protection"],
        difficulty="medium",
    )


def archetype_49_evaluating_flawed_team_dynamics_case_scenario(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Mutual Trust & Safety", seed=seed)

    question_text = (
        f"In a troubled project unit, team members refuse to share information, senior members ridicule junior staff, "
        f"and deadlines are repeatedly missed due to mistrust. Which diagnosis correctly identifies the root failure?"
    )
    correct = (
        "A breakdown in interpersonal relationships characterized by lack of mutual respect, absence of psychological safety, and failure to establish clear ground rules."
    )
    distractors = [
        "Excessive corporate profitability that has overwhelmed the company's accounting calculators.",
        "An overabundance of mutual empathy and excessive collaborative harmony among team members.",
        "A legal mandate from the South African Department of Basic Education ordering the team to fail.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="49_evaluating_flawed_team_dynamics_case_scenario",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "When psychological safety, mutual respect, and ground rules are absent, team dynamics become toxic. "
            "Fear of ridicule causes information hoarding, defensive posturing, low morale, and operational paralysis. Remediation requires structured teambuilding and leadership reset."
        ),
        diagram_svg=svg,
        hints=[
            "Look at the symptoms: ridicule, withholding information, missed deadlines.",
            "This points to a failure of mutual respect, psychological safety, and clear ground rules.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["treating_toxic_behavior_as_inevitable_human_nature", "failing_to_diagnose_interpersonal_root_causes"],
        difficulty="medium",
    )


def archetype_50_master_team_performance_synthesis_capstone(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_tuckman_progression_flowchart_svg("4. Performing", seed=seed)

    question_text = (
        f"{team_data['leader']} presents a master framework on high-performing teams to executive management at {team_data['name']}. "
        f"Which comprehensive strategy best integrates Tuckman's stages, team criteria, and interpersonal dynamics for sustained business success?"
    )
    correct = (
        "Aligning clear SMART goals, cultivating mutual trust and psychological safety, navigating storming constructively into performing, valuing diversity and equity, and continuously reviewing team processes."
    )
    distractors = [
        "Enforcing authoritarian micromanagement, pitting workers against each other in ruthless competition, and punishing anyone who admits an error.",
        "Eliminating all team meetings, abolishing job descriptions, and letting employees work in total isolation without any supervision.",
        "Disbanding all teams permanently and replacing the entire human workforce with automated social media marketing bots.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="50_master_team_performance_synthesis_capstone",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Master team performance synthesizes structural discipline with human empathy: shared SMART goals, psychological safety, "
            "guiding teams through Tuckman's developmental stages into performing, honoring diversity and equity, and embedding continuous process retrospectives."
        ),
        diagram_svg=svg,
        hints=[
            "Consider the comprehensive model of high-performing teams.",
            "Look for the answer integrating SMART goals, mutual trust, navigating Tuckman's stages, valuing diversity, and continuous review.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["viewing_team_performance_as_isolated_luck", "sacrificing_interpersonal_dignity_for_short_term_targets"],
        difficulty="medium",
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_criteria_for_successful_teams_mutual_trust_and_psychological_safety": archetype_26_criteria_for_successful_teams_mutual_trust_and_psychological_safety,
    "27_criteria_for_successful_teams_mutual_respect_and_listening": archetype_27_criteria_for_successful_teams_mutual_respect_and_listening,
    "28_criteria_for_successful_teams_open_communication_and_feedback": archetype_28_criteria_for_successful_teams_open_communication_and_feedback,
    "29_criteria_for_successful_teams_collaboration_and_balanced_skills": archetype_29_criteria_for_successful_teams_collaboration_and_balanced_skills,
    "30_reviewing_team_processes_and_continuous_improvement": archetype_30_reviewing_team_processes_and_continuous_improvement,
    "31_tuckman_model_overview_five_stages_of_development": archetype_31_tuckman_model_overview_five_stages_of_development,
    "32_tuckman_stage_forming_orientation_and_ground_rules": archetype_32_tuckman_stage_forming_orientation_and_ground_rules,
    "33_tuckman_stage_storming_conflict_and_power_struggles": archetype_33_tuckman_stage_storming_conflict_and_power_struggles,
    "34_navigating_storming_conflict_resolution_strategies": archetype_34_navigating_storming_conflict_resolution_strategies,
    "35_tuckman_stage_norming_consensus_and_cohesion": archetype_35_tuckman_stage_norming_consensus_and_cohesion,
    "36_tuckman_stage_performing_autonomous_high_productivity": archetype_36_tuckman_stage_performing_autonomous_high_productivity,
    "37_tuckman_stage_adjourning_closure_and_reflection": archetype_37_tuckman_stage_adjourning_closure_and_reflection,
    "38_team_roles_belbin_complementary_contributions": archetype_38_team_roles_belbin_complementary_contributions,
    "39_causes_of_team_conflict_competing_resources_and_styles": archetype_39_causes_of_team_conflict_competing_resources_and_styles,
    "40_constructive_vs_destructive_conflict_in_teams": archetype_40_constructive_vs_destructive_conflict_in_teams,
    "41_conflict_resolution_process_collaborative_problem_solving": archetype_41_conflict_resolution_process_collaborative_problem_solving,
    "42_mediation_and_third_party_dispute_resolution_in_teams": archetype_42_mediation_and_third_party_dispute_resolution_in_teams,
    "43_teambuilding_interventions_and_social_cohesion": archetype_43_teambuilding_interventions_and_social_cohesion,
    "44_accountability_and_preventing_social_loafing": archetype_44_accountability_and_preventing_social_loafing,
    "45_cross_functional_team_dynamics_in_enterprise": archetype_45_cross_functional_team_dynamics_in_enterprise,
    "46_virtual_and_remote_team_performance_management": archetype_46_virtual_and_remote_team_performance_management,
    "47_celebrating_team_milestones_and_shared_recognition": archetype_47_celebrating_team_milestones_and_shared_recognition,
    "48_ethical_conduct_and_whistleblower_protection_in_teams": archetype_48_ethical_conduct_and_whistleblower_protection_in_teams,
    "49_evaluating_flawed_team_dynamics_case_scenario": archetype_49_evaluating_flawed_team_dynamics_case_scenario,
    "50_master_team_performance_synthesis_capstone": archetype_50_master_team_performance_synthesis_capstone,
}

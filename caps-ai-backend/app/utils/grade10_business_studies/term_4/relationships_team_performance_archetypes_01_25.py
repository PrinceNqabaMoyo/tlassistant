"""Grade 10 Business Studies Term 4 Topic 18: Relationships & Team Performance.
Archetypes 01 to 25.

Subskills:
01_meaning_and_importance_of_business_objectives
02_three_core_business_objectives_profit_productivity_service
03_smart_business_objectives_in_teamwork
04_definition_and_nature_of_teamwork
05_benefits_of_teamwork_synergy_and_shared_ownership
06_benefits_of_teamwork_learning_and_skill_enhancement
07_teamwork_and_calculated_risk_sharing
08_business_hierarchy_and_management_levels_in_teams
09_interpersonal_relationships_definition_and_workplace_role
10_peer_working_relationships_on_equal_footing
11_authority_relationships_manager_and_subordinate
12_group_and_team_relationships_dynamics
13_external_business_relationships_suppliers_and_clients
14_factors_influencing_relationships_prejudice
15_prejudice_types_racism_sexism_xenophobia_ageism
16_strategies_to_confront_and_reduce_workplace_prejudice
17_discrimination_negative_actions_and_unfair_treatment
18_diversity_in_the_workplace_multicultural_strengths
19_fostering_equal_opportunity_and_cross_cultural_inclusion
20_personal_beliefs_and_cultural_values_in_business
21_equity_fairness_and_impartiality_in_human_resources
22_creating_an_enabling_environment_for_teamwork
23_criteria_for_successful_teams_clear_agreed_goals
24_criteria_for_successful_teams_positive_attitudes
25_criteria_for_successful_teams_shared_values_and_integrity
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


def archetype_01_meaning_and_importance_of_business_objectives(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Clear Agreed Goals", seed=seed)

    question_text = (
        f"At {team_data['name']} in {team_data['location']}, the {team_data['team']} meets to review operational targets. "
        f"What is the primary meaning and strategic function of business objectives for a workplace team?"
    )
    correct = (
        "They articulate the specific end results the enterprise aims to achieve and provide a shared directional compass to guide collective team effort."
    )
    distractors = [
        "They serve as informal humorous slogans printed on party balloons for annual staff birthday parties.",
        "They legally transfer the business's permanent debt obligations to the personal names of junior team workers.",
        "They eliminate the need for the enterprise to ever generate profit, deliver services, or manufacture products.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="01_meaning_and_importance_of_business_objectives",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A business objective defines the specific, measurable targets an organization intends to achieve. It aligns team activities, "
            "guides executive decision-making, establishes benchmarks for performance evaluation, and gives purpose to daily operations."
        ),
        diagram_svg=svg,
        hints=[
            "Objectives give direction and define what the enterprise wants to achieve.",
            "They unify team efforts toward clear, measurable goals.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["trivializing_business_objectives_as_party_slogans", "confusing_objectives_with_personal_debt_contracts"],
        difficulty="easy",
    )


def archetype_02_three_core_business_objectives_profit_productivity_service(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Clear Agreed Goals", seed=seed)

    question_text = (
        f"The leadership at {team_data['name']} organizes organizational targets around three foundational pillars. "
        f"Which trio correctly identifies the three primary categories of business objectives in the South African curriculum?"
    )
    correct = (
        "Profit (financial return & sustainability), Productivity (operational efficiency & output), and Service (customer satisfaction & quality delivery)."
    )
    distractors = [
        "Prejudice (social division), Protectionism (foreign trade bans), and Procrastination (delaying projects).",
        "Personal wealth, Political influence, and Perpetual litigation against competing local firms.",
        "Price speculation, Public gossip, and Private luxury holiday travel for executive directors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="02_three_core_business_objectives_profit_productivity_service",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The curriculum identifies three essential business objectives: (1) Profit (generating surplus revenue over costs to reward risk and finance growth), "
            "(2) Productivity (maximizing output per unit of input efficiently), and (3) Service (delivering exceptional customer value and meeting community needs)."
        ),
        diagram_svg=svg,
        hints=[
            "Remember the 3 Ps of core business objectives: Profit, Productivity, and Service.",
            "Profit rewards risk; productivity measures efficiency; service satisfies customer needs.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["misidentifying_core_business_objectives", "omitting_service_and_productivity_from_business_goals"],
        difficulty="easy",
    )


def archetype_03_smart_business_objectives_in_teamwork(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Clear Agreed Goals", seed=seed)

    pct = rng.choice([15, 20, 25])
    months = rng.choice([3, 6, 12])
    question_text = (
        f"{team_data['leader']} leads the {team_data['team']} in setting a team target: "
        f"'Reduce customer dispatch defects by {pct}% over the next {months} months'. Why is this a SMART business objective?"
    )
    correct = (
        f"It is Specific (dispatch defects), Measurable ({pct}% reduction), Achievable, Relevant to service quality, and Time-bound ({months} months)."
    )
    distractors = [
        "It is totally unmeasurable and lacks any timeframe or specific functional area of operations.",
        "It guarantees that zero workers will ever make an error again in human history.",
        "It legally binds the South African government to subsidize the company's manufacturing plant.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="03_smart_business_objectives_in_teamwork",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "SMART objectives provide clarity and accountability: Specific (what is targeted), Measurable (quantified percentage), "
            "Attainable (realistic), Relevant (impacts service and profitability), and Time-bound (clear deadline), enabling teams to track performance."
        ),
        diagram_svg=svg,
        hints=[
            "SMART = Specific, Measurable, Achievable, Relevant, Time-bound.",
            "Notice the clear metric (percentage) and deadline (months).",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_vague_wishes_with_smart_objectives", "overlooking_time_and_measurement_criteria"],
        difficulty="easy",
    )


def archetype_04_definition_and_nature_of_teamwork(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Collaboration & Skills", seed=seed)

    question_text = (
        f"Management at {team_data['name']} evaluates team effectiveness. "
        f"Which statement best captures the formal definition and operational nature of teamwork?"
    )
    correct = (
        "Two or more individuals with complementary skills collaborating cooperatively and efficiently towards a common, agreed business objective."
    )
    distractors = [
        "A group of people sitting in the same room who deliberately refuse to communicate or share resources with one another.",
        "A collection of independent competitors attempting to sabotage each other's work to win personal monetary prizes.",
        "An automated assembly line machine that operates without any human workforce involvement.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="04_definition_and_nature_of_teamwork",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Teamwork occurs when two or more people unite their specialized talents, communicate openly, and coordinate efforts "
            "interdependently to accomplish shared organizational goals that exceed what any single member could achieve alone."
        ),
        diagram_svg=svg,
        hints=[
            "Teamwork is about people working together toward a common goal.",
            "Notice complementary skills, cooperation, and shared objectives.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_a_crowd_with_a_team", "assuming_teamwork_means_working_in_isolated_silos"],
        difficulty="easy",
    )


def archetype_05_benefits_of_teamwork_synergy_and_shared_ownership(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Collaboration & Skills", seed=seed)

    question_text = (
        f"The {team_data['team']} at {team_data['name']} achieves record results. "
        f"What is the business concept of 'synergy' in effective teamwork?"
    )
    correct = (
        "The combined collaborative output and problem-solving power of the team is significantly greater than the sum of their individual separate efforts (1 + 1 > 2)."
    )
    distractors = [
        "The complete elimination of all electricity and water costs across the factory premises.",
        "A mathematical formula proving that isolated individuals always outperform collaborative teams.",
        "The legal requirement that all team members must share a single bank account.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="05_benefits_of_teamwork_synergy_and_shared_ownership",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Synergy (the whole is greater than the sum of its parts) occurs when diverse team members stimulate one another's thinking, "
            "cross-pollinate ideas, and compensate for individual weaknesses, producing breakthrough results unattainable in isolation."
        ),
        diagram_svg=svg,
        hints=[
            "Synergy means working together produces greater results than working apart.",
            "Think: 1 + 1 > 2.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["assuming_individual_isolation_beats_collaboration", "misinterpreting_synergy_as_a_cost_elimination_scheme"],
        difficulty="easy",
    )


def archetype_06_benefits_of_teamwork_learning_and_skill_enhancement(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Collaboration & Skills", seed=seed)

    question_text = (
        f"In the {team_data['team']}, senior artisans mentor junior technicians during daily tasks. "
        f"How does teamwork promote continuous learning and skills development?"
    )
    correct = (
        "Members share tacit knowledge, observe different problem-solving techniques, learn from one another's strengths, and expand their overall skill repertoire."
    )
    distractors = [
        "Junior workers are prohibited from ever learning new techniques to ensure senior staff remain unchallenged.",
        "Teamwork guarantees that all employees will achieve doctorate degrees without any studying or effort.",
        "The enterprise is permanently exempt from paying skills development levies under the Skills Development Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="06_benefits_of_teamwork_learning_and_skill_enhancement",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Working in teams creates a natural learning environment: team members observe diverse technical and interpersonal approaches, "
            "receive real-time peer feedback, exchange best practices, and cross-train, improving organizational resilience."
        ),
        diagram_svg=svg,
        hints=[
            "Collaborating with peers allows knowledge transfer and peer learning.",
            "Team members learn from each other's strengths and techniques.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["believing_teamwork_stifles_individual_learning", "assuming_skills_transfer_only_occurs_in_formal_classrooms"],
        difficulty="easy",
    )


def archetype_07_teamwork_and_calculated_risk_sharing(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Collaboration & Skills", seed=seed)

    question_text = (
        f"{team_data['team']} is developing an innovative production workaround. "
        f"Why does high-performing teamwork encourage healthy, calculated risk-taking in business?"
    )
    correct = (
        "Members feel supported by the group, share collective responsibility, and know that constructive failures are treated as shared learning opportunities."
    )
    distractors = [
        "Team members can blame innocent external bystanders and escape all legal and moral accountability.",
        "Teams are legally permitted to commit reckless financial fraud under South African corporate law.",
        "The risk of complete bankruptcy is eliminated because banks never repossess assets from teams.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="07_teamwork_and_calculated_risk_sharing",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Psychological safety within a cohesive team reduces the paralyzing fear of failure. When risk and responsibility are shared, "
            "individuals are more willing to propose creative innovations and test bold ideas because they have the mutual backing of their peers."
        ),
        diagram_svg=svg,
        hints=[
            "When people feel supported by their team, they aren't terrified of taking calculated risks.",
            "Shared responsibility fosters innovation and learning from mistakes.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["assuming_team_risk_sharing_means_reckless_negligence", "failing_to_connect_psychological_safety_with_innovation"],
        difficulty="medium",
    )


def archetype_08_business_hierarchy_and_management_levels_in_teams(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_workplace_relationships_matrix_svg("Authority", seed=seed)

    question_text = (
        f"At {team_data['name']}, the {team_data['team']} interacts across top, middle, and lower management tiers. "
        f"How does clear organizational hierarchy support effective team performance?"
    )
    correct = (
        "It defines clear lines of authority, clarifies reporting responsibilities, streamlines decision-making, and ensures strategic alignment with enterprise goals."
    )
    distractors = [
        "It creates an oppressive caste system where lower workers are prohibited from speaking English in the workplace.",
        "It ensures that top managers do 100% of manual physical labour while junior workers make strategic decisions.",
        "It guarantees that every employee earns exactly R1 million per hour regardless of job performance.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="08_business_hierarchy_and_management_levels_in_teams",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A structured hierarchy specifies who is accountable to whom, delineates decision-making authority, prevents role conflict, "
            "and provides a clear communication chain to transmit strategic directives down and operational feedback up."
        ),
        diagram_svg=svg,
        hints=[
            "Hierarchy establishes clear reporting lines and authority.",
            "It gives structure and direction to team activities.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["viewing_all_organizational_hierarchy_as_authoritarian_abuse", "ignoring_coordination_benefits_of_reporting_lines"],
        difficulty="easy",
    )


def archetype_09_interpersonal_relationships_definition_and_workplace_role(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_workplace_relationships_matrix_svg("Peer", seed=seed)

    question_text = (
        f"Management studies at {team_data['name']} emphasize strong interpersonal working relationships. "
        f"What is the definition of interpersonal relationships in a business environment?"
    )
    correct = (
        "The social and professional connections, associations, and communication patterns between two or more employees working in the same organization."
    )
    distractors = [
        "A formal legal contract governing property inheritance between distant biological relatives.",
        "An automated computer algorithm that routes internet traffic between server hardware racks.",
        "A political treaty signed between two sovereign nations to regulate international airspace.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="09_interpersonal_relationships_definition_and_workplace_role",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Interpersonal relationships encompass how coworkers interact, communicate, trust, and collaborate daily. "
            "Healthy relationships create a positive workplace climate, reduce turnover, and boost overall organizational productivity."
        ),
        diagram_svg=svg,
        hints=[
            "Interpersonal refers to relationships between people at work.",
            "Think about social and professional interactions between coworkers.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_interpersonal_work_relationships_with_family_inheritance", "reducing_relationships_to_machine_algorithms"],
        difficulty="easy",
    )


def archetype_10_peer_working_relationships_on_equal_footing(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_workplace_relationships_matrix_svg("Peer", seed=seed)

    question_text = (
        f"Two machine operators in the {team_data['team']} collaborate on daily maintenance schedules. "
        f"Which characteristic defines peer working relationships in the workplace?"
    )
    correct = (
        "Relationships between colleagues on the same organizational level, operating as equals and grounded in mutual respect and shared tasks."
    )
    distractors = [
        "A relationship between the company CEO and an external bank auditor investigating tax evasion.",
        "A hierarchical relationship where one employee has the legal power to terminate the other's employment contract.",
        "A relationship between competing retail shop owners who refuse to greet each other in public.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="10_peer_working_relationships_on_equal_footing",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Peer relationships link employees occupying equivalent organizational rank. Because neither holds direct managerial authority over the other, "
            "collaboration relies on mutual respect, persuasive communication, empathy, and voluntary cooperation."
        ),
        diagram_svg=svg,
        hints=[
            "Peers are coworkers on the same level (equals).",
            "They share tasks and cooperate without one having authority over the other.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_peer_relationships_with_hierarchical_supervision", "overlooking_the_horizontal_nature_of_peer_ties"],
        difficulty="easy",
    )


def archetype_11_authority_relationships_manager_and_subordinate(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_workplace_relationships_matrix_svg("Authority", seed=seed)

    question_text = (
        f"{team_data['leader']} supervises five team technicians in the {team_data['team']}. "
        f"What is a defining feature of an authority relationship in an organization?"
    )
    correct = (
        "A vertical hierarchical relationship between a manager/supervisor and a subordinate, based on delegated responsibility, guidance, and mutual respect."
    )
    distractors = [
        "A horizontal relationship between two high school learners doing weekend retail cashier shifts.",
        "A commercial sales relationship where the subordinate sells office chairs to the supervisor for personal profit.",
        "An anonymous relationship where neither party ever discovers the name or title of the other person.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="11_authority_relationships_manager_and_subordinate",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Authority relationships link managers with subordinates along the chain of command. The supervisor delegates tasks, provides mentorship, "
            "and evaluates performance, while the subordinate fulfills duties conscientiously, both operating with professional dignity."
        ),
        diagram_svg=svg,
        hints=[
            "Authority relationships are vertical (supervisor to subordinate).",
            "They involve guidance, accountability, and mutual respect.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_authority_with_horizontal_peer_ties", "believing_authority_relationships_require_authoritarian_cruelty"],
        difficulty="easy",
    )


def archetype_12_group_and_team_relationships_dynamics(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_workplace_relationships_matrix_svg("Group", seed=seed)

    question_text = (
        f"In the {team_data['team']}, seven specialists must coordinate their work daily. "
        f"What distinguishes group or team relationships from simple pairwise peer relationships?"
    )
    correct = (
        "They involve complex multi-person group dynamics, collective norms, shared accountability, and interdependence among all members."
    )
    distractors = [
        "They involve only two people who speak in secret sign language to conceal operations from management.",
        "They require all participants to legally surrender their personal property to the team leader.",
        "They can only operate if all members are identical in age, gender, and family background.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="12_group_and_team_relationships_dynamics",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Group relationships involve collective social dynamics: establishing team identity, shared communication channels, "
            "informal social norms, mutual peer accountability, and collaborative synergy across multiple individuals working as an integrated unit."
        ),
        diagram_svg=svg,
        hints=[
            "Team relationships involve the whole group working together interdependently.",
            "Notice collective norms, multi-person dynamics, and shared accountability.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["limiting_team_relationships_to_isolated_pairs", "ignoring_group_social_norms_and_peer_dynamics"],
        difficulty="medium",
    )


def archetype_13_external_business_relationships_suppliers_and_clients(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_workplace_relationships_matrix_svg("External", seed=seed)

    question_text = (
        f"The {team_data['team']} at {team_data['name']} regularly interacts with wholesale raw material suppliers and corporate clients. "
        f"What is the primary objective of cultivating strong external working relationships?"
    )
    correct = (
        "Building reliable supply chains, fostering client loyalty, enhancing commercial goodwill, and securing favorable long-term business terms."
    )
    distractors = [
        "Stealing commercial secrets through illegal computer hacking and industrial corporate espionage.",
        "Intimidating external suppliers by threatening them with physical violence at their warehouse premises.",
        "Converting commercial clients into unpaid factory assembly workers without their knowledge.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="13_external_business_relationships_suppliers_and_clients",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "External relationships connect the firm to the market environment: suppliers, clients, financiers, and government regulators. "
            "Professional, ethical relationship management secures dependable inputs, customer retention, and an enduring corporate reputation."
        ),
        diagram_svg=svg,
        hints=[
            "External relationships involve outside stakeholders like suppliers and clients.",
            "Good relationships secure reliable supplies, customer loyalty, and goodwill.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_external_relations_with_industrial_espionage", "viewing_suppliers_and_clients_as_adversaries"],
        difficulty="easy",
    )


def archetype_14_factors_influencing_relationships_prejudice(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_workplace_relationships_matrix_svg("Peer", seed=seed)

    question_text = (
        f"A diversity workshop at {team_data['name']} examines factors that harm team cohesion. "
        f"How is 'prejudice' formally defined in the Business Studies curriculum?"
    )
    correct = (
        "A preconceived negative opinion or judgment directed toward an individual, not based on reason, fact, or actual experience, but solely on their social group."
    )
    distractors = [
        "A formal judicial ruling handed down by the Constitutional Court after a full legal trial.",
        "An objective statistical analysis of factory machinery throughput and electricity consumption.",
        "A statutory financial bonus paid to employees who complete 25 years of uninterrupted service.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="14_factors_influencing_relationships_prejudice",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Prejudice is an irrational preconceived attitude formed without evidence. In business teams, prejudice poisons relationships, "
            "generates unwarranted hostility, blinds coworkers to each other's genuine talents, and fractures collaboration."
        ),
        diagram_svg=svg,
        hints=[
            "Prejudice = pre-judging someone before knowing them.",
            "It is a preconceived negative attitude not based on facts or reason.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_prejudice_with_objective_evidence", "misidentifying_prejudice_as_a_court_ruling"],
        difficulty="easy",
    )


def archetype_15_prejudice_types_racism_sexism_xenophobia_ageism(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_workplace_relationships_matrix_svg("Peer", seed=seed)

    question_text = (
        f"A team leader refuses to allocate a complex software task to an older worker, claiming that 'people over 50 cannot understand computers'. "
        f"Which form of workplace prejudice is being demonstrated?"
    )
    correct = (
        "Ageism (stereotyping and bias based on a person's chronological age)."
    )
    distractors = [
        "Xenophobia (fear or hatred of foreign nationals).",
        "Sexism (prejudice or discrimination based on sex or gender).",
        "Classism (bias based on socioeconomic background).",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="15_prejudice_types_racism_sexism_xenophobia_ageism",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Ageism involves unfair stereotyping or prejudice against individuals based on their age (assuming older workers cannot learn tech, "
            "or that younger workers lack discipline). It robs the enterprise of experienced insight and violates fair labor standards."
        ),
        diagram_svg=svg,
        hints=[
            "The bias is based specifically on age ('people over 50').",
            "Age-based stereotyping is called ageism.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_ageism_with_xenophobia_or_sexism", "failing_to_recognize_ageist_stereotyping_in_the_workplace"],
        difficulty="easy",
    )


def archetype_16_strategies_to_confront_and_reduce_workplace_prejudice(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Process Review & Ethics", seed=seed)

    question_text = (
        f"Management at {team_data['name']} takes proactive steps to eradicate prejudice among team members. "
        f"Which three-step personal and organizational approach effectively dismantles workplace prejudice?"
    )
    correct = (
        "Acknowledge learned prejudicial biases -> Actively confront and challenge stereotypes -> Commit to sustained behavioral change and cross-cultural engagement."
    )
    distractors = [
        "Ignore all complaints -> Fire all employees who report bias -> Ban all conversations in the workplace.",
        "Segregate the workforce into separate ethnically divided rooms to prevent any interaction.",
        "Pretend prejudice does not exist in South Africa while punishing anyone who mentions diversity.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="16_strategies_to_confront_and_reduce_workplace_prejudice",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Overcoming prejudice requires honest self-reflection and systemic commitment: (1) acknowledging one's unexamined biases, "
            "(2) confronting stereotypes through education and cross-cultural contact, and (3) committing to inclusive teambuilding and fair human relation policies."
        ),
        diagram_svg=svg,
        hints=[
            "Change begins with acknowledging biases, confronting stereotypes, and committing to change.",
            "Look for the 3-step sequence: Acknowledge -> Confront -> Commit to change.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["believing_ignoring_prejudice_will_cure_it", "failing_to_engage_in_active_self_confrontation_of_biases"],
        difficulty="medium",
    )


def archetype_17_discrimination_negative_actions_and_unfair_treatment(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Process Review & Ethics", seed=seed)

    question_text = (
        f"In Business Studies, a clear distinction is drawn between prejudice and discrimination. "
        f"What is the fundamental difference between prejudice and discrimination?"
    )
    correct = (
        "Prejudice is an internal negative attitude or belief; discrimination is the outward unfair negative action or treatment resulting from that prejudice."
    )
    distractors = [
        "Prejudice is always legal and encouraged; discrimination is mandatory under South African labour law.",
        "Prejudice refers only to financial accounting mistakes; discrimination refers exclusively to factory safety gear.",
        "There is no distinction, as the two terms have identical meanings in business and law.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="17_discrimination_negative_actions_and_unfair_treatment",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Prejudice is the mental attitude (pre-judging someone based on social identity). Discrimination is the observable behavior "
            "(unfair treatment, denying promotion, pay disparity, harassment) that violates human rights and South African employment equity legislation."
        ),
        diagram_svg=svg,
        hints=[
            "Prejudice is the attitude/thought.",
            "Discrimination is the physical action/behavior.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["conflating_mental_attitude_with_behavioral_action", "failing_to_distinguish_prejudice_from_discrimination"],
        difficulty="easy",
    )


def archetype_18_diversity_in_the_workplace_multicultural_strengths(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Mutual Trust & Safety", seed=seed)

    question_text = (
        f"The {team_data['team']} comprises individuals of diverse cultural backgrounds, genders, languages, and life experiences. "
        f"How does workforce diversity strengthen team performance?"
    )
    correct = (
        "It broadens perspectives, stimulates creative problem solving, mirrors diverse customer demographics, and sparks innovative solutions."
    )
    distractors = [
        "It guarantees that all team members will hold identical political and religious viewpoints.",
        "It eliminates the need for any workplace rules, employment contracts, or job descriptions.",
        "It forces the enterprise to manufacture products exclusively for foreign international markets.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="18_diversity_in_the_workplace_multicultural_strengths",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Diversity is a competitive strength. Varied life experiences and cultural viewpoints challenge groupthink, enrich brainstorming, "
            "enhance understanding of South Africa's diverse consumer base, and lead to superior problem-solving outcomes."
        ),
        diagram_svg=svg,
        hints=[
            "Diverse teams bring different perspectives and ideas to the table.",
            "Think about creativity, avoiding groupthink, and understanding customers.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["viewing_diversity_as_an_inevitable_obstacle_rather_than_asset", "fearing_cultural_differences_in_teams"],
        difficulty="easy",
    )


def archetype_19_fostering_equal_opportunity_and_cross_cultural_inclusion(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Process Review & Ethics", seed=seed)

    question_text = (
        f"Human resources at {team_data['name']} implements policies supporting cross-cultural inclusion. "
        f"Which organizational action fosters genuine equal opportunity in teams?"
    )
    correct = (
        "Adhering to transparent merit-based appointments, conducting teambuilding across cultural boundaries, and enforcing zero tolerance for harassment."
    )
    distractors = [
        "Appointing exclusively family relatives and friends of the managing director to all senior roles.",
        "Forbidding employees from speaking indigenous African languages during lunch and tea breaks.",
        "Firing any employee who celebrates a religious holiday not observed by executive directors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="19_fostering_equal_opportunity_and_cross_cultural_inclusion",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Creating an inclusive culture requires deliberate policies: fair recruitment and promotion based on competence, cross-cultural sensitivity "
            "workshops, celebrating cultural holidays respectfully, and maintaining robust grievance procedures to stamp out discrimination."
        ),
        diagram_svg=svg,
        hints=[
            "Inclusion means fair opportunities and respect for all cultures.",
            "Transparent merit-based hiring, teambuilding, and anti-harassment policies create inclusion.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["nepotism_and_favoritism_in_appointments", "imposing_cultural_assimilation_in_the_workplace"],
        difficulty="easy",
    )


def archetype_20_personal_beliefs_and_cultural_values_in_business(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Mutual Trust & Safety", seed=seed)

    question_text = (
        f"Employees in the {team_data['team']} hold diverse personal, cultural, and religious beliefs. "
        f"How should an effective business team handle differing personal beliefs among colleagues?"
    )
    correct = (
        "Acknowledge and respect individual beliefs while maintaining shared commitment to corporate core values, professional conduct, and team goals."
    )
    distractors = [
        "Demand that all team members abandon their religious faiths upon entering the factory gates.",
        "Encourage daily hostile theological debates during working hours instead of completing business tasks.",
        "Refuse to work with colleagues whose cultural traditions differ from the shift supervisor's background.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="20_personal_beliefs_and_cultural_values_in_business",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Personal beliefs shape individual moral identity. Teams thrive when members respect one another's convictions without imposing them on others, "
            "while uniting around shared business values: honesty, quality, client service, and collaborative excellence."
        ),
        diagram_svg=svg,
        hints=[
            "Respecting personal beliefs while focusing on common business goals preserves harmony.",
            "Look for mutual respect and uniting behind corporate values.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["forcing_religious_conformity_at_work", "allowing_personal_belief_debates_to_disrupt_operations"],
        difficulty="easy",
    )


def archetype_21_equity_fairness_and_impartiality_in_human_resources(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Process Review & Ethics", seed=seed)

    question_text = (
        f"The employment equity committee at {team_data['name']} evaluates promotion practices. "
        f"What is the core principle of 'equity' in the workplace?"
    )
    correct = (
        "Ensuring fairness, impartiality, and dignity for every employee, eliminating unfair barriers, and providing equal access to opportunities and resources."
    )
    distractors = [
        "Paying all employees exactly R10 per month regardless of qualifications or responsibilities.",
        "Granting permanent immunity from disciplinary hearings to favored executive employees.",
        "Confiscating company assets and dividing them equally among passersby on the street.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="21_equity_fairness_and_impartiality_in_human_resources",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Equity means treating all workers fairly and impartially. Under South Africa's Employment Equity Act (EEA), businesses must dismantle "
            "unfair discrimination, promote equal opportunity, and ensure fair treatment in appointments, training, and working conditions."
        ),
        diagram_svg=svg,
        hints=[
            "Equity is fairness, impartiality, and equal opportunity.",
            "It removes unfair barriers so everyone has a fair chance to succeed.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["confusing_equity_with_uniform_poverty", "misunderstanding_statutory_employment_equity_mandates"],
        difficulty="easy",
    )


def archetype_22_creating_an_enabling_environment_for_teamwork(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Clear Agreed Goals", seed=seed)

    question_text = (
        f"Leadership at {team_data['name']} seeks to create an organizational culture that enables teams to perform at their best. "
        f"Which managerial practice directly fosters an enabling team environment?"
    )
    correct = (
        "Ensuring team members clearly understand business objectives, establishing clear ground rules, valuing diverse ideas, and rewarding collaborative success."
    )
    distractors = [
        "Pitting workers against each other in vicious public shouting contests to see who survives.",
        "Refusing to share any operational information with teams while threatening them with retrenchment.",
        "Cancelling all tea breaks and prohibiting employees from looking at each other during shifts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="22_creating_an_enabling_environment_for_teamwork",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "An enabling team environment requires structural and cultural support: clear goal alignment, well-defined ground rules, "
            "transparent resource sharing, valuing all member contributions, psychological safety, and celebrating collective achievements."
        ),
        diagram_svg=svg,
        hints=[
            "How does management help teams succeed?",
            "Clear goals, ground rules, valuing contributions, and celebrating collaborative success.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["believing_internal_cutthroat_competition_improves_teamwork", "neglecting_managerial_support_for_team_dynamics"],
        difficulty="easy",
    )


def archetype_23_criteria_for_successful_teams_clear_agreed_goals(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Clear Agreed Goals", seed=seed)

    question_text = (
        f"Why is having 'clear objectives and agreed goals' recognized as the foundational criterion "
        f"for successful collaborative team performance?"
    )
    correct = (
        "When members jointly agree on explicit goals, they understand their roles clearly, commit emotionally to outcomes, and focus collective energy on common success."
    )
    distractors = [
        "It guarantees that the team will never have to perform any daily operational tasks.",
        "It legally prevents any team member from ever leaving the company for the next 40 years.",
        "It eliminates the need for any corporate financial accounting or budgeting.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="23_criteria_for_successful_teams_clear_agreed_goals",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Agreed goals provide direction and commitment. If members do not understand or agree with the team's objectives, "
            "effort fractures into competing individual agendas. Shared buy-in produces alignment and sustained motivation."
        ),
        diagram_svg=svg,
        hints=[
            "When goals are clear and agreed upon, everyone pulls in the same direction.",
            "Shared buy-in builds commitment and focus.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["assuming_teams_can_succeed_with_vague_or_conflicting_goals", "imposing_goals_without_securing_member_buy_in"],
        difficulty="easy",
    )


def archetype_24_criteria_for_successful_teams_positive_attitudes(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Mutual Trust & Safety", seed=seed)

    question_text = (
        f"In assessing team dynamics in the {team_data['team']}, {team_data['leader']} emphasizes interpersonal attitudes. "
        f"How do positive interpersonal attitudes and behavior drive team success?"
    )
    correct = (
        "They foster an encouraging atmosphere of mutual motivation, boost job satisfaction and morale, and inspire team members to go the extra mile."
    )
    distractors = [
        "They permanently eliminate all factory machinery wear and tear.",
        "They force corporate clients to pay double the agreed contract price automatically.",
        "They replace the need for employees to possess any technical or trade skills.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="24_criteria_for_successful_teams_positive_attitudes",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Attitude is contagious. A positive, supportive team climate elevates team morale, reduces absenteeism, encourages perseverance "
            "during tough project phases, and creates an environment where members take pride in collective excellence."
        ),
        diagram_svg=svg,
        hints=[
            "A positive team climate inspires motivation and morale.",
            "Coworkers support each other rather than dragging each other down.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["dismissing_attitude_as_unimportant_compared_to_technical_skill", "underestimating_the_contagious_nature_of_workplace_morale"],
        difficulty="easy",
    )


def archetype_25_criteria_for_successful_teams_shared_values_and_integrity(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    team_data = rng.choice(ENTERPRISE_TEAMS_BANK)
    svg = build_team_effectiveness_radar_svg("Process Review & Ethics", seed=seed)

    question_text = (
        f"Members of the {team_data['team']} sign a team charter committing to shared values and ethical integrity. "
        f"How do shared values and mutual respect underpin high-performing teams?"
    )
    correct = (
        "They establish baseline ethical standards, ensure members respect each other's contributions, meet commitments reliably, and act with integrity."
    )
    distractors = [
        "They permit team members to falsify timesheets as long as everyone shares the extra cash equally.",
        "They guarantee that no competitor will ever enter the regional market environment.",
        "They replace the need for the business to pay municipal rates or corporate taxes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="25_criteria_for_successful_teams_shared_values_and_integrity",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Shared values (integrity, reliability, accountability, mutual respect) form the moral bedrock of collaborative teams. "
            "They create predictable expectations: members fulfill duties conscientiously, honor deadlines, and respect colleagues' dignity."
        ),
        diagram_svg=svg,
        hints=[
            "Shared values establish common ethical ground.",
            "Respecting contributions and acting with integrity ensures reliability.",
            "Distinguish Tuckman team stages, interpersonal conflict vs grievance procedures, and synergy principles to rule out distractors.",
        ],
        misconception_tags=["viewing_integrity_as_negotiable_in_team_settings", "confusing_team_loyalty_with_unethical_complicity"],
        difficulty="easy",
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_meaning_and_importance_of_business_objectives": archetype_01_meaning_and_importance_of_business_objectives,
    "02_three_core_business_objectives_profit_productivity_service": archetype_02_three_core_business_objectives_profit_productivity_service,
    "03_smart_business_objectives_in_teamwork": archetype_03_smart_business_objectives_in_teamwork,
    "04_definition_and_nature_of_teamwork": archetype_04_definition_and_nature_of_teamwork,
    "05_benefits_of_teamwork_synergy_and_shared_ownership": archetype_05_benefits_of_teamwork_synergy_and_shared_ownership,
    "06_benefits_of_teamwork_learning_and_skill_enhancement": archetype_06_benefits_of_teamwork_learning_and_skill_enhancement,
    "07_teamwork_and_calculated_risk_sharing": archetype_07_teamwork_and_calculated_risk_sharing,
    "08_business_hierarchy_and_management_levels_in_teams": archetype_08_business_hierarchy_and_management_levels_in_teams,
    "09_interpersonal_relationships_definition_and_workplace_role": archetype_09_interpersonal_relationships_definition_and_workplace_role,
    "10_peer_working_relationships_on_equal_footing": archetype_10_peer_working_relationships_on_equal_footing,
    "11_authority_relationships_manager_and_subordinate": archetype_11_authority_relationships_manager_and_subordinate,
    "12_group_and_team_relationships_dynamics": archetype_12_group_and_team_relationships_dynamics,
    "13_external_business_relationships_suppliers_and_clients": archetype_13_external_business_relationships_suppliers_and_clients,
    "14_factors_influencing_relationships_prejudice": archetype_14_factors_influencing_relationships_prejudice,
    "15_prejudice_types_racism_sexism_xenophobia_ageism": archetype_15_prejudice_types_racism_sexism_xenophobia_ageism,
    "16_strategies_to_confront_and_reduce_workplace_prejudice": archetype_16_strategies_to_confront_and_reduce_workplace_prejudice,
    "17_discrimination_negative_actions_and_unfair_treatment": archetype_17_discrimination_negative_actions_and_unfair_treatment,
    "18_diversity_in_the_workplace_multicultural_strengths": archetype_18_diversity_in_the_workplace_multicultural_strengths,
    "19_fostering_equal_opportunity_and_cross_cultural_inclusion": archetype_19_fostering_equal_opportunity_and_cross_cultural_inclusion,
    "20_personal_beliefs_and_cultural_values_in_business": archetype_20_personal_beliefs_and_cultural_values_in_business,
    "21_equity_fairness_and_impartiality_in_human_resources": archetype_21_equity_fairness_and_impartiality_in_human_resources,
    "22_creating_an_enabling_environment_for_teamwork": archetype_22_creating_an_enabling_environment_for_teamwork,
    "23_criteria_for_successful_teams_clear_agreed_goals": archetype_23_criteria_for_successful_teams_clear_agreed_goals,
    "24_criteria_for_successful_teams_positive_attitudes": archetype_24_criteria_for_successful_teams_positive_attitudes,
    "25_criteria_for_successful_teams_shared_values_and_integrity": archetype_25_criteria_for_successful_teams_shared_values_and_integrity,
}

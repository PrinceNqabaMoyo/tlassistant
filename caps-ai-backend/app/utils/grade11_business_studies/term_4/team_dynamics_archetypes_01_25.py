"""Grade 11 Business Studies - Term 4 - Topic 17: Team dynamics & conflict management.
Archetypes 01–25: Teamwork importance, Tuckman's 5 stages, Belbin roles, Jungian theory, MTR-I, Margerison-McCann, consensus, and conflict causes.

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
    build_thomas_kilmann_conflict_grid_svg,
    build_tuckmans_stages_ladder_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 01–25
# ---------------------------------------------------------------------------

def build_01_importance_of_teamwork_in_business(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]
    team_name = sc["team_name"]

    prompt = (
        f"{company} structured its operations around the {team_name}. "
        "Which statement BEST explains the strategic importance and operational benefits of teamwork in modern commercial enterprises?"
    )
    correct = "It fosters synergy, pools diverse skills and perspectives, empowers employees, improves productivity and job satisfaction, and achieves goals that individuals cannot attain alone."
    distractors = [
        "It eliminates the necessity for executive directors to pay wages or comply with South African taxation laws.",
        "It enables individual employees to avoid personal accountability by blaming colleagues for all operational mistakes.",
        "It guarantees that all team members will never disagree or experience differences in professional opinion.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="01_importance_of_teamwork_in_business",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Teamwork creates synergy (the whole is greater than the sum of its parts), encourages creative problem-solving, "
            "boosts employee morale, builds shared commitment, and enables complex business goals to be achieved efficiently."
        ),
        hints=[
            "Focus on synergy, diverse talent combination, and mutual empowerment.",
            "Teamwork enhances organizational effectiveness rather than avoiding accountability.",
            "It unites individuals around common enterprise objectives.",
        ],
        misconception_tags=["treats_teamwork_as_evasion_of_accountability", "underestimates_collaborative_synergy"],
        svg_diagram=svg,
    )


def build_02_tuckman_stage_1_forming_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    team_name = sc["team_name"]
    company = sc["company"]

    prompt = (
        f"The {team_name} at {company} has just held its first project kickoff meeting. "
        "Which set of behavioral characteristics indicates that the group is in Tuckman's 'Forming' stage of development?"
    )
    correct = "Members display polite behavior, show anxiety about their roles, look to the leader for direction, and focus on getting acquainted with boundaries."
    distractors = [
        "Members confront each other aggressively, challenge the leader's authority, and split into hostile rival factions.",
        "The team functions with complete autonomy, solving high-level strategic crises with zero managerial oversight.",
        "The project is officially closed, and members are saying goodbye while filing final archival reports.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="02_tuckman_stage_1_forming_characteristics",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "In Tuckman's Forming stage, members are newly brought together. Behavior is polite, tentative, and cautious as individuals "
            "explore the team's purpose, seek guidance from the leader, and clarify personal roles and ground rules."
        ),
        hints=[
            "Forming is the initial orientation stage where members first meet.",
            "Expect polite ambiguity, cautious communication, and heavy reliance on the leader.",
            "Fierce conflict belongs to Storming, while autonomous work belongs to Performing.",
        ],
        misconception_tags=["confuses_forming_with_storming", "expects_peak_autonomy_in_initial_meetings"],
        svg_diagram=svg,
    )


def build_03_tuckman_stage_2_storming_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    team_name = sc["team_name"]
    conflict_context = sc["conflict_context"]

    prompt = (
        f"Three weeks into the assignment, members of {team_name} experience {conflict_context}. "
        "Why is this friction characteristic of Tuckman's 'Storming' stage of team development?"
    )
    correct = "Members begin confronting differing ideas, testing boundaries, competing for influence and status, and challenging leadership decisions."
    distractors = [
        "Members have reached complete harmony and finalized all operational workflows without disagreement.",
        "The team is celebrating the successful completion of the assignment and holding a celebratory lunch.",
        "Members refuse to speak to one another because the enterprise was placed under formal business rescue.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="03_tuckman_stage_2_storming_characteristics",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Storming stage is characterized by conflict, resistance to established constraints, competition for leadership roles, "
            "and passionate debate over project priorities as members voice authentic opinions."
        ),
        hints=[
            "Storming is marked by interpersonal friction, competing perspectives, and power struggles.",
            "It is a natural and necessary phase before true consensus and cohesion emerge.",
            "Do not confuse storming conflict with permanent corporate liquidation.",
        ],
        misconception_tags=["views_storming_as_unmitigated_failure", "confuses_storming_with_norming"],
        svg_diagram=svg,
    )


def build_04_tuckman_stage_3_norming_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    team_name = sc["team_name"]
    company = sc["company"]

    prompt = (
        f"Following facilitated mediation at {company}, members of {team_name} reconcile their differences. "
        "Which behavioral indicators show that the team has successfully transitioned into Tuckman's 'Norming' stage?"
    )
    correct = "Agreement on team ground rules, clear acceptance of individual roles, mutual respect, collaborative problem-solving, and a sense of shared team identity."
    distractors = [
        "Escalating physical altercations between project managers and trade union shop stewards.",
        "Total disbandment of the project committee due to insurmountable ideological paralysis.",
        "Tentative silence where members refuse to express any opinions for fear of offending strangers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="04_tuckman_stage_3_norming_characteristics",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "In the Norming stage, interpersonal conflicts are resolved. The group establishes cohesion, agrees on norms and standards of work, "
            "accepts assigned roles, and builds trust and mutual support."
        ),
        hints=[
            "Norming represents reconciliation, consensus, and rule-setting.",
            "Conflict subsides and cooperation takes over.",
            "Roles and responsibilities are understood and accepted by all.",
        ],
        misconception_tags=["confuses_norming_with_forming", "overlooks_reconciliation_in_norming"],
        svg_diagram=svg,
    )


def build_05_tuckman_stage_4_performing_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    team_name = sc["team_name"]
    company = sc["company"]

    prompt = (
        f"The {team_name} at {company} has become highly effective. "
        "Which features distinguish Tuckman's 'Performing' stage as the pinnacle of team development?"
    )
    correct = "High productivity, autonomous problem-solving without constant managerial intervention, deep role flexibility, and synergy directed entirely at achieving strategic goals."
    distractors = [
        "Continuous factional infighting over who gets to sit in the largest office chair.",
        "Polite introductions where members exchange business cards and discuss personal backgrounds.",
        "Handing over all unfinished project deliverables to an outside insolvency auctioneer.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="05_tuckman_stage_4_performing_characteristics",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "In the Performing stage, the team operates at peak competence and synergy. Structure and processes support execution, "
            "members solve problems autonomously, and leaders delegate authority with confidence."
        ),
        hints=[
            "Performing represents peak team effectiveness and autonomous delivery.",
            "Energy is directed toward high achievement and seamless collaboration.",
            "The leader delegates rather than micromanaging.",
        ],
        misconception_tags=["assumes_performing_requires_heavy_micromanagement", "confuses_performing_with_forming"],
        svg_diagram=svg,
    )


def build_06_tuckman_stage_5_adjourning_mourning_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    team_name = sc["team_name"]
    company = sc["company"]

    prompt = (
        f"Having achieved all deliverables, the {team_name} at {company} reaches the 'Adjourning' (Mourning) stage. "
        "What takes place during this final stage of team development?"
    )
    correct = "Completing remaining documentation, celebrating achievements, recognizing individual contributions, and disbanding the group while members transition to new roles."
    distractors = [
        "Filing criminal fraud charges against all team members for concluding the project on schedule.",
        "Commencing the first round of brainstorming to decide the core objectives of the project.",
        "Refusing to release finished products to clients until the team is granted lifetime employment.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="06_tuckman_stage_5_adjourning_mourning_characteristics",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Adjourning/Mourning stage marks the conclusion of the project. Tasks are finalized, success is recognized, "
            "and the team is formally disbanded, which can involve feelings of loss (mourning) as close working relationships end."
        ),
        hints=[
            "Adjourning is the wrap-up and disbandment phase of a project team.",
            "It involves task closure, documentation, celebration, and transition.",
            "Members may experience mixed emotions as the successful team separates.",
        ],
        misconception_tags=["overlooks_emotional_transition_in_adjourning", "confuses_adjourning_with_project_failure"],
        svg_diagram=svg,
    )


def build_07_scenario_identification_tuckman_stages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    team_name = sc["team_name"]
    leader = sc["leader"]

    prompt = (
        f"{leader} notes that team members in {team_name} are openly arguing about who should lead weekly scrums, "
        "frequently challenging each other's technical proposals, and forming rival cliques. In which stage is this team?"
    )
    correct = "Storming stage, because members are actively confronting each other's ideas and competing for power and authority."
    distractors = [
        "Performing stage, because peak productivity always manifests through aggressive personal conflicts.",
        "Forming stage, because polite strangers never voice personal opinions during team meetings.",
        "Adjourning stage, because the project has reached formal legal closure.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="07_scenario_identification_tuckman_stages",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Open competition for leadership, ideological arguments, and factional friction are textbook hallmarks of Tuckman's Storming stage. "
            "A skilled leader guides the group through this phase toward agreed norms and mutual respect."
        ),
        hints=[
            "Friction, power struggles, and challenging ideas identify the Storming stage.",
            "Forming is cautious and polite; Norming has resolved these clashes.",
            "Performing is highly productive and cohesive.",
        ],
        misconception_tags=["misidentifies_storming_as_performing", "fails_to_spot_classic_storming_friction"],
        svg_diagram=svg,
    )


def build_08_reasons_why_businesses_use_team_dynamic_theories(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Why does management at {company} utilize team dynamic theories when establishing project teams?"
    )
    correct = "To understand personality types, allocate tasks aligned with individual strengths, build balanced teams, maximize performance, and proactively minimize friction."
    distractors = [
        "To legally replace all human workers with automated factory robots within twenty-four hours.",
        "To ensure that all employees possess identical, clones of one single personality profile.",
        "To enable the company to avoid complying with the Basic Conditions of Employment Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="08_reasons_why_businesses_use_team_dynamic_theories",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Businesses use team dynamic theories (Belbin, Jung, MTR-I, Margerison-McCann) to select complementary personality types, "
            "assign roles matching natural strengths, balance team capabilities, and reduce destructive conflict."
        ),
        hints=[
            "Theories help understand behavioural preferences and psychological diversity.",
            "Matching roles to individual natural strengths boosts productivity.",
            "A balanced team prevents blind spots and personality clashes.",
        ],
        misconception_tags=["assumes_teams_should_be_homogeneous", "underestimates_role_balancing_value"],
        svg_diagram=svg,
    )


def build_09_belbin_role_theory_overview_and_three_categories(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Management at {company} studies Meredith Belbin's Team Role Theory. "
        "Which statement correctly summarizes Belbin's framework of nine team roles across three overarching categories?"
    )
    correct = "Belbin identifies nine roles grouped into Action-oriented roles, Cerebral/Thinking-oriented roles, and People/Relationship-oriented roles to form a balanced team."
    distractors = [
        "Belbin identifies three roles: Directors, Shareholders, and Casual Labourers who never interact with each other.",
        "Belbin asserts that every successful team must consist exclusively of introverted financial accountants.",
        "Belbin proves that team performance depends solely on the physical height and sporting agility of team members.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="09_belbin_role_theory_overview_and_three_categories",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Belbin's nine team roles are organized into three primary categories: Action-oriented (Implementer, Shaper, Completer-Finisher), "
            "Cerebral/Thinking (Plant, Monitor-Evaluator, Specialist), and People-oriented (Coordinator, Team Worker, Resource Investigator)."
        ),
        hints=[
            "Remember the three Belbin categories: Action, Cerebral (Thinking), and People.",
            "There are 9 distinct roles in total (3 per category).",
            "A balanced team requires representation across all three dimensions.",
        ],
        misconception_tags=["confuses_belbin_roles_with_formal_job_titles", "omits_cerebral_or_people_categories"],
        svg_diagram=svg,
    )


def build_10_belbin_action_roles_implementer_shaper_completer_finisher(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"In Belbin's model, which behavioral descriptions correctly match the three Action-oriented roles at {company}?"
    )
    correct = "Implementer (disciplined, reliable, turns ideas into practical action), Shaper (dynamic, challenges team to improve), Completer-Finisher (meticulous, error-spotting, deadline-driven)."
    distractors = [
        "Implementer (daydreams creative ideas), Shaper (sleeps during scrums), Completer-Finisher (cancels meetings arbitrarily).",
        "Implementer (manages trade union strikes), Shaper (audits general ledgers), Completer-Finisher (designs company marketing logos).",
        "All three roles are restricted to external legal advocates who visit the factory once per year.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="10_belbin_action_roles_implementer_shaper_completer_finisher",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Action roles focus on getting things done: Implementers organize practical execution, Shapers provide drive and challenge "
            "the team under pressure, and Completer-Finishers ensure flawless accuracy and deadline adherence."
        ),
        hints=[
            "Action roles: Implementer (practical organizer), Shaper (driven challenger), Completer-Finisher (detail/deadline focus).",
            "These roles turn concepts and plans into completed realities.",
            "Do not confuse with Cerebral (Plant/Monitor) or People roles.",
        ],
        misconception_tags=["confuses_shaper_with_creative_plant", "misunderstands_action_orientations"],
        svg_diagram=svg,
    )


def build_11_belbin_cerebral_roles_plant_monitor_evaluator_specialist(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"When evaluating technical problem-solving at {company}, which descriptions correctly characterize Belbin's three Cerebral-oriented roles?"
    )
    correct = "Plant (creative innovator, unorthodox problem-solver), Monitor-Evaluator (sober, analytical, strategic evaluator), Specialist (dedicated expert providing scarce technical knowledge)."
    distractors = [
        "Plant (waters office decorative shrubs), Monitor-Evaluator (repairs computer monitors), Specialist (distributes employee payslips).",
        "Plant (argues with clients), Monitor-Evaluator (drives delivery trucks), Specialist (locks warehouse doors at night).",
        "All three roles focus exclusively on organizing social events and birthday parties for the department.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="11_belbin_cerebral_roles_plant_monitor_evaluator_specialist",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Belbin's Cerebral roles focus on intellectual rigor: Plants generate original ideas and solutions, Monitor-Evaluators provide "
            "objective, logical critique and strategic judgment, and Specialists contribute deep subject-matter expertise."
        ),
        hints=[
            "Cerebral roles involve thinking, analyzing, and innovating.",
            "Plant = Creative ideas; Monitor-Evaluator = Analytical critique; Specialist = In-depth technical knowledge.",
            "They supply intellectual horsepower to the team.",
        ],
        misconception_tags=["takes_plant_literally_as_gardening", "confuses_monitor_evaluator_with_hardware_technician"],
        svg_diagram=svg,
    )


def build_12_belbin_people_roles_coordinator_team_worker_resource_investigator(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"How do Belbin's three People-oriented roles foster interpersonal effectiveness within {company}?"
    )
    correct = "Coordinator (mature leader who clarifies goals and delegates), Team Worker (diplomatic, perceptive, fosters harmony), Resource Investigator (extroverted, networks, explores outside opportunities)."
    distractors = [
        "Coordinator (imposes tyrannical discipline), Team Worker (incites strikes), Resource Investigator (steals factory materials).",
        "All three roles refuse to interact with human colleagues and work exclusively in soundproof isolation booths.",
        "They are responsible for conducting surprise financial audits and reporting staff members to SARS.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="12_belbin_people_roles_coordinator_team_worker_resource_investigator",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "People roles build relationships and maintain cohesion: Coordinators guide discussion and delegate effectively, "
            "Team Workers diffuse tension and support colleagues, and Resource Investigators establish external networks and bring in ideas."
        ),
        hints=[
            "People roles: Coordinator (facilitates and delegates), Team Worker (builds harmony), Resource Investigator (networks).",
            "They focus on interpersonal dynamics, communication, and external connections.",
            "They prevent team isolation and internal friction.",
        ],
        misconception_tags=["confuses_resource_investigator_with_detective", "misunderstands_coordinator_facilitation"],
        svg_diagram=svg,
    )


def build_13_scenario_identification_belbin_roles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    team_name = sc["team_name"]

    prompt = (
        f"In {team_name}, an engineer named Sipho is brilliant at generating radically new engineering concepts, but often struggles with practical implementation. "
        "Meanwhile, Nomvula meticulously checks every calculation for errors and ensures deadlines are met. Which Belbin roles do Sipho and Nomvula display?"
    )
    correct = "Sipho displays the 'Plant' role (creative innovator), while Nomvula displays the 'Completer-Finisher' role (meticulous detail and deadline driver)."
    distractors = [
        "Sipho displays the 'Implementer' role, while Nomvula displays the 'Resource Investigator' role.",
        "Sipho displays the 'Shaper' role, while Nomvula displays the 'Coordinator' role.",
        "Sipho displays the 'Team Worker' role, while Nomvula displays the 'Specialist' role.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="13_scenario_identification_belbin_roles",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Generating innovative, unorthodox ideas is the hallmark of Belbin's Plant. Painstakingly checking work for errors, "
            "polishing details, and enforcing strict deadlines characterizes the Completer-Finisher."
        ),
        hints=[
            "Plant generates imaginative solutions but may overlook practical details.",
            "Completer-Finisher focuses on error-free precision, perfectionism, and deadlines.",
            "Together they balance innovation with operational execution.",
        ],
        misconception_tags=["confuses_plant_with_implementer", "inverts_belbin_role_definitions"],
        svg_diagram=svg,
    )


def build_14_jungian_theory_extrovert_vs_introvert_in_teams(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Applying Carl Jung's psychological personality framework at {company}, how do extroverts and introverts differ in team interactions?"
    )
    correct = "Extroverts draw energy from interacting with people and outer events (outgoing, verbally active), whereas introverts draw energy inward through reflection and quiet focus (prefer deeper 1-on-1 dialogue)."
    distractors = [
        "Extroverts are completely incapable of working in business, while introverts must never be allowed into team meetings.",
        "Extroverts are legally obligated to work double shifts, while introverts receive half salary under South African law.",
        "Extroverts and introverts have identical cognitive patterns and behave in exactly the same way in all environments.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="14_jungian_theory_extrovert_vs_introvert_in_teams",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Jungian theory distinguishes between outward and inward energy focus: extroverts thrive on social interaction, verbal brainstorming, "
            "and external activity, while introverts excel at deep contemplation, focused individual analysis, and thoughtful reflection."
        ),
        hints=[
            "Extroversion focuses on the external world of people and dynamic interaction.",
            "Introversion focuses on the internal world of ideas, thoughts, and quiet focus.",
            "Both personality preferences add complementary value to a well-structured team.",
        ],
        misconception_tags=["views_introversion_as_inferior_competence", "assumes_extroverts_are_always_better_leaders"],
        svg_diagram=svg,
    )


def build_15_jungian_four_functional_types_thinking_feeling_sensing_intuition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Under Jungian theory, four psychological functions guide how team members gather information and make decisions at {company}. "
        "Which pair of cognitive opposites is correctly matched to their functional definitions?"
    )
    correct = "Thinking (logic, objective cause-and-effect analysis) vs Feeling (values, empathy, harmony); and Sensing (concrete facts, present reality) vs Intuition (patterns, big-picture possibilities)."
    distractors = [
        "Thinking (guessing randomly) vs Feeling (physical touch); and Sensing (smelling food) vs Intuition (superstitious omens).",
        "Thinking (shouting loudly) vs Feeling (writing emails); and Sensing (reading books) vs Intuition (sleeping during day).",
        "All four functions are identical and cannot be differentiated in workplace environments.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="15_jungian_four_functional_types_thinking_feeling_sensing_intuition",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Jung's model presents two perceptual functions (Sensing: concrete data via five senses vs Intuition: big picture, possibilities) "
            "and two judgment functions (Thinking: logical, impersonal cause-and-effect vs Feeling: human values, empathy, and social harmony)."
        ),
        hints=[
            "Perception pair: Sensing (facts, details) vs Intuition (patterns, future vision).",
            "Judgment pair: Thinking (logic, objectivity) vs Feeling (values, interpersonal harmony).",
            "Teams balance logical analysis with human empathy and present facts with future vision.",
        ],
        misconception_tags=["takes_sensing_as_crude_physical_senses", "confuses_thinking_with_unemotional_cruelty"],
        svg_diagram=svg,
    )


def build_16_mtri_management_team_role_indicator_approach(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Why does {company} implement the Management Team Role Indicator (MTR-I) approach developed by Myers?"
    )
    correct = "To analyze the situational roles team members actually perform on a day-to-day basis, recognizing that roles can adapt dynamically to changing project pressures."
    distractors = [
        "To terminate employee contracts automatically if a worker does not memorize Myers' textbook.",
        "To force all engineers to become financial accountants without providing any university training.",
        "To replace the South African legal court system with informal committee voting.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="16_mtri_management_team_role_indicator_approach",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The MTR-I approach assesses the actual behavioral roles team members adopt in response to current workplace demands, "
            "helping teams understand how pressure alters team dynamics and identify role imbalances."
        ),
        hints=[
            "MTR-I measures what team members actually do in response to current work challenges.",
            "It recognizes that situational pressure can shift the roles people adopt.",
            "It builds on Jungian personality concepts.",
        ],
        misconception_tags=["treats_mtri_as_rigid_unalterable_label", "confuses_mtri_with_disciplinary_code"],
        svg_diagram=svg,
    )


def build_17_mtri_eight_roles_analysis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"In the MTR-I framework used at {company}, which matching correctly pairs specific roles with their core behavioral contributions?"
    )
    correct = "Coach (creates harmony, builds positive atmosphere), Conductor (organizes, plans, structures work), Sculptor (action-oriented, gets things done quickly), Scientist (analyzes data to explain how and why)."
    distractors = [
        "Coach (physically trains employees in soccer), Conductor (checks train tickets), Sculptor (carves stone statues), Scientist (mixes dangerous explosives).",
        "Coach (issues warning letters), Conductor (drives buses), Sculptor (sleeps during scrums), Scientist (forgets data).",
        "All eight MTR-I roles describe exactly the same mechanical maintenance procedure.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="17_mtri_eight_roles_analysis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The MTR-I model identifies 8 behavioral roles: Coach (harmony/welfare), Conductor (planning/structuring), "
            "Crusader (values/importance), Curator (clarifying data), Explorer (uncovering opportunities), Innovator (creativity), "
            "Scientist (logical analysis), and Sculptor (urgent action/execution)."
        ),
        hints=[
            "Coach builds morale and harmony; Conductor organizes and structures.",
            "Sculptor drives fast execution; Scientist provides logical analysis.",
            "Remember that these are metaphoric business roles, not literal sports or artistic jobs.",
        ],
        misconception_tags=["takes_mtri_role_titles_literally", "confuses_conductor_with_railway_operator"],
        svg_diagram=svg,
    )


def build_18_margerison_mccann_team_management_profiles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Doctors Margerison and McCann researched why some teams succeed while others fail. "
        "What is the foundational premise of the Margerison-McCann Team Management System?"
    )
    correct = "People perform significantly better at tasks they genuinely enjoy doing; high-performing teams balance complementary work preferences across the entire team."
    distractors = [
        "Teams succeed only when workers are forced to perform tasks they thoroughly despise every day.",
        "Team performance is determined purely by the monetary value of equipment owned by the enterprise.",
        "Teams fail because employees have diverse skills; therefore, all team members should perform identical tasks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="18_margerison_mccann_team_management_profiles",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Margerison-McCann established that individuals excel when their responsibilities match their preferred work styles. "
            "A balanced team aligns preferred roles (advising, innovating, promoting, organizing, producing, inspecting) to ensure all critical functions are covered."
        ),
        hints=[
            "People do better at what they enjoy and prefer.",
            "A balanced team aligns individual role preferences with needed tasks.",
            "Diversity of preferences creates a complete, high-performing team.",
        ],
        misconception_tags=["believes_forcing_disliked_tasks_boosts_quality", "overlooks_preference_matching_value"],
        svg_diagram=svg,
    )


def build_19_margerison_mccann_nine_role_preferences(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Within the Margerison-McCann profile at {company}, which definition accurately describes the 'Linker' and 'Thruster-Organiser' roles?"
    )
    correct = "The Linker coordinates, integrates, and connects the work of all team members; while the Thruster-Organiser drives results, makes quick decisions, and pushes projects forward."
    distractors = [
        "The Linker breaks all internet connections to reduce distraction; while the Thruster-Organiser files bankruptcy papers.",
        "The Linker argues with suppliers; while the Thruster-Organiser sleeps through morning executive meetings.",
        "Both roles describe junior apprentices who are not allowed to speak during team reviews.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="19_margerison_mccann_nine_role_preferences",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "In Margerison-McCann's wheel: the Linker is the central integrator who coordinates communication across all functions, "
            "and the Thruster-Organiser provides dynamic thrust, pushing forward to get practical, results-driven outcomes."
        ),
        hints=[
            "The Linker connects and coordinates people and tasks together.",
            "The Thruster-Organiser pushes hard for tangible results and rapid decisions.",
            "They are vital roles in Margerison-McCann's Team Management Wheel.",
        ],
        misconception_tags=["confuses_linker_with_it_network_cable", "misunderstands_thruster_drive"],
        svg_diagram=svg,
    )


def build_20_group_consensus_concept_and_steps(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"When faced with a critical strategic choice, the executive team at {company} uses the group consensus method. "
        "Which sequence correctly outlines the three core steps in the group consensus decision-making process?"
    )
    correct = "Step 1: Discuss the issue and define the problem; Step 2: Consider each proposal, set priorities, and evaluate plans; Step 3: Facilitator calls for consensus to confirm mutual acceptance."
    distractors = [
        "Step 1: Dismiss all dissenting employees; Step 2: Flip a coin; Step 3: Announce the result on social media.",
        "Step 1: Sign the final contract; Step 2: Ask what the problem was; Step 3: Start arguing about the budget.",
        "Step 1: Hand over decision-making to external auditors; Step 2: Delete all company records; Step 3: Resign.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="20_group_consensus_concept_and_steps",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Group consensus proceeds systematically: (1) defining the problem and sharing perspectives, (2) evaluating proposals "
            "and setting shared priorities, and (3) testing the plan and calling for consensus to confirm universal group buy-in."
        ),
        hints=[
            "Step 1: Define the problem and discuss feelings.",
            "Step 2: Evaluate options and craft a proposal.",
            "Step 3: Call for consensus and verify acceptance.",
        ],
        misconception_tags=["inverts_consensus_steps", "confuses_consensus_with_autocratic_decree"],
        svg_diagram=svg,
    )


def build_21_group_consensus_vs_majority_voting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Why might {company} prioritize group consensus over simple majority voting when resolving complex team decisions?"
    )
    correct = "Consensus actively engages all members, values minority input to craft a superior integrated solution, and avoids creating resentful 'winners and losers'."
    distractors = [
        "Consensus guarantees that decisions are finalized within thirty seconds without discussion.",
        "Majority voting is illegal in South Africa under all corporate governance regulations.",
        "Consensus forces the majority to surrender all decision-making authority to the most junior employee.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_tuckmans_stages_ladder_svg(seed)
    return make_6pillar_question(
        subskill_id="21_group_consensus_vs_majority_voting",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Majority voting creates a winning majority and a disgruntled minority whose input is discarded. "
            "Group consensus strives for an agreement everyone can live with and support, ensuring higher commitment and stronger team unity."
        ),
        hints=[
            "Voting creates winners and losers, potentially alienating the minority.",
            "Consensus integrates all perspectives so everyone supports the final decision.",
            "Consensus takes longer but yields deeper, more durable organizational commitment.",
        ],
        misconception_tags=["assumes_voting_is_always_superior_to_consensus", "believes_consensus_is_instantaneous"],
        svg_diagram=svg,
    )


def build_22_meaning_and_nature_of_workplace_conflict(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Management at {company} studies workplace conflict. "
        "Which statement correctly defines workplace conflict and captures its underlying nature?"
    )
    correct = "A state of disharmony or disagreement arising when individuals or groups perceive incompatible goals, values, beliefs, or competing claims over scarce resources."
    distractors = [
        "A physical boxing match held in the factory cafeteria during scheduled lunch breaks.",
        "An automated computer calculation that balances the general ledger at month-end.",
        "A statutory requirement mandated by SARS to calculate company income tax liability.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="22_meaning_and_nature_of_workplace_conflict",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Conflict in the workplace refers to friction, discord, or opposition occurring between individuals or departments "
            "due to differing goals, perspectives, resource competition, personality clashes, or perceived unfairness."
        ),
        hints=[
            "Conflict stems from perceived differences, incompatible goals, or resource competition.",
            "It is an interpersonal and organizational friction, not a physical brawl.",
            "Conflict can be destructive if unmanaged, but constructive if harnessed effectively.",
        ],
        misconception_tags=["takes_conflict_as_literal_physical_violence", "confuses_conflict_with_accounting_procedures"],
        svg_diagram=svg,
    )


def build_23_causes_of_conflict_resource_scarcity_and_workload(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"At {company}, two departments share a single heavy hydraulic press and compete for limited capital expenditure budget. "
        "How does resource scarcity serve as a primary cause of workplace conflict?"
    )
    correct = "When departments must compete for insufficient equipment, budget, or personnel to meet their targets, friction and protective rivalry naturally emerge."
    distractors = [
        "Resource scarcity guarantees that all employees will happily surrender their salaries to help competitors.",
        "Resource scarcity eliminates all stress and makes workers twice as friendly toward management.",
        "Resource scarcity occurs only when businesses have infinite supplies of raw materials.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="23_causes_of_conflict_resource_scarcity_and_workload",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Limited operational resources (machinery, budget allocations, technical staff, time) force units to compete with one another, "
            "often leading to territorial behavior, finger-pointing, and severe departmental friction."
        ),
        hints=[
            "Scarcity creates competition between internal departments for the same tools or funds.",
            "When one department's gain is seen as another's loss, conflict escalates.",
            "Transparent scheduling and equitable resource allocation mitigate this cause.",
        ],
        misconception_tags=["assumes_resource_scarcity_promotes_harmony", "ignores_budget_competition_friction"],
        svg_diagram=svg,
    )


def build_24_causes_of_conflict_personality_clashes_and_values(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"A dispute arises at {company} between a spontaneous, outspoken team leader and a reserved, highly structured quality auditor. "
        "How do personality clashes and conflicting personal values generate workplace conflict?"
    )
    correct = "Differences in temperament, communication styles, work habits, and ethical priorities can lead to misinterpretation, personal irritation, and defensive behavior."
    distractors = [
        "Differences in personality always result in the immediate closure of the enterprise by the High Court.",
        "Personality differences are illegal under South African labour law and warrant instant dismissal.",
        "Employees with differing personalities are physically unable to breathe the same office air.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="24_causes_of_conflict_personality_clashes_and_values",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Employees bring diverse personalities, backgrounds, communication habits, and cultural values to work. "
            "When these differences are not understood or respected, misunderstandings and emotional resentment trigger personal clashes."
        ),
        hints=[
            "Varying communication styles and behavioral temperaments can cause interpersonal friction.",
            "Without emotional intelligence, style differences are interpreted as personal attacks.",
            "Training in team dynamics helps colleagues appreciate diverse work styles.",
        ],
        misconception_tags=["believes_personality_differences_are_unlawful", "dismisses_interpersonal_dynamics"],
        svg_diagram=svg,
    )


def build_25_causes_of_conflict_unclear_roles_and_communication_breakdown(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_TEAM_BANK)
    company = sc["company"]

    prompt = (
        f"Operational errors occur frequently at {company} because two supervisors both believe they have final sign-off authority over factory dispatch. "
        "Why are role ambiguity and poor communication major drivers of workplace conflict?"
    )
    correct = "Vague job descriptions, overlapping responsibilities, and poor communication channels cause confusion, duplicate effort, territorial defense, and blame-shifting."
    distractors = [
        "Role ambiguity is the most effective modern management technique to achieve world-class operational efficiency.",
        "Clear communication channels are proven to cause widespread employee strikes and factory lockouts.",
        "Overlapping duties automatically doubles company profits because two people perform every single job.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_thomas_kilmann_conflict_grid_svg(seed)
    return make_6pillar_question(
        subskill_id="25_causes_of_conflict_unclear_roles_and_communication_breakdown",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "When boundaries, reporting lines, and job descriptions are vague, employees step on each other's toes, "
            "defend perceived territory, and blame one another when mistakes occur, creating persistent organizational friction."
        ),
        hints=[
            "Unclear boundaries and vague job descriptions lead to territorial infighting.",
            "Lack of clear communication breeds rumors, confusion, and blame-shifting.",
            "Clear role definitions and open communication eliminate this conflict source.",
        ],
        misconception_tags=["believes_role_ambiguity_is_harmless", "underestimates_job_description_clarity"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Dictionary of Archetype Builders 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_importance_of_teamwork_in_business": build_01_importance_of_teamwork_in_business,
    "02_tuckman_stage_1_forming_characteristics": build_02_tuckman_stage_1_forming_characteristics,
    "03_tuckman_stage_2_storming_characteristics": build_03_tuckman_stage_2_storming_characteristics,
    "04_tuckman_stage_3_norming_characteristics": build_04_tuckman_stage_3_norming_characteristics,
    "05_tuckman_stage_4_performing_characteristics": build_05_tuckman_stage_4_performing_characteristics,
    "06_tuckman_stage_5_adjourning_mourning_characteristics": build_06_tuckman_stage_5_adjourning_mourning_characteristics,
    "07_scenario_identification_tuckman_stages": build_07_scenario_identification_tuckman_stages,
    "08_reasons_why_businesses_use_team_dynamic_theories": build_08_reasons_why_businesses_use_team_dynamic_theories,
    "09_belbin_role_theory_overview_and_three_categories": build_09_belbin_role_theory_overview_and_three_categories,
    "10_belbin_action_roles_implementer_shaper_completer_finisher": build_10_belbin_action_roles_implementer_shaper_completer_finisher,
    "11_belbin_cerebral_roles_plant_monitor_evaluator_specialist": build_11_belbin_cerebral_roles_plant_monitor_evaluator_specialist,
    "12_belbin_people_roles_coordinator_team_worker_resource_investigator": build_12_belbin_people_roles_coordinator_team_worker_resource_investigator,
    "13_scenario_identification_belbin_roles": build_13_scenario_identification_belbin_roles,
    "14_jungian_theory_extrovert_vs_introvert_in_teams": build_14_jungian_theory_extrovert_vs_introvert_in_teams,
    "15_jungian_four_functional_types_thinking_feeling_sensing_intuition": build_15_jungian_four_functional_types_thinking_feeling_sensing_intuition,
    "16_mtri_management_team_role_indicator_approach": build_16_mtri_management_team_role_indicator_approach,
    "17_mtri_eight_roles_analysis": build_17_mtri_eight_roles_analysis,
    "18_margerison_mccann_team_management_profiles": build_18_margerison_mccann_team_management_profiles,
    "19_margerison_mccann_nine_role_preferences": build_19_margerison_mccann_nine_role_preferences,
    "20_group_consensus_concept_and_steps": build_20_group_consensus_concept_and_steps,
    "21_group_consensus_vs_majority_voting": build_21_group_consensus_vs_majority_voting,
    "22_meaning_and_nature_of_workplace_conflict": build_22_meaning_and_nature_of_workplace_conflict,
    "23_causes_of_conflict_resource_scarcity_and_workload": build_23_causes_of_conflict_resource_scarcity_and_workload,
    "24_causes_of_conflict_personality_clashes_and_values": build_24_causes_of_conflict_personality_clashes_and_values,
    "25_causes_of_conflict_unclear_roles_and_communication_breakdown": build_25_causes_of_conflict_unclear_roles_and_communication_breakdown,
}

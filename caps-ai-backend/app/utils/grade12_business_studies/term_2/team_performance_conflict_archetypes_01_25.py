"""Grade 12 Business Studies - Term 2 - Topic 15: Team perfomance assessment and conflict management.
Archetype Builders 01 to 25.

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
# Archetypes 01 to 25 Builders
# ---------------------------------------------------------------------------

def build_01_meaning_of_team_and_teamwork(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"At {sc['company_name']}, {sc['leader']} establishes the {sc['team_name']} to execute {sc['project']}. "
        f"According to Grade 12 Business Studies curriculum, which statement accurately defines a team and teamwork?"
    )
    options = [
        "A team is a group of people working collaboratively with complementary skills towards a shared goal; teamwork is the collective effort and mutual commitment to achieve organizational objectives.",
        "A team is an informal gathering of employees during lunch breaks who discuss personal domestic hobbies.",
        "Teamwork refers exclusively to compulsory unpaid weekend labor mandated by municipal zoning inspectors.",
        "A team is a legal association where one individual performs all the work while remaining members sign attendance registers.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="01_meaning_of_team_and_teamwork",
        title="Meaning of Team and Teamwork in Business Operations",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "In Business Studies, a team is defined as a group of two or more individuals possessing complementary skills "
            "who work collaboratively towards a common goal or purpose. Teamwork represents the collective willingness, "
            "cooperation, and shared dedication that enables the group to achieve greater productivity than working individually."
        ),
        hints=[
            "A team involves complementary skills working towards a shared objective.",
            "Teamwork creates synergy and mutual commitment.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["team_definition_confusion", "individual_vs_teamwork_error"],
        difficulty="easy",
    )


def build_02_criteria_interpersonal_attitudes_behaviour(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    member = rng.choice(sc["members"])
    svg = build_team_performance_four_criteria_radar_svg(seed, highlight_criterion="attitude")

    prompt = (
        f"Within {sc['team_name']}, {member} always displays enthusiasm, encourages colleagues during challenging deadlines, "
        f"and {sc['leader']} frequently acknowledges positive individual contributions. Which criterion for successful "
        f"team performance is exemplified here?"
    )
    options = [
        "Interpersonal attitudes and behaviour, where team members maintain a positive attitude of support, motivation, and mutual appreciation.",
        "Adherence to statutory occupational safety regulations under the OHS Act.",
        "External customer relationship marketing across social media platforms.",
        "Automated financial bookkeeping and tax calculation compliance.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="02_criteria_interpersonal_attitudes_behaviour",
        title="Criteria for Team Performance: Interpersonal Attitudes and Behaviour",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Interpersonal attitudes and behaviour as a criterion means members demonstrate a positive attitude of support, "
            "motivation, and enthusiasm towards one another. Sound interpersonal relationships increase team morale, foster high "
            "productivity, and are reinforced when leaders acknowledge members' positive contributions."
        ),
        hints=[
            "Focus on enthusiasm, mutual encouragement, and positive member relationships.",
            "This criterion relates to emotional attitude and supportive behavior within the group.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["criteria_identification_error", "attitudes_vs_values_confusion"],
        difficulty="medium",
    )


def build_03_criteria_shared_values_mutual_trust(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed, highlight_criterion="value")

    prompt = (
        f"The members of {sc['team_name']} respect each other's diverse technical expertise, honor their commitments "
        f"with high integrity, and meet all project deadlines reliably. Which criterion for successful team performance "
        f"is being demonstrated?"
    )
    options = [
        "Shared values and mutual trust, where members respect each other's unique skills and perform tasks with integrity and commitment to deadlines.",
        "Capital expenditure budgeting under GAAP financial reporting guidelines.",
        "Hierarchical disciplinary dismissal procedures under the Labor Relations Act.",
        "Routine machine calibration and automated maintenance schedules.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="03_criteria_shared_values_mutual_trust",
        title="Criteria for Team Performance: Shared Values and Mutual Trust",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Shared values / mutual trust and support requires team members to respect and trust one another despite individual differences. "
            "Members acknowledge fellow colleagues' skills, perform team responsibilities with personal integrity, and show unwavering "
            "commitment to achieving agreed team deadlines."
        ),
        hints=[
            "Notice the emphasis on mutual respect, integrity, and honoring deadline commitments.",
            "Shared ethical standards and mutual trust build collective reliability.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["shared_values_misidentification", "trust_vs_communication_error"],
        difficulty="medium",
    )


def build_04_criteria_communication_openness(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed, highlight_criterion="comm")

    prompt = (
        f"During daily scrums for {sc['project']}, {sc['team_name']} members engage in transparent discussions, "
        f"provide constructive feedback promptly, and clearly outline role procedures. Which criterion for successful "
        f"team performance does this practice fulfill?"
    )
    options = [
        "Communication, where open, honest discussions and quality feedback improve team morale and enable fast, viable decision-making.",
        "Statutory collective bargaining with national trade union shop stewards.",
        "Executing physical stock counts in distribution warehouses.",
        "Registering intellectual property trademarks with CIPC.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="04_criteria_communication_openness",
        title="Criteria for Team Performance: Communication and Open Feedback",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Communication as a team performance criterion requires open, honest, and continuous exchange of information. "
            "Clear procedural role definition, quality constructive feedback, and transparent discussions enhance team morale "
            "and facilitate swift, well-grounded problem-solving."
        ),
        hints=[
            "Look for daily scrums, transparent discussions, and constructive feedback.",
            "Clear channels of information exchange define communication.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["communication_criterion_error", "feedback_vs_collaboration_confusion"],
        difficulty="medium",
    )


def build_05_criteria_collaboration_cooperation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed, highlight_criterion="collab")

    prompt = (
        f"All members of {sc['team_name']} participate actively in strategic decisions, understand their individual roles, "
        f"and willingly assist peers across departmental boundaries to achieve project goals. Which criterion for "
        f"successful team performance is reflected?"
    )
    options = [
        "Co-operation and collaboration, where members clearly know their responsibilities, participate in decision-making, and work willingly together towards team goals.",
        "Unilateral top-down autocratic decree from external board directors.",
        "Individual competitive commission incentives based strictly on personal sales.",
        "Submitting formal consumer protection complaints to the National Consumer Commission.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="05_criteria_collaboration_cooperation",
        title="Criteria for Team Performance: Co-operation and Collaboration",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Co-operation and collaboration implies that team members have realistic, well-defined goals, understand their personal duties, "
            "cooperate actively with leaders and fellow teammates, and participate collectively in consensus-driven decision-making."
        ),
        hints=[
            "All members participate in decision-making and willingly support each other.",
            "Working together across boundaries represents collaboration.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["collaboration_identification_error", "individualism_vs_team_cooperation"],
        difficulty="medium",
    )


def build_06_scenario_identification_four_criteria(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"Evaluate the following operational statements from {sc['company_name']}:\n"
        f"1. Team members provide quality feedback that resolves technical roadblocks swiftly.\n"
        f"2. Team members meet strict delivery deadlines with personal commitment and integrity.\n"
        f"Which criteria for successful team performance match statement 1 and statement 2 respectively?"
    )
    options = [
        "1: Communication; 2: Shared values / Mutual trust and support.",
        "1: Co-operation; 2: Interpersonal attitudes.",
        "1: Disciplinary code; 2: Employment Equity compliance.",
        "1: Collective bargaining; 2: Financial auditing.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="06_scenario_identification_four_criteria",
        title="Scenario Identification: Differentiating the Four Team Criteria",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Statement 1 matches Communication (providing quality feedback and honest discussion to solve problems). "
            "Statement 2 matches Shared Values / Mutual Trust (meeting team deadlines with integrity, mutual trust, and commitment)."
        ),
        hints=[
            "Quality feedback that resolves roadblocks = Communication.",
            "Meeting deadlines with integrity and commitment = Shared values.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["criteria_matching_confusion", "communication_vs_values_distinction"],
        difficulty="medium",
    )


def build_07_characteristics_of_successful_teams(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"In assessing why {sc['team_name']} consistently outperforms rival project groups at {sc['company_name']}, "
        f"which set of traits exemplifies the characteristics of successful team performance?"
    )
    options = [
        "Members share a common vision, foster a climate of respect and trust, resolve conflicts immediately, and take collective accountability for outcomes.",
        "The team leader hoards all critical project information and penalizes members who ask questions.",
        "Members operate in complete isolation and compete aggressively to undermine each other's work.",
        "Decisions are delayed indefinitely until external consultants conduct nationwide public opinion polls.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="07_characteristics_of_successful_teams",
        title="Characteristics of Successful Team Performance",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Characteristics of successful teams include: sharing a common goal set collaboratively, cultivating a climate of "
            "mutual trust and respect, sound intra-team relationships, valuing individual contributions, open communication, "
            "immediate resolution of conflict, and shared accountability within clear time frames."
        ),
        hints=[
            "Successful teams have shared goals, trust, respect, and mutual accountability.",
            "They address conflict promptly rather than letting it fester.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["successful_team_traits_error", "individualism_vs_synergy"],
        difficulty="medium",
    )


def build_08_team_shared_goals_and_vision(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"Why is involving all team members in the process of formulating team goals and vision essential "
        f"for high performance in {sc['team_name']}?"
    )
    options = [
        "Participatory goal-setting creates psychological ownership, aligns individual efforts with team purpose, and secures authentic commitment to project milestones.",
        "It eliminates the legal necessity of paying basic salaries to junior employees.",
        "It prevents executive directors from reviewing the team's completed deliverables.",
        "It allows team members to bypass national labor legislation and workplace safety standards.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="08_team_shared_goals_and_vision",
        title="Team Shared Goals: Participatory Vision and Commitment",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "When team members actively participate in setting team goals, they develop a shared understanding and emotional "
            "ownership of the vision. This shared focus eliminates ambiguity, aligns diverse contributions, and fosters high intrinsic "
            "motivation towards achieving milestones."
        ),
        hints=[
            "Participatory goal-setting creates ownership and alignment.",
            "Members are far more committed to goals they helped define.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["goal_ownership_misunderstanding", "top_down_vs_participatory_goals"],
        difficulty="medium",
    )


def build_09_team_climate_respect_trust_honesty(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"A climate of mutual trust, respect, and honesty exists within {sc['team_name']}. "
        f"How does this psychological climate directly benefit overall business productivity?"
    )
    options = [
        "Members feel psychologically safe to propose innovative ideas, admit mistakes early without fear of ridicule, and collaborate without defensive posturing.",
        "It allows employees to work zero hours while claiming full overtime allowances.",
        "It forces the business to distribute 100% of its retained profits as free bonuses to external suppliers.",
        "It legally transfers all corporate tax obligations to municipal municipal councillors.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="09_team_climate_respect_trust_honesty",
        title="Team Climate: Trust, Respect, and Psychological Safety",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A climate of respect and trust creates psychological safety. Team members openly express creative ideas, acknowledge "
            "errors early before they cause costly defects, seek assistance willingly, and engage in constructive debate without "
            "toxic defensiveness or personal hostility."
        ),
        hints=[
            "Trust enables people to take risks and admit errors early.",
            "Psychological safety fosters innovation and transparent problem-solving.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["psychological_safety_concept", "climate_of_trust_benefit"],
        difficulty="medium",
    )


def build_10_team_accountability_and_deadlines(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"In {sc['team_name']}, deadlines for each phase of {sc['project']} are clearly defined, and members "
        f"hold themselves mutually accountable. What does mutual accountability mean in high-performing teams?"
    )
    options = [
        "Every member accepts personal responsibility for their assigned slice of work and collectively shares responsibility for the final team deliverable.",
        "Only the most junior intern is blamed and fined whenever a project deadline is missed.",
        "The team leader accepts 100% of financial losses personally while members bear zero responsibility.",
        "Accountability means delegating all difficult technical tasks to external subcontracted agencies.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="10_team_accountability_and_deadlines",
        title="Team Performance: Mutual Accountability and Time Frames",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Mutual accountability means team members are not only answerable for their individual assigned responsibilities, "
            "but also take collective ownership of team success or failure. They monitor progress, support lagging peers, and "
            "ensure project deadlines are met without shifting blame."
        ),
        hints=[
            "Mutual accountability means both individual and collective responsibility.",
            "No shifting blame to junior staff or leader alone.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["mutual_accountability_error", "blame_shifting_misconception"],
        difficulty="medium",
    )


def build_11_tuckman_forming_stage_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_tuckmans_stages_development_ladder_svg(seed, active_stage="forming")

    prompt = (
        f"When {sc['team_name']} was first assembled at {sc['company_name']}, members were introduced to each other, "
        f"interacted politely, observed each other's behavior, and focused on administrative procedures. Which stage "
        f"of Bruce Tuckman's model of team development does this describe?"
    )
    options = [
        "Forming, where members meet, behave politely, explore boundaries, and depend heavily on the leader for direction.",
        "Storming, where members engage in intense power struggles and openly challenge each other's ideas.",
        "Norming, where team roles and consensus have already been finalized and codified.",
        "Adjourning, where the project has ended and the team is disbanding.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="11_tuckman_forming_stage_characteristics",
        title="Tuckman's Model: Forming Stage Characteristics",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Forming is the initial stage of team development. Members meet, familiarize themselves with each other, display "
            "polite and cautious behavior, gather impressions, and focus primarily on routine, administrative, and procedural details. "
            "Dependence on the team leader for guidance and clarity is high."
        ),
        hints=[
            "This is the first stage where members are introduced and polite.",
            "Focus is on orientation and administrative details.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["forming_stage_confusion", "tuckman_model_progression_error"],
        difficulty="easy",
    )


def build_12_tuckman_forming_leader_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_tuckmans_stages_development_ladder_svg(seed, active_stage="forming")

    prompt = (
        f"During the Forming stage of {sc['team_name']}, what is the most appropriate leadership style and role "
        f"for {sc['leader']} to adopt?"
    )
    options = [
        "A directive and structuring role: clearly communicating goals, clarifying roles, establishing basic team ground rules, and providing strong direction.",
        "A completely hands-off laissez-faire approach, leaving the new team with zero instruction or contact.",
        "A punitive approach, threatening immediate termination for members who do not achieve expert results on day one.",
        "Disbanding the team immediately before any project work commences.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="12_tuckman_forming_leader_role",
        title="Tuckman's Model: Leadership Role in the Forming Stage",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "In the Forming stage, team members experience high uncertainty about roles and expectations. The leader must adopt a directive "
            "and supportive role, outlining the team's mission, defining responsibilities, answering questions, and establishing procedural ground rules."
        ),
        hints=[
            "New teams need clear direction, structure, and established ground rules.",
            "Hands-off leadership during forming leads to confusion and anxiety.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["forming_leadership_style_error", "directive_vs_laissez_faire_forming"],
        difficulty="medium",
    )


def build_13_tuckman_storming_stage_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_tuckmans_stages_development_ladder_svg(seed, active_stage="storming")

    prompt = (
        f"A few weeks into {sc['project']}, members of {sc['team_name']} began disputing project priorities, "
        f"clashing over technical approaches, and resisting the team leader's authority. Which stage of team "
        f"development is {sc['team_name']} experiencing?"
    )
    options = [
        "Storming, where team members experience friction, confront differing perspectives, and engage in power struggles.",
        "Norming, where members compromise and establish harmonious operational routines.",
        "Performing, where the team works autonomously with high synergy and zero interpersonal tension.",
        "Mourning, where members reflect nostalgically on completed project milestones.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="13_tuckman_storming_stage_characteristics",
        title="Tuckman's Model: Storming Stage Dynamics and Conflict",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Storming occurs when the initial politeness fades. Team members confront differing ideas, clash over roles and authority, "
            "and compete for leadership or influence. Conflict is inevitable in this stage as individuals assert their perspectives; if handled "
            "constructively, it builds the foundation for genuine cohesion."
        ),
        hints=[
            "Disputing priorities, clashing over approaches, and questioning authority characterize storming.",
            "Storming is the conflict stage of team development.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["storming_stage_confusion", "conflict_pathologizing_error"],
        difficulty="easy",
    )


def build_14_tuckman_storming_power_struggles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_tuckmans_stages_development_ladder_svg(seed, active_stage="storming")

    prompt = (
        f"What is the risk to {sc['company_name']} if {sc['team_name']} fails to navigate the Storming stage "
        f"constructively?"
    )
    options = [
        "The team becomes dysfunctional, trapped in unresolved conflict, leading to missed deadlines, low morale, and potential project collapse.",
        "The team automatically skips directly to performing and triples corporate dividend yields.",
        "The team receives an award from the Department of Employment and Labor for conflict generation.",
        "Members are automatically promoted to executive directorships on the JSE board.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="14_tuckman_storming_power_struggles",
        title="Tuckman's Model: Resolving Storming Power Struggles",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "If a team cannot resolve the interpersonal clashes and power struggles of the Storming stage, it stalls. "
            "Persistent unresolved conflict breeds toxic factionalism, high absenteeism, missed deadlines, and project failure. "
            "Effective coaching and conflict resolution are vital to advance to Norming."
        ),
        hints=[
            "Unresolved storming traps the team in conflict.",
            "Without resolution, morale plummets and projects fail.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["unresolved_storming_risk", "team_dysfunction_consequences"],
        difficulty="medium",
    )


def build_15_tuckman_norming_stage_consensus(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_tuckmans_stages_development_ladder_svg(seed, active_stage="norming")

    prompt = (
        f"Following facilitated mediation, {sc['team_name']} reached consensus on shared rules, reconciled their differences, "
        f"and established collaborative working routines. Which stage of team development does this signify?"
    )
    options = [
        "Norming (reconciliation/settling), where team members compromise, reach consensus, achieve role clarity, and agree on common working procedures.",
        "Forming, where members introduce themselves and inspect office stationery.",
        "Storming, where members engage in aggressive arguments regarding project ownership.",
        "Adjourning, where members receive severance packages following corporate liquidation.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="15_tuckman_norming_stage_consensus",
        title="Tuckman's Model: Norming Stage Reconciliation and Consensus",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "In the Norming stage, team members resolve earlier conflicts, compromise on differences, and accept one another. "
            "Roles, duties, and operational procedures are clarified and agreed upon. A sense of team cohesion, mutual respect, and "
            "shared norms emerges, paving the way for collaborative execution."
        ),
        hints=[
            "Reaching consensus, reconciling differences, and setting shared rules define norming.",
            "Norming represents settling and establishing norms.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["norming_stage_confusion", "settling_and_reconciliation_role"],
        difficulty="easy",
    )


def build_16_tuckman_norming_role_clarity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_tuckmans_stages_development_ladder_svg(seed, active_stage="norming")

    prompt = (
        f"How does achieving role clarity during the Norming stage transform team productivity in {sc['team_name']}?"
    )
    options = [
        "It eliminates task duplication, clarifies accountability, builds mutual trust, and enables members to focus their energy on goal achievement rather than interpersonal boundary disputes.",
        "It guarantees that no member ever needs to communicate with colleagues again.",
        "It transfers all operational duties exclusively to automated robotic software.",
        "It eliminates the need for any project deadlines or quality inspections.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="16_tuckman_norming_role_clarity",
        title="Tuckman's Model: Impact of Role Clarity in Norming",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Role clarity achieved during Norming prevents overlapping work and misunderstandings. When every member knows exactly "
            "what is expected of them and trusts colleagues to execute their parts, friction disappears, allowing the group to channel "
            "its energy into productive goal realization."
        ),
        hints=[
            "Role clarity prevents duplication and boundary fights.",
            "When people know their responsibilities, productivity surges.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["role_clarity_benefit_error", "norming_productivity_mechanics"],
        difficulty="medium",
    )


def build_17_tuckman_performing_synergy_autonomy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_tuckmans_stages_development_ladder_svg(seed, active_stage="performing")

    prompt = (
        f"{sc['team_name']} is operating at peak efficiency: members collaborate seamlessly, diagnose and solve "
        f"complex problems autonomously, and achieve remarkable synergy. Which stage of Tuckman's model is this?"
    )
    options = [
        "Performing, where the team operates with high competence, mutual trust, synergy, and autonomous problem-solving towards project goals.",
        "Storming, where members confront each other's ideas with hostile defensiveness.",
        "Forming, where members wait for the leader to explain the project purpose.",
        "Mourning, where team members disband following task finalization.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="17_tuckman_performing_synergy_autonomy",
        title="Tuckman's Model: Performing Stage Synergy and Autonomy",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "In the Performing stage, the team achieves high maturity. Members understand strategies and aims, structures operate smoothly, "
            "and all individuals work competently on their own and collectively. Synergy allows the group to accomplish outcomes far exceeding "
            "the sum of individual capabilities."
        ),
        hints=[
            "Peak efficiency, autonomous problem-solving, and synergy represent performing.",
            "The team works smoothly as a cohesive unit.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["performing_stage_confusion", "synergy_concept_misunderstanding"],
        difficulty="easy",
    )


def build_18_tuckman_performing_leader_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_tuckmans_stages_development_ladder_svg(seed, active_stage="performing")

    prompt = (
        f"When {sc['team_name']} reaches the Performing stage, what should {sc['leader']}'s leadership focus be?"
    )
    options = [
        "Delegating authority, trusting the team to execute without micro-management, overseeing high-level progress, and removing systemic barriers.",
        "Resuming close micro-management and checking every email sent by team members.",
        "Cancelling all team meetings and terminating high-performing specialists to cut costs.",
        "Forbidding team members from making any operational decisions without written board approval.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="18_tuckman_performing_leader_role",
        title="Tuckman's Model: Leadership Delegation in Performing Stage",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "In the Performing stage, team members are highly competent and self-directed. The leader should avoid interference and "
            "micro-management, shifting to a delegative and coaching role: monitoring milestones, securing resources, removing external hurdles, "
            "and empowering the team."
        ),
        hints=[
            "High-performing teams thrive on empowerment and trust.",
            "The leader delegates and supports rather than micro-manages.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["performing_leadership_role_error", "micro_management_in_performing"],
        difficulty="medium",
    )


def build_19_tuckman_adjourning_closure_reflection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_tuckmans_stages_development_ladder_svg(seed, active_stage="adjourning")

    prompt = (
        f"Having successfully completed {sc['project']}, {sc['team_name']} prepares to disband: deliverables are "
        f"handed over, achievements are celebrated, and members reflect on lessons learned. Which stage of team "
        f"development does this describe?"
    )
    options = [
        "Adjourning (mourning/closure), where the task is concluded, the team wraps up final deliverables, and members reflect before moving to new assignments.",
        "Storming, where members resist team dissolution through hostile protest.",
        "Forming, where new members are recruited to restart the identical project from scratch.",
        "Norming, where team procedures are revised for permanent repetition.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="19_tuckman_adjourning_closure_reflection",
        title="Tuckman's Model: Adjourning / Mourning Closure and Reflection",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Adjourning (or Mourning) is the final stage for project-based teams. Goals have been achieved, final documentation is submitted, "
            "and team members disband. It involves celebrating accomplishments, debriefing lessons learned, and acknowledging a sense of loss "
            "or closure as close working relationships transition."
        ),
        hints=[
            "Project completion, celebration, and disbanding define adjourning/mourning.",
            "Final stage of Tuckman's model.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["adjourning_stage_confusion", "project_closure_reflection_role"],
        difficulty="easy",
    )


def build_20_scenario_identification_tuckman_stages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_tuckmans_stages_development_ladder_svg(seed)

    prompt = (
        f"Identify the team development stages demonstrated in these two workplace scenarios at {sc['company_name']}:\n"
        f"• Scenario A: Members openly challenge the project scope, criticize leadership decisions, and compete for influence.\n"
        f"• Scenario B: Members agree on code of conduct rules, support each other collegially, and establish clear operational norms.\n"
        f"Which stages correspond to Scenario A and Scenario B?"
    )
    options = [
        "Scenario A: Storming; Scenario B: Norming.",
        "Scenario A: Forming; Scenario B: Performing.",
        "Scenario A: Adjourning; Scenario B: Storming.",
        "Scenario A: Performing; Scenario B: Forming.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="20_scenario_identification_tuckman_stages",
        title="Scenario Identification: Differentiating Tuckman's Stages",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Scenario A describes Storming (challenging scope, criticizing leadership, competing for influence). "
            "Scenario B describes Norming (agreeing on code of conduct, collegial support, establishing clear operational norms)."
        ),
        hints=[
            "Challenging leadership and competing = Storming.",
            "Agreeing on code of conduct and norms = Norming.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["tuckman_scenario_mapping_error", "storming_vs_norming_identification"],
        difficulty="medium",
    )


def build_21_team_dynamic_theories_importance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"Why is understanding team dynamic theories (such as Tuckman, Belbin, and Jungian personality styles) "
        f"important for managers and team leaders at {sc['company_name']}?"
    )
    options = [
        "It enables leaders to understand behavioral interactions, assign roles matching natural strengths, anticipate developmental hurdles like storming, and foster team cohesion.",
        "It provides legal immunity against paying statutory minimum wages to team members.",
        "It replaces the need for technical skills and engineering competence entirely.",
        "It eliminates all company operational overhead costs by automating sales calls.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="21_team_dynamic_theories_importance",
        title="Team Dynamic Theories: Organizational Importance and Benefits",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Team dynamic theories help leaders diagnose behavioral patterns, leverage complementary personality strengths, "
            "understand the predictable emotional stages of group development, resolve conflict constructively, and build harmonious, "
            "high-performing units."
        ),
        hints=[
            "Theories explain how people interact, behave, and develop together.",
            "They help leaders anticipate conflict and match roles to strengths.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["team_dynamics_importance_error", "theory_vs_practical_application"],
        difficulty="medium",
    )


def build_22_belbin_team_roles_theory_concept(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"According to Belbin's Team Roles theory applied in Business Studies, what is the primary premise "
        f"for constructing a balanced, successful team?"
    )
    options = [
        "A balanced team requires a complementary mix of behavioral roles (action-oriented, people-oriented, and thought-oriented thinkers) rather than individuals with identical personalities.",
        "Every team member must possess exactly the same cognitive personality type to avoid discussion.",
        "Teams should only consist of technical specialists while excluding coordinators and leaders.",
        "The most effective team is one where all members are aggressive implementers who ignore feedback.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="22_belbin_team_roles_theory_concept",
        title="Team Dynamics: Belbin's Complementary Team Roles Theory",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Meredith Belbin's research demonstrated that successful teams depend on complementary behavioral diversity: balancing "
            "action roles (Shaper, Implementer, Completer Finisher), people roles (Coordinator, Teamworker, Resource Investigator), "
            "and thinking roles (Plant, Monitor Evaluator, Specialist). Homogeneous teams frequently develop blind spots."
        ),
        hints=[
            "Belbin emphasizes complementary behavioral roles across action, people, and thinking.",
            "Diversity of roles prevents blind spots and creates balance.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["belbin_theory_confusion", "homogeneous_team_fallacy"],
        difficulty="medium",
    )


def build_23_jungian_mbti_personality_types_in_teams(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_team_performance_four_criteria_radar_svg(seed)

    prompt = (
        f"How does awareness of Jungian personality preferences (such as Introversion vs Extraversion and "
        f"Thinking vs Feeling) assist {sc['leader']} in managing team dynamics effectively?"
    )
    options = [
        "It prevents misinterpreting personality differences as hostility, accommodates diverse communication preferences, and leverages different cognitive perspectives for thorough decision-making.",
        "It enables the leader to legally dismiss introverted employees without a disciplinary hearing.",
        "It forces all team members to change their biological personality through mandatory medical tests.",
        "It restricts extroverts from participating in group discussions to save meeting time.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="23_jungian_mbti_personality_types_in_teams",
        title="Team Dynamics: Personality Diversity and Mutual Understanding",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Understanding personality frameworks helps leaders recognize that people process information, make decisions, "
            "and communicate differently. Recognizing these natural variations prevents interpersonal friction, promotes tolerance, "
            "and ensures decisions incorporate both analytical rigor (Thinking) and human impact (Feeling)."
        ),
        hints=[
            "Personality awareness builds tolerance and prevents personalizing friction.",
            "It values introverted reflection as well as extroverted brainstorming.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["personality_diversity_error", "introvert_extrovert_bias"],
        difficulty="medium",
    )


def build_24_causes_of_conflict_unclear_roles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=1)

    prompt = (
        f"In {sc['team_name']}, two senior technicians repeatedly clash over who has authority to sign off on quality "
        f"inspections, resulting in delayed shipments. Which cause of workplace conflict is demonstrated?"
    )
    options = [
        "Unclear roles and overlapping responsibilities, creating ambiguity over authority and operational boundaries.",
        "Statutory minimum wage disputes negotiated at the National Bargaining Council.",
        "Technological disruption caused by renewable energy solar panels.",
        "Fraudulent manipulation of company share prices on the JSE.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="24_causes_of_conflict_unclear_roles",
        title="Causes of Conflict: Ambiguous Roles and Overlapping Authority",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "When job descriptions, boundaries, or sign-off authorities are vaguely defined, employees step on each other's toes "
            "or engage in turf battles over control. Unclear responsibilities are among the most common organizational drivers of team conflict."
        ),
        hints=[
            "Clashing over authority to sign off indicates boundary confusion.",
            "Vague job descriptions cause jurisdictional disputes.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["causes_of_conflict_identification", "role_ambiguity_confusion"],
        difficulty="easy",
    )


def build_25_causes_of_conflict_personality_clashes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(TEAM_SCENARIOS)
    svg = build_conflict_resolution_workflow_flowchart_svg(seed, active_step=1)

    prompt = (
        f"A quiet, methodical data analyst and a highly vocal, impatient project manager in {sc['team_name']} "
        f"frequently argue during meetings, attacking each other's working pace and demeanor. What is the root cause of this conflict?"
    )
    options = [
        "Personality clashes and differing working styles, where individuals fail to appreciate contrasting behavioral temperaments.",
        "Breach of statutory employment equity targets under the EEA.",
        "Non-payment of corporate unemployment insurance fund (UIF) levies.",
        "Unfair price competition from foreign multinational retail cartels.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="25_causes_of_conflict_personality_clashes",
        title="Causes of Conflict: Personality Clashes and Working Styles",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Personality clashes arise when different interpersonal temperaments, communication styles, and cognitive rhythms collide. "
            "Without mutual understanding and emotional intelligence, stylistic differences are easily personalized as perceived disrespect "
            "or incompetence, triggering chronic interpersonal friction."
        ),
        hints=[
            "Methodical analyst vs impatient manager = contrasting working styles.",
            "Clashing over pace and demeanor indicates personality friction.",
            "Separate team-development stages, conflict-resolution steps, and grievance vs disciplinary procedures to eliminate distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["personality_clash_root_cause", "working_styles_conflict"],
        difficulty="easy",
    )


# ---------------------------------------------------------------------------
# Registry Map for Subskills 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_meaning_of_team_and_teamwork": build_01_meaning_of_team_and_teamwork,
    "02_criteria_interpersonal_attitudes_behaviour": build_02_criteria_interpersonal_attitudes_behaviour,
    "03_criteria_shared_values_mutual_trust": build_03_criteria_shared_values_mutual_trust,
    "04_criteria_communication_openness": build_04_criteria_communication_openness,
    "05_criteria_collaboration_cooperation": build_05_criteria_collaboration_cooperation,
    "06_scenario_identification_four_criteria": build_06_scenario_identification_four_criteria,
    "07_characteristics_of_successful_teams": build_07_characteristics_of_successful_teams,
    "08_team_shared_goals_and_vision": build_08_team_shared_goals_and_vision,
    "09_team_climate_respect_trust_honesty": build_09_team_climate_respect_trust_honesty,
    "10_team_accountability_and_deadlines": build_10_team_accountability_and_deadlines,
    "11_tuckman_forming_stage_characteristics": build_11_tuckman_forming_stage_characteristics,
    "12_tuckman_forming_leader_role": build_12_tuckman_forming_leader_role,
    "13_tuckman_storming_stage_characteristics": build_13_tuckman_storming_stage_characteristics,
    "14_tuckman_storming_power_struggles": build_14_tuckman_storming_power_struggles,
    "15_tuckman_norming_stage_consensus": build_15_tuckman_norming_stage_consensus,
    "16_tuckman_norming_role_clarity": build_16_tuckman_norming_role_clarity,
    "17_tuckman_performing_synergy_autonomy": build_17_tuckman_performing_synergy_autonomy,
    "18_tuckman_performing_leader_role": build_18_tuckman_performing_leader_role,
    "19_tuckman_adjourning_closure_reflection": build_19_tuckman_adjourning_closure_reflection,
    "20_scenario_identification_tuckman_stages": build_20_scenario_identification_tuckman_stages,
    "21_team_dynamic_theories_importance": build_21_team_dynamic_theories_importance,
    "22_belbin_team_roles_theory_concept": build_22_belbin_team_roles_theory_concept,
    "23_jungian_mbti_personality_types_in_teams": build_23_jungian_mbti_personality_types_in_teams,
    "24_causes_of_conflict_unclear_roles": build_24_causes_of_conflict_unclear_roles,
    "25_causes_of_conflict_personality_clashes": build_25_causes_of_conflict_personality_clashes,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

"""Grade 11 Business Studies - Term 3 - Topic 11: Transformation of a business plan into an action plan.
Archetypes 01–25: Strategic planning, action plan principles, action plan steps, and project planning fundamentals.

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

from app.utils.grade11_business_studies.term_3.business_plan_transformation_common import (
    SA_PROJECT_SCENARIOS,
    build_critical_path_network_svg,
    build_gantt_chart_timeline_svg,
    build_work_breakdown_structure_tree_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 01–25
# ---------------------------------------------------------------------------

def build_01_business_plan_definition_and_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"{founder}, managing director of {company}, recently completed a comprehensive business plan. "
        "Which statement BEST describes the core definition and strategic purpose of a business plan in enterprise management?"
    )
    correct = "A formal written document outlining business goals, operational methods, and timeframes, serving as a strategic roadmap to secure funding and guide operations."
    distractors = [
        "A daily operational roster that lists employee shift rotations and vehicle maintenance checklists for factory workers.",
        "A statutory financial return submitted biannually to the South African Revenue Service (SARS) to reconcile PAYE and VAT.",
        "A marketing brochure distributed exclusively to retail shoppers containing discounts and seasonal promotions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Strategic Roadmap", seed=seed)
    return make_6pillar_question(
        title="Business Plan: Definition & Purpose",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A business plan is a formal written document containing the vision, goals, and operational strategies of an enterprise. "
            "It outlines timeframes, market insights, and capital requirements, acting as a roadmap to secure investor funding and guide executive decision-making."
        ),
        subskill_id="01_business_plan_definition_and_purpose",
        hints=[
            "Recall that a business plan is a strategic roadmap rather than a daily operational checklist.",
            "Consider why entrepreneurs present this document to commercial banks and potential equity partners.",
            "It sets out overall goals and the structural methods to achieve them over an extended timeframe.",
        ],
        misconception_tags=["confuses_business_plan_with_operational_checklist", "confuses_business_plan_with_tax_return"],
        svg_diagram=svg,
    )


def build_02_business_plan_components_alignment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"When evaluating the business plan of {company}, the executive committee must verify that functional components align seamlessly. "
        "Why is it essential that the financial plan directly reflects the targets established in the marketing and production plans?"
    )
    correct = "Because marketing expenditure and production capacity dictate projected revenues, operational costs, and working capital requirements."
    distractors = [
        "Because South African company law requires marketing budgets to equal exactly 50% of total factory equipment value.",
        "Because production targets must remain fixed regardless of whether marketing research identifies consumer demand.",
        "Because financial statements in a business plan are purely theoretical and do not impact capital allocation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Functional Plan Alignment", seed=seed)
    return make_6pillar_question(
        title="Business Plan: Functional Alignment",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Functional plans within a business plan are interdependent. The marketing plan forecasts sales volume and promotional costs, "
            "which dictates production scheduling and inventory needs. The financial plan translates these operations into cash flows, budgets, and capital requirements."
        ),
        subskill_id="02_business_plan_components_alignment",
        hints=[
            "Think about how advertising campaigns and manufacturing volume directly influence incoming revenue and expenses.",
            "Consider the role of the financial plan in validating whether operational plans are financially viable.",
            "All functional departments must be coordinated so cash flow projections match actual operating demands.",
        ],
        misconception_tags=["treats_functional_plans_in_isolation", "underestimates_financial_plan_interdependence"],
        svg_diagram=svg,
    )


def build_03_action_plan_definition_and_meaning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"To implement the strategic goals of {company}, {founder} is drafting an action plan. "
        "What is the precise definition and operational function of an action plan?"
    )
    correct = "A detailed checklist of specific sequential activities, designated responsibilities, resource allocations, and firm deadlines needed to execute business goals."
    distractors = [
        "An abstract corporate vision statement displayed in reception areas to motivate visiting stakeholders.",
        "A legally binding contract between suppliers and consumers outlining warranty claims and dispute litigation.",
        "A historical record of audited financial transactions completed over the preceding financial year.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Action Plan: Operational Definition",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "An action plan is an operational execution tool. It transforms high-level business plan goals into a structured checklist of specific activities, "
            "assigning who will do each task, by what deadline, with what resources, and how success will be measured."
        ),
        subskill_id="03_action_plan_definition_and_meaning",
        hints=[
            "Distinguish between broad long-term objectives and actionable daily/weekly execution steps.",
            "An action plan answers the questions: What must be done, who will do it, and by when?",
            "Look for the option that emphasizes specific tasks, responsibilities, resources, and deadlines.",
        ],
        misconception_tags=["confuses_action_plan_with_vision_statement", "confuses_action_plan_with_audited_financials"],
        svg_diagram=svg,
    )


def build_04_business_plan_vs_action_plan(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Management consultants reviewing {company} note that junior team leaders confuse the business plan with the action plan. "
        "Which comparison accurately highlights the distinction between a business plan and an action plan?"
    )
    correct = "A business plan defines overall enterprise goals, strategy, and feasibility; an action plan breaks those goals into operational, time-bound execution tasks."
    distractors = [
        "A business plan is prepared only after project completion; an action plan is drafted before the enterprise is conceived.",
        "A business plan is used exclusively by factory floor workers; an action plan is submitted to commercial banks for loans.",
        "A business plan contains only subjective opinions; an action plan contains only tax deduction schedules.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Business Plan vs Action Plan Distinction",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The business plan is strategic, comprehensive, and directional, articulating 'where the business wants to go' and its economic viability. "
            "The action plan is tactical, chronological, and operational, articulating 'how the team will get there' through assigned tasks and deadlines."
        ),
        subskill_id="04_business_plan_vs_action_plan",
        hints=[
            "Think of the business plan as the destination roadmap and the action plan as the step-by-step turn directions.",
            "Which document is shared with investors to demonstrate commercial viability?",
            "Which document is used weekly by project teams to track task milestones?",
        ],
        misconception_tags=["confuses_strategic_vision_with_tactical_execution", "inverts_business_and_action_plan_roles"],
        svg_diagram=svg,
    )


def build_05_action_plan_importance_time_management(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In executing a major expansion at {company}, why is an action plan indispensable for project time management?"
    )
    correct = "It establishes clear chronological start and completion dates for every activity, preventing schedule slippage and milestone delays."
    distractors = [
        "It eliminates the necessity for employees to record work hours or adhere to contractual working hours.",
        "It guarantees that all suppliers will deliver equipment without charging transportation or import tariffs.",
        "It automatically reduces factory utility electricity tariffs during national peak demand hours.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(current_week=3, seed=seed)
    return make_6pillar_question(
        title="Action Plan Importance: Time Management",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "An action plan establishes firm start and finish dates for each activity. By detailing timeframes and milestones in advance, "
            "it prevents procrastination, identifies schedule dependencies early, and ensures the project finishes on schedule."
        ),
        subskill_id="05_action_plan_importance_time_management",
        hints=[
            "Focus on how setting explicit deadlines affects employee delivery timelines.",
            "Consider the risks of attempting complex multi-stage projects without scheduled task durations.",
            "An action plan ensures tasks occur in logical sequence before target milestone dates.",
        ],
        misconception_tags=["assumes_action_plans_eliminate_external_costs", "underestimates_scheduling_discipline"],
        svg_diagram=svg,
    )


def build_06_action_plan_importance_prioritisation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"{founder} faces multiple competing tasks during the startup phase of {company}. "
        "How does an action plan assist project managers in prioritising activities effectively?"
    )
    correct = "It categorises activities by urgency, logical dependencies, and impact, ensuring critical-path prerequisites are completed before secondary tasks."
    distractors = [
        "It forces management to complete cosmetic branding tasks before addressing legal licensing and regulatory safety permits.",
        "It assigns equal priority to all tasks simultaneously so that team members can pick activities randomly.",
        "It delegates all high-cost activities to external subcontractors while internal staff only handle social media posts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_critical_path_network_svg(seed=seed)
    return make_6pillar_question(
        title="Action Plan Importance: Prioritisation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "An action plan enables prioritisation by illustrating prerequisite dependencies. Tasks that lie on the critical path or are prerequisite "
            "to multiple subsequent steps (e.g. securing regulatory licenses or site access) are prioritized over non-urgent, secondary activities."
        ),
        subskill_id="06_action_plan_importance_prioritisation",
        hints=[
            "Consider what happens if a team works on interior decor before securing building approvals.",
            "Prioritisation means ordering activities so prerequisites are cleared first.",
            "Critical tasks with zero float must take precedence over flexible tasks.",
        ],
        misconception_tags=["believes_all_tasks_have_equal_priority", "confuses_cosmetic_tasks_with_prerequisites"],
        svg_diagram=svg,
    )


def build_07_action_plan_importance_organisation_focus(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"A post-project review of {company} revealed high employee morale and minimal role ambiguity. "
        "How does an action plan foster organizational clarity and staff focus?"
    )
    correct = "By assigning specific roles, expected deliverables, and task ownership to designated individuals, eliminating duplicate effort and confusion."
    distractors = [
        "By allowing every employee to change their job description and compensation rate daily based on personal preference.",
        "By replacing all management oversight with automated social media notifications.",
        "By ensuring that employees work in isolation without needing to collaborate with other project members.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Task Distribution", seed=seed)
    return make_6pillar_question(
        title="Action Plan Importance: Organisational Focus",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "An action plan outlines exactly who is responsible for each deliverable. Clear task delegation gives employees focused objectives, "
            "promotes accountability, prevents duplication of work, and ensures everyone directs their energy towards shared project goals."
        ),
        subskill_id="07_action_plan_importance_organisation_focus",
        hints=[
            "Think about how defining clear responsibilities prevents two people from duplicating the same task.",
            "Focus on the benefits of role clarity and task ownership in team productivity.",
            "Employees work more productively when they know their specific deadlines and deliverables.",
        ],
        misconception_tags=["assumes_action_plans_isolate_workers", "overlooks_accountability_benefits"],
        svg_diagram=svg,
    )


def build_08_action_plan_importance_control_standards(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"During monthly operations meetings at {company}, project directors evaluate team performance against the action plan. "
        "In what way does the action plan serve as an effective managerial control tool?"
    )
    correct = "It provides predetermined milestone benchmarks and deadlines against which actual operational progress can be measured and corrected."
    distractors = [
        "It acts as a legal summons that automatically penalises underperforming employees with criminal sanctions.",
        "It replaces external auditing by eliminating the need to reconcile bank balances or inventory accounts.",
        "It prevents executive directors from modifying operational schedules under any market circumstances.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(current_week=4, seed=seed)
    return make_6pillar_question(
        title="Action Plan Importance: Managerial Control",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Management control requires comparing actual performance against planned performance. An action plan sets explicit standards "
            "(due dates, resource budgets, deliverable specifications). When variances occur, managers can identify bottlenecks and apply corrective measures."
        ),
        subskill_id="08_action_plan_importance_control_standards",
        hints=[
            "Recall the managerial function of control: setting standards, measuring performance, and correcting variances.",
            "How does having planned dates help managers spot that a project is falling behind schedule?",
            "Benchmarks in an action plan allow objective comparison between planned vs actual delivery.",
        ],
        misconception_tags=["confuses_managerial_control_with_punitive_sanctions", "assumes_plans_cannot_be_adjusted"],
        svg_diagram=svg,
    )


def build_09_action_plan_steps_strategic_planning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"{founder} is commencing Step 1 of the action planning process for {company}: Strategic Planning ('Know where you want to go'). "
        "What is the primary objective of this foundational step?"
    )
    correct = "Clarifying the long-term vision, core mission, and overarching strategic target of the venture before detailing individual tasks."
    distractors = [
        "Purchasing office stationery, furniture, and branded uniforms for immediate staff use.",
        "Calculating the exact daily fuel expenditure for individual delivery vehicles.",
        "Drafting individual employment dismissal letters for underperforming temporary workers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Strategic Vision", seed=seed)
    return make_6pillar_question(
        title="Action Plan Steps: Step 1 Strategic Planning",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Step 1 of drawing up an action plan is strategic planning: knowing where you want to go. Before enumerating daily tasks, "
            "entrepreneurs must clarify their destination, defining the strategic vision, market scope, and overarching goals of the initiative."
        ),
        subskill_id="09_action_plan_steps_strategic_planning",
        hints=[
            "Remember the famous quote: 'Plan your work and work your plan.'",
            "What must be established first before dividing work into minor operational tasks?",
            "Step 1 focuses on high-level strategic direction and long-term vision.",
        ],
        misconception_tags=["jumps_to_operational_tactics_before_strategy", "confuses_vision_with_procurement"],
        svg_diagram=svg,
    )


def build_10_action_plan_steps_measurable_goals(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In Step 2 of the action planning process, {company} must formulate measurable goals. "
        "Which of the following targets exemplifies a well-formulated measurable (SMART) project goal?"
    )
    correct = "Commission 12 solar-powered borehole pumps across target commercial farms by 30 November within a budget of R1.5 million."
    distractors = [
        "Improve customer happiness as much as possible at some point in the future whenever time permits.",
        "Become the most famous and beloved renewable technology brand in the Southern Hemisphere immediately.",
        "Encourage employees to try their best to work hard without setting specific completion deadlines.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Action Plan Steps: Step 2 Measurable Goals",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Step 2 requires creating measurable goals. A SMART goal has specific metrics (12 solar-powered pumps), a defined deadline (30 November), "
            "and a clear resource constraint (R1.5 million budget). Vague aspirations cannot be measured or tracked effectively."
        ),
        subskill_id="10_action_plan_steps_measurable_goals",
        hints=[
            "Recall SMART goal principles: Specific, Measurable, Achievable, Relevant, and Time-bound.",
            "Look for quantifiable numbers, explicit calendar deadlines, and budgetary limits.",
            "Avoid subjective, open-ended aspirations like 'do your best' or 'sometime in the future'.",
        ],
        misconception_tags=["accepts_vague_aspirations_as_goals", "ignores_quantifiable_metrics"],
        svg_diagram=svg,
    )


def build_11_action_plan_steps_listing_tasks(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"When executing Step 3 of drawing up an action plan ('List the tasks to be performed'), what must the project team at {company} do?"
    )
    correct = "Brainstorm and compile an exhaustive inventory of all activities that must be executed to achieve the defined project objective."
    distractors = [
        "Immediately pay all supplier invoices in advance before checking whether goods were delivered.",
        "Dismiss all external consultants and rely solely on informal personal advice from friends.",
        "Select the cheapest office furniture catalogue and order executive chairs for all board members.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Task Inventory", seed=seed)
    return make_6pillar_question(
        title="Action Plan Steps: Step 3 Listing Tasks",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Step 3 involves creating a comprehensive checklist of every task required to achieve the goal. "
            "This ensures that no critical preparatory, operational, or legal activities are overlooked before work commences."
        ),
        subskill_id="11_action_plan_steps_listing_tasks",
        hints=[
            "Focus on the requirement to compile a complete list of work tasks.",
            "What must be identified before you can divide large tasks into smaller components?",
            "Listing tasks requires enumerating all steps from commencement to project sign-off.",
        ],
        misconception_tags=["omits_prerequisite_tasks", "confuses_task_listing_with_procurement"],
        svg_diagram=svg,
    )


def build_12_action_plan_steps_task_decomposition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Step 4 of drawing up an action plan requires dividing large tasks into smaller, manageable parts. "
        f"How should {company} decompose the broad task 'Facility Setup' to ensure operational feasibility?"
    )
    correct = "Break it into discrete sub-tasks: (1) sign lease, (2) install electrical three-phase wiring, (3) install cold-room insulation, and (4) obtain health inspection certification."
    distractors = [
        "Assign the entire facility setup to a single junior intern with the instruction 'complete everything by Friday'.",
        "Rename the task 'Make the Facility Great' without identifying any individual engineering or licensing requirements.",
        "Delay all facility discussions until after the business has commenced full commercial manufacturing operations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Facility Decomposition", seed=seed)
    return make_6pillar_question(
        title="Action Plan Steps: Step 4 Task Decomposition",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Large tasks can overwhelm project teams and obscure progress. Step 4 breaks complex deliverables into smaller, discrete, "
            "and assignable work packages, making estimating time, calculating costs, and assigning responsibilities straightforward."
        ),
        subskill_id="12_action_plan_steps_task_decomposition",
        hints=[
            "Look for the option that breaks a general activity into specific sequential steps.",
            "Consider what individual physical and regulatory milestones make up a facility setup.",
            "Decomposition reduces complexity by dividing big tasks into bite-sized work packages.",
        ],
        misconception_tags=["treats_complex_deliverables_as_single_tasks", "delegates_broad_goals_without_breakdown"],
        svg_diagram=svg,
    )


def build_13_action_plan_steps_setting_deadlines(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In Step 5 of the action plan, {company} must establish deadlines for every activity. "
        "Which guideline ensures that project activity deadlines remain realistic and effective?"
    )
    correct = "Consulting experienced technicians, calculating realistic duration estimates, and incorporating contingency buffers for potential supply delays."
    distractors = [
        "Setting every activity deadline to 24 hours regardless of technical complexity to demonstrate extreme urgency.",
        "Allowing individual contractors to finish whenever they feel ready with zero target completion dates.",
        "Copying identical deadlines from an unrelated software development project without adjusting for physical construction times.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Action Plan Steps: Step 5 Setting Deadlines",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Deadlines must be realistic, achievable, and grounded in technical estimates. Setting arbitrary 24-hour targets causes failure, "
            "while open-ended timelines cause chronic delays. Realistic deadlines incorporate input from specialists and reasonable contingency buffers."
        ),
        subskill_id="13_action_plan_steps_setting_deadlines",
        hints=[
            "Consider how realistic estimates are derived from expert consultation.",
            "Think about the consequences of setting unachievable deadlines versus having no deadlines at all.",
            "Effective project planning balances urgency with realistic duration estimates and buffers.",
        ],
        misconception_tags=["believes_arbitrary_short_deadlines_drive_success", "ignores_contingency_buffers"],
        svg_diagram=svg,
    )


def build_14_action_plan_steps_visual_representation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Step 6 of drawing up an action plan involves creating a visual representation of the plan for {company}. "
        "Why is a visual representation (such as a Gantt chart or timeline) superior to a plain narrative text document?"
    )
    correct = "It enables project teams to see task durations, overlapping activities, dependencies, and critical deadlines at a glance."
    distractors = [
        "It eliminates the requirement for project managers to track expenditure or verify invoices.",
        "It prevents external stakeholders from asking questions regarding project costs or delays.",
        "It legally exempts the company from adhering to South African occupational health and safety standards.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Action Plan Steps: Step 6 Visual Representation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A visual representation maps the chronological passage of time and task relationships graphically. "
            "Team members can instantly observe which tasks run concurrently, where bottlenecks lie, and which milestones are approaching."
        ),
        subskill_id="14_action_plan_steps_visual_representation",
        hints=[
            "Think about how visual charts simplify complex scheduling information.",
            "Consider what a Gantt chart reveals that a 20-page text paragraph obscures.",
            "Visual tools illustrate sequence, duration, and dependencies simultaneously.",
        ],
        misconception_tags=["believes_visual_tools_are_purely_decorative", "confuses_visual_planning_with_legal_exemption"],
        svg_diagram=svg,
    )


def build_15_action_plan_steps_progress_monitoring(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"The final stage of action planning (Step 7) is 'Regularly check the progress'. "
        f"How should the project director at {company} implement this step effectively?"
    )
    correct = "Conduct scheduled progress audits, compare completed deliverables against planned milestones, and adjust resource allocations when deviations arise."
    distractors = [
        "Wait until the scheduled launch date arrives and inspect the site for the very first time.",
        "Discard the action plan after week 1 and allow each employee to improvise without supervision.",
        "Publicly discipline any team member whose supplier experienced an unforeseen national road freight strike.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(current_week=4, seed=seed)
    return make_6pillar_question(
        title="Action Plan Steps: Step 7 Progress Monitoring",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Monitoring progress is an ongoing dynamic control function. Regular review meetings enable managers to detect delays early, "
            "reallocate resources to bottleneck areas, resolve interdepartmental friction, and adjust deadlines before minor delays derail the whole project."
        ),
        subskill_id="15_action_plan_steps_progress_monitoring",
        hints=[
            "Recall that monitoring is continuous rather than an end-of-project post-mortem.",
            "What proactive actions should a project director take when a task falls behind schedule?",
            "Look for systematic auditing, milestone comparison, and constructive resource reallocation.",
        ],
        misconception_tags=["assumes_monitoring_only_happens_at_project_end", "ignores_active_remedial_measures"],
        svg_diagram=svg,
    )


def build_16_action_plan_key_questions_framework(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"When formulating the operational action plan for {company}, the planning team must answer eight core questions. "
        "Which pair of questions directly addresses accountability and financial feasibility?"
    )
    correct = "'Who is responsible?' and 'How much will it cost?'"
    distractors = [
        "'What is the corporate font?' and 'Which social media platform is trendiest?'",
        "'Where did the competitors study?' and 'Why is the economic climate unpredictable?'",
        "'Who designed the office wallpaper?' and 'When will the annual Christmas party occur?'",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Action Framework", seed=seed)
    return make_6pillar_question(
        title="Action Plan Framework: Key Operational Questions",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The eight fundamental questions of an action plan are: What, How, Who is responsible, When, Why, Where, What methodology, and How much will it cost. "
            "'Who is responsible?' establishes personal accountability, while 'How much will it cost?' establishes budgetary and financial feasibility."
        ),
        subskill_id="16_action_plan_key_questions_framework",
        hints=[
            "Identify which question assigns task ownership to an individual.",
            "Identify which question determines the financial budget required.",
            "Accountability corresponds to 'Who' and financial feasibility corresponds to 'How much'.",
        ],
        misconception_tags=["confuses_operational_questions_with_cosmetic_details", "overlooks_budgetary_accountability"],
        svg_diagram=svg,
    )


def build_17_project_definition_and_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"{company} frequently undertakes commercial ventures. "
        "Which statement accurately defines a 'business project' and its defining operational characteristics?"
    )
    correct = "A temporary, non-routine undertaking with a defined beginning and end, executed by a team to achieve a specific outcome within cost and time limits."
    distractors = [
        "A permanent, repetitive operational activity that continues unchanged indefinitely without deadlines or budgetary limits.",
        "An informal conversation between colleagues during a lunch break that produces no written documentation or commitments.",
        "A statutory annual general meeting of public company shareholders to vote on executive compensation packages.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Project Characteristics", seed=seed)
    return make_6pillar_question(
        title="Project Management: Project Definition",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A project is distinguished from routine operations by its temporary nature, specific start and end points, cross-functional team collaboration, "
            "and dedicated budget. It aims to deliver a unique product, service, or business outcome."
        ),
        subskill_id="17_project_definition_and_characteristics",
        hints=[
            "Distinguish between continuous routine operations (e.g. daily store opening) and a project.",
            "A project is temporary, has clear beginning and completion dates, and produces a unique result.",
            "It operates under specific scope, time, and financial constraints.",
        ],
        misconception_tags=["confuses_projects_with_routine_operations", "believes_projects_lack_time_limits"],
        svg_diagram=svg,
    )


def build_18_project_planning_steps_scope_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In the first step of project planning, {company} must 'Define the scope of the plan'. "
        "What does defining project scope entail in business practice?"
    )
    correct = "Determining the exact boundaries of the project, including its core purpose, specific deliverables, and the very first and final activities."
    distractors = [
        "Selecting the company's annual brand ambassadors and signing multi-year celebrity endorsement deals.",
        "Issuing public equity shares on the Johannesburg Stock Exchange (JSE) to raise unlimited capital.",
        "Drafting employee severance agreements prior to conducting initial staff interviews.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Scope Boundaries", seed=seed)
    return make_6pillar_question(
        title="Project Planning: Scope Definition",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Defining the scope establishes project parameters: what is included and what is explicitly excluded. "
            "It outlines the project purpose, key deliverables, and identifies the starting milestone and the concluding handover point."
        ),
        subskill_id="18_project_planning_steps_scope_definition",
        hints=[
            "Scope sets boundaries around what work will and will not be completed.",
            "It specifies what the purpose of the project is, and identifies the first and last activities.",
            "Clear scope prevents scope creep where unplanned work drains resources.",
        ],
        misconception_tags=["confuses_scope_with_public_share_issuance", "fails_to_set_project_boundaries"],
        svg_diagram=svg,
    )


def build_19_project_planning_steps_stakeholder_identification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"When executing a capital project at {company}, why must the project team identify all project stakeholders and supporters early?"
    )
    correct = "Because diverse stakeholders (clients, staff, regulators, suppliers) influence project success and their expectations must be managed."
    distractors = [
        "Because South African labour legislation requires company directors to invite all customers to board of director meetings.",
        "Because identifying supporters enables the company to legally avoid paying municipal zoning application fees.",
        "Because external suppliers will provide raw materials without charge if they are listed as project stakeholders.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Stakeholder Mapping", seed=seed)
    return make_6pillar_question(
        title="Project Planning: Stakeholder Identification",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Project stakeholders include customers, end-users, team members, contractors, and regulatory authorities. "
            "Identifying them early ensures their technical requirements are factored into specifications and prevents late opposition or legal stoppages."
        ),
        subskill_id="19_project_planning_steps_stakeholder_identification",
        hints=[
            "Who has a vested interest in the outcome or execution of a business project?",
            "Think about clients, workers, surrounding communities, and municipal regulators.",
            "Stakeholder engagement secures buy-in and aligns expectations from the start.",
        ],
        misconception_tags=["assumes_stakeholders_have_equal_legal_board_seats", "underestimates_stakeholder_impact"],
        svg_diagram=svg,
    )


def build_20_project_planning_steps_deliverables_identification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"A critical project planning step for {company} is 'Determine project deliverables'. "
        "Which of the following represents a concrete, verifiable project deliverable?"
    )
    correct = "A fully inspected and commissioned 50-vehicle cold storage facility certified by municipal environmental health inspectors."
    distractors = [
        "A vague feeling of general optimism shared among factory shift supervisors during a team lunch.",
        "An aspiration to work harder next year without specifying physical facility alterations.",
        "A collection of informal telephone discussions between managers regarding economic news.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Deliverables Spec", seed=seed)
    return make_6pillar_question(
        title="Project Planning: Deliverables Identification",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A project deliverable is a tangible, verifiable output produced by the project (e.g. an architectural blueprint, an operating system, "
            "or a certified physical facility). Deliverables can be inspected, tested, and handed over to clients."
        ),
        subskill_id="20_project_planning_steps_deliverables_identification",
        hints=[
            "Look for a concrete, tangible result that can be physically inspected or certified.",
            "Deliverables are specific outputs, not vague attitudes or general intentions.",
            "A deliverable must satisfy agreed quality standards upon completion.",
        ],
        misconception_tags=["confuses_deliverables_with_subjective_feelings", "fails_to_distinguish_outputs_from_intentions"],
        svg_diagram=svg,
    )


def build_21_project_planning_steps_roles_vs_persons(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"During project planning at {company}, the management consultant stresses: 'A project role is not identical to a specific person.' "
        "What is the operational rationale behind this project governance principle?"
    )
    correct = "A role defines specific duties and authority; separating it from individuals allows tasks to continue smoothly if personnel transfer or resign."
    distractors = [
        "It permits company directors to avoid paying employee wages by claiming tasks were performed by abstract roles.",
        "It requires every single employee in the organization to rotate through the CEO role every two weeks.",
        "It prevents project managers from giving direct feedback or performance evaluations to staff members.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Governance Roles", seed=seed)
    return make_6pillar_question(
        title="Project Planning: Roles vs Persons",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Defining roles (e.g. Quality Controller, Site Safety Officer) by their required skills and accountabilities ensures continuity. "
            "If an individual leaves or falls ill, another qualified person can step into that role without redesigning project workflows."
        ),
        subskill_id="21_project_planning_steps_roles_vs_persons",
        hints=[
            "Think about what happens to a project when a key employee resigns or takes sick leave.",
            "A role defines the job functions and responsibilities needed by the project.",
            "Separating roles from personalities ensures organizational stability and continuity.",
        ],
        misconception_tags=["assumes_roles_are_tied_permanently_to_individuals", "confuses_role_definition_with_evading_wages"],
        svg_diagram=svg,
    )


def build_22_project_planning_steps_activity_sequencing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"When breaking the project into activities at {company}, why must project planners examine task dependencies and sequence?"
    )
    correct = "Because predecessor tasks must be completed before successor tasks can begin, preventing costly work standstills."
    distractors = [
        "Because South African municipal building inspectors require construction workers to paint walls before digging building foundations.",
        "Because all activities in a project must occur simultaneously on the exact same calendar day.",
        "Because task sequencing allows companies to legally defer paying commercial supplier invoices indefinitely.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_critical_path_network_svg(seed=seed)
    return make_6pillar_question(
        title="Project Planning: Activity Sequencing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Activity sequencing identifies which tasks depend on earlier tasks (predecessors). For example, machinery cannot be installed "
            "until the factory foundation has cured. Proper sequencing prevents site standstills and wasted contractor hours."
        ),
        subskill_id="22_project_planning_steps_activity_sequencing",
        hints=[
            "Think about why you cannot paint a wall before the plaster has been applied and dried.",
            "Task dependencies dictate the logical, physical order of operations.",
            "Sequencing ensures prerequisite conditions are met before subsequent work begins.",
        ],
        misconception_tags=["believes_all_tasks_can_be_executed_simultaneously", "ignores_physical_and_logical_dependencies"],
        svg_diagram=svg,
    )


def build_23_project_planning_steps_time_estimation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In estimating activity durations for {company}, which methodology produces the most dependable timeframes?"
    )
    correct = "Consulting technical specialists, reviewing past comparable project performance data, and evaluating resource availability."
    distractors = [
        "Choosing random numbers that fit into a single calendar month to please executive shareholders.",
        "Allowing suppliers to take unlimited time with no contractual completion targets or penalty clauses.",
        "Assuming that doubling the number of workers instantly divides the technical drying time of concrete in half.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Project Planning: Time Estimation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Accurate time estimation requires analyzing the work volume, contractor productivity rates, and technical constraints "
            "(e.g. curing times, delivery lead times). Grounding estimates in historical data and expert judgment prevents unrealistic deadlines."
        ),
        subskill_id="23_project_planning_steps_time_estimation",
        hints=[
            "Look for the approach based on historical experience and technical consultation.",
            "Be cautious of the fallacy that adding workers instantly reduces technical processes linearly.",
            "Sound estimation relies on realistic resource productivity and supplier lead times.",
        ],
        misconception_tags=["believes_adding_workers_infinitely_speeds_up_tasks", "relies_on_wishful_thinking_over_data"],
        svg_diagram=svg,
    )


def build_24_project_planning_steps_milestone_setting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"The project schedule for {company} includes several milestones represented by diamond symbols on the Gantt chart. "
        "What is the specific nature and function of a project milestone?"
    )
    correct = "A zero-duration marker identifying the completion of a major deliverable, critical decision point, or project phase gate."
    distractors = [
        "A prolonged six-week continuous task requiring daily overtime labour from all factory workers.",
        "A financial penalty invoiced by commercial banks whenever equipment imports face port delays.",
        "An optional social gathering for administrative staff with no impact on project governance.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Project Planning: Milestone Setting",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A milestone is a project marker with zero duration. It does not represent work being done; rather, it flags that a significant "
            "stage has been achieved (e.g. 'Site Lease Signed' or 'Health Inspection Passed'), serving as a progress gate."
        ),
        subskill_id="24_project_planning_steps_milestone_setting",
        hints=[
            "Remember that a milestone represents an achievement point, not a duration of work.",
            "It has zero duration on a schedule (a point in time rather than a bar).",
            "Milestones mark key phase completions such as municipal approvals or commissioning sign-offs.",
        ],
        misconception_tags=["confuses_milestones_with_continuous_tasks", "assumes_milestones_have_extended_durations"],
        svg_diagram=svg,
    )


def build_25_project_planning_steps_accountability_mapping(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"{founder} insists on determining accountabilities and designating the person responsible for every decision at {company}. "
        "What major project risk does this practice mitigate?"
    )
    correct = "Diffusion of responsibility, where team members assume someone else is managing critical tasks, leading to unaddressed failures."
    distractors = [
        "The risk of the South African Reserve Bank increasing benchmark repo interest rates.",
        "The risk of inclement weather delaying international sea freight shipping across the Atlantic.",
        "The legal requirement to submit annual Employment Equity reports to the Department of Employment and Labour.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Accountability Matrix", seed=seed)
    return make_6pillar_question(
        title="Project Planning: Accountability Mapping",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "When accountability is unassigned, team members assume others will handle critical items, causing tasks to fall through the cracks. "
            "Explicit accountability mapping ensures that for every decision, one designated leader is answerable for successful delivery."
        ),
        subskill_id="25_project_planning_steps_accountability_mapping",
        hints=[
            "What happens in a team when everyone is nominally responsible for a task but no single person owns it?",
            "Diffusion of responsibility causes tasks to be neglected because 'everyone thought someone else did it'.",
            "Clear accountability fixes ownership and ensures active follow-through.",
        ],
        misconception_tags=["assumes_collective_responsibility_guarantees_action", "confuses_internal_accountability_with_macro_risks"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Registry Mapping 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_business_plan_definition_and_purpose": build_01_business_plan_definition_and_purpose,
    "02_business_plan_components_alignment": build_02_business_plan_components_alignment,
    "03_action_plan_definition_and_meaning": build_03_action_plan_definition_and_meaning,
    "04_business_plan_vs_action_plan": build_04_business_plan_vs_action_plan,
    "05_action_plan_importance_time_management": build_05_action_plan_importance_time_management,
    "06_action_plan_importance_prioritisation": build_06_action_plan_importance_prioritisation,
    "07_action_plan_importance_organisation_focus": build_07_action_plan_importance_organisation_focus,
    "08_action_plan_importance_control_standards": build_08_action_plan_importance_control_standards,
    "09_action_plan_steps_strategic_planning": build_09_action_plan_steps_strategic_planning,
    "10_action_plan_steps_measurable_goals": build_10_action_plan_steps_measurable_goals,
    "11_action_plan_steps_listing_tasks": build_11_action_plan_steps_listing_tasks,
    "12_action_plan_steps_task_decomposition": build_12_action_plan_steps_task_decomposition,
    "13_action_plan_steps_setting_deadlines": build_13_action_plan_steps_setting_deadlines,
    "14_action_plan_steps_visual_representation": build_14_action_plan_steps_visual_representation,
    "15_action_plan_steps_progress_monitoring": build_15_action_plan_steps_progress_monitoring,
    "16_action_plan_key_questions_framework": build_16_action_plan_key_questions_framework,
    "17_project_definition_and_characteristics": build_17_project_definition_and_characteristics,
    "18_project_planning_steps_scope_definition": build_18_project_planning_steps_scope_definition,
    "19_project_planning_steps_stakeholder_identification": build_19_project_planning_steps_stakeholder_identification,
    "20_project_planning_steps_deliverables_identification": build_20_project_planning_steps_deliverables_identification,
    "21_project_planning_steps_roles_vs_persons": build_21_project_planning_steps_roles_vs_persons,
    "22_project_planning_steps_activity_sequencing": build_22_project_planning_steps_activity_sequencing,
    "23_project_planning_steps_time_estimation": build_23_project_planning_steps_time_estimation,
    "24_project_planning_steps_milestone_setting": build_24_project_planning_steps_milestone_setting,
    "25_project_planning_steps_accountability_mapping": build_25_project_planning_steps_accountability_mapping,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

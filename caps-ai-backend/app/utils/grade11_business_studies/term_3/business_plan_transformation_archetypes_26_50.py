"""Grade 11 Business Studies - Term 3 - Topic 11: Transformation of a business plan into an action plan.
Archetypes 26–50: Resource calculations, Gantt charts, WBS, timelines, critical path, and plan transformation.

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
# Archetype Builders 26–50
# ---------------------------------------------------------------------------

def build_26_project_planning_steps_resource_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In planning the commercial project at {company}, why must planners calculate financial, human, and technical resources in advance?"
    )
    correct = "To ensure required specialist skills, machinery, and working capital are funded and on site before each project task commences."
    distractors = [
        "To guarantee that the company can pay zero corporate income tax to SARS for the next five years.",
        "To eliminate the need for the human resources department to issue employment contracts or comply with the BCEA.",
        "To allow project managers to spend company funds without tracking purchase orders or invoices.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Resource Matrix", seed=seed)
    return make_6pillar_question(
        title="Project Planning: Resource Calculation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Calculating resources ensures that every scheduled task has the necessary manpower (skilled personnel), "
            "technical assets (specialised machinery or software), and financial funds (working capital) available on time, preventing costly site stoppages."
        ),
        subskill_id="26_project_planning_steps_resource_calculation",
        hints=[
            "Consider the three primary resource types: financial (money), human (people/skills), and technical (equipment).",
            "What happens if workers arrive on site but the necessary machinery or materials have not been procured?",
            "Advance resource planning matches requirements with task schedules to prevent idle downtime.",
        ],
        misconception_tags=["ignores_technical_and_human_resource_prerequisites", "confuses_resource_planning_with_tax_avoidance"],
        svg_diagram=svg,
    )


def build_27_project_planning_steps_schedule_plotting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"The project planner at {company} has sequenced all activities and estimated durations. "
        "What is the next operational step in the project planning sequence?"
    )
    correct = "Plot the activity schedule into a planning tool (such as a Gantt chart or timeline) to establish a baseline visual schedule."
    distractors = [
        "Immediately commence construction without informing contractors or ordering materials.",
        "Cancel all future progress review meetings to avoid disturbing site engineers during work.",
        "Transfer all remaining company bank reserves to offshore speculative currency trading accounts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Project Planning: Schedule Plotting",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Once activities, durations, and dependencies are determined, they must be plotted into a planning tool (e.g. a Gantt chart). "
            "This creates an official schedule baseline against which future performance can be monitored and tracked."
        ),
        subskill_id="27_project_planning_steps_schedule_plotting",
        hints=[
            "Identify the planning step that converts written duration estimates into a visual schedule.",
            "Plotting activities into a Gantt chart establishes the official project timeline.",
            "This step must occur before physical execution begins.",
        ],
        misconception_tags=["jumps_to_execution_before_plotting_schedule", "confuses_schedule_plotting_with_currency_trading"],
        svg_diagram=svg,
    )


def build_28_project_planning_steps_execution_monitoring(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"During the project execution phase at {company}, why is maintaining rigorous records of all activities and expenditures critical?"
    )
    correct = "It establishes an audit trail, validates milestone completion for contractor payments, and provides data for variance control."
    distractors = [
        "It permits project managers to shred safety certificates once concrete foundations have dried.",
        "It eliminates the requirement for municipal inspectors to visit the physical business premises.",
        "It ensures that competitors cannot view the company's public advertisements in local newspapers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(current_week=4, seed=seed)
    return make_6pillar_question(
        title="Project Planning: Execution & Monitoring Records",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Accurate record-keeping provides proof of contractual milestone delivery, supports financial reconciliation and contractor progress payments, "
            "and documents any variations or delay notices needed if disputes arise."
        ),
        subskill_id="28_project_planning_steps_execution_monitoring",
        hints=[
            "Why do project managers keep written records and sign-off sheets for completed work?",
            "Think about financial auditing, contractor payment approvals, and resolving disputes.",
            "Records provide an objective audit trail of project execution.",
        ],
        misconception_tags=["underestimates_importance_of_project_records", "believes_records_replace_physical_inspections"],
        svg_diagram=svg,
    )


def build_29_project_planning_steps_communication_review(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Why must the project director of {company} communicate and review project progress systematically with all stakeholders?"
    )
    correct = "To maintain transparency, ensure alignment between interdependent teams, and address emerging bottlenecks collaboratively."
    distractors = [
        "To ensure that trade unions are legally prevented from bargaining for statutory workplace conditions.",
        "To conceal serious engineering cost overruns from company shareholders until after project sign-off.",
        "To replace written contracts with informal verbal promises that cannot be verified.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(current_week=3, seed=seed)
    return make_6pillar_question(
        title="Project Planning: Stakeholder Communication",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Regular project communication keeps all stakeholders (clients, management, technical teams) informed of progress, risks, and changes. "
            "Transparent reviews prevent misunderstandings, maintain team alignment, and enable prompt resolution of project bottlenecks."
        ),
        subskill_id="29_project_planning_steps_communication_review",
        hints=[
            "Consider why open communication with clients and suppliers prevents project misunderstandings.",
            "Progress reviews allow teams to identify issues early and coordinate responses.",
            "Transparency builds trust and keeps cross-functional teams working towards the same target.",
        ],
        misconception_tags=["assumes_communication_is_intended_to_conceal_delays", "believes_verbal_updates_replace_formal_reviews"],
        svg_diagram=svg,
    )


def build_30_gantt_chart_definition_and_structure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"The project manager at {company} introduces a Gantt chart to track venture deliverables. "
        "Which statement accurately describes the visual layout and structure of a standard Gantt chart?"
    )
    correct = "A horizontal bar chart displaying scheduled tasks on the vertical axis against chronological time intervals (days, weeks, or months) on the horizontal axis."
    distractors = [
        "A circular pie chart illustrating the percentage distribution of marketing expenses across print and radio channels.",
        "A multi-column balance sheet listing current assets against non-current liabilities.",
        "A geographical topography map depicting national road routes between provincial capital cities.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Gantt Chart: Definition & Structural Layout",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A Gantt chart is a specialized horizontal bar chart. The vertical (Y) axis lists all project activities, while the horizontal (X) axis represents time. "
            "Each task is illustrated by a horizontal bar whose position and length correspond to its scheduled start, duration, and completion dates."
        ),
        subskill_id="30_gantt_chart_definition_and_structure",
        hints=[
            "Identify what is plotted on the horizontal axis versus the vertical axis of a Gantt chart.",
            "Tasks are represented as horizontal bars spanning across time intervals.",
            "It is not a pie chart or a financial balance sheet.",
        ],
        misconception_tags=["confuses_gantt_chart_with_pie_chart", "confuses_gantt_chart_with_balance_sheet"],
        svg_diagram=svg,
    )


def build_31_gantt_chart_task_duration_representation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"When reading the Gantt chart for {company}, how do team leaders interpret the length and position of an individual horizontal bar?"
    )
    correct = "The start of the bar indicates the planned start date, its length indicates the task duration, and its end indicates the target finish date."
    distractors = [
        "The length of the bar represents the monetary salary paid to the individual employee responsible for the task.",
        "The position of the bar indicates the physical distance in kilometres between the factory and Durban Harbour.",
        "The length of the bar indicates the total number of customer complaints received during the preceding calendar month.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Gantt Chart: Task Duration Representation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "On a Gantt chart, the horizontal dimension strictly measures time. The left edge marks task commencement, "
            "the span (length) shows duration (e.g. 3 weeks), and the right edge marks planned completion."
        ),
        subskill_id="31_gantt_chart_task_duration_representation",
        hints=[
            "Recall that the horizontal axis represents time.",
            "The length of the bar directly corresponds to how long the activity takes to complete.",
            "It does not represent financial costs or geographic distances.",
        ],
        misconception_tags=["interprets_bar_length_as_monetary_cost", "confuses_temporal_span_with_physical_distance"],
        svg_diagram=svg,
    )


def build_32_gantt_chart_task_dependencies_overlaps(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In the Gantt chart of {company}, Task 3 ('Procure Capital Equipment') and Task 4 ('Staff Recruitment & Training') "
        "run concurrently across weeks 4 and 5. What does this visual overlap indicate to the project manager?"
    )
    correct = "These two activities are independent of each other and can be executed in parallel, saving overall project calendar time."
    distractors = [
        "A severe scheduling error has occurred because two business tasks must never happen at the same time.",
        "The project has been automatically cancelled by the Department of Trade, Industry and Competition.",
        "Both tasks must share a single physical computer workstation and cannot operate during normal business hours.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Gantt Chart: Overlapping Activities & Dependencies",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Overlapping bars in a Gantt chart illustrate parallel (concurrent) activities. Tasks that do not have prerequisite dependencies "
            "can proceed simultaneously, which compresses the total project duration compared to executing all tasks in strict sequence."
        ),
        subskill_id="32_gantt_chart_task_dependencies_overlaps",
        hints=[
            "Consider whether staff can be interviewed while machinery is being manufactured in another province.",
            "Overlapping bars demonstrate that activities run in parallel without blocking each other.",
            "Parallel scheduling reduces total project lead time.",
        ],
        misconception_tags=["believes_all_tasks_must_occur_in_strict_serial_sequence", "views_parallel_tasks_as_scheduling_errors"],
        svg_diagram=svg,
    )


def build_33_gantt_chart_milestones_and_progress(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"A review of the Gantt chart for {company} at Week 4 shows a vertical dashed status line, partial color fills on task bars, and a gold diamond. "
        "How should the project director interpret these visual indicators?"
    )
    correct = "The vertical line marks the current date, shaded portions represent percentage completion, and the diamond flags a critical zero-duration milestone."
    distractors = [
        "The dashed line marks the factory lunch break, and the diamond indicates where cash bonus payments will be hidden.",
        "The colors represent employee political party affiliations, and the diamond marks the CEO's office location.",
        "The chart indicates that all factory operations must permanently cease within 24 hours.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(current_week=4, seed=seed)
    return make_6pillar_question(
        title="Gantt Chart: Progress & Milestone Indicators",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Gantt charts incorporate progress tracking features: a 'current date' line illustrates where the project stands today, "
            "inner bar shading reveals the percentage of work completed, and milestone diamonds mark critical delivery gates."
        ),
        subskill_id="33_gantt_chart_milestones_and_progress",
        hints=[
            "Identify the standard symbol for a project milestone on a Gantt chart (diamond).",
            "What does an inner dark fill on a task bar represent? (Percentage complete).",
            "The vertical line provides an instant visual reference of actual progress against the calendar.",
        ],
        misconception_tags=["misinterprets_milestone_symbols", "fails_to_recognize_percentage_completion_fills"],
        svg_diagram=svg,
    )


def build_34_gantt_chart_advantages_in_business(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"The executive board of {company} commends the project manager for using Gantt charts across all company divisions. "
        "Which of the following is a key organizational advantage of using Gantt charts in business management?"
    )
    correct = "Provides a clear visual overview of scheduled timelines, highlights task dependencies, and simplifies progress communication across stakeholders."
    distractors = [
        "Guarantees that no raw material supplier will ever experience delivery delays or price inflation.",
        "Automatically calculates and files employee unemployment insurance fund (UIF) contributions with SARS.",
        "Allows junior employees to alter technical engineering specifications without consulting senior architects.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Gantt Chart: Business Advantages",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Gantt charts excel because they simplify complex project data into an accessible visual roadmap. "
            "They clarify durations, reveal task overlaps and dependencies, highlight critical paths, and foster alignment across diverse project contributors."
        ),
        subskill_id="34_gantt_chart_advantages_in_business",
        hints=[
            "Think about why managers prefer a visual timeline over a dense written document.",
            "Gantt charts provide immediate clarity on what needs to be done, when, and in what order.",
            "They serve as an intuitive communication tool for internal teams and external investors.",
        ],
        misconception_tags=["attributes_external_market_guarantees_to_gantt_charts", "confuses_visual_tools_with_statutory_payroll"],
        svg_diagram=svg,
    )


def build_35_gantt_chart_limitations_and_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"While Gantt charts offer significant advantages, project managers at {company} note certain limitations. "
        "What is a recognised operational limitation of Gantt charts in complex, large-scale projects?"
    )
    correct = "They can become excessively complex and unwieldy to maintain when projects involve hundreds of intricate dependencies and frequent schedule shifts."
    distractors = [
        "They are legally prohibited under South African company law for enterprises with more than 10 workers.",
        "They can only display financial figures in US dollars and cannot represent South African Rand (ZAR).",
        "They prevent project teams from using modern computers or electronic spreadsheets.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Gantt Chart: Limitations & Challenges",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A key limitation of Gantt charts is complexity scaling. For very large initiatives with hundreds of interlinked tasks, "
            "the chart can become cluttered and time-consuming to update, and may obscure the underlying resource constraints or total cost implications."
        ),
        subskill_id="35_gantt_chart_limitations_and_challenges",
        hints=[
            "Consider what happens to a visual bar chart when a project grows from 6 tasks to 800 tasks.",
            "Keeping a massive chart updated after every minor delay requires heavy administrative effort.",
            "Gantt charts can become cluttered and difficult to read without specialized software.",
        ],
        misconception_tags=["believes_gantt_charts_are_legally_banned", "assumes_visual_charts_have_zero_limitations"],
        svg_diagram=svg,
    )


def build_36_work_breakdown_structure_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In decomposing the total project scope for {company}, the operations director utilizes a Work Breakdown Structure (WBS). "
        "What is the core definition and purpose of a Work Breakdown Structure?"
    )
    correct = "A hierarchical decomposition of the total project scope into smaller, manageable project stages and deliverable-oriented work packages."
    distractors = [
        "A formal legal indictment served to employees who damage factory machinery during manufacturing shifts.",
        "A daily record of petty cash expenditures used exclusively to purchase coffee and refreshments for visitors.",
        "A promotional social media calendar outlining influencer marketing dates for product launches.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} WBS Overview", seed=seed)
    return make_6pillar_question(
        title="Work Breakdown Structure: Definition & Purpose",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A Work Breakdown Structure (WBS) divides the overall project into manageable sub-deliverables and work packages. "
            "It is hierarchical (Level 1 project, Level 2 major functions, Level 3 specific work packages), defining 100% of the project scope."
        ),
        subskill_id="36_work_breakdown_structure_definition",
        hints=[
            "Focus on the hierarchical decomposition of project scope.",
            "A WBS breaks a massive project into smaller, assignable work packages.",
            "It defines WHAT work must be done rather than WHEN it is scheduled.",
        ],
        misconception_tags=["confuses_wbs_with_petty_cash_records", "confuses_wbs_with_disciplinary_notices"],
        svg_diagram=svg,
    )


def build_37_wbs_four_step_decomposition_process(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"According to curriculum standards, developing an effective WBS at {company} requires four sequential steps. "
        "Which sequence correctly outlines the four main steps of the WBS process?"
    )
    correct = "1. Identify key task → 2. Subdivide into secondary tasks → 3. Breakdown each secondary task with detail → 4. Check for logic and sequence."
    distractors = [
        "1. Discard project budget → 2. Hire random contractors → 3. Order furniture → 4. Issue press release.",
        "1. Check sequence → 2. Pay invoices → 3. Disband project team → 4. Identify initial problem.",
        "1. Rent premises → 2. Terminate staff contracts → 3. Calculate taxes → 4. Formulate corporate vision.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} 4-Step WBS Process", seed=seed)
    return make_6pillar_question(
        title="WBS: 4-Step Decomposition Process",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The four canonical steps of creating a WBS are: (1) Identify the key overall task, (2) Subdivide the key task into secondary functional tasks, "
            "(3) Breakdown each secondary task into detailed, actionable work packages, and (4) Verify the logical sequence, completeness, and level of detail."
        ),
        subskill_id="37_wbs_four_step_decomposition_process",
        hints=[
            "Start with identifying the overarching key task at the top.",
            "Follow through subdivision into secondary tasks and detailed sub-tasks.",
            "The final step is always a quality check for logical sequence and completeness.",
        ],
        misconception_tags=["inverts_wbs_decomposition_sequence", "omits_final_logical_check_step"],
        svg_diagram=svg,
    )


def build_38_wbs_levels_and_work_packages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In the WBS diagram of {company}, Level 1 represents the final project outcome, Level 2 represents major deliverables, "
        "and Level 3 represents discrete work packages. What essential rule governs the relationship between parent and child levels?"
    )
    correct = "The 100% Rule: The work packages at Level 3 must collectively account for 100% of the scope of their parent deliverable at Level 2, with zero omissions."
    distractors = [
        "The 50% Rule: Lower-level packages should only account for half the work, leaving the rest to informal worker improvisation.",
        "The Equal Cost Rule: Every work package across all branches must cost the identical monetary amount down to the exact Cent.",
        "The Random Allocation Rule: Sub-tasks should be assigned by lottery draw regardless of technical department competence.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} 100% Rule Hierarchy", seed=seed)
    return make_6pillar_question(
        title="WBS: Hierarchy & The 100% Rule",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The fundamental governing principle of a WBS is the 100% Rule. The child elements beneath any parent task must represent 100% "
            "of the scope required to achieve that parent task—nothing more, nothing less. This guarantees completeness and prevents scope creep."
        ),
        subskill_id="38_wbs_levels_and_work_packages",
        hints=[
            "Recall the 100% Rule in project scope decomposition.",
            "Sub-tasks must collectively encompass all the work required for the parent deliverable.",
            "No necessary tasks should be omitted and no unauthorized work should be added.",
        ],
        misconception_tags=["assumes_packages_must_have_identical_budgets", "ignores_the_100_percent_scope_rule"],
        svg_diagram=svg,
    )


def build_39_wbs_advantages_and_logical_flow(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Why is developing a thorough WBS an indispensable foundation before creating an action plan at {company}?"
    )
    correct = "It ensures all project components are logically structured, making resource allocation, cost budgeting, and task delegation comprehensive and reliable."
    distractors = [
        "It eliminates the need to pay commercial bank interest on approved project loans.",
        "It automatically completes all physical manufacturing operations overnight using artificial intelligence.",
        "It relieves company directors of any legal obligation to submit annual financial reports to CIPC.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} WBS Benefits", seed=seed)
    return make_6pillar_question(
        title="WBS: Operational Advantages",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A WBS provides structural clarity. By decomposing a massive venture into manageable chunks, planners can accurately estimate costs, "
            "assign responsibilities, prevent forgotten activities, and build a dependable schedule without overlooking critical deliverables."
        ),
        subskill_id="39_wbs_advantages_and_logical_flow",
        hints=[
            "Consider what happens when project managers try to budget without a clear list of all work packages.",
            "A WBS establishes the exhaustive scope baseline needed for budgeting and scheduling.",
            "It structures complex work logically so nothing is omitted.",
        ],
        misconception_tags=["attributes_miraculous_automation_to_wbs", "confuses_structural_planning_with_statutory_exemptions"],
        svg_diagram=svg,
    )


def build_40_wbs_vs_gantt_chart_comparison(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"A trainee project coordinator at {company} asks: 'How does a WBS differ from a Gantt chart?' "
        "Which statement provides the most accurate and insightful distinction?"
    )
    correct = "A WBS decomposes WHAT work must be done into hierarchical deliverables; a Gantt chart schedules WHEN and in what sequence those tasks are executed over time."
    distractors = [
        "A WBS is used only for marketing campaigns, while a Gantt chart is used only by certified accountants for auditing.",
        "A WBS displays time in months, while a Gantt chart cannot measure time under any circumstances.",
        "A WBS is a legal contract with trade unions, while a Gantt chart is an internal suggestion box.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="WBS vs Gantt Chart: Core Distinction",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The distinction is between SCOPE and TIME. The WBS defines the total project scope hierarchically (what must be delivered), "
            "independent of time. The Gantt chart takes those WBS tasks and plots them against a calendar axis (when each task starts, runs, and finishes)."
        ),
        subskill_id="40_wbs_vs_gantt_chart_comparison",
        hints=[
            "Remember: WBS = WHAT (scope hierarchy); Gantt chart = WHEN (temporal schedule).",
            "A WBS does not have a time axis; a Gantt chart has a calendar time axis.",
            "The WBS provides the inputs (tasks) that are then scheduled on the Gantt chart.",
        ],
        misconception_tags=["assumes_wbs_and_gantt_charts_are_identical", "inverts_scope_and_temporal_functions"],
        svg_diagram=svg,
    )


def build_41_timeline_definition_and_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"For presenting an executive overview of upcoming venture milestones at {company}, the CEO recommends using a project timeline. "
        "What are the defining characteristics of a project timeline?"
    )
    correct = "A clean, linear visual display arranging significant project events and target completion dates in chronological sequence along a line."
    distractors = [
        "A complex matrix that calculates the depreciation rate of motor vehicles using the diminishing balance method.",
        "A detailed table listing the home addresses and emergency contact numbers of all temporary construction laborers.",
        "A 300-page narrative novel detailing the biographies of historical South African entrepreneurs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Timelines: Definition & Characteristics",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A timeline is a visual planning tool that displays significant events, milestones, and target completion dates in chronological order along a linear scale. "
            "It gives stakeholders a quick, intuitive sense of what key events must happen and by what dates."
        ),
        subskill_id="41_timeline_definition_and_characteristics",
        hints=[
            "Think of a line with dates and milestone events plotted chronologically from left to right.",
            "Timelines are clean, neat, and visually simple.",
            "They show target completion dates in sequential order.",
        ],
        misconception_tags=["confuses_timeline_with_depreciation_schedules", "confuses_timeline_with_personnel_records"],
        svg_diagram=svg,
    )


def build_42_timeline_advantages_and_milestone_tracking(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Why do project leaders at {company} find timelines particularly advantageous when briefing external clients and non-technical staff?"
    )
    correct = "Because timelines present key dates and milestone checkpoints in a simple, highly readable format that avoids confusing technical clutter."
    distractors = [
        "Because timelines legally prevent clients from withholding payments even if deliverables are defective.",
        "Because timelines eliminate the need for the enterprise to obtain commercial building permits from the municipality.",
        "Because timelines ensure that raw material costs remain permanently frozen regardless of inflation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Timelines: Advantages & Milestone Tracking",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Timelines provide high-level clarity. For external stakeholders and clients who do not need to track daily work packages or technical dependencies, "
            "a timeline communicates major milestone dates and target completions clearly and effectively."
        ),
        subskill_id="42_timeline_advantages_and_milestone_tracking",
        hints=[
            "Consider why a simple visual is easier for non-technical stakeholders to digest than an 80-row spreadsheet.",
            "Timelines highlight key dates without overwhelming viewers with technical detail.",
            "They communicate the overarching chronological journey of the project.",
        ],
        misconception_tags=["assumes_timelines_confer_legal_payment_rights", "overlooks_high_level_communication_benefits"],
        svg_diagram=svg,
    )


def build_43_timeline_vs_gantt_chart_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In assessing planning tools, how does a basic timeline differ significantly from a Gantt chart at {company}?"
    )
    correct = "A timeline shows events and dates marked along a line without showing task durations; a Gantt chart depicts task durations as horizontal bars."
    distractors = [
        "A timeline is only drawn by hand on chalkboard, while a Gantt chart is only stored on government tax servers.",
        "A timeline shows employee overtime hours, while a Gantt chart shows raw material chemical formulas.",
        "A timeline shows past historical centuries, while a Gantt chart only plans events occurring within the next 60 seconds.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(seed=seed)
    return make_6pillar_question(
        title="Timeline vs Gantt Chart Distinction",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "under standard South African principles definitions, a timeline illustrates the passage of time and points in time (due dates or milestone events), "
            "but does not illustrate task durations. A Gantt chart explicitly depicts task durations and overlaps through horizontal bars."
        ),
        subskill_id="43_timeline_vs_gantt_chart_distinction",
        hints=[
            "Does a simple timeline show how many weeks a task takes as a bar, or does it mark key points in time?",
            "A Gantt chart illustrates task duration (start to finish bars).",
            "A timeline marks chronological points along a passage of time.",
        ],
        misconception_tags=["believes_timelines_show_task_durations_like_gantt_bars", "misunderstands_curriculum_definitions"],
        svg_diagram=svg,
    )


def build_44_project_manager_financial_budgeting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"A competent project manager at {company} prepares projected financial cash flows and allocates budgets to each work package. "
        "Why is budget allocation directly linked to the action plan schedule?"
    )
    correct = "Because cash outflows must be synchronized with task commencement and supplier milestone payments to prevent liquidity crises."
    distractors = [
        "Because South African banks require companies to spend all loan capital on the first day of project commencement.",
        "Because linking budgets to schedules guarantees that no equipment will require repairs or maintenance.",
        "Because project managers are legally required to distribute equal cash bonuses to all employees every Friday.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Budget Phasing", seed=seed)
    return make_6pillar_question(
        title="Project Planning: Budget Allocation & Cash Phasing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Capital expenditures (e.g. paying for machinery imports or contractor progress claims) occur at specific stages of the project. "
            "Synchronizing the project schedule with financial cash flow projections ensures the business has liquid funds available when bills fall due."
        ),
        subskill_id="44_project_manager_financial_budgeting",
        hints=[
            "Think about cash flow timing: you cannot pay contractors if funds are not released when milestones are completed.",
            "Budget phasing matches capital availability with scheduled task expenses.",
            "Preventing liquidity shortages requires aligning cash outflows with project milestones.",
        ],
        misconception_tags=["assumes_project_funding_is_spent_all_at_once", "ignores_cash_flow_timing_risks"],
        svg_diagram=svg,
    )


def build_45_project_manager_risk_contingency_planning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"When developing the project plan for {company}, the project manager creates a risk register and contingency buffer. "
        "What is the strategic purpose of proactive risk management and contingency planning in project execution?"
    )
    correct = "Identifying potential disruptions (e.g. port delays, load shedding) in advance and formulating mitigation strategies and schedule buffers."
    distractors = [
        "Guaranteeing that no external economic crisis will affect the South African currency exchange rate.",
        "Allowing the enterprise to eliminate all property and business insurance policies to save operating costs.",
        "Ensuring that project directors are never required to communicate bad news to company shareholders.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_critical_path_network_svg(seed=seed)
    return make_6pillar_question(
        title="Project Management: Risk & Contingency Planning",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Projects face unforeseen hazards such as load shedding, supply chain bottlenecks, or extreme weather. "
            "A proactive project manager identifies potential failure modes, estimates their likelihood and impact, and embeds contingency time and funds to manage them."
        ),
        subskill_id="45_project_manager_risk_contingency_planning",
        hints=[
            "Consider what unexpected events could disrupt a construction or business launch in South Africa.",
            "Proactive risk management plans alternative options before an emergency occurs.",
            "Contingency buffers provide time and financial safety nets to absorb shocks.",
        ],
        misconception_tags=["assumes_risk_management_eliminates_all_external_crises", "views_insurance_as_redundant"],
        svg_diagram=svg,
    )


def build_46_critical_path_identification_and_float(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In analyzing the Activity-on-Node network diagram for {company}, the engineers evaluate the 'Critical Path'. "
        "What is the critical path, and what does having 'zero float' mean for the activities located upon it?"
    )
    correct = "The longest sequence of dependent activities through the project; activities on it have zero float, meaning any delay directly delays the final completion date."
    distractors = [
        "The shortest and least expensive task in the project that can be delayed by six months without consequence.",
        "A designated pedestrian walkway inside the factory where employees must wear high-visibility protective clothing.",
        "The legal route that commercial transport delivery vehicles must follow when driving through residential suburbs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_critical_path_network_svg(seed=seed)
    return make_6pillar_question(
        title="Critical Path Analysis: Definition & Float",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The Critical Path is the sequence of dependent tasks that determines the minimum total project duration. "
            "Tasks on this path have zero float (no slack time). If any critical path task is delayed by even one day, the entire project completion date is pushed back by one day."
        ),
        subskill_id="46_critical_path_identification_and_float",
        hints=[
            "Look for the longest path of dependent tasks that dictates total project duration.",
            "Zero float means there is zero spare time or slack: any slippage delays the overall finish date.",
            "It is not a physical walkway in a warehouse.",
        ],
        misconception_tags=["confuses_critical_path_with_physical_factory_walkway", "assumes_critical_path_has_slack_time"],
        svg_diagram=svg,
    )


def build_47_corrective_action_schedule_slippage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"During Week 4 of project implementation at {company}, a critical-path task ('Capital Equipment Installation') "
        "falls 5 days behind schedule due to transport delays. What is the most effective corrective managerial action?"
    )
    correct = "Apply project compression techniques (such as authorised overtime or reallocating technicians from non-critical tasks with float) to recover lost time."
    distractors = [
        "Conceal the delay from executive directors and hope that calendar dates adjust themselves automatically.",
        "Immediately terminate all factory technicians and re-advertise positions across national newspapers.",
        "Permanently cancel the venture and sell all half-assembled equipment as scrap metal.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(current_week=4, seed=seed)
    return make_6pillar_question(
        title="Project Control: Corrective Action for Slippage",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "When a critical activity slips, managers must take corrective action to recover time (fast-tracking or crashing). "
            "This involves reallocating personnel from non-critical activities that have spare float, or authorizing double shifts/overtime to bring the critical path back on schedule."
        ),
        subskill_id="47_corrective_action_schedule_slippage",
        hints=[
            "How can a project manager speed up a delayed critical activity?",
            "Look for productive resource reallocation from tasks that have slack (float) or adding targeted shifts.",
            "Constructive remedial action recovers schedule slippage without rash cancellations.",
        ],
        misconception_tags=["ignores_schedule_slippage_hoping_it_resolves_itself", "resorts_to_destructive_cancellations"],
        svg_diagram=svg,
    )


def build_48_transforming_marketing_plan_into_action(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"The business plan of {company} specifies: 'Achieve 25% brand awareness in the regional commercial sector within 4 months.' "
        "Which operational action table entry correctly converts this strategic marketing goal into an actionable task?"
    )
    correct = "Task: 'Launch targeted B2B digital and trade-journal campaign'; Responsible: Marketing Manager; Deadline: 15 October; Deliverable: 50 qualified commercial leads."
    distractors = [
        "Task: 'Hope for goodwill'; Responsible: Entire universe; Deadline: When convenient; Deliverable: General pleasant feelings.",
        "Task: 'Order coffee mugs'; Responsible: Receptionist; Deadline: 2 years later; Deliverable: Ceramic cups in kitchen.",
        "Task: 'Complain about economic inflation'; Responsible: Managing Director; Deadline: Immediate; Deliverable: Social media rants.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Marketing Transformation", seed=seed)
    return make_6pillar_question(
        title="Plan Transformation: Marketing Action Conversion",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Transforming a business plan goal into an action plan requires specific operational parameters: "
            "(1) a clear task description, (2) a designated responsible person, (3) a firm calendar deadline, and (4) a measurable, verifiable deliverable."
        ),
        subskill_id="48_transforming_marketing_plan_into_action",
        hints=[
            "Look for all four components of an action plan table: Task, Responsibility, Deadline, and Deliverable.",
            "The task must directly support the marketing objective.",
            "Avoid vague, unassigned, or open-ended entries.",
        ],
        misconception_tags=["accepts_vague_operational_entries", "omits_designated_responsibility_or_deadline"],
        svg_diagram=svg,
    )


def build_49_transforming_operations_finance_into_action(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"The financial section of {company}'s business plan states: 'Secure R2.5 million commercial equipment asset financing.' "
        "Which sequence of operational action tasks correctly executes this financial objective?"
    )
    correct = "1. Finalise audited financial projections → 2. Compile credit application dossier → 3. Present to development finance institutions → 4. Sign term sheet."
    distractors = [
        "1. Spend money immediately on luxury vehicles → 2. Apply for bank loan after default → 3. Close enterprise bank account.",
        "1. Issue unbacked promissory notes to street vendors → 2. Demand immediate cash handouts from municipal council.",
        "1. Refuse to disclose company revenue to lenders → 2. Threaten litigation against loan credit committees.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_work_breakdown_structure_tree_svg(project_title=f"{company} Finance Transformation", seed=seed)
    return make_6pillar_question(
        title="Plan Transformation: Financial Action Conversion",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Securing major asset financing requires systematic execution: preparing realistic audited financial projections, "
            "assembling the credit dossier, submitting applications to commercial lenders or development agencies (e.g. IDC/NEF), and executing the final loan agreement."
        ),
        subskill_id="49_transforming_operations_finance_into_action",
        hints=[
            "What professional steps must a company take to secure a multi-million Rand commercial loan?",
            "Start with financial projections and formal credit documentation.",
            "Follow through formal application, due diligence, and term sheet signing.",
        ],
        misconception_tags=["assumes_commercial_financing_is_obtained_without_documentation", "ignores_prerequisite_financial_projections"],
        svg_diagram=svg,
    )


def build_50_master_action_plan_synthesis_evaluation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_PROJECT_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"In a master strategic review, {founder} synthesizes the transformation of {company}'s business plan into an action plan. "
        "Which holistic principle ensures that a business plan successfully transitions into a thriving, sustainable commercial reality?"
    )
    correct = "Rigorous decomposition of strategic goals into measurable action tasks, visual schedule tracking, disciplined progress audits, and dynamic resource control."
    distractors = [
        "Filing the printed business plan in an executive cabinet and allowing staff to operate with zero schedules or performance targets.",
        "Relying entirely on government subsidies while ignoring product quality, customer service, and market competition.",
        "Assigning all project responsibilities to external suppliers while internal management ceases operational oversight.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_gantt_chart_timeline_svg(current_week=4, seed=seed)
    return make_6pillar_question(
        title="Master Action Plan Synthesis & Evaluation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Strategic success requires bridging the gap between vision and reality. Transforming a business plan into an action plan means "
            "decomposing long-term goals into clear tasks, utilizing visual tools (Gantt charts, WBS, timelines), establishing accountabilities, and actively monitoring progress."
        ),
        subskill_id="50_master_action_plan_synthesis_evaluation",
        hints=[
            "Consider the complete chain from strategic vision to daily operational discipline.",
            "Success requires goals, task decomposition, visual scheduling, and active progress monitoring.",
            "Look for the comprehensive answer that integrates planning tools with active managerial control.",
        ],
        misconception_tags=["believes_a_business_plan_executes_itself_without_action_planning", "neglects_ongoing_managerial_control"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Registry Mapping 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_project_planning_steps_resource_calculation": build_26_project_planning_steps_resource_calculation,
    "27_project_planning_steps_schedule_plotting": build_27_project_planning_steps_schedule_plotting,
    "28_project_planning_steps_execution_monitoring": build_28_project_planning_steps_execution_monitoring,
    "29_project_planning_steps_communication_review": build_29_project_planning_steps_communication_review,
    "30_gantt_chart_definition_and_structure": build_30_gantt_chart_definition_and_structure,
    "31_gantt_chart_task_duration_representation": build_31_gantt_chart_task_duration_representation,
    "32_gantt_chart_task_dependencies_overlaps": build_32_gantt_chart_task_dependencies_overlaps,
    "33_gantt_chart_milestones_and_progress": build_33_gantt_chart_milestones_and_progress,
    "34_gantt_chart_advantages_in_business": build_34_gantt_chart_advantages_in_business,
    "35_gantt_chart_limitations_and_challenges": build_35_gantt_chart_limitations_and_challenges,
    "36_work_breakdown_structure_definition": build_36_work_breakdown_structure_definition,
    "37_wbs_four_step_decomposition_process": build_37_wbs_four_step_decomposition_process,
    "38_wbs_levels_and_work_packages": build_38_wbs_levels_and_work_packages,
    "39_wbs_advantages_and_logical_flow": build_39_wbs_advantages_and_logical_flow,
    "40_wbs_vs_gantt_chart_comparison": build_40_wbs_vs_gantt_chart_comparison,
    "41_timeline_definition_and_characteristics": build_41_timeline_definition_and_characteristics,
    "42_timeline_advantages_and_milestone_tracking": build_42_timeline_advantages_and_milestone_tracking,
    "43_timeline_vs_gantt_chart_distinction": build_43_timeline_vs_gantt_chart_distinction,
    "44_project_manager_financial_budgeting": build_44_project_manager_financial_budgeting,
    "45_project_manager_risk_contingency_planning": build_45_project_manager_risk_contingency_planning,
    "46_critical_path_identification_and_float": build_46_critical_path_identification_and_float,
    "47_corrective_action_schedule_slippage": build_47_corrective_action_schedule_slippage,
    "48_transforming_marketing_plan_into_action": build_48_transforming_marketing_plan_into_action,
    "49_transforming_operations_finance_into_action": build_49_transforming_operations_finance_into_action,
    "50_master_action_plan_synthesis_evaluation": build_50_master_action_plan_synthesis_evaluation,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

"""Grade 10 Business Studies Term 3 Topic 14: Presentation of Business Information.
Archetypes 01 to 25.

Subskills:
01_verbal_vs_non_verbal_presentations
02_business_report_purpose_and_importance
03_guidelines_for_effective_business_reports
04_business_report_structure_and_components
05_executive_summary_purpose_and_drafting
06_business_memo_internal_communication
07_visual_aids_definition_and_selection_criteria
08_data_tables_structure_and_comparisons
09_bar_graphs_categorical_comparisons
10_line_graphs_temporal_trends_and_patterns
11_pie_charts_proportions_and_percentages
12_flow_charts_process_and_decision_mapping
13_illustrations_and_conceptual_diagrams
14_handouts_purpose_and_distribution_timing
15_flip_charts_and_interactive_newsprint
16_posters_and_public_information_displays
17_slides_design_principles_and_legibility
18_slide_layout_contrast_and_the_six_by_six_rule
19_data_projector_setup_and_visual_clarity
20_interactive_whiteboards_and_smartboards
21_video_conferencing_and_remote_presentations
22_video_media_integration_in_presentations
23_audio_visual_aids_advantages_and_impact
24_visual_aids_limitations_and_avoiding_overload
25_misleading_visual_aids_and_data_manipulation
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .presentation_common import (
    ENTERPRISE_PRESENTATION_BANK,
    build_audience_feedback_model_svg,
    build_presentation_stages_timeline_svg,
    build_visual_aid_selection_matrix_svg,
    make_6pillar_question,
)


def archetype_01_verbal_vs_non_verbal_presentations(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 4: Delivery", seed=seed)

    question_text = (
        f"{enterprise['presenter']} is addressing the board of directors at {enterprise['name']} in {enterprise['location']}. "
        f"Which statement correctly differentiates between a verbal and a non-verbal business presentation?"
    )
    correct = (
        "A verbal presentation is delivered orally through spoken words and voice inflection, whereas a non-verbal presentation conveys information through written reports, handouts, charts, and posters."
    )
    distractors = [
        "A verbal presentation relies strictly on silent printed documents, while a non-verbal presentation consists entirely of live spoken speech.",
        "Verbal presentations are illegal in South African corporate boardrooms, whereas non-verbal presentations require unanimous shareholder approval.",
        "There is no distinction, as South African commercial law defines all business communication as non-verbal by default.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="01_verbal_vs_non_verbal_presentations",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A verbal presentation is delivered orally through speech (involving verbal content, vocal inflection, and visual cues). "
            "A non-verbal presentation transfers information using written business reports, handouts, printed charts, diagrams, and posters."
        ),
        diagram_svg=svg,
        hints=[
            "Verbal means spoken or oral communication.",
            "Non-verbal refers to written documents, visual handouts, and charts without spoken commentary.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["inverted_verbal_non_verbal_definitions", "assuming_verbal_only_means_written_words"],
        difficulty="easy",
    )


def archetype_02_business_report_purpose_and_importance(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 1: Planning", seed=seed)

    question_text = (
        f"Management at {enterprise['name']} requires an annual report on '{enterprise['topic']}'. "
        f"What is the primary importance of a business report within an enterprise?"
    )
    correct = (
        "It provides a critical, factual analysis of operational performance to inform executive decision-making and enable investigation of issues."
    )
    distractors = [
        "It acts as an informal social greeting card sent to competing businesses on public holidays.",
        "It permanently replaces the company's legal registration certificate with the CIPC.",
        "It serves solely to entertain employees during annual staff holiday parties without containing business data.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="02_business_report_purpose_and_importance",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A business report is an indispensable management tool. It presents factual, timely data analyzing business performance, "
            "evaluates functional challenges, and equips executives with actionable evidence for strategic decision-making."
        ),
        diagram_svg=svg,
        hints=[
            "Business reports guide executive decision-making with factual evidence.",
            "Think about analyzing business performance and identifying solutions.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["trivializing_business_reports_as_entertainment", "confusing_business_reports_with_statutory_cipc_registration"],
        difficulty="easy",
    )


def archetype_03_guidelines_for_effective_business_reports(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 1: Planning", seed=seed)

    question_text = (
        f"{enterprise['presenter']} is drafting a formal business report for {enterprise['name']}. "
        f"Which guideline should be followed to ensure the report is clear and effective?"
    )
    correct = (
        "Determine the target audience and scope, write concisely using simple language, structure data with visual aids, and proofread thoroughly."
    )
    distractors = [
        "Use dense, highly obscure legal jargon and avoid all headings, paragraphs, or bullet points.",
        "Include as many unverified rumors as possible and deliberately omit table borders and numbers.",
        "Print the entire document in handwritten cursive script using neon green ink on unlined paper.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="03_guidelines_for_effective_business_reports",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Effective report writing guidelines require: establishing clear scope and audience, writing concisely with plain grammar, "
            "using meaningful visual aids (tables/graphs), proofreading for errors, and obtaining peer review before publication."
        ),
        diagram_svg=svg,
        hints=[
            "Good business reports prioritize clarity, audience awareness, and conciseness.",
            "Visual aids, clear structure, and proofreading improve effectiveness.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_complex_jargon_equals_professionalism", "neglecting_proofreading_and_audience_tailoring"],
        difficulty="easy",
    )


def archetype_04_business_report_structure_and_components(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 1: Planning", seed=seed)

    question_text = (
        f"{enterprise['name']} is standardizing its corporate reporting templates. "
        f"Which sequence correctly reflects the standard formal structure of a comprehensive business report?"
    )
    correct = (
        "Title Page -> Table of Contents -> Executive Summary -> Introduction & Scope -> Findings & Analysis -> Conclusions & Recommendations."
    )
    distractors = [
        "Recommendations -> Title Page -> Unsorted Data Scrapbook -> Table of Contents -> Conclusion -> Executive Summary.",
        "Table of Contents -> Disciplinary Warnings -> Incomplete Calculations -> Title Page -> Random Photographs.",
        "Executive Summary -> Recommendations -> Title Page -> Unverified Complaints -> Final Invoice.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="04_business_report_structure_and_components",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A standard formal business report follows a logical hierarchy: Title Page, Table of Contents, Executive Summary, "
            "Introduction (terms of reference/scope), Body (findings and factual analysis), and Concluding section (conclusions and actionable recommendations)."
        ),
        diagram_svg=svg,
        hints=[
            "Reports begin with a title page and table of contents.",
            "Findings and analysis precede conclusions, which lead directly into recommendations.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["inverted_report_structure", "placing_recommendations_before_factual_findings"],
        difficulty="medium",
    )


def archetype_05_executive_summary_purpose_and_drafting(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 1: Planning", seed=seed)

    question_text = (
        f"A 50-page technical evaluation of '{enterprise['topic']}' at {enterprise['name']} includes a two-page executive summary. "
        f"What is the primary function of an executive summary in a business report?"
    )
    correct = (
        "Providing a concise synopsis of the report's purpose, key findings, conclusions, and core recommendations for busy executive decision-makers."
    )
    distractors = [
        "Listing the personal home addresses and private cellphone numbers of all junior factory workers.",
        "Providing an exhaustive, word-for-word reprint of every single page of the full technical appendix.",
        "Serving as a binding legal contract that automatically fires the department head if read by an external auditor.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="05_executive_summary_purpose_and_drafting",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "An executive summary condenses a lengthy report into a standalone overview. It highlights the problem, method, critical findings, "
            "and recommendations, allowing senior executives to understand the core message without reading the entire document."
        ),
        diagram_svg=svg,
        hints=[
            "Executives often lack time to read 50-page reports.",
            "An executive summary captures the essential points, findings, and recommendations in 1-2 pages.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["confusing_executive_summary_with_raw_appendix", "misinterpreting_executive_summary_as_confidential_staff_register"],
        difficulty="easy",
    )


def archetype_06_business_memo_internal_communication(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 1: Planning", seed=seed)

    question_text = (
        f"The operations director at {enterprise['name']} needs to notify all department supervisors of a revised safety procedure. "
        f"Why is an internal business memorandum (memo) suitable for this communication?"
    )
    correct = (
        "It provides a short, concise, and structured written internal record containing explicit headings (To, From, Date, Subject) for organizational tracking."
    )
    distractors = [
        "It is broadcast over national radio frequencies to reach commercial competitors.",
        "It legally transfers personal company debts to individual employees upon signature.",
        "It replaces the need for any formal employment contracts or payroll records.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="06_business_memo_internal_communication",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A business memorandum (memo) is used for brief internal written communication within an organization. It features standardized "
            "header fields (To, From, Date, Subject) and conveys directives, policy changes, or announcements clearly and concisely."
        ),
        diagram_svg=svg,
        hints=[
            "Memos are internal written messages within the business.",
            "Notice the standard format: To, From, Date, Subject.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["confusing_internal_memos_with_external_broadcasts", "misidentifying_memos_as_debt_contracts"],
        difficulty="easy",
    )


def archetype_07_visual_aids_definition_and_selection_criteria(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Visual Aids", seed=seed)

    question_text = (
        f"{enterprise['presenter']} is selecting visual support aids for a presentation on '{enterprise['topic']}'. "
        f"What should be the primary criterion when selecting visual aids?"
    )
    correct = (
        "Choosing aids that match the audience's background, enhance understanding of complex concepts, and directly support the core presentation objectives."
    )
    distractors = [
        "Selecting the most complicated, animated 3D graphics possible to intentionally confuse the audience.",
        "Using visual aids solely to eliminate the need for the speaker to ever speak or make eye contact.",
        "Displaying visual aids that are completely unrelated to the topic to test audience alertness.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="07_visual_aids_definition_and_selection_criteria",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Visual aids must serve the communication message. The presenter must consider audience background, venue size, "
            "equipment availability, and whether the aid clarifies complex data without causing visual overload or distraction."
        ),
        diagram_svg=svg,
        hints=[
            "Visual aids support the speaker; they do not replace the speaker.",
            "They must match the audience profile and clarify difficult information.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["using_visuals_as_a_distraction_or_crutch", "ignoring_audience_demographics_in_visual_selection"],
        difficulty="easy",
    )


def archetype_08_data_tables_structure_and_comparisons(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Tables & Spreadsheets", seed=seed)

    question_text = (
        f"{enterprise['presenter']} wants to compare monthly fuel consumption across {rng.randint(3, 6)} different delivery depots. "
        f"Why is a structured table an appropriate visual aid for this information?"
    )
    correct = (
        "It arranges exact numerical figures systematically into labeled rows and columns, enabling precise side-by-side comparison."
    )
    distractors = [
        "It converts numerical data into abstract musical melodies that play through venue speakers.",
        "It guarantees that fuel prices across all South African provinces will remain fixed for 50 years.",
        "It conceals all numbers behind cartoon drawings to prevent stakeholders from evaluating costs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="08_data_tables_structure_and_comparisons",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A table is a grid of rows and columns designed to organize detailed numerical or categorical data systematically, "
            "enabling audiences to examine exact values and draw direct side-by-side comparisons."
        ),
        diagram_svg=svg,
        hints=[
            "Tables organize data into rows and columns.",
            "They are ideal when exact figures and structured side-by-side comparisons are needed.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["confusing_tables_with_audio_media", "overlooking_tabular_comparative_utility"],
        difficulty="easy",
    )


def archetype_09_bar_graphs_categorical_comparisons(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Bar & Line Graphs", seed=seed)

    question_text = (
        f"At {enterprise['name']}, sales revenue across four distinct regional branches must be presented visually. "
        f"Why is a bar graph particularly well-suited for displaying this data?"
    )
    correct = (
        "It uses proportional rectangular bars to compare discrete categorical figures clearly, making relative size differences instantly visible."
    )
    distractors = [
        "It displays continuous multi-decade continuous temperature changes across ocean currents.",
        "It guarantees that underperforming branches will be granted automatic government bailouts.",
        "It operates as a legal deed of transfer for commercial real estate properties.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="09_bar_graphs_categorical_comparisons",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Bar graphs represent data using vertical or horizontal rectangular bars whose lengths are proportional to values. "
            "They excel at comparing discrete categories (such as regional sales, product lines, or departmental costs)."
        ),
        diagram_svg=svg,
        hints=[
            "Bar graphs use rectangular bars to compare distinct categories.",
            "They allow quick visual comparison of values across groups.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["confusing_bar_graphs_with_continuous_trend_lines", "misattributing_legal_status_to_statistical_graphs"],
        difficulty="easy",
    )


def archetype_10_line_graphs_temporal_trends_and_patterns(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Bar & Line Graphs", seed=seed)

    question_text = (
        f"{enterprise['name']} needs to demonstrate monthly sales fluctuations over a continuous 12-month period. "
        f"Which visual aid is best suited to illustrate changes and trends over time?"
    )
    correct = (
        "A line graph connecting plotted data points, clearly showing upward or downward trends over the continuous timeline."
    )
    distractors = [
        "A pie chart showing five static percentage wedges without any time axis.",
        "A printed flyer containing only decorative cartoons of smiling factory employees.",
        "An architectural floor blueprint of the company's employee washrooms.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="10_line_graphs_temporal_trends_and_patterns",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A line graph plots continuous data points joined by line segments over time (days, months, years). "
            "It is the optimal visual tool for tracking patterns, cyclical fluctuations, and historical trends over a specified period."
        ),
        diagram_svg=svg,
        hints=[
            "Tracking changes over time requires a continuous timeline.",
            "Line graphs connect data points across an X-axis representing time.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["using_static_pie_charts_for_time_series_data", "ignoring_temporal_tracking_properties_of_line_graphs"],
        difficulty="easy",
    )


def archetype_11_pie_charts_proportions_and_percentages(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Pie Charts & Infographics", seed=seed)

    question_text = (
        f"The financial officer at {enterprise['name']} is illustrating how total annual operating expenditure is divided "
        f"across salaries, rent, utilities, and raw materials. Why is a pie chart ideal for this presentation?"
    )
    correct = (
        "It depicts a single circular total (100%) divided into proportional slices, showing each expense category as a percentage of the whole."
    )
    distractors = [
        "It displays a chronological sequence of manufacturing steps along a continuous timeline.",
        "It serves as a legal substitute for filing the statutory annual return with SARS.",
        "It is designed exclusively to track second-by-second fluctuations in currency exchange rates.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="11_pie_charts_proportions_and_percentages",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A pie chart is a circular graph divided into sectors representing proportions of a whole (100%). "
            "It is best used when demonstrating how an entire budget or market share is distributed among a limited number of components."
        ),
        diagram_svg=svg,
        hints=[
            "Pie charts represent parts of a whole (slices adding up to 100%).",
            "Think of budget breakdowns and percentage allocations.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["using_pie_charts_for_process_flows", "assuming_pie_charts_track_continuous_time_series"],
        difficulty="easy",
    )


def archetype_12_flow_charts_process_and_decision_mapping(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Flow Charts & Diagrams", seed=seed)

    question_text = (
        f"{enterprise['name']} is introducing a new customer return and refund procedure. "
        f"Why is a flow chart the most effective visual aid for explaining this process to staff?"
    )
    correct = (
        "It maps sequential steps and decision branches using connected shapes and arrows, clearly showing how actions progress from start to finish."
    )
    distractors = [
        "It displays the company's balance sheet assets in alphabetical order.",
        "It calculates compound interest amortisation on commercial vehicle lease agreements.",
        "It provides a decorative photographic portrait of the company founder's private residence.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="12_flow_charts_process_and_decision_mapping",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Flow charts use standardized geometric symbols (rectangles for steps, diamonds for decision points, arrows for flow) "
            "to visually communicate processes, workflows, and conditional decision paths step by step."
        ),
        diagram_svg=svg,
        hints=[
            "Flow charts illustrate step-by-step procedures and decision trees.",
            "Arrows connect boxes and decision diamonds.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["confusing_flow_charts_with_balance_sheets", "misinterpreting_process_diagrams"],
        difficulty="easy",
    )


def archetype_13_illustrations_and_conceptual_diagrams(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Flow Charts & Diagrams", seed=seed)

    question_text = (
        f"In a technical presentation at {enterprise['name']}, the engineering team uses simplified illustrations and diagrams. "
        f"What is the main advantage of using illustrations and conceptual diagrams in a business presentation?"
    )
    correct = (
        "They clarify abstract concepts, visualize product components, reinforce brand messaging, and make complex ideas easier to grasp."
    )
    distractors = [
        "They eliminate the need for the enterprise to manufacture physical products before selling them.",
        "They permanently exempt the business from health and safety inspections by the Department of Labour.",
        "They replace the requirement for formal written employment contracts with factory workers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="13_illustrations_and_conceptual_diagrams",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Illustrations, pictures, and diagrams provide visual points of reference. They help bridge the gap between technical language "
            "and audience understanding, making conceptual ideas tangible and memorable."
        ),
        diagram_svg=svg,
        hints=[
            "Illustrations help people visualize what words alone cannot easily convey.",
            "Think about simplifying complex ideas and clarifying concepts.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_illustrations_exempt_statutory_duties", "trivializing_diagrams_as_useless_decorations"],
        difficulty="easy",
    )


def archetype_14_handouts_purpose_and_distribution_timing(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Visual Aids", seed=seed)

    question_text = (
        f"{enterprise['presenter']} is deciding when to distribute printed summary handouts during a presentation for {enterprise['name']}. "
        f"What is the recommended guideline regarding the distribution of handouts?"
    )
    correct = (
        "Distribute them at the end of the presentation (or clearly instruct the audience when to refer to them) to prevent attendees from reading ahead and ignoring the speaker."
    )
    distractors = [
        "Throw all handouts across the room into the audience during the first 10 seconds of the presentation.",
        "Require attendees to sign a 20-year non-disclosure agreement before handing out a 1-page agenda.",
        "Never distribute written handouts under any circumstances because South African corporate law bans paper in meetings.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="14_handouts_purpose_and_distribution_timing",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Handouts provide a written summary for future reference. Distributing them at the conclusion (or at a designated time) "
            "prevents the audience from rustling paper, reading ahead, and losing focus on the presenter's spoken message."
        ),
        diagram_svg=svg,
        hints=[
            "If handouts are distributed too early, what will the audience do instead of listening?",
            "They will read ahead and stop paying attention to the presenter.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["ignoring_audience_distraction_from_early_handouts", "misunderstanding_the_role_of_printed_handouts"],
        difficulty="medium",
    )


def archetype_15_flip_charts_and_interactive_newsprint(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Visual Aids", seed=seed)

    question_text = (
        f"During a strategy brainstorming session at {enterprise['name']}, the facilitator uses a flip chart (newsprint). "
        f"What is a primary advantage of utilizing a flip chart during collaborative business meetings?"
    )
    correct = (
        "It allows spontaneous recording of audience ideas, fosters active group participation, and requires no electricity or digital software."
    )
    distractors = [
        "It automatically backs up all spoken thoughts into a secure military satellite database.",
        "It can be seen clearly by 50,000 spectators in an open outdoor soccer stadium.",
        "It replaces the need for any subsequent implementation or financial budgeting.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="15_flip_charts_and_interactive_newsprint",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Flip charts (newsprint pads on easels) are low-tech, flexible tools ideal for small group workshops and brainstorming. "
            "They capture participant ideas live, can be torn off and displayed on walls, and operate independently of electrical power."
        ),
        diagram_svg=svg,
        hints=[
            "Flip charts are used interactively with markers in workshops.",
            "They encourage brainstorming, capture ideas live, and don't need electricity.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["attributing_digital_features_to_analog_flipcharts", "overestimating_flipchart_visibility_in_massive_stadiums"],
        difficulty="easy",
    )


def archetype_16_posters_and_public_information_displays(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Visual Aids", seed=seed)

    question_text = (
        f"{enterprise['name']} is designing public workplace safety posters to display across its production plant. "
        f"Which design principle makes an informational poster effective?"
    )
    correct = (
        "Using bold headlines, prominent imagery, brief impactful text, and high color contrast to deliver messages quickly from a distance."
    )
    distractors = [
        "Filling the poster with 5,000 words of tiny 6-point font describing the history of world civil law.",
        "Using pale gray text on a white background so that only people with magnifying glasses can read it.",
        "Hiding the poster behind heavy machinery storage crates in a dark, unlit basement corridor.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="16_posters_and_public_information_displays",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Posters are large public visual displays meant to catch passing attention. Effective posters rely on bold headings, "
            "clear visuals, high visual contrast, and minimal text to convey an immediate, memorable message from a distance."
        ),
        diagram_svg=svg,
        hints=[
            "Posters are viewed by people walking past.",
            "They must be readable from a distance with bold text and strong visuals.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["treating_posters_like_dense_legal_contracts", "neglecting_distance_readability_in_poster_design"],
        difficulty="easy",
    )


def archetype_17_slides_design_principles_and_legibility(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Audio-Visual / Slides", seed=seed)

    question_text = (
        f"{enterprise['presenter']} is creating digital presentation slides (e.g. PowerPoint). "
        f"Which guideline ensures that slides remain professional and easy to read?"
    )
    correct = (
        "Use consistent, legible fonts, contrasting text and background colors, logical bullet points, and avoid overcrowding slides with excessive text."
    )
    distractors = [
        "Include 15 different clashing decorative fonts and animated flashing clip-art on every slide.",
        "Copy and paste entire chapters of technical textbooks verbatim in tiny, unformatted text blocks.",
        "Use dark navy blue text against a pitch-black background to create an aura of corporate mystery.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="17_slides_design_principles_and_legibility",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Professional slide design emphasizes clarity and minimalism: standard legible sans-serif fonts (e.g. Arial, Calibri), "
            "strong color contrast (dark text on light background or vice versa), structured bullet points, and ample white space."
        ),
        diagram_svg=svg,
        hints=[
            "Slides should be easy for audience members in the back row to read.",
            "Think about font consistency, color contrast, and uncluttered layout.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["overloading_slides_with_text_walls", "using_excessive_confusing_animations_and_fonts"],
        difficulty="easy",
    )


def archetype_18_slide_layout_contrast_and_the_six_by_six_rule(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Audio-Visual / Slides", seed=seed)

    question_text = (
        f"In professional presentation design, speakers often follow the '6x6 Rule' when formatting text slides. "
        f"What does the '6x6 Rule' advise?"
    )
    correct = (
        "Limit each slide to a maximum of six bullet lines, with no more than six words per line, to keep content concise and readable."
    )
    distractors = [
        "Include exactly six different languages and six competing corporate logos on every slide.",
        "Ensure the presentation lasts for six consecutive days with six hours of speaking per day.",
        "Require every attendee to bring six personal character references before entering the room.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="18_slide_layout_contrast_and_the_six_by_six_rule",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The 6x6 rule is a widely recognized presentation guideline: no more than 6 bullet points per slide, "
            "and no more than 6 words per bullet line. It forces brevity and prevents slides from becoming overwhelming text blocks."
        ),
        diagram_svg=svg,
        hints=[
            "The 6x6 rule limits text density on presentation slides.",
            "Think: maximum 6 bullet points, maximum 6 words per line.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["confusing_slide_rules_with_presentation_duration", "misinterpreting_text_brevity_guidelines"],
        difficulty="medium",
    )


def archetype_19_data_projector_setup_and_visual_clarity(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Audio-Visual / Slides", seed=seed)

    question_text = (
        f"{enterprise['presenter']} arrives at the presentation venue 45 minutes before the meeting to set up a digital data projector. "
        f"Why is this pre-presentation check essential?"
    )
    correct = (
        "To test cable compatibility, verify image focus and screen alignment, check room lighting, and ensure the presentation displays smoothly."
    )
    distractors = [
        "To disassemble the projector's internal optical lens using personal pocket knives.",
        "To secretly lock the venue doors so that arriving board members cannot enter the room.",
        "To delete all backup files from the presenter's laptop computer before the audience arrives.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="19_data_projector_setup_and_visual_clarity",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Pre-presentation technical checks ensure that the data projector connects properly with the laptop, the display resolution "
            "is calibrated, the image is focused and legible from the back of the room, and backup cables/adapters are on hand."
        ),
        diagram_svg=svg,
        hints=[
            "Technical issues with projectors can ruin a presentation if not caught early.",
            "Testing cables, focus, screen size, and lighting ahead of time prevents delays.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_technology_never_fails", "neglecting_pre_presentation_equipment_testing"],
        difficulty="easy",
    )


def archetype_20_interactive_whiteboards_and_smartboards(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Audio-Visual / Slides", seed=seed)

    question_text = (
        f"{enterprise['name']} equips its executive boardroom with an interactive whiteboard (Smartboard). "
        f"What is a distinct operational capability of an interactive whiteboard compared to a standard projection screen?"
    )
    correct = (
        "It features a touch-sensitive surface allowing the presenter to write notes, manipulate digital content on-screen, and save annotations collaboratively."
    )
    distractors = [
        "It operates without any electricity, software, or computer connection whatsoever.",
        "It automatically deducts 10% from the salary of any attendee who asks a challenging question.",
        "It acts as a physical security barrier that prevents union shop stewards from entering the building.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="20_interactive_whiteboards_and_smartboards",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "An interactive whiteboard (Smartboard) combines computer display with direct touch input. Users can navigate software, "
            "annotate documents live using digital ink, highlight points directly on the board, and save and email the annotated output to participants."
        ),
        diagram_svg=svg,
        hints=[
            "Smartboards allow direct touch interaction and live writing on the screen.",
            "You can manipulate files and save real-time annotations.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_smartboards_are_just_passive_whiteboards", "confusing_smartboards_with_security_systems"],
        difficulty="easy",
    )


def archetype_21_video_conferencing_and_remote_presentations(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Audio-Visual / Slides", seed=seed)

    question_text = (
        f"{enterprise['presenter']} is delivering a financial presentation to regional directors in Cape Town, Durban, and Johannesburg "
        f"simultaneously using video conferencing software (e.g. MS Teams, Zoom). What is a primary business benefit of video conferencing?"
    )
    correct = (
        "It enables real-time face-to-face audiovisual communication and screen sharing across multiple locations without incurring travel costs or travel time."
    )
    distractors = [
        "It guarantees that all participating directors will automatically agree with every management proposal.",
        "It exempts the enterprise from all South African corporate tax and financial accounting requirements.",
        "It replaces the need for any company internet connection, webcams, or computer hardware.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="21_video_conferencing_and_remote_presentations",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Video conferencing connects distributed teams in real time using audio, video, and screen-sharing tools. "
            "It slashes travel expenditures, saves managerial transit time, and allows instant cross-regional collaboration."
        ),
        diagram_svg=svg,
        hints=[
            "Video conferencing links people in different cities without physical travel.",
            "Consider the savings in flight/hotel costs and travel time.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_virtual_meetings_guarantee_unanimous_consensus", "believing_video_conferencing_requires_no_internet"],
        difficulty="easy",
    )


def archetype_22_video_media_integration_in_presentations(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Audio-Visual / Slides", seed=seed)

    question_text = (
        f"In a marketing pitch for {enterprise['name']}, the presenter embeds a 60-second video clip showing customers "
        f"using the product. How does integrating short video clips enhance a business presentation?"
    )
    correct = (
        "It engages both sight and sound, breaks monotony, provides authentic real-world demonstration, and powerfully captures audience attention."
    )
    distractors = [
        "It allows the presenter to leave the auditorium permanently and go home while the audience watches TV.",
        "It legally forces every viewer to purchase 1,000 shares in the enterprise immediately.",
        "It replaces the need for any corporate product warranties or consumer safety standards.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="22_video_media_integration_in_presentations",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Short video clips are powerful multi-sensory aids. They stimulate both auditory and visual senses, offer dynamic proof "
            "of product performance, refresh audience energy, and reinforce complex arguments with emotional resonance."
        ),
        diagram_svg=svg,
        hints=[
            "Videos appeal to both seeing and hearing (audio-visual).",
            "They capture attention, demonstrate real actions, and break presentation monotony.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["using_video_as_an_excuse_to_abandon_the_presentation", "overestimating_video_legal_compulsion"],
        difficulty="easy",
    )


def archetype_23_audio_visual_aids_advantages_and_impact(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Audio-Visual / Slides", seed=seed)

    question_text = (
        f"{enterprise['name']} invests in modern audio-visual technology for its training division. "
        f"Which statement accurately summarizes the core educational and communication advantage of audio-visual aids?"
    )
    correct = (
        "They reinforce spoken information through visual and auditory channels, boosting audience comprehension and long-term retention of key concepts."
    )
    distractors = [
        "They eliminate the need for the speaker to possess any knowledge or subject matter understanding.",
        "They guarantee that every attendee will achieve 100% in subsequent professional licensing exams without studying.",
        "They convert all business discussions into legally binding national statutes without parliamentary debate.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="23_audio_visual_aids_advantages_and_impact",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Research in human cognitive processing demonstrates that information presented through dual sensory modalities (visual and auditory) "
            "is understood more deeply, processed more rapidly, and retained in memory far longer than spoken words alone."
        ),
        diagram_svg=svg,
        hints=[
            "Audio-visual aids appeal to both eyes and ears.",
            "Multi-sensory learning improves understanding and long-term memory.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_visual_aids_substitute_for_speaker_expertise", "believing_audiovisuals_guarantee_effortless_mastery"],
        difficulty="easy",
    )


def archetype_24_visual_aids_limitations_and_avoiding_overload(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Visual Aids", seed=seed)

    question_text = (
        f"During a presentation at {enterprise['name']}, a presenter displays {rng.randint(60, 90)} complex graphs in 20 minutes. "
        f"What is a recognized disadvantage or hazard of using excessive visual aids?"
    )
    correct = (
        "It causes cognitive information overload, confuses attendees, and distracts attention away from the speaker's core message."
    )
    distractors = [
        "It automatically causes the laptop computer to catch fire due to excessive graphic processing.",
        "It forces the South African Revenue Service to audit the personal tax returns of all attendees.",
        "It grants the presenter diplomatic immunity from South African traffic fines.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="24_visual_aids_limitations_and_avoiding_overload",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Excessive visual aids (chart overload, text-heavy slides, too many animations) overwhelm the audience's mental capacity. "
            "Listeners become fatigued trying to decipher complex graphics and miss the presenter's key strategic takeaways."
        ),
        diagram_svg=svg,
        hints=[
            "Too much of a good thing can be harmful in presentations.",
            "Displaying too many complex charts overwhelms and confuses listeners.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["believing_more_graphs_always_equals_better_presentations", "ignoring_cognitive_load_limitations"],
        difficulty="easy",
    )


def archetype_25_misleading_visual_aids_and_data_manipulation(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Bar & Line Graphs", seed=seed)

    question_text = (
        f"An analyst at {enterprise['name']} prepares a bar graph where the vertical Y-axis begins at R{rng.randint(85, 95)} million "
        f"instead of zero, making a minor 2% sales gain look like a massive 500% surge. What ethical presentation risk does this illustrate?"
    )
    correct = (
        "Misleading graphic scaling that distorts data proportionality, creating false impressions and manipulating stakeholder interpretation."
    )
    distractors = [
        "A recognized statutory accounting convention mandated by the South African Companies Act.",
        "An innovative artistic technique that automatically improves the physical durability of factory machinery.",
        "A mandatory procedure required by the Johannesburg Stock Exchange for all listed enterprises.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="25_misleading_visual_aids_and_data_manipulation",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Trunkated or distorted graph axes (such as non-zero baselines or uneven intervals) visually exaggerate or downplay trends, "
            "misleading the audience. Ethical presentation standards require honest, proportionate visual representation of data."
        ),
        diagram_svg=svg,
        hints=[
            "Starting a vertical graph axis away from zero can distort visual perception.",
            "It makes small changes look huge, misleading decision-makers.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_graphic_manipulation_is_acceptable_marketing", "disregarding_ethical_truthfulness_in_reporting"],
        difficulty="medium",
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_verbal_vs_non_verbal_presentations": archetype_01_verbal_vs_non_verbal_presentations,
    "02_business_report_purpose_and_importance": archetype_02_business_report_purpose_and_importance,
    "03_guidelines_for_effective_business_reports": archetype_03_guidelines_for_effective_business_reports,
    "04_business_report_structure_and_components": archetype_04_business_report_structure_and_components,
    "05_executive_summary_purpose_and_drafting": archetype_05_executive_summary_purpose_and_drafting,
    "06_business_memo_internal_communication": archetype_06_business_memo_internal_communication,
    "07_visual_aids_definition_and_selection_criteria": archetype_07_visual_aids_definition_and_selection_criteria,
    "08_data_tables_structure_and_comparisons": archetype_08_data_tables_structure_and_comparisons,
    "09_bar_graphs_categorical_comparisons": archetype_09_bar_graphs_categorical_comparisons,
    "10_line_graphs_temporal_trends_and_patterns": archetype_10_line_graphs_temporal_trends_and_patterns,
    "11_pie_charts_proportions_and_percentages": archetype_11_pie_charts_proportions_and_percentages,
    "12_flow_charts_process_and_decision_mapping": archetype_12_flow_charts_process_and_decision_mapping,
    "13_illustrations_and_conceptual_diagrams": archetype_13_illustrations_and_conceptual_diagrams,
    "14_handouts_purpose_and_distribution_timing": archetype_14_handouts_purpose_and_distribution_timing,
    "15_flip_charts_and_interactive_newsprint": archetype_15_flip_charts_and_interactive_newsprint,
    "16_posters_and_public_information_displays": archetype_16_posters_and_public_information_displays,
    "17_slides_design_principles_and_legibility": archetype_17_slides_design_principles_and_legibility,
    "18_slide_layout_contrast_and_the_six_by_six_rule": archetype_18_slide_layout_contrast_and_the_six_by_six_rule,
    "19_data_projector_setup_and_visual_clarity": archetype_19_data_projector_setup_and_visual_clarity,
    "20_interactive_whiteboards_and_smartboards": archetype_20_interactive_whiteboards_and_smartboards,
    "21_video_conferencing_and_remote_presentations": archetype_21_video_conferencing_and_remote_presentations,
    "22_video_media_integration_in_presentations": archetype_22_video_media_integration_in_presentations,
    "23_audio_visual_aids_advantages_and_impact": archetype_23_audio_visual_aids_advantages_and_impact,
    "24_visual_aids_limitations_and_avoiding_overload": archetype_24_visual_aids_limitations_and_avoiding_overload,
    "25_misleading_visual_aids_and_data_manipulation": archetype_25_misleading_visual_aids_and_data_manipulation,
}

"""Grade 11 Business Studies - Term 3 - Topic 13: Presentation of business information.
Archetypes 01–25: Importance, verbal vs non-verbal, visual aids, preparation, and presentation factors.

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

from app.utils.grade11_business_studies.term_3.presentation_of_information_common import (
    ENTERPRISE_PRESENTATION_BANK,
    build_presentation_planning_funnel_svg,
    build_visual_aids_effectiveness_matrix_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 01–25
# ---------------------------------------------------------------------------

def build_01_importance_of_presenting_business_information(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]
    presenter = sc["presenter"]

    prompt = (
        f"{presenter} at {company} regularly delivers structured business presentations to internal and external stakeholders. "
        "Which statement BEST explains the strategic importance of presenting business information for modern commercial enterprises?"
    )
    correct = "It enables management to share financial performance, attract investors, identify market opportunities, and align employees with operational objectives."
    distractors = [
        "It eliminates the requirement to comply with South African taxation laws and statutory reporting standards.",
        "It is conducted primarily to entertain commercial rivals and disclose confidential trade secrets to the public.",
        "It serves solely to replace written legal contracts with informal verbal understandings between directors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="01_importance_of_presenting_business_information",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Presenting business information is essential because it informs management of market trends, communicates financial health to investors, "
            "attracts capital, aligns employee performance with strategic goals, and creates competitive advantages."
        ),
        hints=[
            "Focus on how information sharing influences investor confidence and internal strategic alignment.",
            "Consider whether presentations replace statutory legal compliance or enhance business transparency.",
            "Effective presentations connect internal performance data with market opportunities and investor relations.",
        ],
        misconception_tags=["assumes_presentations_replace_formal_records", "underestimates_stakeholder_communication_value"],
        svg_diagram=svg,
    )


def build_02_verbal_presentation_meaning_and_examples(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"{presenter} is preparing a verbal presentation for an upcoming executive forum. "
        "Which of the following correctly defines a verbal presentation and gives an authentic commercial example?"
    )
    correct = "Conveying information by spoken word to an audience; such as delivering a live oral pitch or conducting a press conference."
    distractors = [
        "Transmitting data solely through silent printed manuals; such as distributing an annual balance sheet without spoken commentary.",
        "Communicating exclusively through body language and gestures without speaking any words.",
        "Publishing billboard advertisements along highways to promote brand awareness without verbal engagement.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="02_verbal_presentation_meaning_and_examples",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A verbal presentation involves using spoken words to deliver a message to an audience. "
            "Examples include live oral sales pitches, board meetings, lectures, and press briefings."
        ),
        hints=[
            "Verbal presentations rely fundamentally on spoken language and acoustic vocal delivery.",
            "Distinguish between spoken dialogue and written documentation.",
            "Consider formats where the speaker directly addresses listeners using voice.",
        ],
        misconception_tags=["confuses_verbal_with_written_documents", "confuses_verbal_with_body_language"],
        svg_diagram=svg,
    )


def build_03_non_verbal_presentation_meaning_and_examples(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"During an annual general meeting at {company}, the board provides delegates with non-verbal presentation materials. "
        "Which statement accurately defines a non-verbal presentation and highlights its typical business media?"
    )
    correct = "Communicating information without spoken words; using printed reports, statistical tables, charts, posters, and professional body language."
    distractors = [
        "Delivering a live telephone conference call with international sales directors.",
        "Conducting an interactive radio talk show interview regarding enterprise restructuring.",
        "Delivering a live keynote speech through auditorium loudspeakers without visual slides.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="03_non_verbal_presentation_meaning_and_examples",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Non-verbal presentations communicate information without spoken words. "
            "They utilize printed financial statements, infographics, tables, diagrams, handouts, charts, and presenter body language."
        ),
        hints=[
            "Non-verbal presentations do not rely on speech or spoken narration.",
            "Look for media that present facts through visual, graphic, or written formats.",
            "Charts, written reports, and physical posters are prime non-verbal business tools.",
        ],
        misconception_tags=["confuses_non_verbal_with_oral_calls", "ignores_written_and_graphical_media"],
        svg_diagram=svg,
    )


def build_04_differences_verbal_vs_non_verbal_presentations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"{presenter} is designing an executive communication workshop. "
        "Which comparison correctly contrasts verbal and non-verbal presentations in an enterprise environment?"
    )
    correct = "Verbal presentations use spoken language to interact dynamically with listeners, whereas non-verbal presentations communicate through visual aids, written text, and body language."
    distractors = [
        "Verbal presentations are strictly restricted to written emails, whereas non-verbal presentations require shouting through megaphones.",
        "Verbal presentations provide a permanent legal audit trail, whereas non-verbal presentations vanish immediately without record.",
        "Verbal presentations never involve human speakers, whereas non-verbal presentations require continuous theatrical recitation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="04_differences_verbal_vs_non_verbal_presentations",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The key difference lies in the transmission channel: verbal presentations rely on spoken articulation and immediate vocal feedback, "
            "while non-verbal presentations utilize visual symbols, written records, printed handouts, and physical gestures."
        ),
        hints=[
            "Compare the primary sensory mode: auditory speech versus visual or textual perception.",
            "Note that non-verbal materials can often be kept as tangible reference records.",
            "Verbal delivery allows real-time vocal inflection and tone adjustments.",
        ],
        misconception_tags=["inverts_verbal_and_non_verbal_definitions", "assumes_verbal_means_written"],
        svg_diagram=svg,
    )


def build_05_visual_aids_tables_purpose_and_design(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"A financial analyst at {company} needs to present audited divisional revenue, expenditure, and taxation metrics side-by-side. "
        "Why is a structured table the most effective visual aid for this specific business communication purpose?"
    )
    correct = "Tables present exact numerical data clearly arranged in columns and rows, facilitating precise side-by-side comparison of detailed figures."
    distractors = [
        "Tables display fluid three-dimensional cinematic movements that entertain casual audiences without numerical data.",
        "Tables are designed exclusively to replace corporate bank accounts and automatically balance general ledgers.",
        "Tables obscure numerical data behind decorative abstract patterns to prevent investors from reading financial figures.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="05_visual_aids_tables_purpose_and_design",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Tables organize complex numerical facts and figures into systematic columns and rows, allowing stakeholders to examine exact figures, "
            "compare categories, and verify underlying calculation accuracy."
        ),
        hints=[
            "Think about how financial statements and comparison matrices are laid out.",
            "Tables excel at showing exact figures in orderly rows and columns.",
            "They prioritize precise numerical detail over pictorial trend lines.",
        ],
        misconception_tags=["confuses_table_with_pictorial_chart", "underestimates_tabular_precision"],
        svg_diagram=svg,
    )


def build_06_visual_aids_bar_graphs_comparative_data(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"The sales director at {company} wants to compare quarterly product sales volumes across five distinct South African provinces. "
        "Why is a bar graph particularly suitable for presenting this comparative business information?"
    )
    correct = "Bar graphs display discrete categories using rectangular bars whose heights or lengths clearly show comparative differences between groups."
    distractors = [
        "Bar graphs show continuous continuous chemical reactions without using axis scales or measurement units.",
        "Bar graphs are legal contracts that bind retail consumers to long-term credit purchase agreements.",
        "Bar graphs must always be drawn in concentric circles showing only percentages that sum to 100%.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="06_visual_aids_bar_graphs_comparative_data",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Bar graphs display discrete categories along one axis and quantitative values along the other, making it easy for viewers "
            "to visually compare magnitudes across distinct categories such as provinces, products, or years."
        ),
        hints=[
            "Bar graphs use rectangular bars of varying length to compare discrete categories.",
            "They make high and low values immediately visible at a glance.",
            "Do not confuse bar graphs with pie charts or continuous wave diagrams.",
        ],
        misconception_tags=["confuses_bar_graphs_with_pie_charts", "misunderstands_discrete_vs_continuous_data"],
        svg_diagram=svg,
    )


def build_07_visual_aids_line_graphs_trend_analysis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"The operations manager at {company} wants to illustrate monthly fuel price fluctuations over a consecutive 24-month period. "
        "Which visual aid is BEST suited to illustrate this continuous trend over time?"
    )
    correct = "A line graph, because it connects sequential data points with lines to reveal fluctuations, trends, and continuous patterns over time."
    distractors = [
        "A pie chart, because it divides continuous monthly timelines into static circular segments that hide chronological order.",
        "A printed flyer, because it is impossible to display numbers on digital presentation slides.",
        "An organizational flowchart, because it outlines hierarchical reporting authority between factory supervisors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="07_visual_aids_line_graphs_trend_analysis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Line graphs connect successive data points across continuous intervals (such as time), making them the ideal visual tool "
            "for identifying upward trends, downward movements, and cyclical fluctuations over time."
        ),
        hints=[
            "When analyzing data over time (chronological trends), connected data points show movements best.",
            "Line graphs illustrate trajectories, peaks, and troughs clearly.",
            "Pie charts show proportions of a whole, not continuous timeline trends.",
        ],
        misconception_tags=["selects_pie_chart_for_time_series", "confuses_line_graph_with_flowchart"],
        svg_diagram=svg,
    )


def build_08_visual_aids_pie_charts_proportions_and_percentages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"The marketing executive at {company} needs to demonstrate market share distribution across four major retail competitors. "
        "What key visual principle makes a pie chart the optimal choice for displaying this data?"
    )
    correct = "A pie chart represents a complete whole (100%), dividing the circle into proportionate slices that show the relative share of each component."
    distractors = [
        "A pie chart displays operational timelines with milestone dates and dependency arrows across multiple years.",
        "A pie chart lists verbatim transcripts of employee grievances submitted to human resources.",
        "A pie chart requires thirty independent data series to be plotted along three-dimensional Cartesian axes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="08_visual_aids_pie_charts_proportions_and_percentages",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A pie chart displays proportions and percentages of a single total (100%). Each slice corresponds to the relative contribution "
            "of a category, making relative market share or budget breakdowns intuitive to digest."
        ),
        hints=[
            "Remember that a pie chart represents an entire circle totaling 100 percent.",
            "Each wedge or slice represents a proportional share of that single total.",
            "It is best used when there are a manageable number of components (e.g., 3 to 6).",
        ],
        misconception_tags=["assumes_pie_chart_shows_trends_over_time", "confuses_slice_proportions_with_timelines"],
        svg_diagram=svg,
    )


def build_09_visual_aids_diagrams_and_flowcharts_process_flows(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"{company} has re-engineered its customer dispute resolution process. "
        "Why would management use a flowchart diagram rather than an unformatted paragraph of text during staff training?"
    )
    correct = "Flowcharts use standardized symbols and directional arrows to depict sequential stages, decision checkpoints, and operational workflows clearly."
    distractors = [
        "Flowcharts eliminate the need for employees to follow company policies or terms of service.",
        "Flowcharts are required by the South African Reserve Bank to issue paper currency banknotes.",
        "Flowcharts automatically calculate corporate income tax rates without human input.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="09_visual_aids_diagrams_and_flowcharts_process_flows",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Flowcharts and diagrams illustrate relationships, sequences, and procedures using geometric shapes and directional arrows. "
            "This makes complex step-by-step procedures and decision branches easy to understand and follow."
        ),
        hints=[
            "Flowcharts use directional arrows and geometric shapes to outline process steps.",
            "They show sequential paths and decision points clearly.",
            "They transform dense procedural text into clear visual steps.",
        ],
        misconception_tags=["confuses_flowchart_with_statutory_returns", "underestimates_visual_workflow_value"],
        svg_diagram=svg,
    )


def build_10_visual_aids_posters_characteristics_and_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    city = sc["city"]

    prompt = (
        f"A regional enterprise in {city} launches an occupational health and safety awareness campaign across its factory floors. "
        "Which combination of characteristics ensures that workplace safety posters achieve maximum visual impact?"
    )
    correct = "Bold headings, high-contrast imagery, minimal text, readable fonts from a distance, and a single focused message."
    distractors = [
        "Dense paragraphs of single-spaced legal text with pale grey font on a white background.",
        "Unlabeled financial ledgers containing multiple sub-accounts without headings or illustrations.",
        "Ten competing advertising slogans printed in tiny 6-point cursive lettering.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="10_visual_aids_posters_characteristics_and_impact",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Effective posters must be visually engaging and legible from a distance. They rely on high-contrast colours, "
            "striking graphics, large prominent fonts, concise phrasing, and a clear call to action."
        ),
        hints=[
            "Posters must catch attention quickly from several paces away.",
            "Excessive text reduces visual impact and discourages readership.",
            "High contrast and large font sizes promote immediate comprehension.",
        ],
        misconception_tags=["overcrowds_posters_with_excessive_text", "ignores_distance_legibility_requirements"],
        svg_diagram=svg,
    )


def build_11_visual_aids_handouts_purpose_and_structure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"{presenter} distributes printed handouts to participants attending a capital investment seminar. "
        "What is the primary operational purpose of providing handouts to supplement an oral presentation?"
    )
    correct = "To provide an organized summary for note-taking and permanent reference, allowing attendees to review complex data after the session."
    distractors = [
        "To encourage attendees to ignore the speaker completely and read private correspondence during the talk.",
        "To replace the oral presentation so that the speaker can leave the auditorium without speaking.",
        "To force attendees to memorize every spoken word without providing any written details.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="11_visual_aids_handouts_purpose_and_structure",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Handouts provide attendees with a structured summary, key data tables, contact details, and space for personal notes. "
            "They reinforce retention and serve as permanent reference material after the presentation concludes."
        ),
        hints=[
            "Consider what attendees take home after an executive presentation.",
            "Handouts summarize main points and preserve key figures for later reference.",
            "They support the speaker rather than replacing personal interaction.",
        ],
        misconception_tags=["assumes_handouts_replace_the_presenter", "overlooks_post_presentation_retention"],
        svg_diagram=svg,
    )


def build_12_visual_aids_transparencies_and_slides_projectors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"The executive committee at {company} evaluates the use of digital slides (PowerPoint) via a data projector for large-audience meetings. "
        "Which of the following represents a major advantage of projected digital slides?"
    )
    correct = "They can project high-resolution visuals, charts, and bullet points to large audiences, maintaining professional structure and speaker pacing."
    distractors = [
        "They operate reliably without electrical power, computer hardware, or projection screens.",
        "They automatically ensure that every audience member understands technical financial jargon without explanation.",
        "They completely eliminate the possibility of any technical breakdown or equipment incompatibility.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="12_visual_aids_transparencies_and_slides_projectors",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Digital slides projected on large screens allow presenters to reach sizable audiences, combine graphics with text, "
            "and guide listeners through complex information in an organized, visually engaging manner."
        ),
        hints=[
            "Think about how slides display content in large conference venues.",
            "Slides structure points and visualize charts for many people simultaneously.",
            "Keep in mind that digital projectors depend on reliable power and equipment.",
        ],
        misconception_tags=["assumes_technology_is_immune_to_power_outages", "confuses_projected_slides_with_audio_only"],
        svg_diagram=svg,
    )


def build_13_preparing_transparencies_and_slides_guidelines(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"When designing electronic presentation slides for a board review, which guideline should {presenter} strictly follow?"
    )
    correct = "Apply consistent font styles, limit text to 5 to 7 bullet points per slide, use high-contrast backgrounds, and avoid cluttered animations."
    distractors = [
        "Fill every slide edge-to-edge with continuous 10-point text copied verbatim from the annual financial report.",
        "Use eight different flashing font colours and rapid sound effects on every bullet transition to maintain excitement.",
        "Present complex tables with hundreds of unlabelled numbers that cannot be read from the back row.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="13_preparing_transparencies_and_slides_guidelines",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Effective slide preparation requires restraint: using consistent professional typography, limiting text (e.g., 5-7 lines per slide), "
            "maintaining strong color contrast between background and text, and using relevant visuals rather than distracting animations."
        ),
        hints=[
            "Recall the rule of thumb for slides: keep text concise and easy to read.",
            "Avoid overwhelming slides with tiny fonts, excessive bullet points, or wild sound effects.",
            "High contrast and clean layouts ensure readability across the entire room.",
        ],
        misconception_tags=["overcrowds_slides_with_text", "uses_distracting_animations"],
        svg_diagram=svg,
    )


def build_14_preparing_posters_eye_catching_guidelines(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"The marketing team at {company} is designing promotional posters for a trade exhibition. "
        "Which design guideline is essential for producing professional, eye-catching posters?"
    )
    correct = "Use a prominent central headline, harmonize complementary colours, balance empty whitespace with graphics, and ensure key messages are legible from 3 to 5 metres away."
    distractors = [
        "Include entire contract terms and conditions in fine print across the bottom of the poster.",
        "Use low-contrast pastel yellow text placed directly over a light cream background.",
        "Avoid using any graphics, logos, or headings to keep the paper completely plain.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="14_preparing_posters_eye_catching_guidelines",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A well-designed poster features a dominant headline, a clear visual focal point, generous whitespace to prevent visual clutter, "
            "harmonious colour contrast, and large typography readable from distance."
        ),
        hints=[
            "Posters must convey their message quickly to people walking past.",
            "Whitespace, bold headings, and strong contrast help key messages stand out.",
            "Do not bury vital information in tiny fine print.",
        ],
        misconception_tags=["neglects_whitespace_and_contrast", "treats_poster_as_detailed_written_report"],
        svg_diagram=svg,
    )


def build_15_preparing_handouts_complementary_notes_guidelines(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"{presenter} is compiling printed handouts to accompany a technical product launch. "
        "Which practice represents the BEST guideline for preparing effective presentation handouts?"
    )
    correct = "Organize content with clear headings, include summary tables and reference links, provide margin space for participant notes, and distribute them at the strategically appropriate moment."
    distractors = [
        "Print only unindexed raw computer code without explanatory headings, titles, or page numbers.",
        "Hand out all materials during the first minute of a complex video clip to divert audience attention away from the screen.",
        "Print handouts on dark black paper using dark navy ink so text cannot be read in daylight.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="15_preparing_handouts_complementary_notes_guidelines",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Effective handouts are neatly formatted with logical headings, summarized data tables, references, and designated margins for personal notes. "
            "The timing of distribution should be planned so it supports rather than distracts from the oral presentation."
        ),
        hints=[
            "Handouts should be clearly structured and readable, with room for notes.",
            "Consider the timing of handout distribution to prevent audience distraction.",
            "They should complement the presentation without duplicating every spoken word.",
        ],
        misconception_tags=["distributes_handouts_at_distracting_times", "creates_unreadable_handout_layouts"],
        svg_diagram=svg,
    )


def build_16_factors_before_presentation_audience_analysis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]
    audience = sc["audience"]

    prompt = (
        f"Prior to addressing {audience}, {presenter} conducts an audience analysis. "
        "Why is analyzing the audience before preparing a business presentation critical for success?"
    )
    correct = "It allows the presenter to tailor the tone, depth of technical detail, language level, and visual aids to match audience expectations and knowledge."
    distractors = [
        "It guarantees that all audience members will agree with every proposal without question.",
        "It eliminates the necessity of testing venue audiovisual equipment or rehearsing timing.",
        "It allows the presenter to cancel the presentation if any audience member asks for financial data.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="16_factors_before_presentation_audience_analysis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Audience analysis enables the speaker to understand listeners' knowledge levels, professional background, language familiarity, "
            "and expectations. This ensures that content is neither overly simplistic nor incomprehensibly technical."
        ),
        hints=[
            "Consider how speaking to factory workers differs from presenting to institutional investors.",
            "Adapting tone, vocabulary, and depth to listeners ensures communication is effective.",
            "It builds relevance and prevents misunderstandings.",
        ],
        misconception_tags=["assumes_one_size_fits_all_presentation", "confuses_audience_analysis_with_guaranteed_consensus"],
        svg_diagram=svg,
    )


def build_17_factors_before_presentation_clear_purpose_and_outline(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    topic = sc["topic"]

    prompt = (
        f"When planning a presentation on '{topic}', why must the presenter define a clear primary purpose and structured outline?"
    )
    correct = "A clear purpose establishes whether to inform, persuade, or train, while an outline creates a logical flow from introduction to body and conclusion."
    distractors = [
        "Defining an outline guarantees that the business will automatically double its net profit margin.",
        "An outline is only necessary if the presentation is delivered outdoors in rainy weather.",
        "A clear purpose allows the speaker to skip the actual presentation and send a brief text message instead.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="17_factors_before_presentation_clear_purpose_and_outline",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Establishing the presentation's core objective (e.g., to persuade, inform, or motivate) clarifies focus, "
            "while an outline organizes ideas into a coherent three-part structure: introduction, body arguments, and conclusion."
        ),
        hints=[
            "Every presentation needs an explicit goal: to inform, persuade, or train.",
            "A structured outline ensures a smooth transition between key points.",
            "A strong outline keeps the speaker focused and prevents rambling.",
        ],
        misconception_tags=["confuses_purpose_with_financial_guarantee", "neglects_structural_outlining"],
        svg_diagram=svg,
    )


def build_18_factors_before_presentation_content_familiarity_and_flow(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"{presenter} spends several hours mastering the presentation content and facts prior to the conference. "
        "What is the main benefit of possessing deep content familiarity before delivering a business presentation?"
    )
    correct = "It enables the presenter to speak naturally without reading verbatim from notes, project genuine authority, and handle unexpected questions with confidence."
    distractors = [
        "It permits the presenter to fabricate false financial statistics without risk of detection.",
        "It eliminates the requirement of arriving at the venue on time.",
        "It enables the speaker to bypass visual aids and deliver a five-hour continuous monologue.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="18_factors_before_presentation_content_familiarity_and_flow",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Deep subject familiarity gives presenters confidence, allows them to maintain conversational eye contact rather than reading verbatim slides, "
            "and equips them to answer probing questions authoritatively during discussion."
        ),
        hints=[
            "Presenters who know their material well don't need to read word-for-word from slides.",
            "Content mastery boosts personal confidence and professional credibility.",
            "It prepares the speaker for unexpected questions during Q&A.",
        ],
        misconception_tags=["assumes_reading_verbatim_is_acceptable", "underestimates_thorough_preparation"],
        svg_diagram=svg,
    )


def build_19_factors_before_presentation_rehearsal_and_timing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"{presenter} has been allocated a strict 20-minute slot on a national business symposium program. "
        "Why is systematic rehearsal with a stopwatch essential before delivering this presentation?"
    )
    correct = "It ensures that the presentation fits within the allocated time limit, allows smooth pacing, identifies awkward transitions, and reserves time for audience questions."
    distractors = [
        "It guarantees that the audience will not be allowed to ask any questions at the end.",
        "It proves that reading slides at triple speed is the most respected presentation method.",
        "It enables the presenter to arrive after the session has already started without penalty.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="19_factors_before_presentation_rehearsal_and_timing",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Rehearsing with a timer prevents exceeding allocated time limits, refines vocal pacing, smooths slide transitions, "
            "and leaves sufficient time for stakeholder questions and discussion."
        ),
        hints=[
            "Exceeding allocated presentation time disrupts conference schedules and frustrates audiences.",
            "Rehearsal helps identify sections that take too long or feel rushed.",
            "Always budget time for audience interaction and questions.",
        ],
        misconception_tags=["overlooks_time_management_in_presentations", "assumes_rehearsal_is_unnecessary"],
        svg_diagram=svg,
    )


def build_20_factors_before_presentation_venue_and_equipment_check(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"Prior to a major shareholder presentation, the event coordinator at {company} arrives at the auditorium an hour early. "
        "Which set of actions BEST reflects thorough venue and equipment preparation?"
    )
    correct = "Testing projector cables, checking microphone audio levels, verifying room lighting and ventilation, and arranging seating for optimal sightlines."
    distractors = [
        "Unplugging all electrical outlets and locking the entrance doors to keep attendees outside.",
        "Assuming all digital equipment will function perfectly without turning anything on.",
        "Replacing the presentation slides with an impromptu musical performance without testing sound equipment.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="20_factors_before_presentation_venue_and_equipment_check",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Arriving early allows the presenter to test audiovisual equipment (projector, microphones, remote clicker), "
            "adjust lighting and room temperature, test computer compatibility, and arrange seating so all attendees have clear sightlines."
        ),
        hints=[
            "Think about practical logistics before a conference starts.",
            "Checking sound, video projection, cables, and seating prevents technical embarrassment.",
            "Never assume third-party technology will work without advance testing.",
        ],
        misconception_tags=["assumes_equipment_never_fails", "neglects_physical_room_comfort"],
        svg_diagram=svg,
    )


def build_21_factors_during_presentation_eye_contact_and_posture(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"While presenting to institutional investors, {presenter} maintains an upright posture and sweeps eye contact across all sections of the room. "
        "Why are eye contact and confident posture vital non-verbal elements during presentation delivery?"
    )
    correct = "They project confidence, build rapport, keep listeners engaged, and signal that the presenter is sincere, open, and trustworthy."
    distractors = [
        "They intimidate listeners so that nobody feels brave enough to inspect financial statements.",
        "They allow the speaker to memorize the personal clothing styles of every attendee.",
        "They replace the need to provide factual evidence or audited numerical figures.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="21_factors_during_presentation_eye_contact_and_posture",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Direct eye contact and upright posture establish credibility, demonstrate confidence, engage the audience, "
            "and create a personal connection that makes listeners more receptive to the message."
        ),
        hints=[
            "Body language communicates attitude and confidence before a word is processed.",
            "Looking at the audience engages them and keeps their attention focused.",
            "Slouching or staring exclusively at notes signals nervousness or disinterest.",
        ],
        misconception_tags=["believes_staring_at_notes_is_acceptable", "confuses_eye_contact_with_intimidation"],
        svg_diagram=svg,
    )


def build_22_factors_during_presentation_voice_modulation_and_pace(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"During a presentation, {presenter} varies vocal pitch, adjusts volume to reach the back row, and pauses deliberately after key points. "
        "What is the communication impact of effective voice modulation and pacing?"
    )
    correct = "It maintains audience interest, prevents monotonous delivery, emphasizes crucial concepts, and gives listeners time to absorb important facts."
    distractors = [
        "It forces the audience to fall asleep due to predictable acoustic frequency vibrations.",
        "It conceals factual errors by confusing listeners with unpredictable shouting and whispering.",
        "It eliminates the need to speak audibly in large conference halls.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="22_factors_during_presentation_voice_modulation_and_pace",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Varying vocal pitch, tone, pace, and volume prevents monotone delivery, highlights key takeaways, "
            "and keeps listeners engaged throughout the presentation."
        ),
        hints=[
            "Speaking in a monotone voice quickly causes audience boredom.",
            "Deliberate pauses allow listeners to digest important figures and statements.",
            "Vocal variety emphasizes key points effectively.",
        ],
        misconception_tags=["assumes_monotone_is_professional", "confuses_pacing_with_rushing"],
        svg_diagram=svg,
    )


def build_23_factors_during_presentation_audience_engagement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"{presenter} notices that some attendees seem distracted halfway through a long technical presentation. "
        "Which technique is most effective for re-engaging the audience during the presentation?"
    )
    correct = "Asking rhetorical or interactive questions, sharing a brief relatable industry scenario, and adjusting vocal energy and movement."
    distractors = [
        "Reprimanding distracted attendees harshly in front of their colleagues to demand silence.",
        "Speaking significantly faster and turning off all room lights so attendees cannot see each other.",
        "Stopping the presentation immediately and cancelling the remaining agenda items.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="23_factors_during_presentation_audience_engagement",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Presenters re-energize an audience by asking thought-provoking questions, introducing relevant practical examples, "
            "varying their physical positioning, and using dynamic vocal modulation."
        ),
        hints=[
            "Hostile scolding alienates audiences and destroys rapport.",
            "Interactive questions and relatable case examples draw attention back naturally.",
            "Varying movement and vocal dynamics reignites interest.",
        ],
        misconception_tags=["advocates_hostile_audience_confrontation", "assumes_passive_monologue_is_unalterable"],
        svg_diagram=svg,
    )


def build_24_factors_during_presentation_effective_use_of_visual_aids(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"When referring to slides displayed on the screen, how should {presenter} interact with visual aids during the presentation?"
    )
    correct = "Face the audience while speaking, briefly glance at the screen to point out key data, and allow the slide to support rather than dominate the talk."
    distractors = [
        "Turn their back completely to the audience and read every word directly from the projection screen.",
        "Stand directly in front of the projector beam, casting a heavy shadow over the slide figures.",
        "Switch through slides continuously every three seconds so the audience cannot read any text.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="24_factors_during_presentation_effective_use_of_visual_aids",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The presenter should maintain connection with the audience, facing them rather than turning their back to read from the screen. "
            "Visual aids should enhance the spoken message, not become a script read word-for-word."
        ),
        hints=[
            "Never turn your back on your audience to read off the projection wall.",
            "Use a pointer or brief glance to direct attention to specific data points.",
            "The speaker remains the focal point of communication; the slides provide support.",
        ],
        misconception_tags=["reads_slides_with_back_to_audience", "blocks_projector_beam"],
        svg_diagram=svg,
    )


def build_25_handling_questions_active_listening_and_interpretation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"At the conclusion of a presentation, an audience member raises a complex question. "
        f"How should {presenter} demonstrate active listening before answering?"
    )
    correct = "Listen attentively without interrupting, maintain respectful eye contact, nod to acknowledge understanding, and ensure the full intent of the question is grasped."
    distractors = [
        "Cut the attendee off mid-sentence to give an immediate rehearsed answer before the question is finished.",
        "Look at a mobile phone and laugh dismissively while the attendee speaks.",
        "Refuse to acknowledge the question and immediately pack up presentation equipment to leave.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="25_handling_questions_active_listening_and_interpretation",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Active listening requires giving the questioner full attention, allowing them to finish without interruption, "
            "observing body language, and fully understanding the query before formulating a professional response."
        ),
        hints=[
            "Interrupting questioners creates friction and signals defensive arrogance.",
            "Active listening means focusing entirely on what the speaker is saying without premature judgment.",
            "Acknowledge the question respectfully before responding.",
        ],
        misconception_tags=["interrupts_questioners_prematurely", "treats_inquiries_as_personal_attacks"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Dictionary of Archetype Builders 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_importance_of_presenting_business_information": build_01_importance_of_presenting_business_information,
    "02_verbal_presentation_meaning_and_examples": build_02_verbal_presentation_meaning_and_examples,
    "03_non_verbal_presentation_meaning_and_examples": build_03_non_verbal_presentation_meaning_and_examples,
    "04_differences_verbal_vs_non_verbal_presentations": build_04_differences_verbal_vs_non_verbal_presentations,
    "05_visual_aids_tables_purpose_and_design": build_05_visual_aids_tables_purpose_and_design,
    "06_visual_aids_bar_graphs_comparative_data": build_06_visual_aids_bar_graphs_comparative_data,
    "07_visual_aids_line_graphs_trend_analysis": build_07_visual_aids_line_graphs_trend_analysis,
    "08_visual_aids_pie_charts_proportions_and_percentages": build_08_visual_aids_pie_charts_proportions_and_percentages,
    "09_visual_aids_diagrams_and_flowcharts_process_flows": build_09_visual_aids_diagrams_and_flowcharts_process_flows,
    "10_visual_aids_posters_characteristics_and_impact": build_10_visual_aids_posters_characteristics_and_impact,
    "11_visual_aids_handouts_purpose_and_structure": build_11_visual_aids_handouts_purpose_and_structure,
    "12_visual_aids_transparencies_and_slides_projectors": build_12_visual_aids_transparencies_and_slides_projectors,
    "13_preparing_transparencies_and_slides_guidelines": build_13_preparing_transparencies_and_slides_guidelines,
    "14_preparing_posters_eye_catching_guidelines": build_14_preparing_posters_eye_catching_guidelines,
    "15_preparing_handouts_complementary_notes_guidelines": build_15_preparing_handouts_complementary_notes_guidelines,
    "16_factors_before_presentation_audience_analysis": build_16_factors_before_presentation_audience_analysis,
    "17_factors_before_presentation_clear_purpose_and_outline": build_17_factors_before_presentation_clear_purpose_and_outline,
    "18_factors_before_presentation_content_familiarity_and_flow": build_18_factors_before_presentation_content_familiarity_and_flow,
    "19_factors_before_presentation_rehearsal_and_timing": build_19_factors_before_presentation_rehearsal_and_timing,
    "20_factors_before_presentation_venue_and_equipment_check": build_20_factors_before_presentation_venue_and_equipment_check,
    "21_factors_during_presentation_eye_contact_and_posture": build_21_factors_during_presentation_eye_contact_and_posture,
    "22_factors_during_presentation_voice_modulation_and_pace": build_22_factors_during_presentation_voice_modulation_and_pace,
    "23_factors_during_presentation_audience_engagement": build_23_factors_during_presentation_audience_engagement,
    "24_factors_during_presentation_effective_use_of_visual_aids": build_24_factors_during_presentation_effective_use_of_visual_aids,
    "25_handling_questions_active_listening_and_interpretation": build_25_handling_questions_active_listening_and_interpretation,
}

"""Grade 12 Business Studies Term 3 Topic 13: Presentations & data responses.
Archetypes 26 to 50: Specialized Visual Aids (OHP, Handouts, Flipcharts, Smartboards, Posters),
Non-Verbal Data Responses (Tables, Graphs, Charts), Scenario Diagnoses, and Master Synthesis.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict, List

from .presentation_data_responses_common import (
    ENTERPRISE_PRESENTATION_BANK,
    build_data_response_analytical_dashboard_svg,
    build_presentation_mastery_lifecycle_funnel_svg,
    build_six_visual_aids_evaluation_matrix_svg,
    make_6pillar_question,
)


def gen_26_visual_aid_overhead_projector_transparencies_positives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"At {ent['company']} in {ent['city']}, {ent['presenter']} evaluates the use of an Overhead Projector (OHP) and acetate transparencies.\n\n"
        f"What operational advantage does an overhead projector provide as a visual presentation aid?"
    )

    correct = (
        "Transparencies can be annotated by hand in real-time using special transparency pens during the talk, "
        "serve as an effective manual backup if computers fail, and can be pre-printed with multi-colored graphics."
    )
    distractors = [
        "Transparencies automatically stream high-definition 4K video clips directly from satellite networks.",
        "Overhead projectors consume zero electrical power and function in total outdoor rainstorms.",
        "Using transparencies legally replaces the requirement to file audited financial statements with CIPC.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "While older technology, overhead projectors allow real-time manual annotations on transparencies, operate simply without complex software, "
        "and serve as a robust backup when computer data projectors crash."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="overhead", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: Overhead Projectors and Transparencies (Advantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="26_visual_aid_overhead_projector_transparencies_positives",
        misconception_tag="overlooking_the_manual_annotation_and_backup_utility_of_overhead_transparencies",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_27_visual_aid_overhead_projector_transparencies_negatives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"In assessing the limitations of Overhead Projectors (OHP) in modern corporate environments:\n\n"
        f"Which disadvantage restricts the effectiveness of an overhead projector compared to modern digital projectors?"
    )

    correct = (
        "They appear outdated and cannot play sound or video clips, transparencies easily become disarranged or smudged if dropped, "
        "and the required dimmed room lighting hinders audience members from recording handwritten notes."
    )
    distractors = [
        "Overhead projectors are prohibited under Section 27 of the Basic Conditions of Employment Act.",
        "Transparencies emit toxic ozone fumes that set off municipal fire alarm sprinklers.",
        "Overhead projectors cost R1,000,000 each and require commercial pilot licenses to operate.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "OHP limitations include lack of multimedia support (no audio/video), fragile or messy transparency handling, an outdated visual aesthetic, "
        "and dimming the venue lights which makes it difficult for attendees to take clear written notes."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="overhead", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: Overhead Projectors and Transparencies (Disadvantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="27_visual_aid_overhead_projector_transparencies_negatives",
        misconception_tag="assuming_overhead_projectors_support_video_and_audio_capabilities",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_28_visual_aid_handouts_flyers_brochures_positives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"{ent['presenter']} prepares professionally printed summary handouts and brochures for {ent['audience']}.\n\n"
        f"What primary communication advantage do printed handouts and brochures offer to a business presentation?"
    )

    correct = (
        "They provide tangible, permanent take-home documentation that audience members can review after the session, "
        "enabling stakeholders to verify complex financial tables and share details with non-attending executive colleagues."
    )
    distractors = [
        "Handouts legally compel all recipients to sign commercial purchase orders within 24 hours.",
        "Distributing printed handouts automatically doubles the audience's physical reading speed.",
        "Handouts eliminate the need for the presenter to speak aloud or answer any questions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Handouts provide a durable, tangible reference. Attendees can revisit detailed tables, reference contacts, and share the summary "
        "with fellow decision-makers long after the verbal presentation has concluded."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="handouts", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: Handouts and Brochures (Advantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="28_visual_aid_handouts_flyers_brochures_positives",
        misconception_tag="underestimating_the_post_event_decision_making_value_of_tangible_handouts",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_29_visual_aid_handouts_timing_of_distribution_negatives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"A presenter hands out full printed presentation booklets to all 100 delegates five minutes BEFORE commencing the talk.\n\n"
        f"Why is distributing detailed handouts at the start of a presentation considered a severe tactical mistake?"
    )

    correct = (
        "Audience members flip through the pages ahead, read text instead of looking at the presenter, lose track of verbal explanations, "
        "and become thoroughly distracted, destroying the presenter's control over the room's attention."
    )
    distractors = [
        "Paper handouts catch fire spontaneously when held near digital projection beams.",
        "Distributing paper violates the South African Protection of Personal Information Act (POPIA).",
        "Early handouts cause the data projector to automatically delete all stored PowerPoint files.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Distributing handouts beforehand splits audience attention: listeners read ahead rather than making eye contact with the speaker. "
        "Best practice dictates distributing comprehensive handouts AFTER the presentation or during dedicated workshop exercises."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="handouts", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: Timing of Handout Distribution (Pitfalls)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="29_visual_aid_handouts_timing_of_distribution_negatives",
        misconception_tag="distributing_handouts_prematurely_causing_audience_distraction_and_disengagement",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_30_visual_aid_flip_charts_small_group_ideation_positives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"During an intimate strategic workshop with eight division heads at {ent['company']}, {ent['presenter']} utilizes a Flipchart.\n\n"
        f"Under what circumstances is a flipchart the most effective and versatile visual presentation aid?"
    )

    correct = (
        "In small interactive group sessions where the presenter captures spontaneous brainstorming ideas, records participant feedback live, "
        "and tears off sheets to post around the room without relying on electrical power."
    )
    distractors = [
        "In a 5,000-seat sports stadium where small paper sheets must be viewed from 100 meters away.",
        "When playing complex high-resolution 3D medical animation videos with surround sound.",
        "When calculating automated real-time algorithmic forex trade settlements on the stock exchange.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Flipcharts excel in small, collaborative workshops: they require no electricity (unaffected by power outages), allow immediate recording "
        "of group ideas, and sheets can be taped to walls as a continuous visual thinking record."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="flipcharts", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: Flipcharts in Small Group Ideation (Advantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="30_visual_aid_flip_charts_small_group_ideation_positives",
        misconception_tag="overlooking_the_collaborative_spontaneity_and_power_independence_of_flipcharts",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_31_visual_aid_flip_charts_legibility_and_messiness_negatives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"In assessing the practical limitations of using flipcharts during business presentations:\n\n"
        f"Which operational disadvantages can undermine a presenter's professionalism when using a flipchart?"
    )

    correct = (
        "Messy or illegible handwriting can confuse and frustrate attendees, ink markers can dry out or bleed through paper, "
        "and the small physical size makes flipcharts completely invisible to medium or large audiences."
    )
    distractors = [
        "Flipchart paper is classified as a hazardous chemical under national occupational safety law.",
        "Flipcharts require daily software license renewals costing thousands of rands.",
        "Using a flipchart automatically locks all conference room doors from the outside.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Flipcharts suffer from illegibility (poor handwriting), messy cross-outs, limited page area, and poor visibility for audiences larger "
        "than 15-20 people. Presenters also risk turning their backs to the room while scribbling."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="flipcharts", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: Flipcharts (Disadvantages and Limitations)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="31_visual_aid_flip_charts_legibility_and_messiness_negatives",
        misconception_tag="attempting_to_use_flipcharts_for_large_audiences_where_handwriting_is_illegible",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_32_visual_aid_interactive_whiteboards_smartboards_positives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"{ent['company']} installs state-of-the-art Interactive Whiteboards (Smartboards) across its executive briefing suites.\n\n"
        f"What advanced capability makes an interactive whiteboard a superior visual presentation aid?"
    )

    correct = (
        "It integrates touch-screen manipulation, allows direct digital writing and editing with digital stylus pens, plays multimedia video, "
        "and captures and saves all live annotations directly to cloud files to email to stakeholders immediately."
    )
    distractors = [
        "It operates continuously for six months without requiring electrical power or batteries.",
        "It automatically delivers the verbal speech on behalf of the presenter using robotic voice synthesis.",
        "It prevents all audience members from asking critical questions through ultrasonic frequency waves.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Smartboards combine digital projection with interactive touchscreen editing. Presenters manipulate 3D models, write live annotations, "
        "and save the annotated slide files directly to digital distribution lists, eliminating manual transcription."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="smartboards", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: Interactive Smartboards (Advantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="32_visual_aid_interactive_whiteboards_smartboards_positives",
        misconception_tag="treating_smartboards_as_ordinary_dry_erase_boards_ignoring_digital_saving_features",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_33_visual_aid_interactive_whiteboards_loadshedding_tech_negatives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"In assessing the vulnerabilities of relying on Interactive Smartboards in South African business contexts:\n\n"
        f"Which technological and infrastructure risk poses the greatest threat to a presentation relying on a smartboard?"
    )

    correct = (
        "Vulnerability to municipal load shedding and power cuts, expensive capital acquisition and maintenance costs, "
        "and software calibration glitches if the presenter is not thoroughly trained in operating the device."
    )
    distractors = [
        "Smartboards can only be purchased by state-owned corporations under the Public Finance Management Act.",
        "Digital pens legally require ink refills imported exclusively from Antarctica.",
        "Smartboards cannot display any English words due to international copyright restrictions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Smartboards demand reliable power (highly vulnerable to load shedding without UPS generators), require software calibration, "
        "entail high capital costs, and demand technical proficiency so presenters do not flounder with unfamiliar touch gestures."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="smartboards", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: Interactive Smartboards (Vulnerabilities)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="33_visual_aid_interactive_whiteboards_loadshedding_tech_negatives",
        misconception_tag="overlooking_power_dependency_and_technical_learning_curves_of_smartboards",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_34_visual_aid_posters_banners_flags_continuous_display_positives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"At an industrial trade expo in {ent['city']}, {ent['company']} deploys pull-up banners, branded posters, and flags.\n\n"
        f"What distinctive communication advantage do posters, banners, and advertising stands provide?"
    )

    correct = (
        "They provide continuous, highly visible visual branding and core message reinforcement throughout the entire event, "
        "require zero electricity, are durable and portable, and attract foot traffic before the speaker even begins."
    )
    distractors = [
        "They answer audience questions aloud through embedded microchip speakers.",
        "They legally replace the requirement to hold an Annual General Meeting under the Companies Act.",
        "They can automatically update their printed text in real-time as inflation rates fluctuate.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Posters and pull-up banners provide persistent visual branding. They establish physical venue identity, summarize core value propositions, "
        "require no electricity, and remain visible continuously to pass-by traffic throughout the event."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="posters", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: Posters, Banners, and Flags (Advantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="34_visual_aid_posters_banners_flags_continuous_display_positives",
        misconception_tag="underestimating_the_continuous_passive_branding_impact_of_portable_banners",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_35_visual_aid_posters_banners_static_nature_negatives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"In evaluating the limitations of Posters and Banners as stand-alone presentation aids:\n\n"
        f"Which constraint limits the ability of posters to convey complex business information?"
    )

    correct = (
        "They are static and inflexible (cannot be edited once printed), have limited physical space that cannot accommodate detailed data, "
        "and lack multimedia sound, motion, or interactive responsiveness to engage audience queries."
    )
    distractors = [
        "Posters are illegal to display inside corporate offices under the Basic Conditions of Employment Act.",
        "Banners cause audience members to permanently lose their eyesight if viewed for more than two minutes.",
        "Posters must be destroyed by municipal police within ten minutes of being erected.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Posters are static: once printed, errors or data changes cannot be corrected without reprinting. Their limited surface area cannot "
        "explain nuanced corporate strategy, and they cannot provide audio, video, or real-time interactive responses."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="posters", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: Posters and Banners (Limitations)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="35_visual_aid_posters_banners_static_nature_negatives",
        misconception_tag="attempting_to_crowd_detailed_financial_data_onto_static_posters_and_banners",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_36_non_verbal_presentations_interpreting_tables_columns_rows(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"In a data response business report at {ent['company']}, financial figures are arranged in a structured grid of columns and rows.\n\n"
        f"What is the specific analytical advantage of presenting numerical information in a 'Table'?"
    )

    correct = (
        "It organizes large volumes of exact, structured facts and figures into systematic rows and columns, allowing precise cross-referencing, "
        "direct side-by-side numerical comparisons, and exact auditing of line-item metrics."
    )
    distractors = [
        "It converts numerical data into high-energy rhythmic music played through venue speakers.",
        "It guarantees that all financial figures displayed in the table are legally exempt from SARS tax audits.",
        "It eliminates all need for headings or labels because numbers automatically explain themselves.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Tables arrange precise numerical data systematically in rows and columns. Unlike graphs that highlight trends, tables excel when exact "
        "numerical values, line-item budgets, and multi-variable financial comparisons must be inspected in detail."
    )

    svg = build_data_response_analytical_dashboard_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Non-Verbal Data Response: Interpreting Tables",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="36_non_verbal_presentations_interpreting_tables_columns_rows",
        misconception_tag="confusing_exact_tabular_data_with_visual_trendline_graphs",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_37_non_verbal_presentations_interpreting_bar_graphs_comparisons(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"A data response slide at {ent['company']} displays vertical rectangular bars comparing sales across four operating quarters.\n\n"
        f"What is the primary visual and analytical function of a 'Bar Graph' in business presentations?"
    )

    correct = (
        "Displaying and comparing discrete categories or discrete time intervals side-by-side, where the length or height of each bar "
        "is proportional to the numerical quantity it represents, making volume differences instantly apparent."
    )
    distractors = [
        "Illustrating how a single fixed total budget is divided into circular percentage wedges summing to exactly 100% of one whole pie.",
        "Tracking continuous micro-second fluctuations in live stock market share prices using connected jagged trend lines over time.",
        "Displaying multi-page legal contract paragraphs and qualitative executive summaries without including any comparative numerical data.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Bar graphs show comparative magnitudes across distinct categories (e.g., quarterly sales, departmental budgets). The visual contrast "
        "in bar heights allows viewers to immediately spot relative performance differences without reading raw numbers."
    )

    svg = build_data_response_analytical_dashboard_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Non-Verbal Data Response: Interpreting Bar Graphs",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="37_non_verbal_presentations_interpreting_bar_graphs_comparisons",
        misconception_tag="confusing_discrete_category_bar_graphs_with_continuous_pie_or_line_graphs",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_38_non_verbal_presentations_interpreting_line_graphs_trends(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"In an annual investor presentation for {ent['company']}, a chart depicts client retention percentage over five consecutive years.\n\n"
        f"Why is a 'Line Graph' the superior non-verbal visual format for depicting continuous trends over time?"
    )

    correct = (
        "It connects sequential data points with a continuous line or curve, visually demonstrating the direction, momentum, "
        "and rate of change (growth, stability, or decline) over continuous chronological time periods."
    )
    distractors = [
        "It divides an organization into legal partnership shares under the Companies Act.",
        "It prints physical cardboard certificates for employees who attend training sessions.",
        "It replaces the need to keep financial balance sheets under South African tax law.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Line graphs are ideal for time-series data. Connecting points along a timeline reveals upward/downward trajectories, seasonal fluctuations, "
        "and rates of change, enabling audiences to grasp multi-year trends at a glance."
    )

    svg = build_data_response_analytical_dashboard_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Non-Verbal Data Response: Interpreting Line Graphs",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="38_non_verbal_presentations_interpreting_line_graphs_trends",
        misconception_tag="using_bar_charts_instead_of_continuous_line_graphs_to_depict_long_term_trends",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_39_non_verbal_presentations_interpreting_pie_charts_proportions(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"A data response slide depicts a circle divided into four colored wedges representing product market share in {ent['city']}.\n\n"
        f"What fundamental statistical relationship does a 'Pie Chart' represent in non-verbal business reporting?"
    )

    correct = (
        "It represents the proportional composition of a single whole (100%), where each wedge segment reflects the percentage share "
        "or fractional contribution of an individual category to the total aggregate."
    )
    distractors = [
        "It depicts a chronological 20-year history of employee retirement dates along a linear curve.",
        "It measures the physical weight in kilograms of raw materials entering a manufacturing plant.",
        "It illustrates the organizational chain of command between the CEO and departmental cleaners.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A pie chart represents parts of a whole totaling 100%. Each wedge segment illustrates the relative percentage contribution of a category "
        "(e.g., market share, budget breakdown), making relative proportions immediately intuitive."
    )

    svg = build_data_response_analytical_dashboard_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Non-Verbal Data Response: Interpreting Pie Charts",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="39_non_verbal_presentations_interpreting_pie_charts_proportions",
        misconception_tag="attempting_to_show_chronological_time_trends_using_a_static_pie_chart",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_40_non_verbal_presentations_interpreting_histograms_frequencies(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"An operations quality report at {ent['company']} presents delivery times grouped into contiguous intervals (0-15m, 15-30m, 30-45m).\n\n"
        f"How does a 'Histogram' differ from a standard 'Bar Graph' in non-verbal statistical presentation?"
    )

    correct = (
        "A histogram displays the frequency distribution of continuous numerical data grouped into adjacent class intervals without gaps between bars, "
        "whereas a bar graph compares discrete, separate categories with spaces between bars."
    )
    distractors = [
        "A histogram is a decorative circular pie chart with slices representing employee birthday dates.",
        "A histogram is a written paragraph of text containing zero numbers or graphical representations.",
        "Both are identical terms with zero mathematical or visual distinctions in commercial practice.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Histograms depict frequency distributions of continuous quantitative variables across contiguous bins (no gaps between bars). "
        "Standard bar charts compare distinct categorical groups with gaps between bars."
    )

    svg = build_data_response_analytical_dashboard_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Non-Verbal Data Response: Histograms vs. Bar Graphs",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="40_non_verbal_presentations_interpreting_histograms_frequencies",
        misconception_tag="confusing_frequency_distribution_histograms_with_discrete_category_bar_charts",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_41_non_verbal_presentations_written_business_reports_structure(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"{ent['presenter']} compiles a formal 'Written Business Report' to accompany the executive presentation at {ent['company']}.\n\n"
        f"Which structural component ensures a written business report provides executive decision-makers with actionable value?"
    )

    correct = (
        "An Executive Summary outlining key findings and recommendations, followed by an Introduction, detailed Findings with data support, "
        "a balanced Conclusion, and clear, practical Recommendations for strategic action."
    )
    distractors = [
        "A collection of unverified social media rumors compiled without headings, page numbers, or dates.",
        "A fictional novel describing the founder's childhood hobbies without mentioning business operations.",
        "An encrypted cipher that cannot be read by anyone except the company's external IT technician.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A professional business report follows a disciplined architecture: Title page, Table of contents, Executive summary, Terms of reference, "
        "Findings with visual support, Conclusions, and concrete Recommendations to guide executive decisions."
    )

    svg = build_data_response_analytical_dashboard_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Non-Verbal Data Response: Written Business Report Structure",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="41_non_verbal_presentations_written_business_reports_structure",
        misconception_tag="omitting_the_executive_summary_and_actionable_recommendations_from_reports",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_42_scenario_diagnosis_presentation_phase_before_during_after(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    scenarios = [
        ("The presenter checks the venue lighting, tests the data projector cables, and reviews audience profiles.", "Before the presentation", "it involves proactive preparation and technical verification prior to speaking."),
        ("The presenter maintains upright posture, sweeps eye contact across the auditorium, and modulates voice tempo.", "During the presentation", "it encompasses physical delivery and non-verbal communication while speaking to the audience."),
        ("The presenter stands politely, listens actively without interrupting, and promises follow-up on an unknown metric.", "After the presentation", "it governs professional feedback handling and non-aggressive Q&A conduct."),
    ]
    scen_text, right_phase, right_reason = rng.choice(scenarios)

    prompt = (
        f"Consider the following presenter action at {ent['company']}:\n\n"
        f"\"{scen_text}\"\n\n"
        f"Which phase of the presentation mastery cycle is demonstrated in this scenario, and why?"
    )

    correct = f"{right_phase}, because {right_reason}"
    other_phases = [s for s in scenarios if s[1] != right_phase]
    rng.shuffle(other_phases)
    distractors = [f"{op[1]}, because {op[2]}" for op in other_phases]
    distractors.append("During the initial CIPC incorporation phase, because all presentations are filed under company law.")

    options = [correct] + distractors[:3]
    rng.shuffle(options)

    expl = (
        f"The presentation cycle is split into three distinct phases: Before (Preparation), During (Delivery), and After (Q&A/Feedback). "
        f"In this scenario, {scen_text} explicitly falls under {right_phase}."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario Diagnosis: Classifying Presentation Phases",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="42_scenario_diagnosis_presentation_phase_before_during_after",
        misconception_tag="confusing_preparatory_actions_with_active_delivery_or_post_event_feedback",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_43_scenario_diagnosis_selecting_appropriate_visual_aid(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    cases = [
        ("A keynote speaker presenting annual profit results to 450 investors in a darkened convention hall requiring high-impact video clips.", "PowerPoint and Data Projector", "it scales to massive audiences and integrates dynamic multimedia effortlessly."),
        ("A project manager facilitating a 6-person brainstorming session in a rural clinic without electrical power.", "Flipchart", "it operates independently of electricity and captures live participant ideas on portable sheets."),
        ("A technical trainer delivering hands-on software coding training where students must see live digital annotations and save notes.", "Interactive Smartboard", "it allows live touchscreen stylus interaction and saves annotated files directly to cloud storage."),
        ("A trade marketing team setting up an exhibition stall in a busy shopping mall concourse to attract passing foot traffic.", "Pull-up Banners and Posters", "they deliver persistent visual branding and require zero electricity or verbal narration."),
    ]
    case_desc, right_aid, right_reason = rng.choice(cases)

    prompt = (
        f"Review the operational context at {ent['company']}:\n\n"
        f"\"{case_desc}\"\n\n"
        f"Which visual aid is most appropriate for this scenario, and why?"
    )

    correct = f"{right_aid}, because {right_reason}"
    other_cases = [c for c in cases if c[1] != right_aid]
    rng.shuffle(other_cases)
    distractors = [f"{oc[1]}, because {oc[2]}" for oc in other_cases[:3]]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        f"Choosing the right visual aid depends on audience scale, venue infrastructure, and interactive goals. For this context, "
        f"{right_aid} is optimal because {right_reason}"
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario Diagnosis: Selecting the Optimal Visual Aid",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="43_scenario_diagnosis_selecting_appropriate_visual_aid",
        misconception_tag="selecting_inappropriate_visual_aids_that_mismatch_venue_scale_or_power_availability",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_44_scenario_diagnosis_evaluating_non_aggressive_feedback_response(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"During a contentious Q&A session at {ent['company']}, a shareholder shouts that executive forecasts are 'completely delusional'.\n\n"
        f"Which response demonstrates a professional, non-aggressive handling of this hostile feedback?"
    )

    correct = (
        "The presenter remains standing calmly, maintains polite eye contact, acknowledges the shareholder's frustration, "
        "and responds: 'Thank you for raising that concern. Let us review the audited market growth data on Slide 12 that underpins our projections.'"
    )
    distractors = [
        "The presenter shouts back into the microphone, insulting the shareholder's intelligence and ordering security to throw them out.",
        "The presenter begins crying hysterically and accuses the shareholder of ruining their personal career.",
        "The presenter immediately cancels the entire meeting, switches off the lights, and storms out of the auditorium.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Professional non-aggressive feedback handling diffuses hostility. By remaining calm, standing poised, acknowledging the emotion politely, "
        "and refocusing on verified data, the presenter protects corporate credibility and maintains control of the room."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="after", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario Diagnosis: Professional Non-Aggressive Q&A Handling",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="44_scenario_diagnosis_evaluating_non_aggressive_feedback_response",
        misconception_tag="reacting_with_anger_or_sarcasm_when_confronted_with_aggressive_audience_criticism",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_45_scenario_diagnosis_identifying_poor_multimedia_design_flaws(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"An executive slide deck at {ent['company']} features bright yellow text on an orange background, full unformatted paragraphs "
        f"in 9-point font, unlabelled charts, and loud siren sound effects on every bullet point transition.\n\n"
        f"Which critique accurately diagnoses the fatal multimedia design flaws in this presentation?"
    )

    correct = (
        "Poor color contrast makes text illegible, text clutter violates the 6x6 rule causing cognitive overload, unlabelled charts confuse data, "
        "and intrusive sound effects distract attendees from the core strategic message."
    )
    distractors = [
        "The slide deck is flawed solely because it does not include the personal horoscope of every company director.",
        "The slide deck is illegal under JSE listings rules because only black-and-white slides are permitted in South Africa.",
        "The slide deck is flawless and represents the gold standard of modern multimedia graphic design.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Effective multimedia design avoids sensory overload. Clashing low-contrast colors, paragraph-dense slides, missing chart axis labels, "
        "and distracting sound effects sabotage communication and frustrate professional audiences."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="powerpoint", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario Diagnosis: Identifying Multimedia Design Flaws",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="45_scenario_diagnosis_identifying_poor_multimedia_design_flaws",
        misconception_tag="assuming_excessive_sound_effects_and_decorative_colors_enhance_business_presentations",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_46_handling_disruptive_or_aggressive_audience_members(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"During a public stakeholder report delivered by {ent['presenter']}, an audience member repeatedly interrupts, talks over other attendees, "
        f"and refuses to yield the microphone.\n\n"
        f"How should the presenter handle this disruptive attendee professionally without escalating conflict?"
    )

    correct = (
        "Acknowledge their passion politely, remind them of the meeting ground rules and time allocations for other attendees, "
        "offer to discuss their specific points one-on-one during the refreshment break, and firmly direct the microphone to the next questioner."
    )
    distractors = [
        "Physically tackle the disruptive attendee to the ground and confiscate their personal belongings.",
        "Engage in a 45-minute personal screaming match from the podium to prove who has the louder voice.",
        "Immediately surrender the podium and allow the disruptive attendee to deliver the rest of the corporate presentation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "De-escalating disruptive individuals requires firm, polite boundary setting. Reasserting meeting ground rules, offering offline follow-up, "
        "and protecting the speaking rights of other delegates preserves meeting decorum without aggressive confrontation."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="after", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Audience Management: Handling Disruptive Attendees",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="46_handling_disruptive_or_aggressive_audience_members",
        misconception_tag="allowing_a_single_disruptive_individual_to_hijack_the_entire_stakeholder_meeting",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_47_virtual_and_hybrid_video_conferencing_presentation_etiquette(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"{ent['presenter']} prepares to deliver a hybrid presentation via Microsoft Teams / Zoom to international investors across three continents.\n\n"
        f"Which technical and non-verbal protocol is essential for delivering a high-impact virtual business presentation?"
    )

    correct = (
        "Positioning the webcam at eye level, ensuring front-facing lighting without backlighting glare, looking directly into the camera lens "
        "to simulate eye contact, muting non-speaking participants, and sharing optimized slides with minimal lag."
    )
    distractors = [
        "Presenting in a completely dark room with the microphone muted while eating lunch on camera.",
        "Looking down at a smartphone in lap throughout the entire call while showing unformatted desktop files.",
        "Inviting random online gamers to join the executive video call and play video games during financial slides.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Virtual presentation mastery demands disciplined technical setup: eye-level camera framing, professional lighting, direct camera eye contact "
        "(rather than staring at the monitor), clear microphone audio, and structured digital slide sharing."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="during", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Virtual Presentation Etiquette and Technical Setup",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="47_virtual_and_hybrid_video_conferencing_presentation_etiquette",
        misconception_tag="ignoring_camera_framing_lighting_and_audio_etiquette_during_virtual_presentations",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_48_managing_presentation_anxiety_and_nervousness(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"While waiting for {ent['audience']} to settle into their seats, {ent['presenter']} experiences acute stage fright and physical nervousness.\n\n"
        f"What should the presenter understand about presentation nervousness, and how should it be managed constructively?"
    )

    correct = (
        "Nervousness is a completely natural physiological response that dissipates once speaking begins; the presenter should practice deep breathing, "
        "focus on serving the audience rather than self-consciousness, and channel adrenaline into positive vocal energy."
    )
    distractors = [
        "Experiencing nervousness proves that the presenter is permanently incompetent and should immediately cancel the speech.",
        "The presenter should consume three double espresso shots and run laps around the stage to exhaust the nerves.",
        "The presenter should tell the audience they are terrified and beg attendees not to look at them.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Stage fright is normal even for experienced executives. Deep diaphragmatic breathing, thorough rehearsal, and cognitive reframing "
        "(viewing adrenaline as energy rather than fear) channel nervous tension into passionate, engaging delivery."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="before", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Psychological Preparation: Managing Presentation Anxiety",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="48_managing_presentation_anxiety_and_nervousness",
        misconception_tag="viewing_natural_presentation_nerves_as_evidence_of_inherent_incompetence",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_49_strategic_executive_presentations_to_investors_and_boards(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"When pitching a multi-million-rand capital expansion to the Board of Directors at {ent['company']}:\n\n"
        f"Which communication strategy ensures the presentation aligns with executive decision-making criteria?"
    )

    correct = (
        "Leading with the bottom-line financial impact (ROI, payback period, risk mitigation), supporting assertions with rigorous data, "
        "anticipating strategic objections with clear contingency options, and presenting a concise, actionable decision request."
    )
    distractors = [
        "Hiding all cost estimates and demanding that the board approve the funding blindly without asking questions.",
        "Delivering a 4-hour historical lecture on the origins of the steam engine before mentioning the current proposal.",
        "Presenting unsubstantiated optimistic revenue guesses while refusing to disclose operational risks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Executive board presentations demand bottom-line clarity: lead with the core business case, show return on investment (ROI), "
        "address risks transparently, and make the required governance decision or resource allocation crystal clear."
    )

    svg = build_data_response_analytical_dashboard_svg(chart_type="dashboard", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Executive Strategy: High-Stakes Boardroom Presentations",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="49_strategic_executive_presentations_to_investors_and_boards",
        misconception_tag="burying_the_executive_bottom_line_under_mountains_of_unstructured_operational_minutiae",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_50_master_presentation_mastery_and_data_response_synthesis(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"Synthesizing the complete Presentations & Data Responses curriculum at {ent['company']}:\n\n"
        f"Which end-to-end sequence accurately captures the full mastery arc of a professional business communicator?"
    )

    correct = (
        "1. Profile audience and rehearse timing -> 2. Conduct venue and AV equipment checks -> 3. Deliver with upright posture, eye contact, and vocal modulation -> "
        "4. Integrate legible, high-contrast multimedia visual aids -> 5. Handle post-presentation feedback politely and non-aggressively -> "
        "6. Analyze data responses, reflect on unachieved goals, and implement continuous improvements for future presentations."
    )
    distractors = [
        "1. Ignore the audience background -> 2. Hide behind equipment on stage -> 3. Read dense slide text in a monotone whisper -> "
        "4. Argue aggressively with attendees during Q&A -> 5. Shred audience feedback forms -> 6. Conclude.",
        "1. Print 500 uninspected brochures -> 2. Distribute them 30 minutes early to distract attendees -> 3. Skip rehearsal -> "
        "4. Use yellow fonts on orange backgrounds -> 5. Blame listeners for misunderstandings -> 6. Dissolve company.",
        "1. Deliver presentation without visual aids -> 2. Refuse to answer questions -> 3. Conceal all financial graphs -> "
        "4. Leave conference venue immediately -> 5. Threaten critical investors with lawsuits -> 6. Retire.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Mastery of presentation and data response unites rigorous advance preparation, engaging and confident delivery, judicious visual aid selection, "
        "cordial non-aggressive Q&A handling, and disciplined post-event reflection for continuous presentation refinement."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Master Presentation Mastery and Data Response Synthesis",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="50_master_presentation_mastery_and_data_response_synthesis",
        misconception_tag="treating_presentations_as_isolated_one_off_events_rather_than_an_iterative_professional_craft",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


SUBSKILLS_26_50 = [
    ("26_visual_aid_overhead_projector_transparencies_positives", gen_26_visual_aid_overhead_projector_transparencies_positives),
    ("27_visual_aid_overhead_projector_transparencies_negatives", gen_27_visual_aid_overhead_projector_transparencies_negatives),
    ("28_visual_aid_handouts_flyers_brochures_positives", gen_28_visual_aid_handouts_flyers_brochures_positives),
    ("29_visual_aid_handouts_timing_of_distribution_negatives", gen_29_visual_aid_handouts_timing_of_distribution_negatives),
    ("30_visual_aid_flip_charts_small_group_ideation_positives", gen_30_visual_aid_flip_charts_small_group_ideation_positives),
    ("31_visual_aid_flip_charts_legibility_and_messiness_negatives", gen_31_visual_aid_flip_charts_legibility_and_messiness_negatives),
    ("32_visual_aid_interactive_whiteboards_smartboards_positives", gen_32_visual_aid_interactive_whiteboards_smartboards_positives),
    ("33_visual_aid_interactive_whiteboards_loadshedding_tech_negatives", gen_33_visual_aid_interactive_whiteboards_loadshedding_tech_negatives),
    ("34_visual_aid_posters_banners_flags_continuous_display_positives", gen_34_visual_aid_posters_banners_flags_continuous_display_positives),
    ("35_visual_aid_posters_banners_static_nature_negatives", gen_35_visual_aid_posters_banners_static_nature_negatives),
    ("36_non_verbal_presentations_interpreting_tables_columns_rows", gen_36_non_verbal_presentations_interpreting_tables_columns_rows),
    ("37_non_verbal_presentations_interpreting_bar_graphs_comparisons", gen_37_non_verbal_presentations_interpreting_bar_graphs_comparisons),
    ("38_non_verbal_presentations_interpreting_line_graphs_trends", gen_38_non_verbal_presentations_interpreting_line_graphs_trends),
    ("39_non_verbal_presentations_interpreting_pie_charts_proportions", gen_39_non_verbal_presentations_interpreting_pie_charts_proportions),
    ("40_non_verbal_presentations_interpreting_histograms_frequencies", gen_40_non_verbal_presentations_interpreting_histograms_frequencies),
    ("41_non_verbal_presentations_written_business_reports_structure", gen_41_non_verbal_presentations_written_business_reports_structure),
    ("42_scenario_diagnosis_presentation_phase_before_during_after", gen_42_scenario_diagnosis_presentation_phase_before_during_after),
    ("43_scenario_diagnosis_selecting_appropriate_visual_aid", gen_43_scenario_diagnosis_selecting_appropriate_visual_aid),
    ("44_scenario_diagnosis_evaluating_non_aggressive_feedback_response", gen_44_scenario_diagnosis_evaluating_non_aggressive_feedback_response),
    ("45_scenario_diagnosis_identifying_poor_multimedia_design_flaws", gen_45_scenario_diagnosis_identifying_poor_multimedia_design_flaws),
    ("46_handling_disruptive_or_aggressive_audience_members", gen_46_handling_disruptive_or_aggressive_audience_members),
    ("47_virtual_and_hybrid_video_conferencing_presentation_etiquette", gen_47_virtual_and_hybrid_video_conferencing_presentation_etiquette),
    ("48_managing_presentation_anxiety_and_nervousness", gen_48_managing_presentation_anxiety_and_nervousness),
    ("49_strategic_executive_presentations_to_investors_and_boards", gen_49_strategic_executive_presentations_to_investors_and_boards),
    ("50_master_presentation_mastery_and_data_response_synthesis", gen_50_master_presentation_mastery_and_data_response_synthesis),
]

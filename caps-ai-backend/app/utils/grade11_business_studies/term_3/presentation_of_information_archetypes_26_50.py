"""Grade 11 Business Studies - Term 3 - Topic 13: Presentation of business information.
Archetypes 26–50: Handling feedback, written reports, 7-step report writing, flyer design, and synthesis.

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
    build_report_writing_architecture_tree_svg,
    build_visual_aids_effectiveness_matrix_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 26–50
# ---------------------------------------------------------------------------

def build_26_handling_questions_rephrasing_and_clarification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"An investor asks a lengthy, convoluted question during a presentation by {presenter}. "
        "Why should the presenter rephrase and repeat the question before providing an answer?"
    )
    correct = "To ensure the entire audience has heard the question, confirm personal understanding, and organize thoughts before answering."
    distractors = [
        "To mock the questioner's poor grammar and make them feel embarrassed in public.",
        "To pretend that the question was never asked and smoothly change the subject entirely.",
        "To run out the remaining conference clock so no more questions can be asked.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="26_handling_questions_rephrasing_and_clarification",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Rephrasing or restating a question ensures that all attendees hear what was asked, verifies that the presenter understood correctly, "
            "and buys valuable seconds to structure a coherent, focused response."
        ),
        hints=[
            "Restating confirms mutual understanding between speaker and audience.",
            "It ensures delegates at the back of the room hear the inquiry clearly.",
            "It gives the presenter a moment to structure a concise answer.",
        ],
        misconception_tags=["treats_rephrasing_as_delay_tactic", "confuses_clarification_with_defensiveness"],
        svg_diagram=svg,
    )


def build_27_handling_questions_addressing_topic_not_person(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"During a tense Q&A session, a delegate questions the presenter's personal competence rather than the data presented. "
        f"How should {presenter} handle this challenge professionally?"
    )
    correct = "Address the business topic and factual merits of the issue calmly without engaging in personal insults or defensive retaliation."
    distractors = [
        "Retaliate immediately by insulting the delegate's qualifications and professional history.",
        "Demand that security guards remove the delegate immediately from the building.",
        "Break down into tears and leave the auditorium without finishing the session.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="27_handling_questions_addressing_topic_not_person",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A professional presenter focuses strictly on the objective subject matter and underlying facts, refusing to be drawn into personal disputes, "
            "insults, or emotional clashes."
        ),
        hints=[
            "Separate the message from the messenger.",
            "Maintain professional dignity by sticking to objective facts and operational data.",
            "Avoid defensive or aggressive personal counter-attacks.",
        ],
        misconception_tags=["believes_personal_retaliation_is_warranted", "confuses_assertiveness_with_aggression"],
        svg_diagram=svg,
    )


def build_28_handling_questions_acknowledging_good_contributions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"An attendee offers an insightful perspective that expands upon {presenter}'s presentation. "
        "What is the best way for the presenter to respond to this contribution?"
    )
    correct = "Acknowledge the valuable contribution cordially, validate the insight, and tie it back to the core objectives of the presentation."
    distractors = [
        "Dismiss the comment curtly to demonstrate that only the main presenter is qualified to share insights.",
        "Claim immediate credit for having thought of the idea earlier without acknowledging the attendee.",
        "Interrupt the attendee aggressively and tell them to remain silent until the session ends.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="28_handling_questions_acknowledging_good_contributions",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Cordially acknowledging constructive feedback and valuable audience contributions creates goodwill, fosters collaborative discussion, "
            "and reinforces key presentation themes."
        ),
        hints=[
            "Recognizing good input demonstrates confidence and humility.",
            "Connecting valid audience points to the central theme enriches the session.",
            "Arrogant dismissal alienates the room.",
        ],
        misconception_tags=["assumes_presenters_must_monopolize_insights", "confuses_validation_with_loss_of_authority"],
        svg_diagram=svg,
    )


def build_29_handling_questions_admitting_unknown_answers_honestly(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"A shareholder asks {presenter} for a highly specific legal statistic that the presenter does not possess. "
        "What is the most professional way to handle this situation?"
    )
    correct = "Acknowledge honestly that the exact data is not at hand, offer to investigate the matter, and commit to following up directly with the shareholder."
    distractors = [
        "Fabricate an estimated number on the spot and state it with absolute certainty to avoid looking uninformed.",
        "Tell the shareholder that their question is irrelevant and refuse to speak to them further.",
        "Blame junior administrative assistants publicly for failing to include the statistic in the presentation folder.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="29_handling_questions_admitting_unknown_answers_honestly",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Honesty maintains credibility. When a presenter does not know an answer, the professional approach is to openly admit it, "
            "promise to find the verified information, and follow up with the inquirer promptly."
        ),
        hints=[
            "Fabricating false information destroys professional integrity when discovered.",
            "Promising to investigate and follow up demonstrates thoroughness and accountability.",
            "Admitting a knowledge gap honestly is respected more than guessing.",
        ],
        misconception_tags=["advocates_guessing_or_bluffing_answers", "fears_loss_of_face_over_factual_accuracy"],
        svg_diagram=svg,
    )


def build_30_handling_questions_admitting_mistakes_non_aggressively(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"An auditor points out a calculation discrepancy on slide 14 of {presenter}'s presentation. "
        "How should the presenter respond to maintain ethical and professional standards?"
    )
    correct = "Politely acknowledge the error without defensiveness, express gratitude for the correction, and commit to issuing an amended version."
    distractors = [
        "Argue aggressively that the auditor is mathematically illiterate and demand an apology.",
        "Deny that slide 14 exists and quickly delete the file from the projection laptop.",
        "Accuse the auditor of corporate espionage and order them to leave the building immediately.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="30_handling_questions_admitting_mistakes_non_aggressively",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "When an honest error is identified, the presenter should accept the correction gracefully, thank the attendee, "
            "and take responsibility to rectify the data in the official record."
        ),
        hints=[
            "Defensiveness turns a minor typographical error into a major credibility crisis.",
            "Gracefully thanking the spotter shows professional maturity.",
            "Correcting mistakes transparently preserves stakeholder trust.",
        ],
        misconception_tags=["defends_obvious_errors_aggressively", "confuses_humility_with_incompetence"],
        svg_diagram=svg,
    )


def build_31_handling_questions_maintaining_professional_composure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]
    challenge = sc["challenge"]

    prompt = (
        f"Faced with {challenge}, how should {presenter} maintain professional composure during the session?"
    )
    correct = "Remain calm and poised, maintain steady breathing and a measured vocal tone, and respond systematically using verifiable facts."
    distractors = [
        "Slam the podium repeatedly and shout louder than the attendees to establish dominance.",
        "Fold arms, stare down at the floor in sullen silence, and refuse to conclude the presentation.",
        "Threaten to sue all attendees for defamation if questioning continues.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="31_handling_questions_maintaining_professional_composure",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Maintaining composure during hostile or challenging questioning requires emotional self-regulation, steady breathing, "
            "a polite vocal tone, and reliance on verifiable operational evidence."
        ),
        hints=[
            "Emotional outbursts undermine the presenter's credibility instantly.",
            "Calm, measured responses diffuse hostility in executive meetings.",
            "Let facts and logic drive the response.",
        ],
        misconception_tags=["equates_anger_with_authority", "assumes_emotional_outbursts_are_justified"],
        svg_diagram=svg,
    )


def build_32_handling_questions_refraining_from_debates_and_arguments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]

    prompt = (
        f"A participant repeatedly tries to draw {presenter} into an extended political debate during an operational presentation. "
        "What is the most effective way for the presenter to handle this situation?"
    )
    correct = "Politely state that the matter falls outside the session scope, offer to discuss it privately after the meeting, and steer discussion back to the agenda."
    distractors = [
        "Abandon the scheduled agenda and spend the remaining two hours arguing intensely with the participant.",
        "Encourage the audience to vote on whether the participant should be physically evicted.",
        "Resign on the spot from the company to protest the participant's ideological stance.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="32_handling_questions_refraining_from_debates_and_arguments",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A presenter must refrain from getting sidetracked into unproductive debates. Stating diplomatically that the topic is outside the session's scope "
            "and offering an offline follow-up protects the meeting's agenda and respects other attendees' time."
        ),
        hints=[
            "Extended arguments derail the meeting schedule and bore other participants.",
            "Diplomatically defer non-agenda topics to one-on-one discussions after the meeting.",
            "Keep the entire group focused on the defined objectives.",
        ],
        misconception_tags=["allows_single_attendee_to_hijack_agenda", "believes_every_debate_must_be_fought_publicly"],
        svg_diagram=svg,
    )


def build_33_reasons_why_presentations_must_be_written(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"The board of directors at {company} requires all executive presentations to be documented in a written report. "
        "Why is written documentation indispensable for commercial business presentations?"
    )
    correct = "It provides a permanent legal record, allows stakeholders to review complex data at their own pace, reduces ambiguity, and ensures institutional memory."
    distractors = [
        "It eliminates the need for businesses to maintain accounting departments or hire auditors.",
        "It prevents all customers from ever returning defective merchandise under warranty.",
        "It serves solely as scrap paper for factory workers to use during packaging operations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="33_reasons_why_presentations_must_be_written",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Written presentations provide permanent tangible evidence, enable auditing, allow stakeholders to study dense calculations thoroughly, "
            "and create an authoritative corporate archive that survives staff turnover."
        ),
        hints=[
            "Spoken words fade, but written records provide an enduring legal and operational audit trail.",
            "Stakeholders need written text to verify complex figures and terms.",
            "Written reports preserve corporate knowledge over time.",
        ],
        misconception_tags=["underestimates_importance_of_permanent_records", "assumes_oral_agreements_are_sufficient"],
        svg_diagram=svg,
    )


def build_34_types_of_written_information_business_reports(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"Management at {company} commissions a formal business report. "
        "Which statement BEST describes the core characteristics and primary function of a formal business report?"
    )
    correct = "A structured, factual document that investigates a specific business issue, analyzes findings objectively, and recommends actionable operational solutions."
    distractors = [
        "An informal handwritten diary entry recording personal feelings and gossip about colleagues.",
        "A promotional retail coupon booklet offering discounts on consumer household groceries.",
        "A creative fictional novel written to entertain business school students during holidays.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="34_types_of_written_information_business_reports",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A formal business report is an organized, factual document that examines a specific operational problem or opportunity, "
            "evaluates data objectively, and delivers informed recommendations to decision-makers."
        ),
        hints=[
            "Reports are formal, structured, and factual.",
            "They investigate an issue, evaluate evidence, and propose solutions.",
            "They guide managerial decision-making.",
        ],
        misconception_tags=["confuses_business_report_with_fictional_writing", "misunderstands_formal_business_documentation"],
        svg_diagram=svg,
    )


def build_35_types_of_written_information_business_plans(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"The executive team at {company} compiles a business plan for an upcoming expansion. "
        "What distinguishes a business plan from routine operational correspondence?"
    )
    correct = "It is a comprehensive strategic blueprint detailing business goals, market research, financial forecasts, and operational plans to secure capital and guide future growth."
    distractors = [
        "It is a single-page notice pinned on a staff bulletin board announcing the date of the office year-end party.",
        "It is a shipping receipt issued by a courier firm confirming the delivery of paper envelopes.",
        "It is an urgent internal email instructing employees to evacuate the premises during a fire drill.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="35_types_of_written_information_business_plans",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A business plan is an overarching forward-looking blueprint. It articulates market strategy, operational architecture, "
            "management structure, and detailed financial projections to attract investors and guide strategic execution."
        ),
        hints=[
            "A business plan is forward-looking and comprehensive.",
            "It combines marketing, operational, financial, and management plans.",
            "It is used to secure funding and steer enterprise growth.",
        ],
        misconception_tags=["confuses_business_plan_with_routine_memos", "underestimates_comprehensive_strategic_scope"],
        svg_diagram=svg,
    )


def build_36_types_of_written_information_informational_reports(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"The compliance officer at {company} prepares a monthly informational report for the board. "
        "What is the defining characteristic of an informational report?"
    )
    correct = "It provides factual updates, statistics, or procedural compliance data without offering deep causal analysis or subjective recommendations."
    distractors = [
        "It recommends the immediate hostile takeover of competing enterprises without presenting facts.",
        "It consists entirely of artistic charcoal drawings without any text, headings, or metrics.",
        "It serves solely to alter statutory legislation passed by the national parliament.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="36_types_of_written_information_informational_reports",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Informational reports present straightforward facts, figures, and status updates (such as attendance records or monthly expenditure summaries) "
            "without extensive causal analysis, interpretations, or recommendations."
        ),
        hints=[
            "Informational reports stick strictly to reporting the facts as they are.",
            "They answer 'what happened' rather than 'why it happened' or 'what should we do next'.",
            "They do not typically contain strategic recommendations.",
        ],
        misconception_tags=["expects_recommendations_in_informational_reports", "confuses_informational_with_analytical_reports"],
        svg_diagram=svg,
    )


def build_37_types_of_written_information_research_reports(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"The market development division at {company} compiles a formal research report. "
        "Which element is uniquely central to a research report in business practice?"
    )
    correct = "Systematic empirical investigation using methodology, data collection from primary or secondary sources, and scientific validation of findings."
    distractors = [
        "Unverified rumours overheard in cafeteria conversations without supporting evidence.",
        "A collection of motivational quotes copied from public social media profiles.",
        "A list of prospective baby names submitted by staff members.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="37_types_of_written_information_research_reports",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Research reports are built upon rigorous, systematic investigation. They document research methodology, "
            "present data collected through surveys, experiments, or literature reviews, and provide substantiated findings."
        ),
        hints=[
            "Research reports require methodology, data gathering, and empirical evidence.",
            "They test hypotheses or investigate unknown market questions scientifically.",
            "Look for structured data collection and objective analysis.",
        ],
        misconception_tags=["relies_on_anecdotal_rumours_instead_of_research", "ignores_methodology_requirements"],
        svg_diagram=svg,
    )


def build_38_types_of_written_information_analytical_reports(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"Following a sharp decline in regional sales, executive management at {company} requests an analytical report. "
        "What distinguishes an analytical report from a purely informational report?"
    )
    correct = "An analytical report not only presents factual data but also evaluates root causes, weighs alternative solutions, and delivers justified recommendations."
    distractors = [
        "An analytical report excludes all numbers, graphs, and evidence to focus solely on emotional poetry.",
        "An analytical report is limited strictly to recording employee clock-in and clock-out timestamps.",
        "An analytical report must be kept secret from executive directors and shared only with competitors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="38_types_of_written_information_analytical_reports",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Unlike informational reports which merely describe facts, analytical reports probe deeper by explaining causes, "
            "evaluating strategic options, and recommending solutions to business challenges."
        ),
        hints=[
            "Analytical reports interpret the data to find underlying causes.",
            "They weigh pros and cons of possible actions.",
            "They culminate in actionable recommendations for management.",
        ],
        misconception_tags=["treats_analytical_reports_as_passive_data_dumps", "overlooks_evaluative_recommendations"],
        svg_diagram=svg,
    )


def build_39_report_writing_step_1_terms_of_reference(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"When beginning the business report writing process at {company}, why is defining the 'Terms of Reference' the critical first step?"
    )
    correct = "It clearly defines the report's purpose, scope, boundaries, target audience, and deadlines, ensuring the writer stays focused on key objectives."
    distractors = [
        "It formats all page margins into diagonal zig-zags to make the document look modern.",
        "It prints 500 copies of blank paper to verify that the office printer is functioning properly.",
        "It enables the writer to formulate final recommendations before conducting any research.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="39_report_writing_step_1_terms_of_reference",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Terms of Reference establish the mission of the report: who requested it, what specific questions must be answered, "
            "what boundaries/limits apply, and when it is due. This prevents wasted effort on irrelevant tangents."
        ),
        hints=[
            "Step 1 sets the rules and boundaries of the assignment.",
            "It specifies purpose, scope, audience, and deadlines.",
            "Without clear terms of reference, a report easily loses focus.",
        ],
        misconception_tags=["formulates_recommendations_before_defining_scope", "skips_terms_of_reference"],
        svg_diagram=svg,
    )


def build_40_report_writing_step_2_conduct_research_and_data_collection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"In Step 2 of report writing at {company}, the investigator gathers data. "
        "Which approach reflects sound business methodology during the research and data collection phase?"
    )
    correct = "Gathering relevant, reliable data from authentic primary sources (surveys, interviews) and verified secondary sources (industry reports, financial audits)."
    distractors = [
        "Copying opinions from anonymous internet forums without verifying facts or credentials.",
        "Fabricating fictional survey statistics to ensure results match management's preconceived biases.",
        "Refusing to collect any data to save time and proceeding directly to binding the document.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="40_report_writing_step_2_conduct_research_and_data_collection",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Step 2 requires rigorous data collection from reputable primary sources (first-hand observation, internal audits, surveys) "
            "and secondary sources (published market stats, industry benchmarks) to establish a factual foundation."
        ),
        hints=[
            "Reliable business reports require verified, authentic data sources.",
            "Data can be primary (first-hand) or secondary (published records).",
            "Unsubstantiated rumours do not belong in formal business research.",
        ],
        misconception_tags=["relies_on_unverified_rumours", "fabricates_convenient_survey_data"],
        svg_diagram=svg,
    )


def build_41_report_writing_step_3_write_outline_and_structure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"Why must the report writer at {company} construct a structured outline in Step 3 before drafting full paragraphs?"
    )
    correct = "An outline organizes findings into logical headings and subheadings, discards irrelevant data, and ensures a coherent flow of arguments."
    distractors = [
        "An outline is legally required to be stamped by the High Court before any typing can begin.",
        "An outline ensures that all sentences contain exactly seven words to maintain rhythm.",
        "An outline allows the writer to publish the report without writing the body sections.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="41_report_writing_step_3_write_outline_and_structure",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Developing an outline establishes a logical skeleton (Title, Table of Contents, Executive Summary, Introduction, "
            "Findings, Conclusions, Recommendations), categorizing information systematically before drafting."
        ),
        hints=[
            "An outline is like an architectural blueprint for the document.",
            "It groups data into logical headings and subheadings.",
            "It eliminates irrelevant research before full drafting begins.",
        ],
        misconception_tags=["writes_unstructured_draft_without_outline", "confuses_outline_with_final_report"],
        svg_diagram=svg,
    )


def build_42_report_writing_step_4_write_first_draft(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"During Step 4 of the report writing process at {company}, the author produces the first draft. "
        "What should the writer primarily focus on during this initial drafting stage?"
    )
    correct = "Fleshing out the outline into complete, coherent paragraphs, presenting facts objectively, and getting all essential ideas down without premature perfectionism."
    distractors = [
        "Spending three days polishing the calligraphy of the document title while leaving all body chapters empty.",
        "Immediately printing and binding 500 gold-embossed copies for board distribution before proofreading.",
        "Deleting all gathered evidence and writing a personal opinion piece on unrelated hobbies.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="42_report_writing_step_4_write_first_draft",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The initial drafting stage focuses on converting outline headings into full explanations, inserting evidence, "
            "and ensuring all core arguments are articulated without getting stalled by minor formatting details."
        ),
        hints=[
            "The first draft is about getting all necessary content written and structured.",
            "Do not confuse early drafting with final polished publication.",
            "Focus on completeness, clarity, and factual continuity.",
        ],
        misconception_tags=["mistakes_first_draft_for_final_deliverable", "suffers_paralysis_over_formatting"],
        svg_diagram=svg,
    )


def build_43_report_writing_step_5_analyze_data_and_record_findings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"In Step 5 of the business report process, the team at {company} analyzes collected data and records findings. "
        "What does this analytical step require the writer to do?"
    )
    correct = "Interpret raw data objectively, identify patterns, correlations, and anomalies, and explain what the evidence actually means for the business."
    distractors = [
        "Manipulate the numbers so that all departments appear equally profitable regardless of reality.",
        "Replace all recorded data with unverified emotional anecdotes from former employees.",
        "Discard all unfavorable findings to ensure management does not face any bad news.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="43_report_writing_step_5_analyze_data_and_record_findings",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Step 5 transforms raw facts and metrics into meaningful intelligence. The writer identifies trends, benchmarks, "
            "and root causes, explaining the business implications impartially."
        ),
        hints=[
            "Data analysis goes beyond presenting raw numbers; it interprets their meaning.",
            "Look for objectivity and identification of trends or operational bottlenecks.",
            "Honest analysis reports both positive and negative findings.",
        ],
        misconception_tags=["suppresses_unfavourable_findings", "treats_raw_numbers_as_self_explanatory"],
        svg_diagram=svg,
    )


def build_44_report_writing_step_6_recommend_course_of_action(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"In Step 6 of compiling a business report for {company}, the author formulates recommendations. "
        "What standard must effective business report recommendations strictly meet?"
    )
    correct = "They must be realistic, actionable, cost-effective, directly substantiated by the report findings, and assigned with clear implementation timeframes."
    distractors = [
        "They should propose impossible, exorbitant schemes that the business cannot afford or legally execute.",
        "They must be completely detached from the findings and based solely on random speculation.",
        "They should advise management to shut down the enterprise whenever any challenge is identified.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="44_report_writing_step_6_recommend_course_of_action",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Recommendations provide executive decision-makers with practical next steps. They must be grounded directly in the analyzed findings, "
            "financially and operationally feasible, and accompanied by timelines and responsibilities."
        ),
        hints=[
            "Recommendations must be SMART: specific, measurable, achievable, relevant, and time-bound.",
            "They must logically flow from the findings in the report, not out of nowhere.",
            "Practical feasibility is essential for management sign-off.",
        ],
        misconception_tags=["proposes_unsubstantiated_unrealistic_solutions", "detaches_recommendations_from_findings"],
        svg_diagram=svg,
    )


def build_45_report_writing_step_7_edit_proofread_and_distribute(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"Step 7 is the final stage of report production at {company}. "
        "Which activities must be executed thoroughly before distributing the report to stakeholders?"
    )
    correct = "Proofreading for spelling and grammatical errors, verifying figure accuracy, checking layout and page numbering, and delivering via appropriate secure channels."
    distractors = [
        "Randomly swapping paragraphs around to create suspense for the executive readers.",
        "Deleting the executive summary and conclusions to force readers to decipher raw appendices.",
        "Handing out copies only to unauthorized competitors before internal executives receive it.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="45_report_writing_step_7_edit_proofread_and_distribute",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Final editing and proofreading eliminate typos, verify calculations, confirm that references match, "
            "ensure professional formatting, and ensure the document reaches intended decision-makers securely."
        ),
        hints=[
            "Typos and incorrect numbers undermine the entire credibility of a report.",
            "Proofreading catches formatting anomalies, broken references, and spelling slips.",
            "Secure, timely distribution concludes the lifecycle.",
        ],
        misconception_tags=["skips_final_proofreading", "ignores_secure_distribution_protocols"],
        svg_diagram=svg,
    )


def build_46_business_reports_critical_analysis_and_improvements(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"A draft business report submitted to the board of {company} is criticized for being overly dense, jargon-laden, and lacking clear headings. "
        "Which remediation strategy will MOST effectively improve the quality and usability of this report?"
    )
    correct = "Add an executive summary, insert descriptive numbered headings, use bullet points for key takeaways, replace jargon with plain language, and visualize data in tables or charts."
    distractors = [
        "Double the volume of technical jargon and delete all numbers so nobody can challenge the text.",
        "Remove all page breaks and condense the entire report into a single 40-page paragraph.",
        "Change the language of the entire report to Latin to make it appear ancient and prestigious.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="46_business_reports_critical_analysis_and_improvements",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Critically improving a poor report involves enhancing readability: adding an executive summary, structuring sections with numbered headings, "
            "using plain language, incorporating bullet points, and using visual charts to summarize complex data."
        ),
        hints=[
            "Busy executives need reports that are easy to navigate and digest.",
            "Clear headings, bullet summaries, and plain language dramatically improve readability.",
            "Visual aids break up dense blocks of text.",
        ],
        misconception_tags=["assumes_complex_jargon_signals_high_quality", "neglects_reader_navigation_tools"],
        svg_diagram=svg,
    )


def build_47_composing_flyers_central_theme_and_appeal(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"When designing a promotional flyer for a new product line at {company}, why is establishing a single central theme essential?"
    )
    correct = "A central theme gives the flyer an immediate focus, preventing confusion and ensuring prospective customers instantly understand the core value proposition."
    distractors = [
        "A central theme allows the business to print flyers without including contact numbers or addresses.",
        "A central theme guarantees that every recipient will purchase the product within 24 hours.",
        "A central theme forces the company to adopt a non-profit legal ownership structure.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="47_composing_flyers_central_theme_and_appeal",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A flyer has only a few seconds to capture a customer's interest. Having a clear, unified central theme ensures that "
            "the core message and promotional offer are communicated instantly without competing distractions."
        ),
        hints=[
            "Flyers must deliver an immediate, focused visual impact.",
            "A single central theme prevents competing messages from confusing the reader.",
            "It directs customer attention directly to the core offer.",
        ],
        misconception_tags=["overloads_flyers_with_multiple_competing_themes", "confuses_flyer_theme_with_legal_status"],
        svg_diagram=svg,
    )


def build_48_composing_flyers_visual_hierarchy_layout_and_aida(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]

    prompt = (
        f"The graphic designer composing promotional flyers for {company} applies the AIDA framework (Attention, Interest, Desire, Action). "
        "Which layout strategy correctly reflects this marketing principle?"
    )
    correct = "A bold eye-catching headline captures Attention, engaging benefits spark Interest and Desire, and prominent contact details prompt immediate customer Action."
    distractors = [
        "Hiding the contact details and price behind a scratch-off opaque sticker to frustrate readers.",
        "Placing a small footnote at the bottom that advises customers to purchase products from a rival firm.",
        "Printing continuous unformatted paragraphs of legal disclaimers without images or headlines.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_visual_aids_effectiveness_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="48_composing_flyers_visual_hierarchy_layout_and_aida",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A flyer designed on the AIDA model uses visual hierarchy: an impactful visual/headline for Attention, compelling benefits for Interest, "
            "appealing incentives for Desire, and clear, convenient call-to-action details (phone, website, address) for Action."
        ),
        hints=[
            "AIDA stands for Attention, Interest, Desire, and Action.",
            "The headline grabs attention; benefits build interest and desire; contact info triggers action.",
            "Clear contact details and calls to action are essential.",
        ],
        misconception_tags=["omits_call_to_action_on_flyers", "neglects_visual_hierarchy"],
        svg_diagram=svg,
    )


def build_49_scenario_identification_presentation_defects(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    presenter = sc["presenter"]
    company = sc["company"]

    prompt = (
        f"During a critical presentation at {company}, {presenter} spoke in an unvarying monotone, turned their back to the audience to read small 10-point slide text, "
        "and angrily argued with a director who questioned a sales projection. Which diagnosis correctly identifies the major presentation defects?"
    )
    correct = "Defective vocal modulation, over-reliance on reading slides while breaking eye contact, and failure to maintain professional composure during feedback."
    distractors = [
        "Exemplary adherence to the seven-step report writing architecture and outstanding active listening.",
        "Effective application of the AIDA principle combined with advanced statistical data triangulation.",
        "Appropriate use of printed handouts and flawless rehearsal of conference timing.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_presentation_planning_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="49_scenario_identification_presentation_defects",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The presenter exhibited multiple critical defects: poor vocal variety (monotone), reading from slides rather than engaging the audience, "
            "and emotional defensiveness during questioning instead of maintaining professional composure."
        ),
        hints=[
            "Identify the violations of best practices described in the scenario.",
            "Monotone speech, reading slides, and arguing with questioners are severe errors.",
            "These behaviors destroy presenter credibility.",
        ],
        misconception_tags=["fails_to_diagnose_presentation_defects", "condones_unprofessional_feedback_handling"],
        svg_diagram=svg,
    )


def build_50_master_presentation_and_business_reporting_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    company = sc["company"]
    presenter = sc["presenter"]

    prompt = (
        f"To ensure {company}'s strategic communications remain world-class, {presenter} synthesizes verbal presentation delivery with formal written reporting. "
        "Which integrated policy BEST ensures comprehensive communication excellence across the enterprise?"
    )
    correct = "Combining thorough audience analysis, dynamic verbal delivery supported by clear visual aids, courteous feedback management, and rigorous written reports grounded in substantiated facts."
    distractors = [
        "Eliminating written documentation entirely and conducting all corporate governance exclusively through unrecorded casual conversations.",
        "Refusing to allow shareholders or employees to ask questions or view financial figures under any circumstances.",
        "Basing all executive decisions on unverified flyer advertisements while ignoring audited financial reports.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_report_writing_architecture_tree_svg(seed)
    return make_6pillar_question(
        subskill_id="50_master_presentation_and_business_reporting_synthesis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Business communication excellence synthesizes verbal and written dimensions: rigorous preparation and audience analysis, engaging oral delivery, "
            "judicious visual aid usage, non-defensive Q&A handling, and verifiable written reports with actionable recommendations."
        ),
        hints=[
            "Look for the comprehensive strategy that unifies verbal presentation, visual aids, and formal written reporting.",
            "Effective enterprise communication relies on both polished oral delivery and substantiated written documentation.",
            "Synthesizing these elements ensures credibility and strategic clarity.",
        ],
        misconception_tags=["assumes_verbal_and_written_are_mutually_exclusive", "neglects_holistic_communication_governance"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Dictionary of Archetype Builders 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_handling_questions_rephrasing_and_clarification": build_26_handling_questions_rephrasing_and_clarification,
    "27_handling_questions_addressing_topic_not_person": build_27_handling_questions_addressing_topic_not_person,
    "28_handling_questions_acknowledging_good_contributions": build_28_handling_questions_acknowledging_good_contributions,
    "29_handling_questions_admitting_unknown_answers_honestly": build_29_handling_questions_admitting_unknown_answers_honestly,
    "30_handling_questions_admitting_mistakes_non_aggressively": build_30_handling_questions_admitting_mistakes_non_aggressively,
    "31_handling_questions_maintaining_professional_composure": build_31_handling_questions_maintaining_professional_composure,
    "32_handling_questions_refraining_from_debates_and_arguments": build_32_handling_questions_refraining_from_debates_and_arguments,
    "33_reasons_why_presentations_must_be_written": build_33_reasons_why_presentations_must_be_written,
    "34_types_of_written_information_business_reports": build_34_types_of_written_information_business_reports,
    "35_types_of_written_information_business_plans": build_35_types_of_written_information_business_plans,
    "36_types_of_written_information_informational_reports": build_36_types_of_written_information_informational_reports,
    "37_types_of_written_information_research_reports": build_37_types_of_written_information_research_reports,
    "38_types_of_written_information_analytical_reports": build_38_types_of_written_information_analytical_reports,
    "39_report_writing_step_1_terms_of_reference": build_39_report_writing_step_1_terms_of_reference,
    "40_report_writing_step_2_conduct_research_and_data_collection": build_40_report_writing_step_2_conduct_research_and_data_collection,
    "41_report_writing_step_3_write_outline_and_structure": build_41_report_writing_step_3_write_outline_and_structure,
    "42_report_writing_step_4_write_first_draft": build_42_report_writing_step_4_write_first_draft,
    "43_report_writing_step_5_analyze_data_and_record_findings": build_43_report_writing_step_5_analyze_data_and_record_findings,
    "44_report_writing_step_6_recommend_course_of_action": build_44_report_writing_step_6_recommend_course_of_action,
    "45_report_writing_step_7_edit_proofread_and_distribute": build_45_report_writing_step_7_edit_proofread_and_distribute,
    "46_business_reports_critical_analysis_and_improvements": build_46_business_reports_critical_analysis_and_improvements,
    "47_composing_flyers_central_theme_and_appeal": build_47_composing_flyers_central_theme_and_appeal,
    "48_composing_flyers_visual_hierarchy_layout_and_aida": build_48_composing_flyers_visual_hierarchy_layout_and_aida,
    "49_scenario_identification_presentation_defects": build_49_scenario_identification_presentation_defects,
    "50_master_presentation_and_business_reporting_synthesis": build_50_master_presentation_and_business_reporting_synthesis,
}

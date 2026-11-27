"""Grade 10 Business Studies Term 3 Topic 14: Presentation of Business Information.
Archetypes 26 to 50.

Subskills:
26_presentation_planning_defining_objectives
27_audience_analysis_and_demographic_tailoring
28_structuring_a_presentation_introduction_body_conclusion
29_crafting_an_impactful_presentation_introduction
30_designing_a_memorable_presentation_conclusion
31_venue_logistics_and_equipment_pre_check
32_time_management_and_presentation_duration
33_rehearsal_techniques_and_peer_critique
34_vocal_delivery_pitch_tone_and_pacing
35_body_language_posture_and_eye_contact
36_managing_presentation_anxiety_and_nervousness
37_maintaining_audience_engagement_and_interest
38_effective_use_of_presentation_notes_and_cue_cards
39_handling_audience_questions_structured_approach
40_managing_difficult_or_hostile_audience_members
41_admitting_knowledge_gaps_and_following_up
42_evaluating_presentation_feedback_and_self_critique
43_written_presentation_editing_and_proofreading
44_plain_language_principles_in_business_writing
45_ethical_transparency_in_business_reporting
46_cross_cultural_considerations_in_presentations
47_interactive_presentation_technologies_and_polls
48_remedying_equipment_failure_during_presentations
49_comparing_presentation_modalities_for_stakeholders
50_master_business_presentation_capstone_case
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


def archetype_26_presentation_planning_defining_objectives(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 1: Planning", seed=seed)

    question_text = (
        f"Before designing slides for '{enterprise['topic']}' at {enterprise['name']}, {enterprise['presenter']} "
        f"clarifies the primary aim of the presentation. Why is establishing clear presentation objectives critical in the planning phase?"
    )
    correct = (
        "It focuses research, guides content selection, ensures all arguments support a unified goal, and provides a benchmark to measure communication success."
    )
    distractors = [
        "It legally forces the audience to sign a binding financial loan agreement upon entering the room.",
        "It eliminates all need for the presenter to gather data, review facts, or rehearse spoken arguments.",
        "It guarantees that no audience member will ever hold a different opinion from executive management.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="26_presentation_planning_defining_objectives",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Defining clear objectives answers: What should the audience know, feel, or do after this presentation? "
            "It filters relevant facts from unnecessary clutter, structures arguments logically, and ensures efficient time management."
        ),
        diagram_svg=svg,
        hints=[
            "Objectives give direction to every element of the presentation.",
            "Without clear goals, presentations become rambling and unfocused.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_presentations_succeed_without_defined_goals", "confusing_objectives_with_legal_contracts"],
        difficulty="easy",
    )


def archetype_27_audience_analysis_and_demographic_tailoring(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 1: Planning", seed=seed)

    question_text = (
        f"{enterprise['presenter']} must present '{enterprise['topic']}' to two separate groups: a panel of institutional bankers "
        f"and a group of community factory workers. How should audience analysis shape the presentation strategy?"
    )
    correct = (
        "Content, technical terminology, and visual aids must be adapted to each group's education level, financial background, and specific interests."
    )
    distractors = [
        "Deliver an identical 4-hour speech using obscure financial formulas to both groups without altering a single word.",
        "Refuse to speak with factory workers and cancel the presentation because only bankers matter in business.",
        "Require community workers to pass an advanced tertiary accounting exam before entering the auditorium.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="27_audience_analysis_and_demographic_tailoring",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Audience analysis examines listeners' background, knowledge level, expectations, and attitudes. "
            "Tailoring tone, vocabulary, examples, and visual aids ensures the message resonates effectively with each distinct stakeholder group."
        ),
        diagram_svg=svg,
        hints=[
            "Different audiences have different knowledge levels and concerns.",
            "Bankers focus on financial metrics; shopfloor workers focus on operational and job impacts.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["one_size_fits_all_presentation_fallacy", "ignoring_audience_demographics_and_concerns"],
        difficulty="medium",
    )


def archetype_28_structuring_a_presentation_introduction_body_conclusion(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 2: Design", seed=seed)

    question_text = (
        f"{enterprise['name']} requires presenters to follow the classic three-part presentation structure. "
        f"Which sequence accurately outlines this structural framework and its respective functions?"
    )
    correct = (
        "Introduction (capture attention & outline purpose) -> Body (present evidence, data & analysis in logical order) -> Conclusion (summarize key takeaways & state next steps)."
    )
    distractors = [
        "Conclusion (read final summary) -> Body (show random charts) -> Introduction (welcome guests after everyone has left).",
        "Body (list raw numbers) -> Conclusion (apologize for errors) -> Introduction (admit lack of preparation).",
        "Introduction (tell jokes) -> Introduction part 2 (repeat jokes) -> Final invoice distribution without any business content.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="28_structuring_a_presentation_introduction_body_conclusion",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The classic tripartite structure consists of: (1) Introduction (hook, thesis, agenda), (2) Body (supporting points organized "
            "logically with evidence/visuals), and (3) Conclusion (summary of main findings, call to action, and Q&A transition)."
        ),
        diagram_svg=svg,
        hints=[
            "Tell them what you are going to tell them (Intro).",
            "Tell them (Body).",
            "Tell them what you told them (Conclusion).",
        ],
        misconception_tags=["inverted_presentation_structure", "omitting_introductory_agenda_or_closing_summary"],
        difficulty="easy",
    )


def archetype_29_crafting_an_impactful_presentation_introduction(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 2: Design", seed=seed)

    question_text = (
        f"In delivering the opening remarks on '{enterprise['topic']}' at {enterprise['name']}, "
        f"what should {enterprise['presenter']} achieve within the first two minutes?"
    )
    correct = (
        "Capture audience attention, introduce the central theme and relevance to stakeholders, and outline the agenda points to follow."
    )
    distractors = [
        "Apologize for being unqualified, complain about the venue temperature, and read aloud a list of personal grievances.",
        "Hand out blank sheets of paper and demand that attendees calculate quadratic equations in silence.",
        "Immediately turn off all room lights and show a 45-minute silent film about deep-sea mining.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="29_crafting_an_impactful_presentation_introduction",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "An effective introduction establishes rapport and credibility. Presenters should hook the audience (e.g. compelling statistic or question), "
            "state the core business purpose, explain why the topic matters to the listeners, and provide a clear roadmap of the presentation."
        ),
        diagram_svg=svg,
        hints=[
            "The first two minutes set the tone for the entire session.",
            "You need to grab interest, state your purpose, and outline your agenda.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["starting_with_demoralizing_apologies", "failing_to_establish_agenda_in_opening_minutes"],
        difficulty="easy",
    )


def archetype_30_designing_a_memorable_presentation_conclusion(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 2: Design", seed=seed)

    question_text = (
        f"{enterprise['presenter']} is concluding a major executive presentation at {enterprise['name']}. "
        f"Which approach constitutes an effective, professional presentation conclusion?"
    )
    correct = (
        "Restating the core thesis, summarizing the main findings, issuing a clear call to action or recommendation, and inviting audience questions."
    )
    distractors = [
        "Abruptly stopping mid-sentence, packing up the laptop immediately, and walking out of the room without greeting the audience.",
        "Introducing completely brand-new, complex statistical formulas that were never mentioned during the presentation.",
        "Telling the audience that all previous slides were completely false and made up as a joke.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="30_designing_a_memorable_presentation_conclusion",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The conclusion leaves the final lasting impression. A professional presenter summarizes key takeaways, reinforces the primary message, "
            "presents actionable recommendations (call to action), thanks the audience for their time, and smoothly opens the floor for questions."
        ),
        diagram_svg=svg,
        hints=[
            "The conclusion ties all threads together and leaves a lasting impact.",
            "Summarize the main points and invite questions.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["abrupt_unprofessional_presentation_endings", "introducing_new_unsupported_topics_in_the_conclusion"],
        difficulty="easy",
    )


def archetype_31_venue_logistics_and_equipment_pre_check(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 3: Rehearsal", seed=seed)

    question_text = (
        f"{enterprise['presenter']} is traveling to an external conference facility in {enterprise['location']}. "
        f"Why is visiting the venue beforehand to check seating and AV equipment considered a mandatory best practice?"
    )
    correct = (
        "It prevents last-minute technical surprises, verifies room sightlines and acoustics, and ensures backup cables and power plugs are available."
    )
    distractors = [
        "It entitles the presenter to take permanent ownership of the conference hotel building.",
        "It guarantees that all attendees will arrive exactly 30 minutes before the scheduled start time.",
        "It eliminates the need to prepare any slides, reports, or speaking notes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="31_venue_logistics_and_equipment_pre_check",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Arriving early to inspect venue logistics (room layout, screen visibility, projector resolution, microphone acoustics, "
            "power outlets, lighting controls) allows the presenter to resolve technical issues before the audience arrives, preserving professional credibility."
        ),
        diagram_svg=svg,
        hints=[
            "Checking the venue in advance removes technical uncertainty and stress.",
            "Think about verifying acoustics, seating lines, cables, and power plugs.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_external_venues_never_have_av_glitches", "neglecting_pre_event_acoustic_and_lighting_checks"],
        difficulty="easy",
    )


def archetype_32_time_management_and_presentation_duration(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 3: Rehearsal", seed=seed)

    allocated_mins = rng.choice([20, 30, 45])
    question_text = (
        f"{enterprise['presenter']} is allocated {allocated_mins} minutes for a board presentation on '{enterprise['topic']}'. "
        f"How should the presenter manage presentation time effectively?"
    )
    correct = (
        f"Allocate approximately {allocated_mins * 3 // 4} minutes for the core presentation and reserve the remaining {allocated_mins // 4} minutes for interactive questions and discussion."
    )
    distractors = [
        f"Speak continuously for {allocated_mins + 45} minutes without stopping, completely ignoring the agreed time limit and denying all audience questions.",
        "Rush through all slides in 90 seconds and sit in silence for the remaining time staring at the ceiling.",
        "Demand that the board of directors cancel all other scheduled business items to listen to personal anecdotes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="32_time_management_and_presentation_duration",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Professional time management respects the audience's schedule. A proven rule of thumb is allocating ~70-75% of the allotted "
            "slot for the structured delivery and reserving ~25-30% for audience questions, discussion, and closing remarks."
        ),
        diagram_svg=svg,
        hints=[
            "Respecting time limits demonstrates executive professionalism.",
            "Always leave a dedicated buffer for questions and feedback.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["overrunning_allocated_presentation_time", "omitting_buffer_time_for_audience_qa"],
        difficulty="medium",
    )


def archetype_33_rehearsal_techniques_and_peer_critique(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 3: Rehearsal", seed=seed)

    question_text = (
        f"Prior to presenting to senior executives, {enterprise['presenter']} conducts two complete rehearsals in front of colleagues. "
        f"What is the primary benefit of rehearsing in front of peers?"
    )
    correct = (
        "It tests timing, refines smooth slide transitions, highlights confusing explanations, and provides constructive feedback to boost delivery confidence."
    )
    distractors = [
        "It allows colleagues to steal the presenter's salary for the month.",
        "It guarantees that the actual presentation will be cancelled by the CEO.",
        "It legally binds the peer audience to purchase commercial insurance policies from the presenter.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="33_rehearsal_techniques_and_peer_critique",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Rehearsing out loud in front of a critical, trusted colleague exposes pacing issues, awkward transitions, confusing phrasing, "
            "and unconscious filler words (e.g. 'um', 'uh'). It transforms nervous energy into polished, confident execution."
        ),
        diagram_svg=svg,
        hints=[
            "Practice makes permanent: rehearsing in front of others provides honest critique.",
            "It tests time, identifies weak explanations, and builds confidence.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_silent_reading_replaces_spoken_rehearsal", "overlooking_the_value_of_peer_feedback"],
        difficulty="easy",
    )


def archetype_34_vocal_delivery_pitch_tone_and_pacing(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_audience_feedback_model_svg("Vocal Dimension", seed=seed)

    question_text = (
        f"During a presentation at {enterprise['name']}, {enterprise['presenter']} is advised to modulate vocal delivery. "
        f"Which vocal technique maintains audience attention and enhances message impact?"
    )
    correct = (
        "Varying pitch, volume, and pacing dynamically, articulating words clearly, and utilizing deliberate pauses before key concepts."
    )
    distractors = [
        "Speaking in an unvarying, flat robotic monotone at lightning speed while facing the chalkboard.",
        "Screaming continuously at maximum lung capacity through the microphone for 40 minutes.",
        "Whispering unintelligible murmurs while chewing gum and giggling between sentences.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="34_vocal_delivery_pitch_tone_and_pacing",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Effective vocal delivery utilizes vocal variety: altering pitch and volume to emphasize critical takeaways, varying pacing "
            "to match content gravity, enunciating words clearly, and using dramatic pauses to allow complex ideas to sink in."
        ),
        diagram_svg=svg,
        hints=[
            "Monotone speaking puts audiences to sleep.",
            "Varying tone, volume, speed, and using intentional pauses engages listeners.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["believing_monotone_delivery_is_professional", "neglecting_the_power_of_vocal_pauses"],
        difficulty="easy",
    )


def archetype_35_body_language_posture_and_eye_contact(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_audience_feedback_model_svg("Visual Dimension", seed=seed)

    question_text = (
        f"When delivering a business proposal at {enterprise['name']}, how should {enterprise['presenter']} "
        f"demonstrate professional non-verbal body language?"
    )
    correct = (
        "Maintain upright, open posture, distribute natural eye contact across the entire room, and use purposeful hand gestures."
    )
    distractors = [
        "Turn their back completely to the audience, slouch over the podium, and stare exclusively at their shoes.",
        "Pace nervously back and forth like a caged animal while jingling metallic keys in their trousers pocket.",
        "Cross arms tightly across the chest, scowl aggressively at the board, and refuse to blink.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="35_body_language_posture_and_eye_contact",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Positive body language builds trust and rapport: standing tall with relaxed shoulders (open posture), distributing direct eye "
            "contact across different audience sections, smiling naturally, and using open, measured hand gestures to reinforce points."
        ),
        diagram_svg=svg,
        hints=[
            "Body language communicates confidence and credibility.",
            "Eye contact connects with listeners; open posture conveys approachable authority.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["defensive_posture_and_eye_contact_avoidance", "distracting_fidgeting_habits"],
        difficulty="easy",
    )


def archetype_36_managing_presentation_anxiety_and_nervousness(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 4: Delivery", seed=seed)

    question_text = (
        f"{enterprise['presenter']} experiences rapid heartbeat and nervous tension immediately before stepping up to speak. "
        f"Which technique effectively mitigates presentation anxiety and stage fright?"
    )
    correct = (
        "Practicing deep diaphragmatic breathing, focusing on the message and audience value rather than self-doubt, and thorough pre-event rehearsal."
    )
    distractors = [
        "Consuming large amounts of energy drinks and shouting insults at the event security guards.",
        "Refusing to breathe for three minutes until fainting on the auditorium stage floor.",
        "Cancelling the entire company division and submitting immediate resignation letters to the board.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="36_managing_presentation_anxiety_and_nervousness",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Stage fright is natural and manageable: slow, deep breathing calms the autonomic nervous system; mental reframing shifts "
            "focus from personal performance anxiety to helping the audience; and rigorous rehearsal instills muscular familiarity and calm."
        ),
        diagram_svg=svg,
        hints=[
            "Stage fright is physiological: breathing exercises physically lower heart rate.",
            "Preparation and shifting focus to the audience's needs reduces anxiety.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["believing_nervousness_means_failure", "resorting_to_harmful_or_erratic_stimulants"],
        difficulty="easy",
    )


def archetype_37_maintaining_audience_engagement_and_interest(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_audience_feedback_model_svg("Constructive Q&A", seed=seed)

    question_text = (
        f"Halfway through a technical presentation at {enterprise['name']}, the speaker notices attendees glancing at mobile phones. "
        f"Which technique should {enterprise['presenter']} apply to re-engage audience attention?"
    )
    correct = (
        "Ask thought-provoking rhetorical questions, share an illustrative real-world case study, or invite a quick show of hands."
    )
    distractors = [
        "Confiscate all smartphones permanently and demand R1,000 cash fines from each attendee.",
        "Turn off the air conditioning and lock the venue fire exits to trap attendees in the room.",
        "Burst into tears and scream at the executive committee for being disrespectful.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="37_maintaining_audience_engagement_and_interest",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Audience attention naturally ebbs after 10-15 minutes. Presenters can reset cognitive attention by changing delivery tempo, "
            "posing reflective questions, conducting quick interactive polls, or introducing a compelling practical case story."
        ),
        diagram_svg=svg,
        hints=[
            "When interest wanes, interactive elements wake up the room.",
            "Ask questions, tell a relatable story, or ask for a show of hands.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["hostile_reactions_to_waning_audience_attention", "failing_to_utilize_interactive_reset_techniques"],
        difficulty="easy",
    )


def archetype_38_effective_use_of_presentation_notes_and_cue_cards(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_audience_feedback_model_svg("Verbal Dimension", seed=seed)

    question_text = (
        f"{enterprise['presenter']} uses index cue cards while speaking on '{enterprise['topic']}'. "
        f"What is the recommended practice for using presentation notes and cue cards?"
    )
    correct = (
        "Write brief keywords and numerical prompts on numbered cards to jog memory while keeping eyes focused on the audience."
    )
    distractors = [
        "Write 10,000 words in tiny font on a single card and read every word aloud with head buried in the paper.",
        "Hold large cardboard poster boards in front of the presenter's face to hide from the audience.",
        "Shuffle and drop 500 loose loose-leaf pages across the podium floor every 30 seconds.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="38_effective_use_of_presentation_notes_and_cue_cards",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Cue cards should contain bulleted trigger keywords, exact data points, or transition cues—not full verbatim scripts. "
            "They serve as quick memory prompts, allowing the presenter to maintain continuous eye contact and natural, conversational delivery."
        ),
        diagram_svg=svg,
        hints=[
            "Cue cards are prompts, not a script to read aloud word-for-word.",
            "They should contain brief bullet points, key figures, and numbers.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["reading_scripts_verbatim_from_notes", "overloading_cue_cards_with_full_text"],
        difficulty="easy",
    )


def archetype_39_handling_audience_questions_structured_approach(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_audience_feedback_model_svg("Constructive Q&A", seed=seed)

    question_text = (
        f"At the conclusion of a presentation at {enterprise['name']}, a director asks a complex question. "
        f"Which sequence represents a professional, structured approach to handling audience questions?"
    )
    correct = (
        "Listen actively without interrupting -> Paraphrase or rephrase the question to verify understanding -> Formulate a concise, factual answer -> Confirm satisfaction with the inquirer."
    )
    distractors = [
        "Interrupt the questioner loudly -> Insult their intelligence -> Threaten legal action -> Walk out of the auditorium.",
        "Ignore the question completely -> Change the topic to soccer -> Demand a round of applause -> Terminate the meeting.",
        "Ask the questioner to pay R500 before answering -> Refuse to answer -> Accuse the audience of corporate espionage.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="39_handling_audience_questions_structured_approach",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The professional Q&A protocol follows: (1) listen attentively without interrupting, (2) repeat/clarify the question so all attendees hear, "
            "(3) deliver an accurate, concise answer, and (4) verify that the response addresses the inquirer's concern."
        ),
        diagram_svg=svg,
        hints=[
            "Active listening comes first; never cut off an audience question.",
            "Paraphrasing ensures everyone heard and understood before you answer.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["defensive_aggressive_reactions_to_questions", "ignoring_or_talking_over_questioners"],
        difficulty="medium",
    )


def archetype_40_managing_difficult_or_hostile_audience_members(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_audience_feedback_model_svg("Constructive Q&A", seed=seed)

    question_text = (
        f"During the feedback session at {enterprise['name']}, an attendee aggressively criticizes the proposed strategy. "
        f"How should {enterprise['presenter']} respond to an aggressive or hostile participant?"
    )
    correct = (
        "Remain calm and polite, avoid defensive arguments, acknowledge their perspective, and offer to discuss specific details privately after the meeting."
    )
    distractors = [
        "Retaliate with loud personal insults and challenge the attendee to a physical altercation outside.",
        "Have the company security staff immediately arrest the attendee and seize their personal vehicle.",
        "Burst into tears, apologize for existing, and withdraw all business operations from South Africa.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="40_managing_difficult_or_hostile_audience_members",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Handling hostile feedback requires emotional intelligence: staying composed, depersonalizing attacks, acknowledging legitimate underlying concerns, "
            "protecting the agenda from hijacking, and tactfully offering an offline discussion after the formal session."
        ),
        diagram_svg=svg,
        hints=[
            "Never lose your temper or get into a public shouting match.",
            "Stay composed, acknowledge their point, and take it offline if needed.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["escalating_conflict_with_aggressive_audience_members", "taking_business_criticism_as_personal_attacks"],
        difficulty="easy",
    )


def archetype_41_admitting_knowledge_gaps_and_following_up(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_audience_feedback_model_svg("Constructive Q&A", seed=seed)

    question_text = (
        f"An executive asks {enterprise['presenter']} for an obscure historical financial metric that the presenter does not know. "
        f"What is the most professional response?"
    )
    correct = (
        "Honestly acknowledge that you do not have the exact figure on hand, record the inquiry, and commit to following up with verified data by a specific date."
    )
    distractors = [
        "Invent a completely fictitious number on the spot and state it with false certainty to save face.",
        "Pretend you did not hear the question and ask the room to join in singing the national anthem.",
        "Blame the junior receptionist for sabotaging the presentation and fire them publicly.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="41_admitting_knowledge_gaps_and_following_up",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Credibility is enhanced, not diminished, by honesty. Fabricating figures damages executive trust. "
            "Admitting a gap and committing to follow up with verified documentation by an agreed deadline demonstrates integrity and accountability."
        ),
        diagram_svg=svg,
        hints=[
            "Never guess or fabricate numbers in a professional business presentation.",
            "Honesty and promising a verified follow-up preserves credibility.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["fabricating_unverified_data_to_save_face", "viewing_knowledge_gaps_as_career_ending_disasters"],
        difficulty="easy",
    )


def archetype_42_evaluating_presentation_feedback_and_self_critique(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_audience_feedback_model_svg("Constructive Q&A", seed=seed)

    question_text = (
        f"Following the presentation at {enterprise['name']}, {enterprise['presenter']} reviews attendee evaluation forms. "
        f"Why is post-presentation evaluation valuable for a business professional?"
    )
    correct = (
        "It provides objective evidence on whether communication goals were achieved, reveals delivery blind spots, and guides continuous presentation improvement."
    )
    distractors = [
        "It allows the presenter to track down critical attendees and ban them from shopping at local retail stores.",
        "It legally invalidates all board decisions made during the preceding meeting.",
        "It provides an automatic tax refund from the South African Department of Trade, Industry and Competition.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="42_evaluating_presentation_feedback_and_self_critique",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Post-presentation feedback (evaluation forms, peer critique, Q&A themes) creates a continuous improvement cycle. "
            "It measures message comprehension, identifies what resonated or fell flat, and sharpens future communication capabilities."
        ),
        diagram_svg=svg,
        hints=[
            "Reflecting on feedback helps presenters grow and improve.",
            "It shows what worked, what didn't, and guides future development.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["ignoring_post_presentation_feedback", "viewing_constructive_evaluation_as_punishment"],
        difficulty="easy",
    )


def archetype_43_written_presentation_editing_and_proofreading(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 1: Planning", seed=seed)

    question_text = (
        f"{enterprise['name']} is preparing to print 200 copies of an annual stakeholder report. "
        f"Why must thorough editing and proofreading take place before publication?"
    )
    correct = (
        "To eliminate spelling, grammatical, and formatting errors that undermine corporate credibility and could cause costly data misinterpretations."
    )
    distractors = [
        "To ensure that all pages are printed completely upside down to test reader dexterity.",
        "To replace all financial numbers with astrological horoscope predictions.",
        "To ensure that no reader is able to understand any part of the document.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="43_written_presentation_editing_and_proofreading",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Written reports represent the professional reputation of the enterprise. Typographical, numerical, and grammatical errors "
            "distract readers, erode executive confidence in the underlying findings, and can lead to erroneous decision-making."
        ),
        diagram_svg=svg,
        hints=[
            "Errors in printed business reports make the company look careless.",
            "Proofreading protects corporate credibility and ensures data accuracy.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["dismissing_proofreading_as_unimportant", "assuming_spellcheck_software_catches_100_percent_of_errors"],
        difficulty="easy",
    )


def archetype_44_plain_language_principles_in_business_writing(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 1: Planning", seed=seed)

    question_text = (
        f"The communications manager at {enterprise['name']} trains staff in 'Plain Language' writing principles. "
        f"What is the primary objective of using plain language in business documents and presentations?"
    )
    correct = (
        "Ensuring that the target audience can easily find, understand, and act upon the information on first reading."
    )
    distractors = [
        "Deliberately confusing consumers so that they sign unfavorable sales contracts unknowingly.",
        "Complying with secret legal codes that only certified attorneys are permitted to read.",
        "Eliminating all nouns and verbs from English business correspondence.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="44_plain_language_principles_in_business_writing",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Plain language (promoted under South Africa's Consumer Protection Act) prioritizes short sentences, active voice, everyday vocabulary, "
            "and clear layout so that ordinary stakeholders can understand the message effortlessly without ambiguity."
        ),
        diagram_svg=svg,
        hints=[
            "Plain language is about clarity, simplicity, and ease of understanding.",
            "It ensures readers can find, understand, and use the information immediately.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_plain_language_is_dumbed_down_or_unprofessional", "conflating_dense_jargon_with_expertise"],
        difficulty="easy",
    )


def archetype_45_ethical_transparency_in_business_reporting(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 1: Planning", seed=seed)

    question_text = (
        f"During an annual presentation at {enterprise['name']}, a finance officer is pressured to conceal R{rng.randint(2, 5)} million "
        f"in environmental pollution penalties. What ethical obligation must a business presenter uphold?"
    )
    correct = (
        "Presenting an honest, balanced, and transparent account of both successes and failures, avoiding deceptive omission of material facts."
    )
    distractors = [
        "Falsifying accounting records to artificially inflate executive year-end performance bonuses.",
        "Shredding all environmental compliance audit reports and denying their existence under oath.",
        "Threatening journalists who report on factory pollution incidents with physical intimidation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="45_ethical_transparency_in_business_reporting",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Ethical presentation and reporting standards (codified in the King IV Code of Corporate Governance) mandate transparency, "
            "integrity, and accountability. Presenters must communicate material realities truthfully, without cherry-picking data or concealing liabilities."
        ),
        diagram_svg=svg,
        hints=[
            "Business ethics and King IV require complete transparency.",
            "Omitting material negatives is dishonest and misleads stakeholders.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["believing_business_presentations_should_only_show_good_news", "disregarding_king_iv_transparency_mandates"],
        difficulty="medium",
    )


def archetype_46_cross_cultural_considerations_in_presentations(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 4: Delivery", seed=seed)

    question_text = (
        f"South Africa has eleven official languages and diverse cultural traditions. When presenting to a multicultural workforce "
        f"at {enterprise['name']}, which communication approach is most respectful and effective?"
    )
    correct = (
        "Using culturally inclusive examples, avoiding local slang or idioms that confuse non-native speakers, and demonstrating respect for diverse norms."
    )
    distractors = [
        "Insisting that all employees abandon their cultural heritage and speak only 17th-century Latin in the workplace.",
        "Mocking cultural greetings and traditions during the presentation introduction.",
        "Excluding all workers who speak indigenous languages from attending general staff briefings.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="46_cross_cultural_considerations_in_presentations",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Multicultural awareness is essential in South African business. Effective presenters avoid obscure idioms, culturally insensitive humor, "
            "or exclusionary references, speaking with clarity, empathy, and respect for the diverse background of all listeners."
        ),
        diagram_svg=svg,
        hints=[
            "South Africa's diversity requires cultural sensitivity.",
            "Avoid confusing idioms, maintain respectful body language, and use inclusive examples.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_cultural_uniformity_in_south_african_workplaces", "using_exclusive_idiomatic_language"],
        difficulty="easy",
    )


def archetype_47_interactive_presentation_technologies_and_polls(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Audio-Visual / Slides", seed=seed)

    question_text = (
        f"{enterprise['presenter']} uses digital audience polling software (e.g. Slido, Mentimeter) during an executive workshop at {enterprise['name']}. "
        f"What is the primary advantage of incorporating live digital audience polls into a business presentation?"
    )
    correct = (
        "It provides real-time feedback, engages participants actively, gathers instant anonymous opinions, and displays instant visual consensus."
    )
    distractors = [
        "It automatically deducts money from the bank accounts of attendees who submit negative ratings.",
        "It replaces the need for any subsequent implementation or financial investment.",
        "It legally terminates the employment contracts of any worker who fails to vote within three seconds.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="47_interactive_presentation_technologies_and_polls",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Live polling tools transform passive listeners into active contributors. They collect instant, honest, anonymous stakeholder data, "
            "spark immediate discussion on consensus/disagreements, and increase attendee investment in outcomes."
        ),
        diagram_svg=svg,
        hints=[
            "Live digital polls let audience members vote on their phones and see results instantly.",
            "They gather real-time data, encourage active participation, and show consensus.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["assuming_interactive_polling_is_punitive", "underestimating_interactive_audience_engagement"],
        difficulty="easy",
    )


def archetype_48_remedying_equipment_failure_during_presentations(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 4: Delivery", seed=seed)

    question_text = (
        f"Ten minutes into a presentation at {enterprise['name']}, a sudden electrical load-shedding power cut disables the data projector. "
        f"How should a prepared, professional presenter react?"
    )
    correct = (
        "Remain calm, switch seamlessly to printed handouts or a verbal discussion format, and continue delivering the core message without panic."
    )
    distractors = [
        "Throw the projector through the window, scream in anger, and demand that the state power utility be prosecuted immediately.",
        "Sit on the floor in total silence until the electricity returns six hours later.",
        "Falsify the meeting minutes and claim that the presentation was successfully completed with unanimous shareholder consent.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="48_remedying_equipment_failure_during_presentations",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Contingency planning is vital in business environments subject to technical failure or load shedding. A prepared presenter "
            "always brings printed handouts, knows their material thoroughly, and transitions gracefully to spoken delivery without losing composure."
        ),
        diagram_svg=svg,
        hints=[
            "Technology can fail at any time; the presentation must go on.",
            "A professional presenter switches to backup handouts or oral delivery calmly.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["panicking_and_abandoning_presentations_when_technology_fails", "lacking_analog_contingency_plans"],
        difficulty="easy",
    )


def archetype_49_comparing_presentation_modalities_for_stakeholders(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_visual_aid_selection_matrix_svg("Visual Aids", seed=seed)

    question_text = (
        f"{enterprise['name']} needs to inform 5,000 retail shareholders about an upcoming rights issue. "
        f"Which communication modality is most appropriate for reaching this large, geographically dispersed shareholder base?"
    )
    correct = (
        "A formal written prospectus report supported by an archived video presentation webcast and downloadable electronic documents."
    )
    distractors = [
        "A private face-to-face whispering session in a two-seater coffee shop in Upington.",
        "A handwritten letter pinned to a tree outside the factory entrance.",
        "A verbal phone call to each individual shareholder personally from the company security guard.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="49_comparing_presentation_modalities_for_stakeholders",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "When communicating with large, geographically dispersed audiences, businesses combine formal written documents (prospectus/report) "
            "with scalable digital audio-visual media (webcasts, webinars, downloadable PDFs) to ensure universal, legally compliant access."
        ),
        diagram_svg=svg,
        hints=[
            "Reaching 5,000 dispersed people requires scalable, accessible media.",
            "Formal written reports paired with digital webcasts provide broad, verifiable reach.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["choosing_unscalable_channels_for_mass_communication", "ignoring_statutory_shareholder_disclosure_requirements"],
        difficulty="medium",
    )


def archetype_50_master_business_presentation_capstone_case(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_PRESENTATION_BANK)
    svg = build_presentation_stages_timeline_svg("Phase 4: Delivery", seed=seed)

    question_text = (
        f"{enterprise['presenter']} is delivering a high-stakes investment presentation to foreign venture capitalists at {enterprise['name']}. "
        f"Which comprehensive strategy best integrates planning, design, rehearsal, delivery, and feedback to ensure success?"
    )
    correct = (
        "Grounding content in verified data, using clean visual slides following the 6x6 rule, rehearsing out loud for timing, delivering with confident body language, and handling questions professionally."
    )
    distractors = [
        "Reading verbatim from 80 text-heavy slides without rehearsal, avoiding eye contact, and shouting at investors who ask questions.",
        "Skipping all financial data, distributing blank paper handouts, and telling comedic fictional stories about company executives.",
        "Relying entirely on flashy 3D animations without any business plan, market research, or financial projections.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="50_master_business_presentation_capstone_case",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Excellence in business presentation requires holistic synthesis: rigorous planning and audience analysis, clear visual aids "
            "adhering to design principles, spoken rehearsal for timing, engaging vocal and non-verbal delivery, and respectful, structured handling of audience feedback."
        ),
        diagram_svg=svg,
        hints=[
            "Consider the entire presentation lifecycle from preparation to Q&A.",
            "Look for the comprehensive answer integrating verified facts, clean visual design, rehearsal, confident delivery, and professional Q&A.",
            "Match the visual aid or reporting medium to the audience and data type to eliminate unsuitable presentation choices.",
        ],
        misconception_tags=["treating_presentations_as_isolated_performance_rather_than_systemic_communication", "substituting_style_for_substantive_business_data"],
        difficulty="medium",
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_presentation_planning_defining_objectives": archetype_26_presentation_planning_defining_objectives,
    "27_audience_analysis_and_demographic_tailoring": archetype_27_audience_analysis_and_demographic_tailoring,
    "28_structuring_a_presentation_introduction_body_conclusion": archetype_28_structuring_a_presentation_introduction_body_conclusion,
    "29_crafting_an_impactful_presentation_introduction": archetype_29_crafting_an_impactful_presentation_introduction,
    "30_designing_a_memorable_presentation_conclusion": archetype_30_designing_a_memorable_presentation_conclusion,
    "31_venue_logistics_and_equipment_pre_check": archetype_31_venue_logistics_and_equipment_pre_check,
    "32_time_management_and_presentation_duration": archetype_32_time_management_and_presentation_duration,
    "33_rehearsal_techniques_and_peer_critique": archetype_33_rehearsal_techniques_and_peer_critique,
    "34_vocal_delivery_pitch_tone_and_pacing": archetype_34_vocal_delivery_pitch_tone_and_pacing,
    "35_body_language_posture_and_eye_contact": archetype_35_body_language_posture_and_eye_contact,
    "36_managing_presentation_anxiety_and_nervousness": archetype_36_managing_presentation_anxiety_and_nervousness,
    "37_maintaining_audience_engagement_and_interest": archetype_37_maintaining_audience_engagement_and_interest,
    "38_effective_use_of_presentation_notes_and_cue_cards": archetype_38_effective_use_of_presentation_notes_and_cue_cards,
    "39_handling_audience_questions_structured_approach": archetype_39_handling_audience_questions_structured_approach,
    "40_managing_difficult_or_hostile_audience_members": archetype_40_managing_difficult_or_hostile_audience_members,
    "41_admitting_knowledge_gaps_and_following_up": archetype_41_admitting_knowledge_gaps_and_following_up,
    "42_evaluating_presentation_feedback_and_self_critique": archetype_42_evaluating_presentation_feedback_and_self_critique,
    "43_written_presentation_editing_and_proofreading": archetype_43_written_presentation_editing_and_proofreading,
    "44_plain_language_principles_in_business_writing": archetype_44_plain_language_principles_in_business_writing,
    "45_ethical_transparency_in_business_reporting": archetype_45_ethical_transparency_in_business_reporting,
    "46_cross_cultural_considerations_in_presentations": archetype_46_cross_cultural_considerations_in_presentations,
    "47_interactive_presentation_technologies_and_polls": archetype_47_interactive_presentation_technologies_and_polls,
    "48_remedying_equipment_failure_during_presentations": archetype_48_remedying_equipment_failure_during_presentations,
    "49_comparing_presentation_modalities_for_stakeholders": archetype_49_comparing_presentation_modalities_for_stakeholders,
    "50_master_business_presentation_capstone_case": archetype_50_master_business_presentation_capstone_case,
}

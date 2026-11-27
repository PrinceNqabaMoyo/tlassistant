"""Grade 12 Business Studies Term 3 Topic 13: Presentations & data responses.
Archetypes 01 to 25: Phases of Presentation (Before, During, After), Handling Feedback,
Areas of Improvement, Multimedia Design, and PowerPoint / Data Projector.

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


def gen_01_factors_before_presentation_audience_profiling(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"Presenter {ent['presenter']} at {ent['company']} in {ent['city']} prepares to deliver a high-stakes briefing to {ent['audience']}.\n\n"
        f"Why is conducting thorough 'Audience Profiling' essential during the preparation phase BEFORE the presentation?"
    )

    correct = (
        "It enables the presenter to understand the listeners' background, knowledge level, and specific areas of interest, "
        "allowing the content, language register, and visual aids to be tailored directly to their expectations and needs."
    )
    distractors = [
        "It provides the presenter with a legal basis to confiscate the audience members' private mobile phones at the door.",
        "It guarantees that the audience will agree to buy 100% of the company's products without asking any questions.",
        "It allows the presenter to bypass all municipal venue safety inspections and electrical certifications.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Before presenting, understanding the audience's demographics, prior knowledge, and expectations ensures the presenter selects "
        "the right depth of technical detail, appropriate vocabulary, and relevant examples that resonate with the listeners."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="before", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Preparation Phase: Audience Profiling",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="01_factors_before_presentation_audience_profiling",
        misconception_tag="assuming_a_generic_presentation_can_be_delivered_to_all_audiences_without_profiling",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_02_factors_before_presentation_purpose_and_structure(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"In drafting the presentation outline for {ent['company']}, {ent['presenter']} establishes the core framework.\n\n"
        f"Which structural discipline must a presenter follow when preparing a professional business presentation?"
    )

    correct = (
        "Formulating a clear opening statement that states the main aim, organizing the body in a logical sequential flow, "
        "and summarizing key findings in a conclusion that explicitly links back to the original objective."
    )
    distractors = [
        "Starting with an unrelated 30-minute comedy skit before revealing the actual business topic in the final two minutes.",
        "Arranging slides in completely randomized order to keep the audience guessing about the company's financial status.",
        "Writing a 500-page dense legal contract and reading it word-for-word in a monotone voice without headings.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A well-structured presentation follows the classic triad: Introduction (state purpose and roadmap), Body (logical sequence of evidence and facts), "
        "and Conclusion (summarize key takeaways and tie back to the core purpose)."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="before", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Preparation Phase: Purpose and Logical Structure",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="02_factors_before_presentation_purpose_and_structure",
        misconception_tag="neglecting_the_essential_link_between_the_opening_purpose_and_final_conclusion",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_03_factors_before_presentation_rehearsal_and_timing(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"{ent['presenter']} is allocated exactly 25 minutes to present on '{ent['topic']}' to executive stakeholders.\n\n"
        f"Why is practicing the delivery and timing multiple times beforehand vital for presentation success?"
    )

    correct = (
        "It ensures the presenter does not exceed the allotted time slot, smooths out verbal pacing, builds personal confidence, "
        "and leaves sufficient dedicated time for clarity-seeking questions from the audience."
    )
    distractors = [
        "It eliminates the need for any presentation slides or data charts on the day of the event.",
        "It legally guarantees that no audience member will be permitted to ask questions at the conclusion.",
        "It allows the presenter to memorize the entire Companies Act verbatim to impress listeners.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Rehearsing allows the presenter to calibrate slide pacing, eliminate filler words, ensure the presentation fits comfortably within "
        "the scheduled time limit, and preserves vital minutes for audience Q&A without being cut short."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="before", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Preparation Phase: Rehearsal and Time Management",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="03_factors_before_presentation_rehearsal_and_timing",
        misconception_tag="underestimating_rehearsal_and_overrunning_allotted_executive_time_slots",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_04_factors_before_presentation_venue_and_av_check(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"Forty-eight hours before delivering the presentation in {ent['city']}, {ent['presenter']} visits the conference venue.\n\n"
        f"Which preparatory check should the presenter conduct at the venue to prevent catastrophic technical failure?"
    )

    correct = (
        "Testing the audio-visual equipment, checking projector resolution and audio microphones, verifying seating sightlines, "
        "ensuring power backup generators are operational during load shedding, and confirming slide compatibility."
    )
    distractors = [
        "Repainting the conference hall walls in the company's corporate branding colors without permission.",
        "Removing all chairs from the auditorium to force audience members to stand throughout the three-hour presentation.",
        "Disconnecting the venue's electrical circuit breakers to prove that flashlights can be used as visual aids.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A venue pre-check verifies technical reliability: testing data projector cables, microphone levels, lighting controls, "
        "and backup power supplies (essential given South African load shedding realities), ensuring smooth execution on the day."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="before", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Preparation Phase: Venue and AV Equipment Check",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="04_factors_before_presentation_venue_and_av_check",
        misconception_tag="assuming_untested_third_party_venue_equipment_will_function_flawlessly",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_05_factors_during_presentation_introduction_and_credibility(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"As {ent['presenter']} steps onto the podium at {ent['company']} to address {ent['audience']}:\n\n"
        f"What action should the presenter take at the very start of the presentation to establish authority and rapport?"
    )

    correct = (
        "Introduce themselves professionally with relevant credentials, state the clear purpose and agenda of the presentation upfront, "
        "and outline how the session will add tangible value to the audience's interests."
    )
    distractors = [
        "Begin by complaining about personal traffic delays and expressing resentment at having to present.",
        "Demand that all audience members stand up and recite the company's mission statement in unison.",
        "Skip introductions entirely and begin reading small slide text immediately with back turned to the listeners.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "At the start of delivery, establishing credibility is paramount. Introducing oneself politely, stating the presentation's core purpose, "
        "and previewing the agenda reassures listeners of the presenter's competence and sets a purposeful tone."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="during", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delivery Phase: Introduction and Establishing Credibility",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="05_factors_during_presentation_introduction_and_credibility",
        misconception_tag="neglecting_proper_introductions_and_failing_to_establish_early_audience_rapport",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_06_factors_during_presentation_posture_and_eye_contact(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"During delivery at {ent['company']}, executive {ent['presenter']} seeks to project confidence and command attention.\n\n"
        f"Which physical behavior reflects exemplary non-verbal presentation delivery during the session?"
    )

    correct = (
        "Standing in an upright, open posture without slouching, moving naturally across the stage, and maintaining steady, "
        "inclusive eye contact across all sections of the auditorium rather than staring at a single person or slide."
    )
    distractors = [
        "Staring fixedly at the floor or ceiling while pacing frantically back and forth like a caged animal.",
        "Turning completely away from the audience to read slide bullet points aloud word-for-word from the projector screen.",
        "Sitting slumped behind a tall desk with arms crossed defensively while refusing to look at attendees.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Body language communicates confidence. Standing upright, moving purposefully, and maintaining inclusive eye contact engages "
        "listeners, builds trust, and keeps the audience focused on the speaker rather than passive slides."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="during", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delivery Phase: Posture, Movement, and Eye Contact",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="06_factors_during_presentation_posture_and_eye_contact",
        misconception_tag="reading_directly_from_the_screen_with_back_turned_to_the_audience",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_07_factors_during_presentation_voice_modulation_and_pacing(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"In delivering a technical presentation on '{ent['topic']}', {ent['presenter']} monitors vocal delivery.\n\n"
        f"How does varying tone of voice, tempo, and strategic pauses enhance the effectiveness of a presentation?"
    )

    correct = (
        "It prevents vocal monotony, emphasizes key strategic takeaways, allows the audience time to absorb complex data, "
        "and keeps the room actively engaged throughout the session."
    )
    distractors = [
        "Speaking in a monotone whisper so that audience members in the back rows cannot decipher any words.",
        "Speaking at 300 words per minute without pausing for breath to finish 20 minutes ahead of schedule.",
        "Shouting uncontrollably through the microphone to startle drowsy attendees awake every two minutes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Vocal modulation (varying volume, pitch, and speed) prevents monotony. Strategic pauses allow listeners to process critical numbers "
        "and signal transitions between complex arguments, maintaining audience interest."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="during", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delivery Phase: Voice Modulation and Strategic Pausing",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="07_factors_during_presentation_voice_modulation_and_pacing",
        misconception_tag="delivering_in_a_flat_monotone_without_pauses_causing_listener_disengagement",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_08_factors_during_presentation_avoiding_hiding_behind_equipment(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"A novice presenter at {ent['company']} crouches behind a large computer monitor podium during a keynote address.\n\n"
        f"Why must presenters consciously refrain from 'hiding behind equipment' during presentation delivery?"
    )

    correct = (
        "It creates a physical barrier that signals nervousness and lack of confidence, breaks visual connection with the audience, "
        "and prevents attendees from observing the presenter's expressive facial cues and open body language."
    )
    distractors = [
        "Standing behind equipment causes electrical short-circuits that destroy the conference venue's sound system.",
        "Equipment podiums are legally reserved exclusively for municipal health inspectors.",
        "Hiding behind equipment causes the projector screen to turn completely blank under copyright law.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Hiding behind lecterns or monitors creates emotional distance and signals insecurity. Presenters should stand in an open, visible position "
        "where the audience can see their full posture, fostering direct human connection and commanding respect."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="during", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delivery Phase: Avoiding Hiding Behind Equipment",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="08_factors_during_presentation_avoiding_hiding_behind_equipment",
        misconception_tag="using_podiums_and_monitors_as_a_shield_to_hide_nervousness",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_09_factors_during_presentation_audience_engagement(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"To maintain high energy during an executive briefing to {ent['audience']}, {ent['presenter']} seeks to engage attendees.\n\n"
        f"Which technique effectively captures and sustains audience attention throughout the delivery phase?"
    )

    correct = (
        "Asking thought-provoking rhetorical questions, sharing relatable South African business case anecdotes, integrating interactive visual aids, "
        "and conducting brief pulse checks with listeners to verify comprehension."
    )
    distractors = [
        "Forbidding the audience from taking notes or nodding their heads during the presentation.",
        "Throwing physical stationery items at audience members who glance away from the projection screen.",
        "Reading fifty pages of unformatted numerical accounting ledgers in unbroken silence.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Active audience engagement prevents mental fatigue. Using rhetorical questions, relevant local business stories, interactive polls, "
        "and engaging visuals transforms passive listeners into active participants."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="during", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delivery Phase: Audience Engagement Techniques",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="09_factors_during_presentation_audience_engagement",
        misconception_tag="treating_presentations_as_one_way_lectures_without_audience_interaction",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_10_factors_after_presentation_handling_feedback_professionally(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"Immediately concluding the formal presentation at {ent['company']}, {ent['presenter']} opens the floor for questions.\n\n"
        f"What fundamental posture and demeanor must the presenter maintain during the post-presentation Q&A session?"
    )

    correct = (
        "Stand throughout the feedback session, remain calm, polite, and confident, listen attentively to each query before speaking, "
        "and respond in a cordial, professional, and non-aggressive manner."
    )
    distractors = [
        "Immediately pack up bags and leave the conference room through the emergency fire exit without answering questions.",
        "Sit down slumped with hands over ears and demand that all audience members submit questions in sealed legal affidavits.",
        "Verbally insult the first attendee who raises a hand to intimidate other listeners into silence.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Handling feedback is a test of professional maturity. The presenter should stand upright, listen actively, remain polite and confident, "
        "and deliver clear, concise answers without becoming defensive or combative."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="after", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Post-Presentation Phase: Professional Demeanor in Q&A",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="10_factors_after_presentation_handling_feedback_professionally",
        misconception_tag="becoming_defensive_or_hostile_when_audience_members_raise_queries",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_11_factors_after_presentation_active_listening_and_clarifying(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"An investor poses a complex, multi-part question regarding operating margin forecasts at {ent['company']}.\n\n"
        f"How should {ent['presenter']} apply 'Active Listening' and clarification before providing an answer?"
    )

    correct = (
        "Listen fully without interrupting, take brief written notes, rephrase or summarize the question back to the investor "
        "to confirm accurate understanding, and then deliver a direct, structured response."
    )
    distractors = [
        "Cut the investor off mid-sentence and begin shouting irrelevant marketing slogans through the sound system.",
        "Pretend not to hear the question and immediately move to an unrelated slide from a different presentation.",
        "Refuse to answer unless the investor signs a non-disclosure agreement on the conference floor.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Active listening prevents misunderstandings. Letting the questioner finish, rephrasing the query ('If I understand correctly, you are asking...'), "
        "and clarifying terms ensures the response addresses the exact concern accurately."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="after", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Post-Presentation Phase: Active Listening and Clarification",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="11_factors_after_presentation_active_listening_and_clarifying",
        misconception_tag="interrupting_questioners_before_comprehending_the_full_scope_of_their_query",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_12_factors_after_presentation_addressing_questions_not_person(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"A critical audience member aggressively challenges the cost estimates presented by {ent['presenter']}.\n\n"
        f"What is meant by the core presentation rule: 'Always address the question and not the person'?"
    )

    correct = (
        "Focus strictly on the objective facts, data, and logical merits of the question asked, remaining polite and professional "
        "without launching personal attacks, questioning the questioner's motives, or resorting to sarcasm."
    )
    distractors = [
        "Insult the physical appearance and intelligence of the questioner to win applause from other attendees.",
        "Demand that security guards escort the questioner out of the building for asking a challenging question.",
        "Refuse to look at the data and accuse the questioner of criminal commercial espionage.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Addressing the question and not the person keeps feedback objective. Presenters maintain professional credibility by de-escalating hostility, "
        "sticking to verified facts, and avoiding personal insults or defensive retorts."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="after", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Post-Presentation Phase: Addressing Questions, Not Persons",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="12_factors_after_presentation_addressing_questions_not_person",
        misconception_tag="resorting_to_ad_hominem_personal_attacks_when_faced_with_skeptical_questions",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_13_factors_after_presentation_admitting_unknown_answers_honestly(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"An analyst asks {ent['presenter']} for an obscure regulatory compliance figure that the presenter does not currently have at hand.\n\n"
        f"How should an ethical and professional presenter handle an unknown answer during a Q&A session?"
    )

    correct = (
        "Admit honestly and calmly that the specific figure is not immediately available, avoid guessing or fabricating false information, "
        "and commit to obtaining the verified data and emailing it to the questioner promptly following the session."
    )
    distractors = [
        "Invent a fictional number on the spot with complete confidence, hoping nobody in the audience verifies the facts.",
        "Laugh mockingly at the questioner and claim the question is stupid and unworthy of an answer.",
        "Claim that the figure is a state military secret classified under national security law.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Admitting lack of knowledge honestly preserves credibility. Bluffing or fabricating answers destroys trust when discovered. "
        "A professional admits: 'I do not have that exact metric at hand, but I will verify it with our team and email you by tomorrow morning.'"
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="after", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Post-Presentation Phase: Handling Unknown Answers Honestly",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="13_factors_after_presentation_admitting_unknown_answers_honestly",
        misconception_tag="believing_a_presenter_must_guess_or_fabricate_data_rather_than_promise_follow_up",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_14_factors_after_presentation_avoiding_arguments_and_debates(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"A contentious delegate attempts to drag {ent['presenter']} into a heated ideological debate during a corporate Q&A session.\n\n"
        f"Why must the presenter firmly refuse to become involved in a public debate or argument from the podium?"
    )

    correct = (
        "It hijacks the meeting, alienates the broader audience, wastes allocated presentation time, and diminishes the presenter's professional standing; "
        "the presenter should acknowledge the differing viewpoint politely and offer to continue the discussion privately after the session."
    )
    distractors = [
        "Public debating during corporate Q&A sessions is strictly prohibited under the South African Criminal Procedure Act and carries fines.",
        "Stakeholders and audience delegates are legally barred from holding differing viewpoints or questioning management's financial projections.",
        "The presenter must always engage in combative podium debates to assert unquestioned managerial dominance over every dissenting delegate.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Engaging in arguments from the podium destroys the meeting's momentum and frustrates the rest of the audience. Acknowledging the perspective "
        "and offering an offline one-on-one discussion defuses tension while preserving decorum."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="after", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Post-Presentation Phase: Avoiding Arguments and Debates",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="14_factors_after_presentation_avoiding_arguments_and_debates",
        misconception_tag="getting_sucked_into_combative_podium_arguments_that_alienate_the_general_audience",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_15_factors_after_presentation_addressing_the_whole_audience(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"When answering a question posed by an individual sitting in row 2 of the auditorium at {ent['company']}:\n\n"
        f"Why should {ent['presenter']} direct the verbal response to the entire room rather than exclusively to the individual questioner?"
    )

    correct = (
        "It keeps all audience members engaged and included, ensures everyone hears the context of the solution, "
        "and prevents the session from devolving into an exclusionary private dialogue between two people."
    )
    distractors = [
        "Because looking at the questioner directly is considered a severe criminal offense under corporate governance.",
        "Because individual questioners permanently lose the ability to hear answers if spoken to directly.",
        "Because the microphone will automatically mute if the presenter's eyes focus on row 2.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "When responding to Q&A, acknowledge the questioner initially, but sweep eye contact across the entire audience while delivering the answer. "
        "This maintains universal engagement and ensures the entire room benefits from the insight."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(active_stage="after", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Post-Presentation Phase: Addressing the Entire Audience",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="15_factors_after_presentation_addressing_the_whole_audience",
        misconception_tag="locking_into_an_isolated_two_way_dialogue_that_disengages_the_rest_of_the_room",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_16_areas_of_improvement_revising_unachieved_objectives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"Following an investor presentation at {ent['company']}, {ent['presenter']} conducts an honest post-event reflection.\n\n"
        f"How should a presenter handle presentation objectives that were clearly NOT achieved during the session?"
    )

    correct = (
        "Analyze why the objective was missed (e.g., lack of clarity, insufficient evidence, time constraints), revise the content structure, "
        "and amend future presentations to address the information gaps identified by audience feedback."
    )
    distractors = [
        "Pretend that the unachieved objectives were never part of the original agenda and erase all written meeting records.",
        "Blame the audience members for being too uneducated to understand the presentation.",
        "Resign immediately from the company and surrender all commercial qualifications.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Continuous improvement requires reflective self-assessment. Presenters review which objectives fell short, pinpoint whether timing, "
        "clarity, or evidence was the cause, and systematically refine slides and delivery for subsequent briefings."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Areas of Improvement: Revising Unachieved Objectives",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="16_areas_of_improvement_revising_unachieved_objectives",
        misconception_tag="ignoring_unachieved_goals_rather_than_using_them_as_a_catalyst_for_refinement",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_17_areas_of_improvement_analyzing_audience_critique(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"Post-presentation feedback forms distributed by {ent['company']} reveal that 40% of attendees found the financial graphs confusing.\n\n"
        f"How should {ent['presenter']} utilize this audience feedback to improve future presentations?"
    )

    correct = (
        "Critically evaluate the critique, simplify complex data into clearer visual charts with prominent labels, eliminate visual clutter, "
        "and incorporate step-by-step narration to explain financial metrics more clearly in future sessions."
    )
    distractors = [
        "Shred all feedback forms immediately and accuse the 40% of attendees of malicious bias.",
        "Make the graphs three times more complicated in the next presentation to punish critical attendees.",
        "Stop providing any financial data in future investor presentations and use cartoon drawings instead.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Audience feedback is invaluable data. Constructive criticism regarding confusing graphs signals a design flaw; the presenter should "
        "de-clutter charts, highlight key trendlines, and practice clearer verbal explanations for future presentations."
    )

    svg = build_data_response_analytical_dashboard_svg(chart_type="dashboard", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Areas of Improvement: Analyzing Audience Critique",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="17_areas_of_improvement_analyzing_audience_critique",
        misconception_tag="dismissing_constructive_audience_critique_out_of_defensiveness_or_pride",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_18_areas_of_improvement_timing_and_content_pacing_adjustments(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"During a presentation on '{ent['topic']}', the presenter ran out of time on slide 15 of 35, having to rush through the conclusion.\n\n"
        f"What adjustment should the presenter make to improve pacing and time management in the next presentation?"
    )

    correct = (
        "Ruthlessly trim non-essential content, limit total slides to match the time budget (e.g., 1 to 2 minutes per slide), "
        "rehearse with a strict timer, and assign dedicated checkpoints to ensure delivery stays on schedule."
    )
    distractors = [
        "Demand that conference organizers double the presentation time by canceling all other scheduled speakers.",
        "Talk three times faster without breathing so that 100 slides can be crammed into 10 minutes.",
        "Eliminate the conclusion and Q&A session entirely so that all 35 slides can be shown.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Running out of time is a common flaw caused by slide overload. Presenters must curate content aggressively, keeping only high-impact "
        "material, benchmarking 1-2 minutes per slide, and enforcing timed milestones during rehearsal."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Areas of Improvement: Pacing and Time Calibration",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="18_areas_of_improvement_timing_and_content_pacing_adjustments",
        misconception_tag="overloading_slides_and_failing_to_calibrate_content_to_the_allocated_time_budget",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_19_areas_of_improvement_refining_visual_aids_selection(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"A presenter used small flipcharts in an auditorium of 300 delegates, resulting in complaints that nobody could read the text.\n\n"
        f"What corrective visual aid selection should the presenter implement for future large-scale auditorium presentations?"
    )

    correct = (
        "Replace flipcharts with a high-lumen digital projector and large-format PowerPoint slides with high-contrast, large-font typography, "
        "complemented by printed summary handouts distributed at the end of the session."
    )
    distractors = [
        "Continue using flipcharts but demand that all 300 delegates bring binoculars to future meetings.",
        "Abolish all visual aids and deliver a 4-hour monologue in total darkness.",
        "Use hand-held magnifying glasses passed down row-by-row during the speech.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Visual aid selection must match audience scale. Flipcharts are effective only for small groups (<20 people). "
        "Large auditoriums (300+ people) require high-resolution digital projection with bold fonts legible from the back row."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="flipcharts", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Areas of Improvement: Calibrating Visual Aid to Venue Scale",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="19_areas_of_improvement_refining_visual_aids_selection",
        misconception_tag="mismatching_intimate_small_group_visual_aids_with_large_scale_auditoriums",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_20_multimedia_design_contrast_legibility_and_font_hierarchy(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"When designing slide decks for an executive presentation at {ent['company']}:\n\n"
        f"Which design guideline ensures optimal visual contrast, legibility, and typographical hierarchy?"
    )

    correct = (
        "Using strong color contrast (e.g., dark text on light background or crisp white text on deep navy), avoiding tiny illegible fonts, "
        "and maintaining consistent typographical hierarchy with prominent headings and readable body text."
    )
    distractors = [
        "Using yellow text on a bright green background with decorative gothic script fonts in 8-point size.",
        "Using twenty different colorful font families on every single slide to make the deck look artistic.",
        "Eliminating all text and displaying only flashing neon rainbow animations without labels.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Readability is fundamental. High contrast between text and background ensures legibility in varying lighting conditions. "
        "Standard sans-serif fonts (e.g., Arial, Calibri) with clear hierarchy (32pt+ titles, 20pt+ body) ensure effortless readability."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="powerpoint", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Multimedia Design: Contrast, Hierarchy, and Legibility",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="20_multimedia_design_contrast_legibility_and_font_hierarchy",
        misconception_tag="using_low_contrast_colors_or_decorative_fonts_that_impede_audience_readability",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_21_multimedia_design_avoiding_clutter_and_6x6_guideline(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"In professional corporate slide authoring, what is the primary purpose of applying the '6x6 Rule' (or limiting slide clutter)?"
    )

    correct = (
        "Limiting slides to approximately 6 bullet lines of text, with roughly 6 words per line, preventing cognitive overload "
        "and keeping the audience focused on listening to the speaker rather than reading paragraphs off the screen."
    )
    distractors = [
        "Ensuring every PowerPoint slide embeds exactly six high-definition video clips playing simultaneously to keep delegates entertained.",
        "Requiring all visual presentation handouts to be printed exclusively on 6-inch by 6-inch square laminated cardboard cards.",
        "Mandating that corporate financial presentations last exactly 6 minutes and 6 seconds under Johannesburg Stock Exchange listing rules.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The 6x6 guideline enforces brevity. Densely packed slides turn presentations into reading sessions, causing cognitive overload. "
        "Succinct bullet points act as visual cues that anchor the speaker's verbal elaboration."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="powerpoint", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Multimedia Design: The 6x6 Rule and Clutter Elimination",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="21_multimedia_design_avoiding_clutter_and_6x6_guideline",
        misconception_tag="crowding_slides_with_dense_paragraphs_turning_slides_into_reading_walls",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_22_multimedia_design_hyperlinks_and_media_integration(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"{ent['presenter']} designs a multimedia presentation incorporating video demonstrations and external financial spreadsheets.\n\n"
        f"How should hyperlinks and multimedia elements be integrated to enhance presentation flow without causing technical disruptions?"
    )

    correct = (
        "Embedding hyperlinks to jump directly to supporting videos or spreadsheets smoothly, while embedding local media files directly "
        "into the deck to prevent broken web links or buffering delays during live presentation."
    )
    distractors = [
        "Opening 40 separate browser windows live on stage and searching Google for videos while the audience waits in silence.",
        "Adding loud, jarring sound effects to every slide transition and bullet animation to startle attendees.",
        "Refusing to test hyperlinks before the meeting to preserve spontaneous surprise.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Hyperlinks enable smooth navigation between slides and detailed appendix data without cluttering the main flow. "
        "Embedding video/audio locally avoids reliance on unpredictable conference Wi-Fi, preventing embarrassing buffering freezes."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="powerpoint", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Multimedia Design: Hyperlinks and Media Integration",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="22_multimedia_design_hyperlinks_and_media_integration",
        misconception_tag="relying_on_untested_online_hyperlinks_that_fail_when_venue_wi_fi_disconnects",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_23_multimedia_design_spell_check_and_logical_sequencing(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"Prior to presenting to institutional investors at {ent['company']}, an advisor insists on running a comprehensive spell-check.\n\n"
        f"Why do typographical errors and scrambled slide sequences severely damage an executive presentation?"
    )

    correct = (
        "Spelling and grammatical mistakes undermine the presenter's professional credibility and suggest carelessness, "
        "while illogical sequencing confuses the narrative flow and impairs the audience's ability to follow strategic arguments."
    )
    distractors = [
        "Spelling errors cause data projectors to catch fire due to excessive processing errors.",
        "Typographical errors automatically cancel the company's CIPC business registration certificate.",
        "A single spelling mistake transfers 50% of company equity to the Department of Basic Education.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Slide polish reflects organizational diligence. Careless typos, inconsistent formatting, or erratic slide progression "
        "distract executive audiences and erode trust in the accuracy of the underlying business data."
    )

    svg = build_presentation_mastery_lifecycle_funnel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Multimedia Design: Spell Check and Logical Sequencing",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="23_multimedia_design_spell_check_and_logical_sequencing",
        misconception_tag="treating_typographical_errors_as_trivial_when_they_severely_erode_executive_credibility",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_24_visual_aid_powerpoint_data_projector_positives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"{ent['company']} selects a Data Projector and PowerPoint slides as its primary visual aid for a shareholder meeting.\n\n"
        f"What major advantage does a PowerPoint data projector presentation offer to a business presenter?"
    )

    correct = (
        "It projects large, clear, and colorful visuals, integrates dynamic multimedia (video, charts, audio), captivates large audiences, "
        "and allows slides to be updated or customized effortlessly right up to the start of the event."
    )
    distractors = [
        "It generates free electricity that powers the entire conference center during load shedding.",
        "It legally binds shareholders to vote in favor of all management motions automatically.",
        "It permanently eliminates the requirement for a human speaker to be present in the room.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "PowerPoint with a data projector is the corporate standard for large groups. It combines high visual clarity, seamless multimedia "
        "integration, professional polish, and rapid digital editing flexibility."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="powerpoint", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: PowerPoint and Data Projector (Advantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="24_visual_aid_powerpoint_data_projector_positives",
        misconception_tag="overlooking_the_multimedia_integration_and_dynamic_customization_power_of_powerpoint",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_25_visual_aid_powerpoint_data_projector_negatives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_PRESENTATION_BANK)

    prompt = (
        f"In assessing the risks of relying exclusively on a PowerPoint data projector presentation in South Africa:\n\n"
        f"Which disadvantage or vulnerability represents a critical operational risk for the presenter?"
    )

    correct = (
        "Equipment failure (burned-out bulbs, faulty cables) or municipal load shedding / power cuts can leave the presenter stranded, "
        "and presenters who merely read slide text aloud risk boring and alienating the audience ('Death by PowerPoint')."
    )
    distractors = [
        "PowerPoint slide presentations are strictly prohibited for JSE-listed companies under the Prevention of Organised Crime Act.",
        "Digital data projectors emit toxic ozone fumes during corporate board meetings that cause audience members to lose concentration immediately.",
        "Using PowerPoint presentation slides automatically triples a private company's monthly Value-Added Tax liability with SARS.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "PowerPoint vulnerabilities include technical failure (cables, software incompatibility, load shedding) and presenter misuse "
        "(passively reading slides aloud, cognitive overload from text clutter, and disengaging the room)."
    )

    svg = build_six_visual_aids_evaluation_matrix_svg(active_aid="powerpoint", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Visual Aid: PowerPoint and Data Projector (Disadvantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="25_visual_aid_powerpoint_data_projector_negatives",
        misconception_tag="failing_to_prepare_a_backup_plan_in_case_of_power_failure_or_projector_breakdown",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


SUBSKILLS_01_25 = [
    ("01_factors_before_presentation_audience_profiling", gen_01_factors_before_presentation_audience_profiling),
    ("02_factors_before_presentation_purpose_and_structure", gen_02_factors_before_presentation_purpose_and_structure),
    ("03_factors_before_presentation_rehearsal_and_timing", gen_03_factors_before_presentation_rehearsal_and_timing),
    ("04_factors_before_presentation_venue_and_av_check", gen_04_factors_before_presentation_venue_and_av_check),
    ("05_factors_during_presentation_introduction_and_credibility", gen_05_factors_during_presentation_introduction_and_credibility),
    ("06_factors_during_presentation_posture_and_eye_contact", gen_06_factors_during_presentation_posture_and_eye_contact),
    ("07_factors_during_presentation_voice_modulation_and_pacing", gen_07_factors_during_presentation_voice_modulation_and_pacing),
    ("08_factors_during_presentation_avoiding_hiding_behind_equipment", gen_08_factors_during_presentation_avoiding_hiding_behind_equipment),
    ("09_factors_during_presentation_audience_engagement", gen_09_factors_during_presentation_audience_engagement),
    ("10_factors_after_presentation_handling_feedback_professionally", gen_10_factors_after_presentation_handling_feedback_professionally),
    ("11_factors_after_presentation_active_listening_and_clarifying", gen_11_factors_after_presentation_active_listening_and_clarifying),
    ("12_factors_after_presentation_addressing_questions_not_person", gen_12_factors_after_presentation_addressing_questions_not_person),
    ("13_factors_after_presentation_admitting_unknown_answers_honestly", gen_13_factors_after_presentation_admitting_unknown_answers_honestly),
    ("14_factors_after_presentation_avoiding_arguments_and_debates", gen_14_factors_after_presentation_avoiding_arguments_and_debates),
    ("15_factors_after_presentation_addressing_the_whole_audience", gen_15_factors_after_presentation_addressing_the_whole_audience),
    ("16_areas_of_improvement_revising_unachieved_objectives", gen_16_areas_of_improvement_revising_unachieved_objectives),
    ("17_areas_of_improvement_analyzing_audience_critique", gen_17_areas_of_improvement_analyzing_audience_critique),
    ("18_areas_of_improvement_timing_and_content_pacing_adjustments", gen_18_areas_of_improvement_timing_and_content_pacing_adjustments),
    ("19_areas_of_improvement_refining_visual_aids_selection", gen_19_areas_of_improvement_refining_visual_aids_selection),
    ("20_multimedia_design_contrast_legibility_and_font_hierarchy", gen_20_multimedia_design_contrast_legibility_and_font_hierarchy),
    ("21_multimedia_design_avoiding_clutter_and_6x6_guideline", gen_21_multimedia_design_avoiding_clutter_and_6x6_guideline),
    ("22_multimedia_design_hyperlinks_and_media_integration", gen_22_multimedia_design_hyperlinks_and_media_integration),
    ("23_multimedia_design_spell_check_and_logical_sequencing", gen_23_multimedia_design_spell_check_and_logical_sequencing),
    ("24_visual_aid_powerpoint_data_projector_positives", gen_24_visual_aid_powerpoint_data_projector_positives),
    ("25_visual_aid_powerpoint_data_projector_negatives", gen_25_visual_aid_powerpoint_data_projector_negatives),
]

"""Grade 10 Business Studies - Term 3 - Topic 11: Creative thinking and problem solving.
Archetype builders 26 to 50.

Covers:
- Delphi Technique: Expert Panel, Iterative Questionnaires, Facilitator Role, Consensus, Pros/Cons
- Nominal Group Technique (NGT): Silent Generation, Round-Robin, Anonymous Voting, Preventing Domination
- Mind Mapping: Central Concept, Hierarchical Branches, Keywords, Business Applications
- Brainstorming: Rules, Suspending Judgment, Volume Generation, Idea Clustering & Rating
- Forced Combinations: Unrelated Connections, Lateral Thinking, Product Innovation
- SCAMPER: 7 Triggers (Substitute, Combine, Adapt, Modify, Put to other uses, Eliminate, Reverse/Rearrange)
- Technique Selection, Comparative Evaluation, Feasibility Assessment & Master Innovation Case

Strict adherence to:
- 6-Pillar Generator Contract
- 100% Deterministic Python execution (random.Random(seed))
- VECTOR_2D_OR_GRAPH policy
- Zero diagram description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_business_studies.term_3.creative_thinking_common import (
    build_delphi_process_sequence_svg,
    build_force_field_analysis_svg,
    build_problem_solving_cycle_svg,
    make_creative_question,
    pick_innovation_enterprise,
)

# ---------------------------------------------------------------------------
# Archetype Builders 26 to 50
# ---------------------------------------------------------------------------

def build_26_delphi_technique_definition_and_expert_panel(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the process sequence diagram. What is the defining procedural characteristic "
        "of the expert panel utilized in the Delphi Technique?"
    )
    options = [
        "A panel of independent specialists who provide anonymous input remotely without meeting face-to-face.",
        "A panel of factory shift workers who vote openly by a public show of hands in the cafeteria.",
        "A group of municipal politicians who make binding commercial decisions through parliamentary debates.",
        "A single executive manager who issues non-negotiable operational decrees to all employees.",
    ]
    correct_idx = 0
    explanation = (
        "The Delphi Technique relies on a panel of selected subject matter experts who do not meet in person. "
        "Their independent, remote, and anonymous participation prevents group pressure, peer intimidation, and status bias."
    )
    marking_points = [
        "Identifies that Delphi panelists are independent experts who participate anonymously.",
        "Explains that panelists do not meet face-to-face, eliminating interpersonal bias.",
    ]
    diag = build_delphi_process_sequence_svg(seed, 1)

    return make_creative_question(
        subskill_id="26_delphi_technique_definition_and_expert_panel",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_delphi_expert_panel_nature",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_27_delphi_technique_iterative_questionnaire_rounds(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the process sequence diagram. How does the Delphi Technique progressively guide expert panelists "
        "toward consensus across sequential rounds?"
    )
    options = [
        "By issuing questionnaires, compiling anonymous summary feedback reports, and sending subsequent rounds for experts to refine their judgments.",
        "By eliminating the expert who scores the lowest in a speed-typing competition.",
        "By forcing all panelists to agree with the highest-paid member of the panel immediately.",
        "By tossing a coin to decide which expert's questionnaire should be forwarded to the chief executive.",
    ]
    correct_idx = 0
    explanation = (
        "The Delphi Technique utilizes an iterative series of questionnaires (typically 2 to 4 rounds). Between rounds, "
        "the facilitator distributes anonymized summary feedback, allowing experts to reconsider and refine their views in light of collective reasoning."
    )
    marking_points = [
        "Details the iterative sequence: questionnaire -> feedback summary -> revised questionnaire.",
        "Explains that reviewing peers' anonymized rationales facilitates gradual consensus.",
    ]
    diag = build_delphi_process_sequence_svg(seed, 2)

    return make_creative_question(
        subskill_id="27_delphi_technique_iterative_questionnaire_rounds",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_delphi_iterations_with_one_off_surveys",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_28_delphi_technique_facilitator_role_and_anonymity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What essential neutrality role does the central facilitator play in orchestrating a Delphi Technique exercise?"
    )
    options = [
        "Designing questions, objectively summarizing responses without injecting personal bias, and preserving complete participant anonymity.",
        "Commanding experts to invest their personal pension funds into the enterprise's corporate bonds.",
        "Rewriting all questionnaires to reflect the political preferences of local municipal councilors.",
        "Voting on behalf of all absent experts to guarantee that the project budget is approved.",
    ]
    correct_idx = 0
    explanation = (
        "The facilitator coordinates the entire Delphi process: framing objective questions, aggregating feedback, "
        "highlighting key areas of agreement and divergence, and safeguarding panel anonymity throughout all rounds."
    )
    marking_points = [
        "Identifies the facilitator's role: question design, synthesis of feedback, and maintaining anonymity.",
        "Highlights the necessity of objective, unbiased summarization.",
    ]
    diag = build_delphi_process_sequence_svg(seed, 3)

    return make_creative_question(
        subskill_id="28_delphi_technique_facilitator_role_and_anonymity",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="mischaracterizing_delphi_facilitator_responsibilities",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_29_delphi_technique_advantages_and_time_limitations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which of the following pairs correctly identifies the primary advantage and the main practical limitation "
        "of the Delphi Technique?"
    )
    options = [
        "Advantage: High-quality consensus without interpersonal conflict or dominance; Limitation: Time-consuming process with potential participant attrition across rounds.",
        "Advantage: Instantaneous decision within five minutes; Limitation: Complete absence of any expert knowledge.",
        "Advantage: Zero financial or administrative cost; Limitation: Legally prohibited for private commercial businesses.",
        "Advantage: Complete public disclosure on social media; Limitation: Panelists must live in the same neighborhood.",
    ]
    correct_idx = 0
    explanation = (
        "The Delphi Technique generates well-considered, expert-grounded decisions free from interpersonal friction or groupthink. "
        "However, conducting multiple rounds of questionnaires is slow, and experts may fail to return subsequent surveys."
    )
    marking_points = [
        "Identifies advantage: high-quality consensus free from interpersonal dominance.",
        "Identifies limitation: time-consuming iterations and risk of panelist drop-out.",
    ]
    diag = build_delphi_process_sequence_svg(seed, 4)

    return make_creative_question(
        subskill_id="29_delphi_technique_advantages_and_time_limitations",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="overlooking_delphi_time_delays_and_attrition_risk",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_30_nominal_group_technique_definition_silent_generation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "In the Nominal Group Technique (NGT), what is the first operational rule enforced immediately after "
        "the problem statement is clearly presented to the team?"
    )
    options = [
        "Each team member must work in complete silence, independently brainstorming and writing down as many ideas as possible.",
        "Participants must engage in loud, unstructured debate to argue which idea is superior.",
        "The most senior manager announces the approved solution, which everyone must memorize.",
        "All participants must leave the room and allow an external consultant to write the proposals.",
    ]
    correct_idx = 0
    explanation = (
        "The first step of NGT is silent idea generation. Participants sit together around a table but write down their thoughts "
        "in absolute silence. This prevents vocal individuals from steering or silencing others."
    )
    marking_points = [
        "States the foundational rule: silent, independent idea generation by each participant.",
        "Explains that silence ensures equal opportunity and prevents premature group conformity.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="30_nominal_group_technique_definition_silent_generation",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="assuming_nominal_group_begins_with_verbal_debate",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_31_nominal_group_technique_round_robin_and_clarification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How are individual ideas collected and recorded during the 'round-robin' phase of the Nominal Group Technique?"
    )
    options = [
        "Each member in turn presents one idea at a time to be written on a flipchart; questions are allowed only for clarification, with zero criticism permitted.",
        "Members shout their ideas simultaneously, and only the loudest suggestions are transcribed.",
        "The facilitator tears up any idea that did not originate from a qualified chartered accountant.",
        "Participants whisper their ideas to the person sitting on their left, creating a game of telephone.",
    ]
    correct_idx = 0
    explanation = (
        "In NGT's round-robin phase, each member shares one idea per turn without interruption. The idea is recorded verbatim. "
        "Participants may ask clarifying questions to understand meaning, but no debate, evaluation, or criticism is allowed."
    )
    marking_points = [
        "Describes round-robin recording: one idea per person per turn onto a shared chart.",
        "Emphasizes the strict ban on criticism or debate during clarification.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="31_nominal_group_technique_round_robin_and_clarification",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="permitting_premature_criticism_in_nominal_group",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_32_nominal_group_technique_anonymous_voting_ranking(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How is the final winning solution determined at the conclusion of a Nominal Group Technique session?"
    )
    options = [
        "Participants anonymously score or rank the listed solutions; individual ratings are tallied, and the highest-scoring solution is selected.",
        "The managing director selects their favorite idea and discards all employee voting cards.",
        "The group holds a physical tug-of-war competition in the factory courtyard.",
        "The idea with the longest written title is automatically declared the winner.",
    ]
    correct_idx = 0
    explanation = (
        "After duplicate ideas are consolidated, members vote privately (e.g., ranking their top 5 choices anonymously). "
        "Votes are mathematically tallied, and the option with the highest aggregate score is chosen as the group's collective solution."
    )
    marking_points = [
        "Explains anonymous voting or numerical ranking of consolidated ideas.",
        "Identifies that the final decision is determined by the highest total score.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="32_nominal_group_technique_anonymous_voting_ranking",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_nominal_group_voting_mechanism",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_33_nominal_group_technique_preventing_dominant_personalities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why is the Nominal Group Technique especially valuable in multidisciplinary teams comprising both senior executives "
        "and junior frontline employees?"
    )
    options = [
        "Silent ideation and anonymous voting prevent dominant senior personalities from intimidating junior staff, ensuring equal participation.",
        "It forces senior executives to surrender their managerial authority to the shop floor union representative.",
        "It guarantees that junior employees are exempt from all operational mistakes.",
        "It eliminates the requirement for businesses to maintain accounting records.",
    ]
    correct_idx = 0
    explanation = (
        "NGT creates a level playing field. Because ideation is silent and voting is secret, junior or introverted members "
        "can contribute bold ideas without fear of executive disapproval or social conformity pressures."
    )
    marking_points = [
        "Highlights protection against dominance by forceful personalities or organizational hierarchy.",
        "Explains that secret voting allows honest appraisal without fear of reprisal.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="33_nominal_group_technique_preventing_dominant_personalities",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_hierarchical_bias_in_group_decisions",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_34_mind_mapping_definition_central_theme_concept(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is the foundational structural architecture of a Mind Map as applied in creative business problem solving?"
    )
    options = [
        "A non-linear visual diagram starting with a central core concept or problem, from which major thematic branches and sub-branches radiate outward.",
        "A strictly vertical balance sheet listing historical debit and credit transactions in chronological order.",
        "A legal affidavit sworn under oath before a Commissioner of Oaths at a South African Police Service station.",
        "A linear computer programming script executed sequentially from top to bottom.",
    ]
    correct_idx = 0
    explanation = (
        "A mind map radiates outward from a central image or keyword representing the core challenge. "
        "Associated concepts branch out organically in hierarchical levels, mimicking brain associative memory."
    )
    marking_points = [
        "Defines a mind map as a non-linear visual diagram radiating from a central theme.",
        "Describes major branches linking key ideas and associative sub-concepts.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="34_mind_mapping_definition_central_theme_concept",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_mind_maps_with_linear_text_outlines",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_35_mind_mapping_hierarchical_branches_and_keywords(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which set of design conventions enhances cognitive clarity and creative associations when constructing a business mind map?"
    )
    options = [
        "Using concise single keywords on lines, distinct color-coding for different thematic branches, and integrating visual icons or symbols.",
        "Writing dense multi-paragraph essays inside every branching oval using monochromatic grey text.",
        "Erasing the central theme as soon as the first three sub-branches are connected.",
        "Replacing all words with statutory company registration numbers issued by CIPC.",
    ]
    correct_idx = 0
    explanation = (
        "Effective mind mapping emphasizes single keywords per branch, curved radiating lines, distinctive color-coding for thematic branches, "
        "and symbols or doodles to stimulate both visual and associative brain hemispheres."
    )
    marking_points = [
        "Identifies best practices: single keywords, color-coded branches, and visual icons.",
        "Explains that concise formatting enhances memory retention and mental associations.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="35_mind_mapping_hierarchical_branches_and_keywords",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="cluttering_mind_maps_with_dense_paragraphs",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_36_mind_mapping_applications_in_business_planning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How can an entrepreneur practically utilize a mind map when planning the launch of a new retail store?"
    )
    options = [
        "To map out interrelated operational facets—location, target market, marketing channels, suppliers, and staffing—on a single panoramic visual overview.",
        "To calculate exact interest compounding on commercial overdraft facilities down to two decimal places.",
        "To legally register company directors with the Department of Trade, Industry and Competition.",
        "To replace the physical retail lease contract signed with the commercial shopping mall landlord.",
    ]
    correct_idx = 0
    explanation = (
        "Mind maps enable planners to capture the whole business ecosystem simultaneously, showing how marketing, operations, "
        "human resources, and finance connect back to the core retail launch strategy."
    )
    marking_points = [
        "Applies mind mapping to holistic business planning and project structuring.",
        "Recognizes ability to visualize cross-functional connections and gaps on a single page.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="36_mind_mapping_applications_in_business_planning",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misapplying_mind_mapping_to_inappropriate_numerical_tasks",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_37_brainstorming_definition_rules_and_facilitation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What are the foundational facilitator ground rules governing an effective workplace brainstorming session?"
    )
    options = [
        "Define the problem clearly, encourage rapid spontaneous contributions, record all ideas visibly on a flipchart, and strictly prohibit criticism.",
        "Instruct members to stay silent and submit typed formal memoranda within six weeks.",
        "Impose instant financial fines on any participant whose suggestion seems impractical.",
        "Allow only the most senior manager to propose ideas while junior staff take shorthand notes.",
    ]
    correct_idx = 0
    explanation = (
        "Brainstorming relies on an uninhibited flow of spontaneous ideas. The facilitator ensures the problem is well-defined, "
        "encourages active participation, records every idea visibly, and enforces the rule that no criticism is permitted during ideation."
    )
    marking_points = [
        "Lists core brainstorming rules: clear problem definition, spontaneous contributions, flipchart recording.",
        "Emphasizes the strict ban on criticism or negative judgment during initial idea generation.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="37_brainstorming_definition_rules_and_facilitation",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="allowing_judgment_during_brainstorming_ideation",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_38_brainstorming_suspending_judgment_and_volume(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why is 'quantity breeds quality' and the suspension of judgment a central principle of creative brainstorming?"
    )
    options = [
        "Generating a high volume of ideas pushes teams past obvious conventional answers into unexpected, novel, and breakthrough solutions.",
        "Because South African municipal bylaws require at least one hundred ideas per meeting before a trading license is granted.",
        "Because large volumes of ideas automatically decrease the enterprise's corporate tax bracket.",
        "Because writing quickly on flipcharts burns factory electrical power and reduces overhead costs.",
    ]
    correct_idx = 0
    explanation = (
        "Initial ideas tend to be routine and predictable. Suspending critical evaluation and aiming for a large volume of concepts "
        "frees the subconscious, encourages bold thinking, and produces the raw material for truly innovative breakthroughs."
    )
    marking_points = [
        "Explains that high volume moves thinking past obvious, conventional answers.",
        "Highlights how suspending criticism allows bold, non-traditional connections to surface.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="38_brainstorming_suspending_judgment_and_volume",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="believing_initial_quality_matters_more_than_ideation_volume",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_39_brainstorming_clustering_and_solution_rating(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Once a brainstorming group exhausts its spontaneous ideas and fills the flipchart pages, "
        "what is the next step to convert raw suggestions into an actionable solution?"
    )
    options = [
        "Cluster related ideas into thematic groups using color pens, critically evaluate feasibility, and rate solutions to formulate an action plan.",
        "Throw all flipchart sheets into the municipal recycling bin and leave the room.",
        "Approve every single idea simultaneously and instruct staff to execute 200 tasks by tomorrow morning.",
        "Report the session participants to the Commission for Conciliation, Mediation and Arbitration (CCMA).",
    ]
    correct_idx = 0
    explanation = (
        "After ideation ends, the evaluation phase begins: similar ideas are clustered into categories using color codes, "
        "evaluated realistically for feasibility and cost, rated by the team, and refined into a structured action plan."
    )
    marking_points = [
        "Describes post-ideation steps: clustering related ideas into thematic groups.",
        "Explains evaluating feasibility, rating best options, and developing an action plan.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 4)

    return make_creative_question(
        subskill_id="39_brainstorming_clustering_and_solution_rating",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="failing_to_evaluate_and_cluster_brainstormed_ideas",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_40_forced_combinations_definition_unrelated_connections(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "In creative thinking, how is the 'Forced Combinations' technique defined and conceptually applied?"
    )
    options = [
        "Deliberately taking two or more unrelated objects, concepts, or words and forcing mental connections to generate novel product or service ideas.",
        "Forcing two commercial competitors to merge their balance sheets under high court supervision.",
        "Mandating that employees must wear combinations of mismatched uniform colors every Friday.",
        "Combining statutory Unemployment Insurance Fund deductions with value-added tax returns.",
    ]
    correct_idx = 0
    explanation = (
        "Forced combinations deliberately links concepts that appear completely disconnected (e.g. 'refrigerator' + 'mobile phone'). "
        "The cognitive friction of forcing a connection triggers lateral associations, inventing innovative hybrid products (e.g. smart fridges)."
    )
    marking_points = [
        "Defines forced combinations as deliberately linking unrelated concepts or items.",
        "Explains that forcing lateral connections stimulates unconventional, fresh solutions.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="40_forced_combinations_definition_unrelated_connections",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misdefining_forced_combinations_technique",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_41_forced_combinations_technique_application_steps(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "An innovative bakery wants to create exciting breakfast snack ideas. How would they practically apply "
        "the Forced Combinations technique using a word box?"
    )
    options = [
        "Draw random unrelated words from a container (e.g. 'alarm clock', 'smoothie') and brainstorm ways to combine their attributes into bakery offerings.",
        "Discard the word container and instruct bakers to bake standard white bread loaves only.",
        "Sue the manufacturer of the word box for intellectual property infringement under the Copyright Act.",
        "Select only words that directly describe bread flour and baking yeast to ensure total predictability.",
    ]
    correct_idx = 0
    explanation = (
        "The practical method involves drawing random words from a box, establishing forced associations with the business challenge "
        "without judgment, and exploring how attributes of the random items can inspire unique hybrid offerings."
    )
    marking_points = [
        "Applies forced combinations methodology to a concrete bakery scenario.",
        "Demonstrates drawing random words and brainstorming forced connections to inspire new products.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="41_forced_combinations_technique_application_steps",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="failing_to_execute_forced_combinations_steps",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_42_scamper_technique_overview_and_lateral_thinking(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What does the acronym SCAMPER represent in creative product modification and lateral thinking?"
    )
    options = [
        "Substitute, Combine, Adapt, Modify (Magnify/Minify), Put to other uses, Eliminate, and Reverse (Rearrange).",
        "Standardize, Capitalize, Audit, Manage, Procure, Evaluate, and Reconcile.",
        "Sell, Collect, Apportion, Measure, Purchase, Exchange, and Remit.",
        "Sponsor, Calculate, Allocate, Manufacture, Package, Export, and Report.",
    ]
    correct_idx = 0
    explanation = (
        "SCAMPER is an internationally recognized creativity mnemonic: Substitute, Combine, Adapt, Modify (or Magnify/Minify), "
        "Put to other uses, Eliminate, and Reverse (or Rearrange), prompting 7 lateral perspectives to innovate existing offerings."
    )
    marking_points = [
        "Accurately spells out the 7 SCAMPER mnemonic prompts.",
        "Identifies SCAMPER as a lateral thinking tool for product and process innovation.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="42_scamper_technique_overview_and_lateral_thinking",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misremembering_scamper_acronym_components",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_43_scamper_substitute_and_combine_strategies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which pair of real-world business innovations illustrates the 'Substitute' and 'Combine' elements of SCAMPER?"
    )
    options = [
        "Substitute: Replacing timber construction planks with recycled plastic composite boards; Combine: Merging a digital camera with a mobile telephone.",
        "Substitute: Closing a retail store permanently; Combine: Paying cash wages instead of electronic bank transfers.",
        "Substitute: Firing the marketing manager; Combine: Printing company receipts on white rather than blue paper.",
        "Substitute: Increasing electricity tariffs; Combine: Decreasing daily business operating hours.",
    ]
    correct_idx = 0
    explanation = (
        "'Substitute' replaces materials, components, or people (e.g. plastic timber). 'Combine' merges previously distinct products or functions "
        "into a synergistic new hybrid (e.g. camera phone, e-books)."
    )
    marking_points = [
        "Provides authentic examples of Substitute (alternative eco-materials replacing timber).",
        "Provides authentic examples of Combine (merging mobile telephony and photography).",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="43_scamper_substitute_and_combine_strategies",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_substitute_with_combine_in_scamper",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_44_scamper_adapt_and_modify_strategies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How do the 'Adapt' and 'Modify (Magnify/Minify)' elements of SCAMPER guide product designers?"
    )
    options = [
        "Adapt adjusts an existing feature to solve a new need (e.g. front selfie cameras); Modify alters size, weight, or shape (e.g. slimming TVs down to flat OLED screens).",
        "Adapt forces a business into bankruptcy; Modify requires changing the company logo every 48 hours.",
        "Adapt eliminates all retail warranties; Modify doubles the retail selling price of all products.",
        "Adapt converts a partnership into a sole proprietorship; Modify merges two independent trade unions.",
    ]
    correct_idx = 0
    explanation = (
        "'Adapt' tweaks or re-engineers a product to function in a new situation or meet emergent trends. "
        "'Modify' magnifies (enlarges, adds features) or minifies (miniaturizes, reduces bulk, slims down) components."
    )
    marking_points = [
        "Defines Adapt as altering a component to serve a new user requirement.",
        "Defines Modify/Magnify/Minify as altering physical dimensions, scale, or feature sets.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="44_scamper_adapt_and_modify_strategies",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misapplying_adapt_and_modify_in_scamper",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_45_scamper_put_to_other_uses_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Baking soda was originally sold exclusively as a food cooking ingredient. Marketing it as an odor neutralizer, "
        "refrigerator freshener, and household cleaning agent exemplifies which SCAMPER technique?"
    )
    options = [
        "Put to other uses (Purpose).",
        "Eliminate.",
        "Reverse.",
        "Substitute.",
    ]
    correct_idx = 0
    explanation = (
        "'Put to other uses' (or repurposing) identifies alternative applications, new target markets, or secondary uses "
        "for an existing product without fundamentally altering its chemical composition or core design."
    )
    marking_points = [
        "Classifies the scenario as 'Put to other uses' under SCAMPER.",
        "Recognizes repurposing an existing asset into untapped commercial markets.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="45_scamper_put_to_other_uses_purpose",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misidentifying_put_to_other_uses_in_scamper",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Applying",
    )


def build_46_scamper_eliminate_and_reverse_rearrange(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "A computer manufacturer eliminates the bulky external power brick and DVD optical drive from its ultra-slim laptop, "
        "while rearranging the retail floorplan so customers test devices before entering checkout. Which two SCAMPER elements are illustrated?"
    )
    options = [
        "Eliminate (removing non-essential parts to simplify design) and Reverse / Rearrange (altering the spatial sequence of operations).",
        "Substitute (replacing steel with lead) and Combine (gluing keyboards together).",
        "Put to other uses (using laptops as food trays) and Adapt (painting devices red).",
        "Modify (making boxes twice as heavy) and Eliminate (firing all customer service agents).",
    ]
    correct_idx = 0
    explanation = (
        "'Eliminate' strips away unnecessary components, simplifying the product to its essentials. "
        "'Reverse / Rearrange' inverts the order, flow, or orientation of features or service processes to enhance customer experience."
    )
    marking_points = [
        "Identifies Eliminate as trimming away redundant components.",
        "Identifies Reverse / Rearrange as reordering the sequence or layout of business activities.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="46_scamper_eliminate_and_reverse_rearrange",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_eliminate_and_rearrange_in_scamper",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_47_technique_selection_matching_business_scenarios(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "A national pharmaceutical firm needs to forecast long-range biotechnology trends by consulting 25 medical specialists "
        "scattered across three provinces without bringing them into a shared physical meeting. Which technique should they select?"
    )
    options = [
        "The Delphi Technique.",
        "The Empty Chair Technique.",
        "Unstructured casual brainstorming in a coffee shop.",
        "Musical chairs role-play exercise.",
    ]
    correct_idx = 0
    explanation = (
        "The Delphi Technique is uniquely designed for geographically dispersed panels of experts who contribute independently "
        "via sequential questionnaires, eliminating travel costs and face-to-face peer conformity."
    )
    marking_points = [
        "Selects the Delphi Technique based on geographic dispersion and need for independent expert consensus.",
        "Demonstrates situational matching of problem-solving techniques to business contexts.",
    ]
    diag = build_delphi_process_sequence_svg(seed, 1)

    return make_creative_question(
        subskill_id="47_technique_selection_matching_business_scenarios",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="selecting_inappropriate_technique_for_remote_experts",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Applying",
    )


def build_48_comparative_matrix_delphi_vs_nominal_group(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which of the following accurately contrasts the operational execution of the Delphi Technique "
        "with that of the Nominal Group Technique (NGT)?"
    )
    options = [
        "Delphi involves anonymous external experts responding remotely to written questionnaires; NGT involves a collocated team silently writing ideas and voting together.",
        "Delphi requires loud face-to-face shouting matches, whereas NGT requires participants to communicate in sign language.",
        "Delphi is used only by sole traders, whereas NGT is legally restricted to listed public companies.",
        "Delphi requires participants to draw mind maps on sidewalks, whereas NGT requires role-playing with empty chairs.",
    ]
    correct_idx = 0
    explanation = (
        "Delphi relies on remote, anonymous external experts who never meet, communicating through questionnaires over several rounds. "
        "NGT brings internal team members together around a table for silent ideation, round-robin recording, and secret ballot ranking."
    )
    marking_points = [
        "Contrasts remote, anonymous expert questionnaire rounds (Delphi) with in-person silent ideation and secret voting (NGT).",
        "Recognizes appropriate contextual deployments for each technique.",
    ]
    diag = build_delphi_process_sequence_svg(seed, 3)

    return make_creative_question(
        subskill_id="48_comparative_matrix_delphi_vs_nominal_group",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_delphi_and_nominal_group_operating_environments",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Analyzing",
    )


def build_49_implementing_creative_ideas_feasibility_viability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Before investing millions of rands into a newly brainstormed commercial concept, what two critical criteria "
        "must management thoroughly assess to ensure realistic execution?"
    )
    options = [
        "Feasibility (can it practically and technically be produced?) and Viability (can it generate sustainable profit exceeding its cost?).",
        "Popularity on social media and the astrological sign of the founding entrepreneur.",
        "Whether the idea can be executed without paying employees any wages.",
        "Whether the local municipality is willing to take ownership of all business debts.",
    ]
    correct_idx = 0
    explanation = (
        "A creative idea must be tested for feasibility (technical possibility, resource availability, operational capacity) "
        "and viability (financial profitability, market demand, commercial sustainability) before capital commitment."
    )
    marking_points = [
        "Defines feasibility (technical/operational practicality) and viability (financial profitability/commercial sustainability).",
        "Understands that creative ideas must be vetted against commercial realities before implementation.",
    ]
    diag = build_force_field_analysis_svg(seed, "FEASIBILITY")

    return make_creative_question(
        subskill_id="49_implementing_creative_ideas_feasibility_viability",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_feasibility_with_viability",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Evaluating",
    )


def build_50_creative_problem_solving_master_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_innovation_enterprise(rng)

    prompt = (
        f"The management of {ent['name']} confronts an urgent challenge: {ent['challenge']}. "
        "Which structured, integrated creative problem-solving approach should they follow to formulate and execute an enduring solution?"
    )
    options = [
        "Systematically cycle through identifying the root problem, applying Force Field Analysis and SCAMPER to generate options, executing an Action Plan, and continuously monitoring outcomes.",
        "Immediately terminate all staff and abandon operations without investigating causes.",
        "Rely exclusively on routine thinking and hope that market conditions magically improve without intervention.",
        "Sue the local municipality for causing equipment wear and tear.",
    ]
    correct_idx = 0
    explanation = (
        "Sustainable problem-solving requires combining the 7-step problem-solving cycle with structured creative techniques "
        "(Force Field Analysis for viability, SCAMPER for lateral ideation), backed by disciplined action planning, monitoring, and evaluation."
    )
    marking_points = [
        "Synthesizes the complete creative problem-solving framework into an operational business scenario.",
        "Integrates problem-solving cycle stages with specialized creative techniques and action plan execution.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 4)

    return make_creative_question(
        subskill_id="50_creative_problem_solving_master_case",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="resorting_to_unstructured_improvisation_in_crisis",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Evaluating",
    )


# ---------------------------------------------------------------------------
# Registry Map 26 to 50
# ---------------------------------------------------------------------------
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_delphi_technique_definition_and_expert_panel": build_26_delphi_technique_definition_and_expert_panel,
    "27_delphi_technique_iterative_questionnaire_rounds": build_27_delphi_technique_iterative_questionnaire_rounds,
    "28_delphi_technique_facilitator_role_and_anonymity": build_28_delphi_technique_facilitator_role_and_anonymity,
    "29_delphi_technique_advantages_and_time_limitations": build_29_delphi_technique_advantages_and_time_limitations,
    "30_nominal_group_technique_definition_silent_generation": build_30_nominal_group_technique_definition_silent_generation,
    "31_nominal_group_technique_round_robin_and_clarification": build_31_nominal_group_technique_round_robin_and_clarification,
    "32_nominal_group_technique_anonymous_voting_ranking": build_32_nominal_group_technique_anonymous_voting_ranking,
    "33_nominal_group_technique_preventing_dominant_personalities": build_33_nominal_group_technique_preventing_dominant_personalities,
    "34_mind_mapping_definition_central_theme_concept": build_34_mind_mapping_definition_central_theme_concept,
    "35_mind_mapping_hierarchical_branches_and_keywords": build_35_mind_mapping_hierarchical_branches_and_keywords,
    "36_mind_mapping_applications_in_business_planning": build_36_mind_mapping_applications_in_business_planning,
    "37_brainstorming_definition_rules_and_facilitation": build_37_brainstorming_definition_rules_and_facilitation,
    "38_brainstorming_suspending_judgment_and_volume": build_38_brainstorming_suspending_judgment_and_volume,
    "39_brainstorming_clustering_and_solution_rating": build_39_brainstorming_clustering_and_solution_rating,
    "40_forced_combinations_definition_unrelated_connections": build_40_forced_combinations_definition_unrelated_connections,
    "41_forced_combinations_technique_application_steps": build_41_forced_combinations_technique_application_steps,
    "42_scamper_technique_overview_and_lateral_thinking": build_42_scamper_technique_overview_and_lateral_thinking,
    "43_scamper_substitute_and_combine_strategies": build_43_scamper_substitute_and_combine_strategies,
    "44_scamper_adapt_and_modify_strategies": build_44_scamper_adapt_and_modify_strategies,
    "45_scamper_put_to_other_uses_purpose": build_45_scamper_put_to_other_uses_purpose,
    "46_scamper_eliminate_and_reverse_rearrange": build_46_scamper_eliminate_and_reverse_rearrange,
    "47_technique_selection_matching_business_scenarios": build_47_technique_selection_matching_business_scenarios,
    "48_comparative_matrix_delphi_vs_nominal_group": build_48_comparative_matrix_delphi_vs_nominal_group,
    "49_implementing_creative_ideas_feasibility_viability": build_49_implementing_creative_ideas_feasibility_viability,
    "50_creative_problem_solving_master_case": build_50_creative_problem_solving_master_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

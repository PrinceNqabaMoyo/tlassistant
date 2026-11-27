"""Grade 12 Business Studies Term 1 Topic 6: Creative thinking & problem solving.
Archetypes 01–25: Creative Thinking Concepts, Delphi Technique, Force Field Analysis, Brainstorming & NGT.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict

from .creative_thinking_problem_solving_common import (
    ENTERPRISE_INNOVATION_BANK,
    build_creative_problem_solving_funnel_svg,
    build_delphi_technique_seven_steps_flow_svg,
    build_force_field_analysis_balance_svg,
    make_6pillar_question,
)


def gen_01_meaning_of_creative_thinking(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"At {ent['company']} in {ent['city']}, chief innovation officer {ent['director']} leads a strategic review.\n\n"
        f"Which statement best outlines the meaning of creative thinking in modern enterprise management?"
    )

    correct = (
        "The cognitive ability to think original, novel, and divergent thoughts, look at business challenges from fresh angles, "
        "and generate innovative, practical solutions that depart from traditional routines."
    )
    distractors = [
        "The routine repetition of standard operational accounting ledger entries according to historical tax templates.",
        "The strict adherence to authoritarian managerial decrees without allowing employee feedback or variation.",
        "The compulsory compliance with statutory minimum overtime rates under the Basic Conditions of Employment Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Creative thinking is the generation of novel, valuable ideas through divergent thinking, allowing businesses to adapt, "
        "innovate products, solve operational bottlenecks, and maintain competitive advantage."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Meaning of Creative Thinking",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="01_meaning_of_creative_thinking",
        misconception_tag="confusing_creative_thinking_with_routine_habitual_tasks",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_02_creative_vs_routine_thinking(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} is training junior managers to differentiate between creative thinking and routine thinking.\n\n"
        f"Which table correctly contrasts creative thinking with routine thinking in commercial strategy?"
    )

    correct = (
        "Creative Thinking: Divergent, seeks novel approaches, challenges assumptions, comfortable with ambiguity; "
        "Routine Thinking: Convergent, follows established procedures, relies on past precedent, emphasizes predictability and conformity."
    )
    distractors = [
        "Creative Thinking: Strictly prohibited by corporate governance codes; Routine Thinking: Mandatory for all commercial enterprises.",
        "Creative Thinking: Focuses solely on filing annual tax returns; Routine Thinking: Involves inventing breakthrough aerospace patents.",
        "Creative Thinking: Generates zero commercial value; Routine Thinking: Doubles shareholder dividend payouts annually.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Routine thinking operates within established rules and precedents to maintain daily order. Creative thinking transcends routine, "
        "challenging established norms to discover innovative opportunities and unexpected solutions."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Creative Thinking vs Routine Thinking",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="02_creative_vs_routine_thinking",
        misconception_tag="treating_routine_and_creative_thinking_as_identical",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_03_conventional_vs_non_conventional_solutions(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} faces declining market margins due to {ent['dilemma']}.\n\n"
        f"Which response contrasts a conventional solution with an innovative, non-conventional solution to this dilemma?"
    )

    correct = (
        "Conventional Solution: Applying standard historical cost-cutting and retrenching workers; "
        "Non-Conventional Solution: Repurposing waste by-products into high-margin secondary product lines and forming shared-value cross-sector partnerships."
    )
    distractors = [
        "Conventional Solution: Filing for complete corporate liquidation; Non-Conventional Solution: Ceasing all communication with suppliers.",
        "Conventional Solution: Paying statutory corporate taxes to SARS; Non-Conventional Solution: Embezzling company retirement pensions.",
        "Conventional Solution: Violating the Consumer Protection Act; Non-Conventional Solution: Ignoring basic accounting bookkeeping.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Conventional solutions rely on familiar, traditional remedies (cost-cutting, discounting). Non-conventional solutions use creative, "
        "lateral thinking to transform problems into unexpected opportunities (e.g. circular economy upcycling, platform models)."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Conventional vs Non-Conventional Solutions",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="03_conventional_vs_non_conventional_solutions",
        misconception_tag="failing_to_distinguish_routine_fixes_from_non_conventional_innovations",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_04_business_benefits_of_creative_thinking(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"The managing director of {ent['company']} explains to the board why R&D and creative thinking budgets must be protected.\n\n"
        f"Which statement best evaluates the strategic benefits and competitive advantage of creative thinking for a business?"
    )

    correct = (
        "Differentiates the brand in crowded markets, enables rapid adaptation to complex environmental crises, unlocks new revenue streams, "
        "and enhances employee engagement and retention by fostering purposeful work."
    )
    distractors = [
        "Guarantees that the company will be legally exempt from paying corporate income tax under South African tax law.",
        "Allows the company to seize competitor patents without providing licensing consideration.",
        "Eliminates the requirement for holding disciplinary hearings under the Labour Relations Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Creative thinking drives commercial success by fostering unique product differentiation, agility during disruptions, "
        "cost efficiencies through novel process design, and higher employee morale."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="4", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Strategic Benefits of Creative Thinking",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="04_business_benefits_of_creative_thinking",
        misconception_tag="viewing_creative_thinking_as_a_commercial_luxury_without_roi",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_05_strategies_to_stimulate_workplace_creativity(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"Management at {ent['company']} notices that employees hesitate to propose innovative ideas during team meetings.\n\n"
        f"Which organizational strategy will most effectively stimulate creative thinking in the workplace?"
    )

    correct = (
        "Encourage alternative and unconventional ideas without premature criticism, establish cross-functional innovation hubs, "
        "provide time for open exploration, and actively train staff in creative problem-solving techniques."
    )
    distractors = [
        "Issue written disciplinary reprimands to any employee whose experimental prototype fails initial testing.",
        "Implement strict surveillance cameras in all office areas to ensure employees only perform repetitive routine tasks.",
        "Enforce an autocratic management style where only the chief executive officer is allowed to propose ideas.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Workplace creativity flourishes when leadership suspends premature judgment, encourages diverse perspectives, provides resources "
        "for experimentation, and trains teams in structured ideation methods."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="1", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Strategies to Stimulate Workplace Creativity",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="05_strategies_to_stimulate_workplace_creativity",
        misconception_tag="suppressing_unconventional_ideas_through_early_criticism",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_06_reward_systems_for_creative_ideas(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} wants to formalize an employee incentive mechanism to encourage grassroots innovations.\n\n"
        f"Which reward and recognition system best motivates sustainable employee creativity?"
    )

    correct = (
        "Combining financial bonuses (e.g. sharing a percentage of operational cost savings achieved) with non-monetary recognition "
        "(e.g. innovation awards, career mentorship, project leadership, and public company-wide celebration)."
    )
    distractors = [
        "Threatening employees with immediate wage deductions if they do not register at least three patents every month.",
        "Paying cash rewards exclusively to senior executive board members while keeping junior employee contributions anonymous.",
        "Granting employees unpaid overtime hours as their sole reward for innovative product designs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Effective innovation reward systems integrate both extrinsic rewards (financial bonuses, gain-sharing) and intrinsic motivators "
        "(public recognition, professional autonomy, career advancement, and leadership opportunities)."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="4", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Reward Systems for Creative Ideas",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="06_reward_systems_for_creative_ideas",
        misconception_tag="relying_solely_on_punitive_quotas_rather_than_intrinsic_recognition",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_07_tolerating_failure_and_psychological_safety(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"A prototype developed by an engineering team at {ent['company']} fails its initial laboratory stress test.\n\n"
        f"How should an innovation-driven organization treat failure during the creative problem-solving process?"
    )

    correct = (
        "Treat failure as an essential learning milestone, conduct blameless post-mortem reviews to analyze root causes, "
        "and foster psychological safety so employees feel empowered to take calculated creative risks."
    )
    distractors = [
        "Institute formal disciplinary charges of misconduct against the design team under the Labour Relations Act.",
        "Deduct the total cost of prototype materials directly from the engineers' personal monthly salaries.",
        "Ban the engineers from entering company premises and blacklist them from the aviation industry.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Psychological safety and tolerance of failure are fundamental to creativity. If failure is punished harshly, employees avoid taking risks, "
        "stifling breakthrough innovation. Learning from failed prototypes refines successful end-products."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Tolerating Failure & Psychological Safety",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="07_tolerating_failure_and_psychological_safety",
        misconception_tag="penalizing_calculated_risk_and_stifling_innovation",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_08_diverse_teams_and_collective_synergy(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} forms a problem-solving taskforce comprising chemical engineers, marketing specialists, "
        f"financial analysts, and community liaisons from diverse cultural backgrounds.\n\n"
        f"What is the strategic value of deploying diverse teams in creative problem solving?"
    )

    correct = (
        "Generates collective cognitive synergy, brings varied cultural and technical perspectives, reduces individual confirmation bias, "
        "and leads to more robust, holistic solutions that reflect broad stakeholder needs."
    )
    distractors = [
        "Guarantees that meetings will always be 100% harmonious with zero debate or disagreement.",
        "Eliminates the requirement for taking notes or maintaining meeting minutes.",
        "Allows the company to bypass Employment Equity Act compliance reporting.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Diverse teams combine different cognitive styles, experiences, and cultural paradigms. This diversity prevents groupthink, "
        "stimulates creative debate, and produces comprehensive solutions superior to homogeneous teams."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Diverse Teams & Collective Creative Synergy",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="08_diverse_teams_and_collective_synergy",
        misconception_tag="viewing_workplace_diversity_as_an_operational_hindrance",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_09_problem_solving_cycle_steps(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} is standardizing its corporate problem-solving procedure.\n\n"
        f"Which sequence correctly outlines the sequential stages of the problem-solving cycle?"
    )

    correct = (
        "1. Identify the problem -> 2. Define and analyze root causes -> 3. Formulate creative potential solutions -> "
        "4. Evaluate alternatives against criteria -> 5. Select and implement best solution -> 6. Monitor and evaluate outcomes."
    )
    distractors = [
        "1. Implement solutions immediately -> 2. Identify the problem -> 3. Blame employees -> 4. Formulate budget -> 5. Liquidate company.",
        "1. Allocate rewards -> 2. Evaluate criteria -> 3. Choose alternatives -> 4. Ignore feedback -> 5. Terminate contracts.",
        "1. Brainstorm -> 2. File lawsuit -> 3. Issue advertising -> 4. Hire consultants -> 5. Revise tax returns.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The standard problem-solving cycle follows a rigorous sequence: identifying the problem, defining its scope, generating creative solutions, "
        "evaluating alternatives, executing the chosen plan, and continuously monitoring outcomes."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Sequential Steps of the Problem-Solving Cycle",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="09_problem_solving_cycle_steps",
        misconception_tag="jumping_to_solutions_without_defining_root_causes",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_10_delphi_technique_meaning_and_concept(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} faces a highly complex strategic dilemma regarding {ent['dilemma']}.\n\n"
        f"What is the Delphi Technique, and in what business scenarios is it most appropriately deployed?"
    )

    correct = (
        "A structured, interactive forecasting technique relying on a panel of independent experts who answer questionnaires anonymously "
        "across multiple rounds, used for complex, high-stakes problems where live group meetings could be distorted by dominant personalities."
    )
    distractors = [
        "A rapid, loud face-to-face brainstorming exercise where junior and senior workers shout ideas spontaneously into a microphone in an open boardroom without written reflection.",
        "A compulsory statutory arbitration inquest conducted by a CCMA commissioner to settle unfair dismissal claims and enforce binding retrenchment severance packages.",
        "A statutory retail consumer credit audit enforced by the National Credit Regulator tribunal to verify affordability assessments and penalize reckless lending practices.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Developed by the RAND Corporation, the Delphi technique gathers expert consensus on complex forecasting problems without face-to-face contact. "
        "Anonymity prevents peer pressure, status bias, and groupthink."
    )

    svg = build_delphi_technique_seven_steps_flow_svg(active_step=1, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delphi Technique: Meaning & Conceptual Rationale",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="10_delphi_technique_meaning_and_concept",
        misconception_tag="confusing_delphi_technique_with_in_person_focus_groups",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_11_delphi_technique_expert_panel_selection(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"In preparing a Delphi study at {ent['company']}, {ent['director']} oversees panel selection.\n\n"
        f"What criteria must guide the selection of panellists for a valid Delphi study?"
    )

    correct = (
        "Panellists must possess deep, proven domain expertise relevant to the problem, represent diverse technical/industry backgrounds, "
        "and commit to completing iterative questionnaire rounds while remaining anonymous to one another."
    )
    distractors = [
        "Panellists must all be direct family relatives of the company's chief executive officer.",
        "Panellists must be chosen randomly from junior administrative clerical staff with zero knowledge of the industry.",
        "Panellists must all belong to the same political party and hold identical religious beliefs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The integrity of a Delphi study hinges on expert competence and diversity. Panellists are selected based on subject-matter mastery, "
        "credibility, objectivity, and willingness to participate across iterative rounds."
    )

    svg = build_delphi_technique_seven_steps_flow_svg(active_step=2, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delphi Technique: Expert Panel Selection",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="11_delphi_technique_expert_panel_selection",
        misconception_tag="selecting_homogeneous_or_non_expert_panels_in_delphi",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_12_delphi_technique_anonymous_questionnaires(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"During the Delphi study, panellists never meet face-to-face and submit all answers via anonymous online questionnaires.\n\n"
        f"Why is strict anonymity among panellists a non-negotiable rule in the Delphi technique?"
    )

    correct = (
        "It eliminates dominant personality bias, ego defense, status intimidation (e.g. junior experts deferring to senior professors), "
        "and bandwagon effects, allowing ideas to be evaluated purely on their intellectual merit."
    )
    distractors = [
        "It prevents panellists from claiming their statutory travel and hotel allowances.",
        "It allows the company to conceal the identity of foreign criminal fugitives on the panel.",
        "It enables the facilitator to replace all expert answers with their own personal opinions without detection.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Anonymity is the core strength of Delphi. It insulates participants from social pressure, prevents senior experts from bullying juniors, "
        "and allows participants to change their minds gracefully without losing face."
    )

    svg = build_delphi_technique_seven_steps_flow_svg(active_step=3, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delphi Technique: The Role of Anonymity",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="12_delphi_technique_anonymous_questionnaires",
        misconception_tag="underestimating_the_psychological_power_of_anonymity_in_consensus",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_13_delphi_technique_iterative_feedback_rounds(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"After Round 1 of questionnaires is completed, the central facilitator at {ent['company']} prepares Round 2.\n\n"
        f"What occurs during the feedback loop between rounds in a Delphi study?"
    )

    correct = (
        "The facilitator collates, summarizes, and anonymizes all responses and statistical distributions, sending them back to panellists "
        "so experts can re-evaluate their positions in light of the arguments and data presented by their peers."
    )
    distractors = [
        "The facilitator fires any panellist whose answer disagreed with the chief executive's personal opinion.",
        "The facilitator publishes the full names, phone numbers, and salaries of all panellists on social media.",
        "The facilitator discards all expert answers and substitutes standard Wikipedia definitions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "In Delphi, the facilitator provides controlled feedback after each round: presenting statistical summaries and counter-arguments. "
        "Experts reconsider their initial opinions based on this collective reasoning, steadily moving toward consensus."
    )

    svg = build_delphi_technique_seven_steps_flow_svg(active_step=5, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delphi Technique: Iterative Feedback Loop",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="13_delphi_technique_iterative_feedback_rounds",
        misconception_tag="omitting_the_facilitator_controlled_feedback_mechanism",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_14_delphi_technique_consensus_convergence(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"By Round 3 of the Delphi study at {ent['company']}, statistical variance among expert forecasts drops by 80%.\n\n"
        f"How does the Delphi technique reach final consensus, and what final deliverable is produced?"
    )

    correct = (
        "Consensus is reached when panellists' responses converge within an acceptable statistical tolerance; the facilitator compiles "
        "a comprehensive final report outlining areas of consensus, remaining minority viewpoints, and strategic recommendations."
    )
    distractors = [
        "Consensus is declared only when panellists engage in physical arm-wrestling matches at corporate headquarters.",
        "The study is discarded because total 100.0% unanimous agreement was not achieved on every minor detail.",
        "The facilitator liquidates the company and files for bankruptcy protection under the Insolvency Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Delphi concludes when opinions stabilize into consensus (often measured statistically via interquartile ranges). "
        "The final synthesis documents consensus insights while preserving valuable dissenting perspectives for strategic risk management."
    )

    svg = build_delphi_technique_seven_steps_flow_svg(active_step=6, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delphi Technique: Consensus Convergence & Final Synthesis",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="14_delphi_technique_consensus_convergence",
        misconception_tag="believing_delphi_requires_100_percent_forced_unanimity",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_15_delphi_technique_advantages_evaluation(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"The strategy director at {ent['company']} evaluates whether to use Delphi versus a conventional board retreat.\n\n"
        f"Which statement best evaluates the primary advantages of utilizing the Delphi Technique for complex strategic planning?"
    )

    correct = (
        "Eliminates groupthink and personality clashes, allows geographically dispersed global experts to collaborate without travel costs, "
        "and yields thoughtful, objective consensus grounded in anonymous data."
    )
    distractors = [
        "Guarantees that solutions will be finalized within 15 minutes of initiating the study.",
        "Allows corporate directors to avoid paying commercial advisory fees to panellists.",
        "Permits the enterprise to overturn decisions made by the South African Labour Court.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Key advantages of Delphi: high objectivity, freedom from peer intimidation/groupthink, remote participation across time zones, "
        "and structured reflection that yields high-quality strategic foresight."
    )

    svg = build_delphi_technique_seven_steps_flow_svg(active_step=7, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delphi Technique: Strategic Advantages",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="15_delphi_technique_advantages_evaluation",
        misconception_tag="overlooking_delphi_advantages_over_in_person_meetings",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_16_delphi_technique_disadvantages_evaluation(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"The operations manager at {ent['company']} notes constraints regarding their upcoming Delphi study.\n\n"
        f"Which statement accurately evaluates notable disadvantages or limitations of the Delphi Technique?"
    )

    correct = (
        "It is time-consuming and can take weeks or months to complete multiple rounds, panellist dropout/attrition can compromise validity, "
        "and it lacks the dynamic spontaneous debate found in live workshops."
    )
    distractors = [
        "It is strictly illegal under the South African Consumer Protection Act.",
        "It forces companies to double employee wages across all operating factory lines.",
        "It requires panellists to surrender 50% of their private personal wealth to the state.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Disadvantages of Delphi: protracted turnaround time across questionnaire cycles, administrative expense, high risk of panellist fatigue/dropout, "
        "and lack of verbal cross-pollination."
    )

    svg = build_delphi_technique_seven_steps_flow_svg(active_step=5, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Delphi Technique: Disadvantages & Operational Limitations",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="16_delphi_technique_disadvantages_evaluation",
        misconception_tag="ignoring_time_delays_and_panellist_attrition_in_delphi",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_17_force_field_analysis_lewin_theory(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} is planning a major structural transformation to address {ent['dilemma']}.\n\n"
        f"What is Kurt Lewin's Force Field Analysis theory, and how does it explain organizational change?"
    )

    correct = (
        "It models any organizational situation as a dynamic equilibrium maintained by two opposing sets of forces: "
        "Driving Forces (which push for change) and Restraining Forces (which resist change); change occurs when the balance shifts."
    )
    distractors = [
        "It measures gravitational and electromagnetic forces generated by factory electrical machinery to forecast industrial electricity consumption.",
        "It evaluates physical perimeter security defenses and armed-response protocols protecting company bank vaults against external theft.",
        "It calculates statutory Value-Added Tax liabilities and customs import duties on luxury motor vehicles purchased for executive directors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Kurt Lewin's Force Field Analysis conceptualizes organizational stability as a balance between Driving Forces (pushing towards change) "
        "and Restraining Forces (holding back change). To implement change, leaders must strengthen drivers and reduce resistors."
    )

    svg = build_force_field_analysis_balance_svg(active_force=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Kurt Lewin's Force Field Analysis Theory",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="17_force_field_analysis_lewin_theory",
        misconception_tag="confusing_social_force_field_theory_with_physical_electromagnetism",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_18_force_field_identifying_driving_forces(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} is proposing to automate its factory assembly lines.\n\n"
        f"In a Force Field Analysis, which factor represents a 'Driving Force' supporting the proposed automation change?"
    )

    correct = (
        "Rising manufacturing defect rates under manual assembly and customer demands for faster 24-hour product delivery cycles."
    )
    distractors = [
        "Employee anxiety regarding potential job losses and fear of learning complex robotics software.",
        "The high upfront capital cost of purchasing industrial robotic machinery from overseas.",
        "Trade union opposition and threats of industrial strike action against automation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Driving forces are internal or external factors that push the organization towards the proposed change: customer demands, "
        "cost-reduction pressures, technological opportunities, and executive strategy."
    )

    svg = build_force_field_analysis_balance_svg(active_force="driving", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Force Field Analysis: Identifying Driving Forces",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="18_force_field_identifying_driving_forces",
        misconception_tag="confusing_driving_forces_with_restraining_forces",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_19_force_field_identifying_restraining_forces(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"In analyzing the proposed automation at {ent['company']}, management assesses resistance.\n\n"
        f"Which factor represents a 'Restraining Force' hindering the proposed change?"
    )

    correct = (
        "Worker fear of technological obsolescence, trade union resistance, and the steep initial capital expenditure required for software licenses."
    )
    distractors = [
        "Executive desire to improve product quality and reduce factory defect waste by 50%.",
        "Competitor automation breakthroughs forcing {ent['company']} to accelerate production speed.",
        "New statutory incentives granting tax allowances for local 4IR industrial investments.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Restraining forces are factors that impede or resist change: employee fear of the unknown, habit, existing power structures, "
        "financial capital constraints, and union opposition."
    )

    svg = build_force_field_analysis_balance_svg(active_force="restraining", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Force Field Analysis: Identifying Restraining Forces",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="19_force_field_identifying_restraining_forces",
        misconception_tag="misclassifying_restraining_factors_as_pro_change_drivers",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_20_force_field_scoring_and_weighting(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)
    d_score = rng.randint(11, 14)
    r_score = rng.randint(8, 10)

    prompt = (
        f"{ent['company']} completes a weighted Force Field Analysis for launching a new digital platform.\n"
        f"• Total Driving Forces Score: {d_score} points (out of 15)\n"
        f"• Total Restraining Forces Score: {r_score} points (out of 15)\n\n"
        f"How should management interpret this quantitative force differential, and what is the strategic implication?"
    )

    correct = (
        f"The driving forces ({d_score}) outweigh the restraining forces ({r_score}), indicating that the change is viable; "
        "however, management must still actively work to reduce the restraining forces to prevent passive resistance and execution failure."
    )
    distractors = [
        "The project must be cancelled immediately because any positive restraining force score proves that employee resistance cannot be overcome.",
        "The change will implement itself automatically with zero managerial communication, training workshops, or leadership intervention required.",
        "Management should institute immediate disciplinary and civil legal action against every employee who raised concerns in the restraining force column.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Quantifying forces on a 1–5 scale allows leadership to gauge the viability of change. When driving forces exceed restraining forces, "
        "the environment favors change, but leaders must still mitigate restraining obstacles to ensure smooth adoption."
    )

    svg = build_force_field_analysis_balance_svg(active_force=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Force Field Analysis: Scoring & Force Differentials",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="20_force_field_scoring_and_weighting",
        misconception_tag="assuming_positive_net_force_eliminates_the_need_to_manage_resistors",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_21_force_field_strengthening_driving_forces(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"Management at {ent['company']} seeks to accelerate organizational adoption of a new ERP software system.\n\n"
        f"Which managerial action will effectively strengthen the 'Driving Forces' in a Force Field Analysis?"
    )

    correct = (
        "Communicate the strategic benefits clearly to all tiers, demonstrate quick productivity wins, "
        "secure vocal executive champion sponsorship, and align staff performance bonuses with system adoption."
    )
    distractors = [
        "Threaten to dismiss any employee who expresses anxiety regarding the new computer keyboards.",
        "Increase employee working hours to 70 hours per week under the Basic Conditions of Employment Act.",
        "Hide the software user manuals in locked administrative safes to prevent unauthorized reading.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Strengthening driving forces involves amplifying the positive momentum for change: clear visionary communication, "
        "visible leadership endorsement, performance incentives, and showcasing early tangible benefits."
    )

    svg = build_force_field_analysis_balance_svg(active_force="driving", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Force Field Analysis: Strengthening Driving Forces",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="21_force_field_strengthening_driving_forces",
        misconception_tag="relying_on_intimidation_rather_than_visionary_communication",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_22_force_field_neutralizing_restraining_forces(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"Lewin emphasized that reducing restraining forces is often far more effective than merely adding more driving pressure.\n\n"
        f"Which strategy effectively neutralizes or converts 'Restraining Forces' (employee resistance) into supporters of change at {ent['company']}?"
    )

    correct = (
        "Provide comprehensive retraining, involve employees in system customization via consultative workshops, "
        "offer job security guarantees, and actively address ergonomic and operational concerns."
    )
    distractors = [
        "Ignore employee concerns and force immediate compliance through punitive disciplinary hearings.",
        "Double the price of company consumer products to generate funds for executive bonuses.",
        "Close company operations and liquidate all physical inventory immediately.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Pushing harder on driving forces often triggers equal and opposite resistance. Neutralizing restraining forces via training, "
        "inclusive consultation, empathy, and addressing fears permanently unlocks change momentum."
    )

    svg = build_force_field_analysis_balance_svg(active_force="restraining", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Force Field Analysis: Neutralizing Restraining Forces",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="22_force_field_neutralizing_restraining_forces",
        misconception_tag="attempting_to_overpower_resistance_with_brute_managerial_force",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_23_brainstorming_technique_rules_and_practice(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} conducts a creative brainstorming workshop to generate ideas for new eco-friendly product packaging.\n\n"
        f"What are the foundational rules of an effective brainstorming session established by Alex Osborn?"
    )

    correct = (
        "Suspend criticism (defer judgment), encourage wild and unconventional ideas, aim for high quantity of ideas, "
        "and build/piggyback on the ideas suggested by others."
    )
    distractors = [
        "Criticize every idea immediately to weed out unrealistic thoughts during the first five minutes.",
        "Permit only senior managers to speak while junior staff members remain completely silent.",
        "Select the very first idea proposed and conclude the meeting within two minutes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The core rules of brainstorming are: 1. Defer judgment (no criticism during ideation), 2. Go for wild ideas, "
        "3. Focus on quantity, and 4. Combine and improve on ideas (piggybacking)."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Brainstorming Rules & Creative Divergence",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="23_brainstorming_technique_rules_and_practice",
        misconception_tag="evaluating_and_criticizing_ideas_prematurely_during_brainstorming",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_24_nominal_group_technique_process(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} uses the Nominal Group Technique (NGT) to prioritize capital investment options.\n\n"
        f"Which sequence correctly identifies the procedural stages of the Nominal Group Technique?"
    )

    correct = (
        "1. Silent generation of ideas in writing -> 2. Round-robin recording on a visible chart -> "
        "3. Group clarification and discussion -> 4. Independent, anonymous voting and mathematical ranking."
    )
    distractors = [
        "1. Loud debate and verbal arguing -> 2. Public show of hands -> 3. Executive veto -> 4. Immediate dismissal of dissenters.",
        "1. Sending anonymous letters to competitors -> 2. Publishing confidential patents -> 3. Filing for liquidation.",
        "1. Appointing a single dictator -> 2. Eliminating employee suggestions -> 3. Doubling executive compensation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "NGT balances group participation: participants first write ideas silently (preventing peer pressure), share ideas in round-robin fashion, "
        "clarify each concept, and vote independently and anonymously to rank the best solutions mathematically."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Nominal Group Technique (NGT) Sequential Process",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="24_nominal_group_technique_process",
        misconception_tag="confusing_silent_ngt_generation_with_verbal_brainstorming",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_25_scamper_technique_framework(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)
    scamper_elements = [
        ("Substitute", "Replacing petroleum-based plastics with biodegradable cornstarch polymers."),
        ("Combine", "Merging mobile solar panels directly onto agricultural refrigerated truck roofs."),
        ("Adapt", "Applying medical cold-chain temperature monitoring sensors to fresh dairy logistics."),
        ("Modify/Magnify", "Enlarging the battery capacity and adding ruggedized shock-proof drone casings."),
        ("Put to other use", "Repurposing spent brewery grain mash into high-protein livestock animal feed."),
        ("Eliminate", "Removing all single-use plastic outer wrapping from retail beverage multipacks."),
        ("Reverse/Rearrange", "Reversing the retail store layout so customers enter directly into fresh organic produce."),
    ]
    letter, action_desc = rng.choice(scamper_elements)

    prompt = (
        f"In redesigning its product packaging, {ent['company']} applies the SCAMPER creative thinking framework.\n\n"
        f"Which operational action illustrates the '{letter}' prompt of the SCAMPER model?"
    )

    correct = f"'{letter}': {action_desc}"
    distractors = [
        f"'{letter}': Filing a complaint at the CCMA regarding employee overtime hours.",
        f"'{letter}': Raising prices by 50% without altering product design or packaging.",
        f"'{letter}': Liquidating the company's patent holdings to pay short-term bank debt.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "SCAMPER is an ideation acronym created by Bob Eberle: Substitute, Combine, Adapt, Modify/Magnify, Put to other use, Eliminate, "
        "and Reverse/Rearrange. Each prompt provides a creative lens to innovate existing products."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="SCAMPER Ideation Framework",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="25_scamper_technique_framework",
        misconception_tag="misattributing_scamper_letters_to_unrelated_actions",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


SUBSKILLS_01_25 = [
    ("01_meaning_of_creative_thinking", gen_01_meaning_of_creative_thinking),
    ("02_creative_vs_routine_thinking", gen_02_creative_vs_routine_thinking),
    ("03_conventional_vs_non_conventional_solutions", gen_03_conventional_vs_non_conventional_solutions),
    ("04_business_benefits_of_creative_thinking", gen_04_business_benefits_of_creative_thinking),
    ("05_strategies_to_stimulate_workplace_creativity", gen_05_strategies_to_stimulate_workplace_creativity),
    ("06_reward_systems_for_creative_ideas", gen_06_reward_systems_for_creative_ideas),
    ("07_tolerating_failure_and_psychological_safety", gen_07_tolerating_failure_and_psychological_safety),
    ("08_diverse_teams_and_collective_synergy", gen_08_diverse_teams_and_collective_synergy),
    ("09_problem_solving_cycle_steps", gen_09_problem_solving_cycle_steps),
    ("10_delphi_technique_meaning_and_concept", gen_10_delphi_technique_meaning_and_concept),
    ("11_delphi_technique_expert_panel_selection", gen_11_delphi_technique_expert_panel_selection),
    ("12_delphi_technique_anonymous_questionnaires", gen_12_delphi_technique_anonymous_questionnaires),
    ("13_delphi_technique_iterative_feedback_rounds", gen_13_delphi_technique_iterative_feedback_rounds),
    ("14_delphi_technique_consensus_convergence", gen_14_delphi_technique_consensus_convergence),
    ("15_delphi_technique_advantages_evaluation", gen_15_delphi_technique_advantages_evaluation),
    ("16_delphi_technique_disadvantages_evaluation", gen_16_delphi_technique_disadvantages_evaluation),
    ("17_force_field_analysis_lewin_theory", gen_17_force_field_analysis_lewin_theory),
    ("18_force_field_identifying_driving_forces", gen_18_force_field_identifying_driving_forces),
    ("19_force_field_identifying_restraining_forces", gen_19_force_field_identifying_restraining_forces),
    ("20_force_field_scoring_and_weighting", gen_20_force_field_scoring_and_weighting),
    ("21_force_field_strengthening_driving_forces", gen_21_force_field_strengthening_driving_forces),
    ("22_force_field_neutralizing_restraining_forces", gen_22_force_field_neutralizing_restraining_forces),
    ("23_brainstorming_technique_rules_and_practice", gen_23_brainstorming_technique_rules_and_practice),
    ("24_nominal_group_technique_process", gen_24_nominal_group_technique_process),
    ("25_scamper_technique_framework", gen_25_scamper_technique_framework),
]

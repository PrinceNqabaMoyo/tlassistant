"""Grade 12 Business Studies Term 1 Topic 6: Creative thinking & problem solving.
Archetypes 26 to 50: Advanced Problem Solving Techniques, Functional Interventions,
Comparative Evaluations, Implementation, and Master Synthesis.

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

from .creative_thinking_problem_solving_common import (
    ENTERPRISE_INNOVATION_BANK,
    build_creative_problem_solving_funnel_svg,
    build_delphi_technique_seven_steps_flow_svg,
    build_force_field_analysis_balance_svg,
    make_6pillar_question,
)


def gen_26_mind_mapping_and_visual_diagramming(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"During an executive strategic retreat at {ent['company']} in {ent['city']}, "
        f"{ent['director']} instructs the project team to use mind mapping to deconstruct: "
        f"'{ent['dilemma']}'.\n\n"
        f"Which statement best describes the operational technique and core cognitive benefit "
        f"of mind mapping in business problem-solving?"
    )

    correct = (
        "Placing the central problem statement in the middle of a blank surface, drawing radiating thematic branches "
        "with concise keywords, colors, and symbols to stimulate non-linear, whole-brain associations and uncover hidden connections."
    )
    distractors = [
        "Constructing a rigid, chronological accounting ledger where debits and credits are balanced before any creative ideas are recorded.",
        "Mailing anonymous multiple-choice questionnaires across three iterative rounds to external industry economists without internal staff input.",
        "Conducting an adversarial legal debate where opposing managers vote on predetermined punitive workplace discipline measures.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Mind mapping radiates outward from a central concept using visual branches, colors, and keywords. It stimulates both logical "
        "and imaginative cognitive faculties, allowing teams to visualize complex relationships and organize thoughts spontaneously."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Mind Mapping and Visual Diagramming",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="26_mind_mapping_and_visual_diagramming",
        misconception_tag="confusing_mind_mapping_with_linear_text_summaries",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_27_indigenous_knowledge_systems_in_problem_solving(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} is exploring commercial product innovations derived from South African heritage. "
        f"{ent['director']} proposes integrating Indigenous Knowledge Systems (IKS) into their R&D pipeline.\n\n"
        f"How can a South African enterprise ethically and effectively apply Indigenous Knowledge Systems to solve modern business challenges?"
    )

    correct = (
        "By engaging traditional community knowledge holders collaboratively, respecting customary conservation practices, "
        "and utilizing time-tested natural solutions (e.g., botanical extracts, communal consensus models) with fair benefit-sharing agreements."
    )
    distractors = [
        "By patenting ancestral heritage remedies internationally without attribution, consultation, or royalty payments to indigenous communities.",
        "By discarding all traditional agricultural and craft knowledge in favor of unverified automated artificial intelligence prompts.",
        "By restricting employment exclusively to overseas expatriate technicians who have no familiarity with local cultural contexts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Indigenous Knowledge Systems (IKS) encompass localized, historical wisdom, sustainable environmental stewardship, and "
        "communal problem-solving frameworks. Ethical commercialization requires respectful collaboration, legal compliance (e.g., NEMBA and Bioprospecting regulations), and equitable benefit-sharing."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="1", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Indigenous Knowledge Systems (IKS) in Problem Solving",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="27_indigenous_knowledge_systems_in_problem_solving",
        misconception_tag="believing_iks_is_obsolete_or_incapable_of_commercial_application",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_28_six_thinking_hats_perspective_switching(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    hats = [
        ("White Hat", "neutral, objective facts, verified figures, and information gaps without interpretation"),
        ("Red Hat", "gut feelings, emotional reactions, hunches, and intuition without any need for justification"),
        ("Black Hat", "critical judgment, identifying risks, potential pitfalls, and fatal legal or financial flaws"),
        ("Yellow Hat", "optimism, positive feasibility, identifying value, operational benefits, and potential windfalls"),
        ("Green Hat", "lateral creativity, generating unconventional ideas, out-of-the-box possibilities, and novel concepts"),
        ("Blue Hat", "orchestrating the thinking process, agenda management, session synthesis, and procedural governance"),
    ]
    target_hat, role_desc = rng.choice(hats)

    prompt = (
        f"During a high-stakes strategy session addressing '{ent['dilemma']}', the leadership of {ent['company']} "
        f"adopts Edward de Bono's Six Thinking Hats framework.\n\n"
        f"When {ent['director']} instructs the executive team to put on the '{target_hat}', what specific cognitive focus are participants required to adopt?"
    )

    correct = f"Focusing strictly on {role_desc}."
    wrong_hats = [h for h in hats if h[0] != target_hat]
    rng.shuffle(wrong_hats)
    distractors = [f"Focusing strictly on {w[1]}." for w in wrong_hats[:3]]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        f"In de Bono's Six Thinking Hats, the {target_hat} enforces parallel thinking dedicated to {role_desc}. "
        "This systematic separation prevents emotional bias from derailing rational critique and ensures comprehensive evaluation."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title=f"Six Thinking Hats: {target_hat}",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="28_six_thinking_hats_perspective_switching",
        misconception_tag="confusing_the_distinct_roles_and_colors_of_six_thinking_hats",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_29_empty_chair_and_role_reversal_technique(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"To resolve persistent customer complaints regarding service delivery, {ent['director']} at {ent['company']} "
        f"places an empty physical chair in the center of the executive boardroom.\n\n"
        f"What is the strategic purpose and application of the 'Empty Chair' technique in creative problem-solving?"
    )

    correct = (
        "To consciously symbolize an absent key stakeholder (e.g., an aggrieved customer or frontline worker), inviting managers "
        "to speak from that stakeholder's viewpoint to uncover latent pain points, empathy gaps, and organizational blind spots."
    )
    distractors = [
        "To reserve a symbolic seat for the external tax auditor to ensure accounting compliance before any creative discussion begins.",
        "To physically isolate underperforming staff members during disciplinary hearings before terminating their employment contracts.",
        "To hold space for a replacement director whenever management reaches an unresolvable voting deadlock on operational budgets.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The Empty Chair technique fosters empathy and perspective-taking. By visualizing an absent stakeholder (such as a frustrated consumer "
        "or frontline technician), decision-makers challenge their internal assumptions and identify real-world frictions that data alone may obscure."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="1", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Empty Chair Technique and Role Reversal",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="29_empty_chair_and_role_reversal_technique",
        misconception_tag="misinterpreting_empty_chair_as_punitive_or_bureaucratic_ritual",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_30_forced_combinations_and_random_input(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    pairs = [
        ("Solar Photovoltaic Glass", "Commercial Highway Sound Barriers", "self-powering municipal noise walls generating clean electricity for highway lighting"),
        ("Cold-Chain RFID Sensors", "Biodegradable Fruit Stickers", "real-time spoilage tracking that composts organically with consumer food waste"),
        ("Drone Seed Dispensers", "Indigenous Acacia Thorntrees", "rapid aerial reforestation combating desertification in degraded rural grazing lands"),
        ("Mobile Banking USSD Codes", "Spaza Micro-Credit Pools", "instant zero-data working capital micro-loans disbursed directly to township retail shopkeepers"),
    ]
    c1, c2, outcome = rng.choice(pairs)

    prompt = (
        f"Seeking breakthrough innovations, {ent['company']} conducts an ideation workshop using 'Forced Combinations / Random Input'.\n\n"
        f"The facilitator pairs '{c1}' with '{c2}'. Which innovation represents a valid application of this creative thinking technique?"
    )

    correct = f"Developing {outcome} by cross-pollinating features from both unrelated fields."
    distractors = [
        f"Discarding '{c1}' completely because industry standards dictate sticking strictly to '{c2}'.",
        f"Outsourcing the production of '{c1}' to a foreign vendor without attempting any product modification or synthesis.",
        f"Filing an urgent legal injunction prohibiting any domestic competitor from researching either '{c1}' or '{c2}'.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Forced Combinations (or Random Input) deliberately merges two disparate, seemingly incompatible products or ideas to trigger "
        "novel neural connections, resulting in unconventional, commercially viable hybrid products."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Forced Combinations and Random Input",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="30_forced_combinations_and_random_input",
        misconception_tag="viewing_forced_combinations_as_random_nonsense_rather_than_structured_ideation",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_31_design_thinking_empathize_and_define(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} is redesigning its core customer touchpoint to combat falling user retention. "
        f"{ent['director']} leads the team through the first two stages of Design Thinking: 'Empathize' and 'Define'.\n\n"
        f"What actions correctly characterize these foundational stages of the Design Thinking framework?"
    )

    correct = (
        "Conducting immersive user interviews, observing actual customer behaviors, uncovering unmet emotional needs, "
        "and synthesizing those observations into a clear, actionable, human-centered problem statement."
    )
    distractors = [
        "Building a multimillion-rand mass-production assembly line before interviewing any current or prospective end-users.",
        "Commissioning an aggressive media advertising blitz claiming the product is flawless while ignoring user feedback.",
        "Calculating the statutory corporate income tax liability payable to SARS for the upcoming fiscal assessment year.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Design Thinking begins with 'Empathize' (deeply understanding user experiences, pain points, and desires through observation and interviews) "
        "followed by 'Define' (synthesizing findings into an explicit, human-centered challenge statement, e.g., 'How might we...')."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="1", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Design Thinking: Empathize and Define",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="31_design_thinking_empathize_and_define",
        misconception_tag="jumping_directly_to_product_design_without_empathizing_with_end_users",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_32_design_thinking_ideate_prototype_test(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"Following the definition of the core user challenge at {ent['company']}, the innovation unit progresses to "
        f"the 'Ideate', 'Prototype', and 'Test' stages of Design Thinking.\n\n"
        f"Why is creating quick, low-fidelity prototypes (e.g., paper wireframes, 3D foam mockups) essential before full commercial rollout?"
    )

    correct = (
        "It enables rapid, inexpensive hands-on experimentation with real users, exposing design flaws early and allowing iterative "
        "refinement before committing substantial capital and manufacturing resources."
    )
    distractors = [
        "It satisfies formal statutory listing requirements on the Johannesburg Stock Exchange (JSE) Main Board.",
        "It legally binds surveyed customers into compulsory long-term purchase contracts regardless of product performance.",
        "It replaces the necessity for double-entry financial record-keeping during the operational trading period.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Low-fidelity prototyping embodies the 'fail fast, fail cheap' philosophy. It allows teams to test hypotheses in the real world, "
        "learn from tactile user interactions, and make necessary pivots before embarking on expensive industrial tooling or code architecture."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Design Thinking: Ideate, Prototype, and Test",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="32_design_thinking_ideate_prototype_test",
        misconception_tag="assuming_prototypes_must_be_expensive_and_fully_finished_production_units",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_33_overcoming_cognitive_bias_in_problem_solving(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    biases = [
        ("Confirmation Bias", "favoring information that confirms preexisting beliefs while disregarding contradictory market data", "appointing an independent devil's advocate to actively challenge leadership assumptions"),
        ("Anchoring Bias", "fixating disproportionately on the first piece of pricing or financial information received", "requiring multiple independent estimates and benchmarking data sources before setting baseline costs"),
        ("Sunk Cost Fallacy", "continuing to pour capital into a failing initiative simply because heavy funds have already been invested", "evaluating future project continuation strictly on prospective viability rather than past unrecoverable expenditure"),
        ("Groupthink", "suppressing dissenting opinions to preserve superficial group consensus and harmony", "mandating anonymous voting mechanisms such as the Delphi Technique or silent Nominal Group Technique"),
    ]
    bias_name, bias_def, countermeasure = rng.choice(biases)

    prompt = (
        f"During strategic evaluations at {ent['company']}, {ent['director']} warns the executive committee against '{bias_name}', "
        f"which manifests when managers fall into the trap of {bias_def}.\n\n"
        f"Which operational countermeasure best mitigates this cognitive bias during creative problem-solving?"
    )

    correct = f"By {countermeasure}."
    wrong_counters = [b[2] for b in biases if b[0] != bias_name]
    rng.shuffle(wrong_counters)
    distractors = [f"By {c}." for c in wrong_counters[:3]]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        f"{bias_name} severely undermines objective problem-solving. By {countermeasure}, businesses introduce structural checks "
        "and balances that neutralize unconscious cognitive distortion and promote rigorous, reality-grounded decision-making."
    )

    svg = build_force_field_analysis_balance_svg(active_force="restraining", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title=f"Overcoming Cognitive Bias: {bias_name}",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="33_overcoming_cognitive_bias_in_problem_solving",
        misconception_tag="failing_to_recognize_systematic_cognitive_distortions_in_executive_deliberations",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_34_overcoming_organizational_inertia_and_resistance(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} is attempting to transition its operational model to address: '{ent['dilemma']}'. "
        f"However, middle managers and floor supervisors are exhibiting acute organizational inertia and resistance to change.\n\n"
        f"Which managerial intervention is most effective in dismantling resistance and securing employee buy-in for creative solutions?"
    )

    correct = (
        "Communicating a compelling shared vision, involving affected staff directly in solution co-design, providing adequate retraining, "
        "and celebrating small, visible early wins to demonstrate personal and collective benefits."
    )
    distractors = [
        "Issuing punitive written warnings to all employees who express constructive queries or concerns regarding the new workflow.",
        "Concealing all operational changes from the workforce until the day of mandatory system cutover to prevent pre-launch debate.",
        "Outsourcing the entire operational workforce overnight to offshore labor agencies without consultation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Overcoming organizational resistance requires active change management. Involving employees in the ideation and transition process, "
        "addressing emotional anxieties through transparent communication, and offering upskilling transforms resistors into project champions."
    )

    svg = build_force_field_analysis_balance_svg(active_force="driving", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Overcoming Organizational Inertia and Resistance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="34_overcoming_organizational_inertia_and_resistance",
        misconception_tag="assuming_coercion_and_threats_lead_to_sustainable_organizational_change",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_35_creative_marketing_solutions_for_declining_sales(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"Facing severe customer churn and an 18% decline in quarterly revenues, {ent['company']} in {ent['city']} "
        f"needs a non-conventional marketing solution beyond standard price discounting.\n\n"
        f"Which approach exemplifies a high-impact, non-conventional creative marketing strategy?"
    )

    correct = (
        "Developing an interactive digital co-creation campaign where customers design customized product variants, paired with "
        "pop-up experiential sensory lounges and authentic micro-influencer storytelling that builds an emotional brand community."
    )
    distractors = [
        "Slashing product prices below variable cost to initiate an unsustainable price war that exhausts cash reserves.",
        "Duplicating an aging competitor's print newspaper classified advertisements verbatim without updating messaging.",
        "Completely terminating all promotional activities and social media presence to conserve operational liquidity.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Non-conventional marketing moves away from generic price cuts and passive advertising. Experiential retail, co-creation, and community-driven "
        "brand storytelling generate authentic emotional loyalty, revitalizing demand without degrading gross profit margins."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Creative Marketing Solutions for Declining Sales",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="35_creative_marketing_solutions_for_declining_sales",
        misconception_tag="equating_marketing_solutions_solely_with_destructive_price_discounting",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_36_creative_supply_chain_solutions_for_shortages(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"Global container freight bottlenecks and port congestion threaten critical raw material inputs at {ent['company']}.\n\n"
        f"How can {ent['director']} apply creative problem-solving to protect operations against supply chain paralysis?"
    )

    correct = (
        "Partnering with local South African agricultural or manufacturing SMMEs to develop localized substitute inputs, while adopting "
        "modular product architectures that allow dynamic component interchangeability based on real-time availability."
    )
    distractors = [
        "Halting all factory production lines indefinitely until international shipping schedules spontaneously return to historic norms.",
        "Refusing to accept raw material shipments from any domestic supplier based on an arbitrary bias against South African inputs.",
        "Signing single-source exclusive contracts with a single overseas supplier located in a politically unstable jurisdiction.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Creative supply chain problem-solving leverages nearshoring, supplier enterprise development, and modular product engineering. "
        "Developing local substitute suppliers reduces foreign currency exchange risk and insulates production from geopolitical logistics disruptions."
    )

    svg = build_force_field_analysis_balance_svg(active_force="driving", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Creative Supply Chain Solutions for Shortages",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="36_creative_supply_chain_solutions_for_shortages",
        misconception_tag="viewing_supply_chains_as_rigid_monoliths_incapable_of_local_adaptation",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_37_creative_hr_solutions_for_low_morale(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"An internal workplace survey at {ent['company']} reveals alarming rates of employee burnout, disengagement, and voluntary turnover.\n\n"
        f"Which innovative human resource initiative best reflects creative thinking to rejuvenate staff morale and organizational commitment?"
    )

    correct = (
        "Introducing an 'intrapreneurship sandbox' allowing employees 15% dedicated time to develop their own internal passion projects, "
        "complemented by cross-departmental job shadowing, peer-recognition micro-grants, and flexible wellness work arrangements."
    )
    distractors = [
        "Installing keystroke-logging surveillance software on all employee computers accompanied by mandatory weekend shifts without pay.",
        "Canceling all statutory annual leave entitlements and enforcing silence throughout the open-plan office during working hours.",
        "Eliminating all internal training, maternity benefits, and career progression pathways to minimize human resource overheads.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Creative HR interventions stimulate intrinsic motivation by restoring autonomy, mastery, and purpose. Initiatives like intrapreneurship time "
        "and peer-driven recognition transform the workplace culture from compliance-driven fatigue to empowered innovation."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Creative HR Solutions for Low Morale",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="37_creative_hr_solutions_for_low_morale",
        misconception_tag="believing_punitive_micromanagement_cures_employee_burnout",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_38_creative_environmental_solutions_for_waste(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} produces substantial industrial byproduct waste during processing, incurring escalating landfill disposal surcharges.\n\n"
        f"Which initiative demonstrates an advanced, creative circular economy solution to this operational challenge?"
    )

    correct = (
        "Establishing an industrial symbiosis partnership where the byproduct is re-engineered as an organic soil conditioner or raw input "
        "for neighboring brick-makers, turning a disposal cost center into a secondary revenue stream."
    )
    distractors = [
        "Covertly dumping unprocessed industrial effluent into municipal storm-water drains during midnight rainstorms.",
        "Purchasing adjacent agricultural land solely to bury toxic unsegregated waste barrels in violation of environmental legislation.",
        "Incinerating chemical byproducts in open-air burn pits without filtration or air emission licenses.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The circular economy and industrial symbiosis turn waste from one process into high-value raw material for another. "
        "This creative thinking eliminates landfill levies, satisfies the National Environmental Management Act (NEMA), and creates eco-friendly value."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Creative Environmental Solutions for Industrial Waste",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="38_creative_environmental_solutions_for_waste",
        misconception_tag="assuming_waste_disposal_must_inevitably_be_an_unproductive_cost_burden",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_39_creative_financial_solutions_for_cash_flow(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} faces an acute short-term cash flow crunch due to a 90-day trade debtor payment lag from major retail chain clients, "
        f"despite having a record order book.\n\n"
        f"Which innovative financing mechanism provides a creative working capital solution without incurring predatory unsecured commercial bank debt?"
    )

    correct = (
        "Securitizing verified receivables through dynamic fintech invoice discounting / factoring, coupled with negotiating supplier trade credit terms "
        "linked to early customer settlement discounts."
    )
    distractors = [
        "Defaulting completely on municipal property rates and employee PAYE tax remittances to fund working capital.",
        "Falsifying internal financial records to secure illicit high-interest loans from unregistered informal money lenders.",
        "Permanently shutting down the company's highest-margin product lines to reduce daily invoicing volume.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Creative working capital solutions unlock liquidity tied up in accounts receivable. Invoice factoring and reverse factoring allow enterprises "
        "to obtain immediate liquidity against approved invoices from blue-chip clients, preserving solvency during high-growth cycles."
    )

    svg = build_force_field_analysis_balance_svg(active_force="driving", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Creative Financial Solutions for Cash Flow",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="39_creative_financial_solutions_for_cash_flow",
        misconception_tag="confusing_liquidity_management_with_reckless_tax_evasion_or_unregulated_debt",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_40_comparative_evaluation_delphi_vs_ngt(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"The executive board of {ent['company']} is deciding whether to employ the Delphi Technique or the Nominal Group Technique (NGT) "
        f"to resolve a contentious strategic reorganization.\n\n"
        f"Which comparison accurately highlights the operational distinction between these two problem-solving techniques?"
    )

    correct = (
        "The Delphi Technique uses geographically dispersed, anonymous expert panels answering iterative questionnaires without meeting in person, "
        "whereas the Nominal Group Technique gathers stakeholders in the same room for silent idea generation, structured recording, and private democratic voting."
    )
    distractors = [
        "The Delphi Technique requires physical face-to-face confrontation between rivals, whereas NGT is strictly conducted via anonymous telegraph cables.",
        "The Delphi Technique is exclusively used to calculate statutory tax depreciation, whereas NGT is an informal social tea break.",
        "The Delphi Technique only permits junior apprentices to vote, whereas NGT allows only external auditors to present oral arguments.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Delphi guarantees anonymity and avoids group pressure by keeping experts separated across iterative questionnaire rounds. "
        "In contrast, NGT is an in-person structured group method where participants generate ideas silently, discuss them sequentially, and vote privately."
    )

    svg = build_delphi_technique_seven_steps_flow_svg(active_step=4, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Comparative Evaluation: Delphi Technique vs. NGT",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="40_comparative_evaluation_delphi_vs_ngt",
        misconception_tag="confusing_the_physical_presence_and_communication_modes_of_delphi_and_ngt",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_41_comparative_evaluation_brainstorming_vs_force_field(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['director']} at {ent['company']} explains to department heads the complementary roles of Brainstorming and Force Field Analysis.\n\n"
        f"How do the core cognitive objectives of Brainstorming differ from those of Force Field Analysis?"
    )

    correct = (
        "Brainstorming is an unconstrained, divergent technique aimed at generating a high volume of novel, wild ideas without early judgment, "
        "whereas Force Field Analysis is a convergent, analytical tool that weighs and scores opposing forces to evaluate the viability of a specific proposed change."
    )
    distractors = [
        "Brainstorming is an analytical mathematical audit of cash reserves, whereas Force Field Analysis is an informal creative poetry workshop.",
        "Brainstorming is strictly prohibited in corporate environments by King IV, whereas Force Field Analysis is compulsory under the Labour Relations Act.",
        "Brainstorming requires anonymous external questionnaires, whereas Force Field Analysis requires physical fist-fighting between managers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Brainstorming expands the solution space (divergent thinking) by deferring all criticism. Force Field Analysis narrows and evaluates (convergent thinking) "
        "by systematically scoring the driving forces for change against the restraining forces resisting it."
    )

    svg = build_force_field_analysis_balance_svg(active_force="both", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Comparative Evaluation: Brainstorming vs. Force Field Analysis",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="41_comparative_evaluation_brainstorming_vs_force_field",
        misconception_tag="treating_divergent_ideation_and_convergent_evaluation_as_identical_processes",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_42_selecting_appropriate_technique_from_scenarios(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    scenarios = [
        (
            "An enterprise needs to forecast long-term technological disruption in satellite communications over the next 15 years, involving leading global astrophysicists who are fiercely competitive and located on four different continents.",
            "Delphi Technique",
            "it preserves expert anonymity, eliminates dominant personality dominance, and gathers structured consensus without requiring physical international travel.",
            "Brainstorming in an open boardroom",
        ),
        (
            "A manufacturing plant is deciding whether to automate its packaging line, facing sharp trade union resistance, high capital investment costs, but significant efficiency gains.",
            "Force Field Analysis",
            "it systematically identifies, scores, and balances the driving forces for automation against the restraining forces of employee anxiety and cost.",
            "Empty Chair technique",
        ),
        (
            "A design studio has 60 minutes to generate over 100 wild packaging concept ideas for a newly formulated indigenous beverage brand.",
            "Brainstorming",
            "it maximizes unconstrained idea generation and piggybacking while suspending all immediate critique or feasibility screening.",
            "Delphi Technique",
        ),
        (
            "A departmental committee of eight colleagues suffers from one domineering manager who talks over junior colleagues, requiring a structured in-person vote on office relocation.",
            "Nominal Group Technique (NGT)",
            "it mandates silent individual idea generation, equal round-robin presentation, and confidential democratic voting, neutralizing interpersonal intimidation.",
            "Unmoderated open debate",
        ),
    ]
    scen_text, right_tech, right_reason, wrong_tech = rng.choice(scenarios)

    prompt = (
        f"Consider the following organizational dilemma at {ent['company']}:\n\n"
        f"\"{scen_text}\"\n\n"
        f"Which problem-solving technique should {ent['director']} select, and why?"
    )

    correct = f"{right_tech}, because {right_reason}"
    other_techs = [s for s in scenarios if s[1] != right_tech]
    rng.shuffle(other_techs)
    distractors = [f"{ot[1]}, because {ot[2]}" for ot in other_techs[:3]]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        f"The situational context dictates the technique. For this scenario, {right_tech} is the most effective choice because {right_reason}"
    )

    svg = build_delphi_technique_seven_steps_flow_svg(active_step=2, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Selecting the Appropriate Problem-Solving Technique",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="42_selecting_appropriate_technique_from_scenarios",
        misconception_tag="applying_a_single_rigid_technique_regardless_of_situational_constraints",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_43_facilitating_creative_workshops_for_diverse_staff(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} is convening a multi-disciplinary innovation workshop encompassing factory floor workers, "
        f"software developers, and senior executives.\n\n"
        f"Which facilitation guideline is vital to ensure psychological safety and active participation from all demographic cohorts?"
    )

    correct = (
        "Establishing explicit ground rules that suspend hierarchical seniority, prohibit personal ridicule of raw ideas, "
        "utilize inclusive visual communication, and ensure introverted participants have equal opportunity to contribute silently."
    )
    distractors = [
        "Permitting top executives to publicly criticize and dismiss any proposal from junior staff that does not align with historical policy.",
        "Grading employee contributions on a public scoreboard and threatening immediate salary reductions for ideas deemed impractical.",
        "Requiring all proposals to be drafted in complex legal terminology before they can be considered by the facilitator.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Effective facilitation dismantles power hierarchies. Creating psychological safety ensures diverse perspectives can emerge "
        "without fear of embarrassment or professional reprisal, which is essential for true lateral breakthrough thinking."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Facilitating Creative Workshops for Diverse Staff",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="43_facilitating_creative_workshops_for_diverse_staff",
        misconception_tag="allowing_corporate_hierarchies_to_silence_grassroots_workplace_creativity",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_44_evaluating_commercial_viability_of_creative_ideas(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"Following an intense ideation cycle at {ent['company']}, the team produced 150 novel concepts.\n\n"
        f"Which four critical criteria must {ent['director']} apply to evaluate whether a creative concept possesses authentic commercial viability?"
    )

    correct = (
        "Desirability (do customers genuinely want it?), Feasibility (can we technically engineer and deliver it?), "
        "Viability (does it generate a sustainable profit margin?), and Compliance (does it satisfy legal, ethical, and environmental standards?)."
    )
    distractors = [
        "Extravagance (is it as costly as possible?), Exclusivity (does it alienate 95% of consumers?), Novelty (is it weird?), and Speed (can it be discarded in a week?).",
        "Authoritarianism (did the CEO conceive it?), Secrecy (can we hide it from accountants?), Bureaucracy (does it generate 1,000 forms?), and Tradition (has it existed for 50 years?).",
        "Complexity (is it impossible for users to operate?), Volatility (does it break easily?), Opacity (are costs unknown?), and Risk (is failure guaranteed?).",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Commercial viability is grounded in the classic innovation intersection: Customer Desirability, Technical Feasibility, "
        "Financial Viability, and Legal/Ethical Governance. Ideas lacking any of these pillars fail to translate into sustainable market successes."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Evaluating Commercial Viability of Creative Ideas",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="44_evaluating_commercial_viability_of_creative_ideas",
        misconception_tag="assuming_creativity_alone_is_sufficient_without_evaluating_commercial_feasibility",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_45_prototyping_and_pilot_testing_solutions(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['company']} has developed a revolutionary eco-packaging solution for perishable produce. "
        f"Instead of immediately replacing all packaging nationwide, the company conducts a 60-day pilot test in three retail branches.\n\n"
        f"What is the strategic rationale for conducting a localized pilot test prior to full-scale enterprise rollout?"
    )

    correct = (
        "It provides real-world operational data on shelf-life, supply chain durability, and customer purchasing reactions at a small scale, "
        "allowing managers to identify and rectify unexpected defects before committing millions in capital expenditure."
    )
    distractors = [
        "It guarantees that competitors will replicate the design and secure patent ownership before the originator can file claims.",
        "It fulfills a mandatory statutory penalty imposed by the Competition Commission for introducing new retail products.",
        "It allows the enterprise to completely bypass municipal health inspection certificates and environmental bylaws.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Pilot testing (or controlled market rollout) limits downside risk. It tests assumptions against live customer behavior and supply chain stresses, "
        "providing crucial feedback to calibrate the offering before enterprise-wide launch."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Prototyping and Pilot Testing Solutions",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="45_prototyping_and_pilot_testing_solutions",
        misconception_tag="underestimating_the_risk_reduction_value_of_pilot_testing_before_full_rollout",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_46_measuring_roi_of_innovation_and_creative_programs(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"The board of directors at {ent['company']} allocates R5,000,000 annually to creative thinking workshops and incubator programs. "
        f"They require {ent['director']} to provide measurable metrics demonstrating the Return on Investment (ROI) of these creative initiatives.\n\n"
        f"Which set of Key Performance Indicators (KPIs) provides rigorous, quantitative evidence of an innovation program's business impact?"
    )

    correct = (
        "Percentage of total corporate revenue derived from products launched within the past 36 months, net operational cost savings achieved "
        "through employee-generated process innovations, number of registered intellectual property assets, and speed-to-market metrics."
    )
    distractors = [
        "Number of colorful sticky notes purchased by the stationery department and total cups of coffee consumed during retreats.",
        "Total hours spent by employees playing casual smartphone games during scheduled operational shifts.",
        "The volume of formal complaints lodged by customers regarding billing discrepancies on historical accounts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Innovation ROI must be quantified using balanced outcome metrics: revenue from new products/services, audited cost reductions "
        "stemming from internal process improvements, speed-to-market cycle times, and patent/design registrations."
    )

    svg = build_force_field_analysis_balance_svg(active_force="driving", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Measuring ROI of Innovation Programs",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="46_measuring_roi_of_innovation_and_creative_programs",
        misconception_tag="assuming_creative_programs_are_purely_intangible_and_cannot_be_financially_measured",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_47_intellectual_property_protection_for_creative_solutions(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    ip_types = [
        ("Patent", "a novel technological invention, mechanical mechanism, or unique industrial manufacturing chemical formula", "filing a 20-year patent with the Companies and Intellectual Property Commission (CIPC)"),
        ("Registered Design", "the unique aesthetic shape, ornamental contour, or visual pattern of a commercial product casing", "registering an aesthetic or functional design under the Designs Act with CIPC"),
        ("Trademark", "a distinctive brand name, company emblem, slogan, or logo that distinguishes the business from competitors", "registering a protected trademark under the Trade Marks Act with CIPC"),
        ("Trade Secret", "a proprietary commercial recipe, algorithmic formula, or customer pricing matrix kept confidential", "enforcing strict non-disclosure agreements (NDAs) and restricted digital access security protocols"),
    ]
    ip_name, ip_subject, ip_mech = rng.choice(ip_types)

    prompt = (
        f"Having developed {ip_subject} at {ent['company']}, the board seeks to safeguard this creative asset against unauthorized copying.\n\n"
        f"Which legal mechanism represents the appropriate South African intellectual property protection instrument for this asset?"
    )

    correct = f"By {ip_mech}."
    wrong_mechs = [m[2] for m in ip_types if m[0] != ip_name]
    rng.shuffle(wrong_mechs)
    distractors = [f"By {wm}." for wm in wrong_mechs[:3]]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        f"{ip_name} specifically protects {ip_subject} through {ip_mech}. "
        "Securing formal IP rights prevents competitors from free-riding on an enterprise's R&D investments and enhances company valuation."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title=f"Intellectual Property Protection: {ip_name}",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="47_intellectual_property_protection_for_creative_solutions",
        misconception_tag="confusing_the_distinct_legal_scopes_of_patents_trademarks_designs_and_trade_secrets",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_48_managing_ethical_implications_of_creative_solutions(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"A software engineering team at {ent['company']} discovers that modifying an algorithm can exploit behavioral consumer addiction "
        f"to boost daily app transactions by 35%, though it targets vulnerable low-income youth.\n\n"
        f"How should responsible corporate leadership respond in alignment with ethical creative problem-solving and King IV governance principles?"
    )

    correct = (
        "Rejecting the predatory feature, establishing ethical design review guardrails that prioritize customer financial wellbeing, "
        "and redirecting creative efforts toward value-adding solutions that do not exploit human psychological vulnerabilities."
    )
    distractors = [
        "Quietly deploying the predatory code and doubling the marketing budget targeted at vulnerable teenagers to maximize short-term revenue.",
        "Firing the software team for discovering the flaw and pretending the conversation never occurred in management meetings.",
        "Selling the predatory algorithm to an offshore gambling syndicate without disclosing corporate involvement.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Creative thinking must operate within ethical and social responsibility boundaries. King IV emphasizes ethical leadership and sustainable value creation; "
        "innovations that exploit vulnerability or inflict societal harm violate corporate citizenship and destroy long-term brand equity."
    )

    svg = build_force_field_analysis_balance_svg(active_force="restraining", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Managing Ethical Implications of Creative Solutions",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="48_managing_ethical_implications_of_creative_solutions",
        misconception_tag="believing_profit_maximization_justifies_unethical_or_predatory_creative_mechanisms",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_49_strategic_integration_of_creativity_into_business_dna(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"{ent['director']} at {ent['company']} aims to transition the enterprise from sporadic, isolated brainstorming sessions "
        f"to an enduring culture where creative problem-solving is embedded into the core organizational DNA.\n\n"
        f"Which strategic policy best institutionalizes continuous innovation across all levels of an enterprise?"
    )

    correct = (
        "Embedding innovation KPIs into executive performance appraisals, allocating permanent budget for pilot experimentation, "
        "establishing cross-functional problem-solving squads, and actively rewarding both breakthrough successes and well-executed learning experiments."
    )
    distractors = [
        "Designating creativity as an optional annual hobby day while keeping day-to-day operations under authoritarian command-and-control rules.",
        "Deducting financial penalties from the salaries of employees whose initial creative prototypes fail during customer pilot testing.",
        "Outsourcing all strategic thinking to overseas consultants while requiring local staff to follow immutable 20-year-old operational manuals.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Embedding creativity into corporate DNA requires systemic structural alignment: incentives, funding, organizational design, "
        "and cultural permission to experiment. When innovation is tied to executive performance and employees are rewarded for intelligent experimentation, creativity thrives continuously."
    )

    svg = build_creative_problem_solving_funnel_svg(active_phase="1", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Strategic Integration of Creativity into Business DNA",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="49_strategic_integration_of_creativity_into_business_dna",
        misconception_tag="treating_innovation_as_a_superficial_annual_marketing_slogan_rather_than_systemic_culture",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_50_master_creative_thinking_and_problem_solving_synthesis(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_INNOVATION_BANK)

    prompt = (
        f"Synthesizing the entire creative thinking and problem-solving methodology at {ent['company']}, "
        f"{ent['director']} oversees an end-to-end transformation to resolve: '{ent['dilemma']}'.\n\n"
        f"Which sequence accurately integrates the end-to-end problem-solving architecture from diagnosis to sustainable commercial execution?"
    )

    correct = (
        "1. Identify and define the human challenge (Empathize/Define) -> 2. Generate divergent unconventional concepts (Brainstorming/SCAMPER/Delphi) -> "
        "3. Evaluate opposing constraints and score feasibility (Force Field Analysis) -> 4. Build rapid low-cost prototypes (Design Thinking) -> "
        "5. Pilot test with real users and refine -> 6. Safeguard IP (Patents/Trademarks) and execute ethical commercial rollout."
    )
    distractors = [
        "1. Launch mass production nationwide -> 2. File lawsuits against dissatisfied customers -> 3. Convene an emergency Delphi panel to guess the problem -> "
        "4. Slash prices to liquidate inventory -> 5. Terminate the R&D department -> 6. Shut down operations.",
        "1. Formulate a legal trademark -> 2. Demand immediate revenue without product prototypes -> 3. Score driving forces on Force Field Analysis -> "
        "4. Prohibit employee feedback -> 5. Disregard consumer test results -> 6. Liquidate physical factory assets.",
        "1. Brainstorm in isolation without defining the problem -> 2. Roll out untested prototypes directly to retail chains -> "
        "3. Ignore user complaints -> 4. Rely on confirmation bias to defend the product -> 5. Threaten regulatory bodies -> 6. Conclude project.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The master problem-solving cycle unites empathetic problem identification, divergent ideation, analytical force evaluation (Force Field), "
        "iterative low-cost prototyping, controlled pilot testing, IP protection, and ethical enterprise execution."
    )

    svg = build_delphi_technique_seven_steps_flow_svg(active_step=7, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Master Creative Thinking and Problem-Solving Synthesis",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="50_master_creative_thinking_and_problem_solving_synthesis",
        misconception_tag="viewing_problem_solving_as_disjointed_isolated_tricks_rather_than_an_integrated_lifecycle",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


SUBSKILLS_26_50 = [
    ("26_mind_mapping_and_visual_diagramming", gen_26_mind_mapping_and_visual_diagramming),
    ("27_indigenous_knowledge_systems_in_problem_solving", gen_27_indigenous_knowledge_systems_in_problem_solving),
    ("28_six_thinking_hats_perspective_switching", gen_28_six_thinking_hats_perspective_switching),
    ("29_empty_chair_and_role_reversal_technique", gen_29_empty_chair_and_role_reversal_technique),
    ("30_forced_combinations_and_random_input", gen_30_forced_combinations_and_random_input),
    ("31_design_thinking_empathize_and_define", gen_31_design_thinking_empathize_and_define),
    ("32_design_thinking_ideate_prototype_test", gen_32_design_thinking_ideate_prototype_test),
    ("33_overcoming_cognitive_bias_in_problem_solving", gen_33_overcoming_cognitive_bias_in_problem_solving),
    ("34_overcoming_organizational_inertia_and_resistance", gen_34_overcoming_organizational_inertia_and_resistance),
    ("35_creative_marketing_solutions_for_declining_sales", gen_35_creative_marketing_solutions_for_declining_sales),
    ("36_creative_supply_chain_solutions_for_shortages", gen_36_creative_supply_chain_solutions_for_shortages),
    ("37_creative_hr_solutions_for_low_morale", gen_37_creative_hr_solutions_for_low_morale),
    ("38_creative_environmental_solutions_for_waste", gen_38_creative_environmental_solutions_for_waste),
    ("39_creative_financial_solutions_for_cash_flow", gen_39_creative_financial_solutions_for_cash_flow),
    ("40_comparative_evaluation_delphi_vs_ngt", gen_40_comparative_evaluation_delphi_vs_ngt),
    ("41_comparative_evaluation_brainstorming_vs_force_field", gen_41_comparative_evaluation_brainstorming_vs_force_field),
    ("42_selecting_appropriate_technique_from_scenarios", gen_42_selecting_appropriate_technique_from_scenarios),
    ("43_facilitating_creative_workshops_for_diverse_staff", gen_43_facilitating_creative_workshops_for_diverse_staff),
    ("44_evaluating_commercial_viability_of_creative_ideas", gen_44_evaluating_commercial_viability_of_creative_ideas),
    ("45_prototyping_and_pilot_testing_solutions", gen_45_prototyping_and_pilot_testing_solutions),
    ("46_measuring_roi_of_innovation_and_creative_programs", gen_46_measuring_roi_of_innovation_and_creative_programs),
    ("47_intellectual_property_protection_for_creative_solutions", gen_47_intellectual_property_protection_for_creative_solutions),
    ("48_managing_ethical_implications_of_creative_solutions", gen_48_managing_ethical_implications_of_creative_solutions),
    ("49_strategic_integration_of_creativity_into_business_dna", gen_49_strategic_integration_of_creativity_into_business_dna),
    ("50_master_creative_thinking_and_problem_solving_synthesis", gen_50_master_creative_thinking_and_problem_solving_synthesis),
]

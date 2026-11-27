"""Grade 11 Business Studies Term 2 Topic 10: Ethics and professionalism.
Archetypes 01 to 25: Meanings, Principles, Ethical Theories, Decision Making, and Professional Practices.

Complies strictly with:
- 6-Pillar Generator Contract
- Strict deterministic seed logic (seed-varied questions & vector SVGs)
- Pure deterministic Python
- Zero meta-curriculum phrasing
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .professionalism_and_ethics_common import (
    ENTERPRISE_ETHICS_BANK,
    build_ethics_vs_professionalism_quadrant_svg,
    build_king_iv_governance_pillars_svg,
    build_three_ethical_theories_triangle_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Subskills 01 - 25
# ---------------------------------------------------------------------------

def q01_meaning_of_professional_behaviour(seed: int) -> Dict[str, Any]:
    """01: Defines and explains the meaning of professional behaviour in the workplace."""
    rng = random.Random(seed)
    subskill_id = "01_meaning_of_professional_behaviour"
    scenario = rng.choice(ENTERPRISE_ETHICS_BANK)

    correct = "Acquiring specialized knowledge and skills to adhere to established technical standards, showing respect and dignity to clients and colleagues."
    distractors = [
        "Demanding the highest possible retail price for goods regardless of consumer safety regulations.",
        "Exercising arbitrary personal power over junior staff while ignoring all industry codes of conduct.",
        "Focusing exclusively on short-term speculative gambling with client funds on offshore crypto exchanges.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"In governing operations at {scenario['firm_name']}, what does demonstrating true 'professional behaviour' "
        f"require of practitioner {scenario['practitioner']}?"
    )
    explanation = (
        "Professional behaviour entails applying specialized expertise, knowledge, and competence to uphold the high standards "
        "of a specific vocation or profession. It involves taking pride in work quality, maintaining emotional composure, "
        "dressing appropriately, and treating colleagues and clients with dignity and respect."
    )
    hints = [
        "What characterizes a true professional: technical competence and respect, or aggressive profit-seeking?",
        "Does professional behaviour require adhering to established industry standards and treating others with dignity?",
        "It involves applying specialized skills, adhering to technical standards, and treating others with dignity.",
    ]
    misconceptions = [
        "confusing_professionalism_with_merely_wearing_an_expensive_business_suit",
        "believing_technical_skills_alone_suffice_without_respectful_conduct",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


def q02_meaning_of_ethical_behaviour(seed: int) -> Dict[str, Any]:
    """02: Defines ethical behaviour: moral principles of right and wrong, honesty, and societal values."""
    rng = random.Random(seed)
    subskill_id = "02_meaning_of_ethical_behaviour"

    correct = "Acting in accordance with moral principles of what is right, acceptable, and honest in society, upholding legal obligations even when unmonitored."
    distractors = [
        "Maximizing quarterly net profits by any means necessary as long as the police are not summoned.",
        "Obeying only those company rules that do not interfere with immediate personal financial bonuses.",
        "Exploiting legal loopholes to sell expired consumer items to impoverished rural communities.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which statement correctly defines the meaning of 'ethical behaviour' in a business environment?"
    )
    explanation = (
        "Ethical behaviour is guided by moral principles of right and wrong that conform to universally accepted societal "
        "values. It means conducting business with honesty, integrity, fairness, and transparency, choosing the morally "
        "correct path even in the absence of external monitoring."
    )
    hints = [
        "What guides ethical behaviour: moral principles of right and wrong or pure greed?",
        "Does ethical conduct mean doing what is right even when no one is watching?",
        "Ethical behaviour is guided by moral principles of right, wrong, and honesty in society.",
    ]
    misconceptions = [
        "thinking_an_action_is_ethical_simply_because_it_is_not_explicitly_illegal",
        "confusing_ethical_values_with_short_term_financial_convenience",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


def q03_differences_between_professionalism_and_ethics(seed: int) -> Dict[str, Any]:
    """03: Contrasts professionalism (specialized skill, reputation, standards) with ethics (moral compass, values, right vs wrong)."""
    rng = random.Random(seed)
    subskill_id = "03_differences_between_professionalism_and_ethics"

    correct = "Professionalism focuses on technical competence, standards, and industry reputation; ethics focuses on moral principles, right vs wrong, and human values."
    distractors = [
        "Professionalism is strictly about moral philosophy; ethics is purely about wearing formal ties and polishing shoes.",
        "Both terms are identical in South African commercial law and carry zero conceptual or operational distinction.",
        "Professionalism applies only to doctors, whereas ethics applies exclusively to registered non-profit charities.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What is the fundamental difference between 'professionalism' and 'ethics' in business studies?"
    )
    explanation = (
        "Professionalism concerns the acquisition of specialized skills, adherence to industry codes of conduct, appearance, "
        "and upholding the reputation of a profession. Ethics, by contrast, concerns an individual's moral compass, guiding "
        "decisions of right and wrong based on fairness, honesty, and societal well-being."
    )
    hints = [
        "Which concept deals with specialized skills and technical standards, and which deals with moral right vs wrong?",
        "Can a highly skilled professional act unethically? Yes, which proves they are distinct concepts.",
        "Professionalism relates to competence and technical standards; ethics relates to moral right and wrong.",
    ]
    misconceptions = [
        "assuming_technical_competence_automatically_guarantees_ethical_behaviour",
        "believing_professionalism_and_ethics_are_synonymous_terms",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


def q04_principles_of_ethics_competency(seed: int) -> Dict[str, Any]:
    """04: Evaluates competency: applying specialized knowledge, continuous learning, and performing duties skillfully."""
    rng = random.Random(seed)
    subskill_id = "04_principles_of_ethics_competency"
    scenario = ENTERPRISE_ETHICS_BANK[0]

    correct = "Possessing and applying the required technical qualifications, skills, and diligence to perform professional duties accurately."
    distractors = [
        "Accepting complex technical assignments without the requisite training and guessing the calculations.",
        "Refusing to undergo continuous professional development (CPD) or learn updated statutory standards.",
        "Delegating high-risk auditing tasks to unqualified office interns without any senior review.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"At {scenario['firm_name']}, why does 'competency' constitute a non-negotiable ethical and professional principle "
        f"for practitioner {scenario['practitioner']}?"
    )
    explanation = (
        "The ethical principle of competency requires professionals to undertake only work they are qualified to perform, "
        "execute tasks with due care and diligence, and continually update their knowledge to protect clients and the public "
        "from erroneous or substandard work."
    )
    hints = [
        "What does it mean to be professionally 'competent' in a specialized field?",
        "Should a professional accept assignments they lack the technical training to execute?",
        "Competency means possessing the necessary qualifications, skills, and diligence to perform work accurately.",
    ]
    misconceptions = [
        "believing_good_intentions_can_substitute_for_technical_competence",
        "assuming_professionals_do_not_need_to_update_their_knowledge_after_graduating",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_king_iv_governance_pillars_svg(seed), "diagram_role": "context"},
    )


def q05_principles_of_ethics_integrity_and_honesty(seed: int) -> Dict[str, Any]:
    """05: Analyzes integrity: uncompromising honesty, consistency of actions, and doing what is right when unobserved."""
    rng = random.Random(seed)
    subskill_id = "05_principles_of_ethics_integrity_and_honesty"
    scenario = ENTERPRISE_ETHICS_BANK[2]

    correct = "Demonstrating steadfast honesty, refusing bribes, and executing all duties according to moral standards even when unmonitored."
    distractors = [
        "Falsifying construction safety records to meet quarterly project completion bonuses.",
        "Accepting secret cash kickbacks from sub-contractors while claiming total ignorance in public.",
        "Altering concrete mixture ratios below engineering safety thresholds to pocket surplus materials.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"When faced with {scenario['ethical_dilemma']}, what does the principle of 'integrity' require "
        f"{scenario['practitioner']} to do?"
    )
    explanation = (
        "Integrity represents incorruptibility and uncompromising adherence to ethical truth. It demands that professionals "
        "reject bribery, refuse to compromise public safety standards, and execute their duties with total honesty, "
        "regardless of personal gain or external pressure."
    )
    hints = [
        "What is the definition of integrity when offered a corrupt bribe?",
        "Does a person of integrity compromise safety standards to make quick money?",
        "Integrity demands steadfast honesty, refusing bribes, and upholding moral standards even when unmonitored.",
    ]
    misconceptions = [
        "believing_integrity_can_be_compromised_just_once_without_ethical_failure",
        "confusing_clever_deception_with_authentic_professional_integrity",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_king_iv_governance_pillars_svg(seed), "diagram_role": "context"},
    )


def q06_principles_of_ethics_respect_and_dignity(seed: int) -> Dict[str, Any]:
    """06: Evaluates respect and human dignity: anti-discrimination, valuing diverse perspectives, and courteous conduct."""
    rng = random.Random(seed)
    subskill_id = "06_principles_of_ethics_respect_and_dignity"

    correct = "Treating all individuals—regardless of demographic background—with inherent human dignity, courtesy, fairness, and consideration."
    distractors = [
        "Treating senior managers with excessive flattery while verbally abusing junior cleaners and security staff.",
        "Mocking colleagues' religious beliefs or cultural practices during open staff meetings.",
        "Excluding employees with disabilities from corporate events because of architectural inconvenience.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How is the ethical principle of 'respect and dignity' practically manifested in a professional South African workplace?"
    )
    explanation = (
        "Respect and dignity reflect Constitutional values: acknowledging every worker's inherent human worth, eliminating "
        "unfair discrimination based on race, gender, disability, or religion, listening attentively to colleagues, and "
        "fostering an inclusive, courteous working environment."
    )
    hints = [
        "How should every employee be treated in a professional workplace, regardless of their job title or background?",
        "Does respect involve valuing diverse perspectives and rejecting discrimination?",
        "Respect means treating every human being with courtesy, fairness, and inherent dignity.",
    ]
    misconceptions = [
        "believing_respect_is_only_owed_to_wealthy_clients_or_top_executives",
        "confusing_stern_supervision_with_unwarranted_personal_disrespect",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_king_iv_governance_pillars_svg(seed), "diagram_role": "context"},
    )


def q07_principles_of_ethics_objectivity_and_fairness(seed: int) -> Dict[str, Any]:
    """07: Evaluates objectivity: making decisions without bias, nepotism, favouritism, or personal prejudice."""
    rng = random.Random(seed)
    subskill_id = "07_principles_of_ethics_objectivity_and_fairness"
    scenario = ENTERPRISE_ETHICS_BANK[0]

    correct = "Making decisions based strictly on verifiable evidence, facts, and impartial standards without allowing personal bias, favouritism, or external influence to intrude."
    distractors = [
        "Awarding lucrative supplier contracts exclusively to close personal golf buddies without competitive tender vetting.",
        "Grading employee performance appraisals based purely on personal emotional feelings and mood swings.",
        "Favouring candidates from one's own immediate family over far more qualified external applicants.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"In performing financial audits at {scenario['firm_name']}, why must {scenario['practitioner']} "
        f"strictly preserve professional 'objectivity'?"
    )
    explanation = (
        "Objectivity imposes a duty to be fair, intellectually honest, and free from conflicts of interest. Professionals "
        "must base judgements on verifiable facts, objective data, and professional standards, completely detached from "
        "personal prejudices, friendships, or commercial pressure."
    )
    hints = [
        "What does an objective auditor base their opinion on: verifiable facts or personal friendships?",
        "How does objectivity prevent nepotism and biased decision-making?",
        "Objectivity requires basing decisions on verifiable facts and standards without bias or favouritism.",
    ]
    misconceptions = [
        "assuming_personal_friendships_with_clients_do_not_impair_professional_objectivity",
        "confusing_objective_factual_analysis_with_subjective_personal_opinion",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_king_iv_governance_pillars_svg(seed), "diagram_role": "context"},
    )


def q08_principles_of_ethics_confidentiality_and_popia(seed: int) -> Dict[str, Any]:
    """08: Analyzes confidentiality under the Protection of Personal Information Act (POPIA) and trade secret protection."""
    rng = random.Random(seed)
    subskill_id = "08_principles_of_ethics_confidentiality_and_popia"

    correct = "Protecting sensitive client, employee, and business information from unauthorized access, disclosure, or commercial exploitation under POPIA."
    distractors = [
        "Publishing private customer medical records on public internet forums to generate advertising click revenue.",
        "Selling the company's proprietary patented chemical formulas to foreign competitors for personal cash.",
        "Discussing confidential client tax fraud investigations openly at public restaurant bars with friends.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Under professional codes of conduct and the Protection of Personal Information Act (POPIA), what is the "
        "statutory obligation of 'confidentiality'?"
    )
    explanation = (
        "Confidentiality forbids employees and professionals from disclosing or exploiting confidential client data, "
        "trade secrets, or personal consumer information acquired during business operations without explicit legal mandate "
        "or authorized consent, protecting stakeholder privacy and competitive advantage."
    )
    hints = [
        "Can a company employee share client bank details or private data with outside parties?",
        "What South African privacy law mandates the strict safeguarding of personal data?",
        "Confidentiality prohibits disclosing sensitive stakeholder data without lawful consent under POPIA.",
    ]
    misconceptions = [
        "believing_confidentiality_lapses_the_moment_an_employee_leaves_the_company",
        "thinking_sharing_customer_data_with_marketing_spammers_is_acceptable_if_unpaid",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_king_iv_governance_pillars_svg(seed), "diagram_role": "context"},
    )


def q09_principles_of_ethics_transparency_and_full_disclosure(seed: int) -> Dict[str, Any]:
    """09: Evaluates transparency: full disclosure, open communication, and absence of deceitful concealment."""
    rng = random.Random(seed)
    subskill_id = "09_principles_of_ethics_transparency_and_full_disclosure"
    scenario = ENTERPRISE_ETHICS_BANK[3]

    correct = "Providing accurate, clear, and complete information to stakeholders without deceptive omissions or misleading fine print."
    distractors = [
        "Burying critical product defect warnings inside unreadable microscopic footnotes at the bottom of contracts.",
        "Operating complex offshore shadow companies to hide financial losses from shareholders and tax authorities.",
        "Fabricating fictitious advertising claims that cannot be scientifically substantiated by independent laboratory tests.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"At {scenario['firm_name']}, why does the ethical principle of 'transparency' forbid deceptive product "
        f"labeling and misleading marketing claims?"
    )
    explanation = (
        "Transparency requires businesses to communicate openly, honestly, and completely. Operating transparently ensures "
        "consumers possess truthful information to make informed purchasing choices, eliminating deceptive claims, "
        "hidden fees, and misleading marketing that exploit customer trust."
    )
    hints = [
        "What does transparency demand in product labeling and customer contracts?",
        "Does transparency allow hiding product defects in tiny unreadable footnotes?",
        "Transparency demands clear, accurate disclosure without deceptive omissions or misleading claims.",
    ]
    misconceptions = [
        "assuming_transparency_means_giving_away_patented_trade_secrets_for_free",
        "believing_cleverly_omitting_the_truth_is_different_from_lying",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_king_iv_governance_pillars_svg(seed), "diagram_role": "context"},
    )


def q10_principles_of_ethics_conflict_of_interest_avoidance(seed: int) -> Dict[str, Any]:
    """10: Examines conflict of interest: personal benefit vs official duty, mandatory declaration, and recusal."""
    rng = random.Random(seed)
    subskill_id = "10_principles_of_ethics_conflict_of_interest_avoidance"

    correct = "A situation where personal or financial interests clash with official professional duties, requiring formal declaration and recusal from decision-making."
    distractors = [
        "A peaceful workplace discussion where two colleagues agree on the best way to assemble a mechanical valve.",
        "An employee working overtime on a weekend to help a colleague meet a tight production target.",
        "A company donating surplus computers to an accredited local primary school in need.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What is the statutory and ethical definition of a 'conflict of interest' in corporate governance?"
    )
    explanation = (
        "A conflict of interest arises when an individual's private personal, financial, or familial interests clash with "
        "their professional duty to act impartially in the best interest of the enterprise. Ethical codes mandate full disclosure "
        "of such interests and immediate recusal from the decision-making process."
    )
    hints = [
        "What happens when a procurement manager awards a contract to a company owned by their own spouse?",
        "What must an employee do if they stand to benefit personally from an official decision: hide it or declare and recuse?",
        "It occurs when personal interests clash with professional duties, requiring formal disclosure and recusal.",
    ]
    misconceptions = [
        "believing_a_conflict_of_interest_is_acceptable_if_nobody_discovers_it",
        "confusing_routine_professional_disagreements_with_a_conflict_of_interest",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_king_iv_governance_pillars_svg(seed), "diagram_role": "context"},
    )


def q11_principles_of_ethics_caring_and_social_responsibility(seed: int) -> Dict[str, Any]:
    """11: Evaluates corporate caring: Corporate Social Investment (CSI), community upliftment, and compassion."""
    rng = random.Random(seed)
    subskill_id = "11_principles_of_ethics_caring_and_social_responsibility"
    scenario = ENTERPRISE_ETHICS_BANK[1]

    correct = "Demonstrating compassion and social responsibility by investing resources into local community welfare, healthcare access, and poverty alleviation."
    distractors = [
        "Exploiting impoverished local residents by charging exorbitant prices during regional product shortages.",
        "Refusing to participate in any community initiatives unless guaranteed immediate 300% tax write-offs.",
        "Dumping unsorted industrial rubbish outside neighboring residential nursery schools to save disposal fees.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"In operating {scenario['firm_name']}, how does the ethical principle of 'caring and social responsibility' "
        f"guide practitioner {scenario['practitioner']} when pricing chronic medication in impoverished communities?"
    )
    explanation = (
        "The ethical principle of caring acknowledges that businesses exist within a societal ecosystem. Companies must "
        "act with empathy, avoiding predatory pricing, supporting community well-being, and investing in corporate social "
        "initiatives (CSI) that uplift vulnerable members of society."
    )
    hints = [
        "How should an ethical pharmaceutical firm behave towards poor patients during shortages?",
        "Does corporate caring mean showing empathy for community health rather than ruthless exploitation?",
        "Caring involves compassion, fair pricing, and investing in community welfare and upliftment.",
    ]
    misconceptions = [
        "believing_the_sole_purpose_of_business_is_profit_with_zero_ethical_duty_to_care_for_people",
        "treating_corporate_social_responsibility_purely_as_a_superficial_marketing_stunt",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_king_iv_governance_pillars_svg(seed), "diagram_role": "context"},
    )


def q12_principles_of_ethics_environmental_sustainability(seed: int) -> Dict[str, Any]:
    """12: Analyzes environmental stewardship: ecological responsibility, carbon footprint reduction, and future generations."""
    rng = random.Random(seed)
    subskill_id = "12_principles_of_ethics_environmental_sustainability"
    scenario = ENTERPRISE_ETHICS_BANK[4]

    correct = "Operating sustainably to protect natural ecosystems, minimizing pollution, conserving water and energy, and safeguarding the planet for future generations."
    distractors = [
        "Discharging untreated toxic chemical effluent into municipal rivers under cover of darkness to cut processing expenses.",
        "Incinerating hazardous synthetic plastics on open factory grounds without any air filtration equipment.",
        "Ignoring all national environmental legislation on the assumption that nature cleans itself automatically.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"Faced with {scenario['ethical_dilemma']}, what does the principle of 'environmental sustainability' "
        f"mandate that {scenario['practitioner']} must do?"
    )
    explanation = (
        "Environmental responsibility dictates that businesses must minimize ecological harm, prevent pollution, comply "
        "with the National Environmental Management Act (NEMA), and conduct operations so that current resource consumption "
        "does not compromise the ecological survival and well-being of future generations."
    )
    hints = [
        "Can an ethical business poison rivers or pollute clean air to save a few thousand rands?",
        "What does sustainable development require regarding the protection of natural resources?",
        "Sustainability requires protecting ecosystems, minimizing pollution, and conserving resources for the future.",
    ]
    misconceptions = [
        "assuming_environmental_destruction_is_an_acceptable_unavoidable_cost_of_doing_business",
        "believing_environmental_laws_do_not_apply_to_private_commercial_factories",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_king_iv_governance_pillars_svg(seed), "diagram_role": "context"},
    )


def q13_theories_of_ethics_consequentialist_theory(seed: int) -> Dict[str, Any]:
    """13: Evaluates Consequentialist (Utilitarian) ethical theory: judging moral rightness strictly by outcomes."""
    rng = random.Random(seed)
    subskill_id = "13_theories_of_ethics_consequentialist_theory"

    correct = "Judges the morality of an action strictly by its outcomes: an action is right if it produces positive, beneficial results, and wrong if it yields harmful consequences."
    distractors = [
        "Judges actions purely by whether ancient religious texts explicitly forbid the action in writing.",
        "Claims that actions have zero consequences and that human beings should make decisions by flipping coins.",
        "Mandates that businesses must always choose the option that maximizes immediate personal pleasure for the CEO.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How does the 'Consequentialist Theory' evaluate whether a business decision is ethically right or wrong?"
    )
    explanation = (
        "The Consequentialist (or outcome-based/utilitarian) theory posits that the moral worth of an action is determined "
        "solely by its results. If an action generates net beneficial, good outcomes for the greatest number of stakeholders, "
        "it is deemed morally right; if it produces net harm, suffering, or loss, it is ethically wrong."
    )
    hints = [
        "Look at the root word: 'consequence'. What does this theory focus on?",
        "Does consequentialism evaluate the results and outcomes of an action to judge its morality?",
        "An action is morally right if its consequences produce net good results, and wrong if harmful.",
    ]
    misconceptions = [
        "confusing_consequentialism_with_rigid_rule_based_dogmatism",
        "believing_consequentialism_ignores_the_actual_real_world_results_of_decisions",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_three_ethical_theories_triangle_svg(seed), "diagram_role": "context"},
    )


def q14_theories_of_ethics_common_good_approach(seed: int) -> Dict[str, Any]:
    """14: Analyzes the Common Good approach: community welfare, social harmony, and interlocking societal systems."""
    rng = random.Random(seed)
    subskill_id = "14_theories_of_ethics_common_good_approach"
    scenario = ENTERPRISE_ETHICS_BANK[1]

    correct = "Ensures business decisions align with the shared welfare, social harmony, and collective moral expectations of the community in which it operates."
    distractors = [
        "Focuses strictly on enriching the sole majority shareholder while ignoring all community healthcare and environmental needs.",
        "Mandates that foreign multinational policies be forced onto local rural communities without any cultural consultation.",
        "Declares that businesses owe zero obligations to the societies that provide their infrastructure and workforce.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"If {scenario['firm_name']} adopts the 'Common Good Approach' to ethics, what core consideration "
        f"will guide its commercial decision-making?"
    )
    explanation = (
        "The Common Good approach recognizes that individuals' lives are deeply interconnected within a community. It holds "
        "that ethical business actions must sustain and enrich the social fabric, public institutions, and collective welfare "
        "of the society within which the enterprise operates."
    )
    hints = [
        "What does the 'common good' mean: private selfishness or shared community welfare?",
        "Does the common good approach align business practices with societal harmony and public well-being?",
        "It ensures decisions support the shared welfare, harmony, and values of the broader community.",
    ]
    misconceptions = [
        "confusing_the_common_good_approach_with_purely_individualistic_libertarianism",
        "believing_common_good_ethics_only_applies_to_state_governments_rather_than_businesses",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_three_ethical_theories_triangle_svg(seed), "diagram_role": "context"},
    )


def q15_theories_of_ethics_rights_approach(seed: int) -> Dict[str, Any]:
    """15: Evaluates the Rights Approach: fundamental human rights, dignity, autonomy, and prohibiting exploitation."""
    rng = random.Random(seed)
    subskill_id = "15_theories_of_ethics_rights_approach"

    correct = "Emphasizes that every human being possesses fundamental moral rights and dignity, and must never be treated merely as a means to an end or exploited."
    distractors = [
        "Asserts that employers have the absolute moral right to lock workers inside factories without fire escapes.",
        "Claims that only wealthy corporate shareholders have moral rights, while wage labourers have none.",
        "Stipulates that fundamental rights can be revoked whenever a business experiences a quarterly drop in profit.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What fundamental moral principle forms the core foundation of the 'Rights Approach' in workplace ethics?"
    )
    explanation = (
        "The Rights approach (grounded in human dignity and Kantian ethics) holds that people have fundamental moral rights "
        "— such as the right to truth, privacy, safe conditions, and fair treatment. Businesses have an inviolable duty to "
        "respect these rights, and must never exploit or ill-treat humans merely as disposable instruments for profit."
    )
    hints = [
        "What is the focus of the Rights Approach: fundamental human dignity or ruthless profit extraction?",
        "Can an employer violate a worker's basic human rights just to boost sales figures?",
        "Every human has fundamental moral rights and dignity that must never be exploited or violated.",
    ]
    misconceptions = [
        "believing_human_rights_can_be_bargained_away_in_commercial_employment_contracts",
        "confusing_the_rights_approach_with_utilitarian_outcome_maximization",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_three_ethical_theories_triangle_svg(seed), "diagram_role": "context"},
    )


def q16_comparative_analysis_three_ethical_theories(seed: int) -> Dict[str, Any]:
    """16: Compares Consequentialist vs Common Good vs Rights approaches in resolving complex ethical dilemmas."""
    rng = random.Random(seed)
    subskill_id = "16_comparative_analysis_three_ethical_theories"

    theories_summary = [
        ("Consequentialist Theory", "Outcomes & results", "Rights Approach", "Inherent human dignity"),
        ("Common Good Approach", "Community welfare & social fabric", "Consequentialist Theory", "Net good vs bad consequences"),
        ("Rights Approach", "Respecting individual rights", "Common Good Approach", "Aligning with societal harmony"),
    ]
    t1_name, t1_focus, t2_name, t2_focus = rng.choice(theories_summary)

    correct = f"{t1_name} focuses on {t1_focus}, whereas {t2_name} is grounded in {t2_focus}."
    distractors = [
        f"{t1_name} and {t2_name} both claim that businesses have zero ethical responsibilities towards any human being.",
        f"{t1_name} applies exclusively to international space agencies, while {t2_name} applies only to sole proprietors.",
        f"{t1_name} mandates violating human rights whenever {t2_name} is mentioned in a company handbook.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"In comparing workplace ethical frameworks, how does the focus of the {t1_name} contrast with "
        f"that of the {t2_name}?"
    )
    explanation = (
        f"Each ethical theory provides a distinct lens: {t1_name} evaluates decisions through {t1_focus}, while "
        f"{t2_name} analyzes moral obligations through {t2_focus}. Integrating all three frameworks provides "
        f"comprehensive moral discernment for corporate leadership."
    )
    hints = [
        f"Recall the primary analytical focus of {t1_name} versus {t2_name}.",
        "One theory looks at outcomes/results, another at community welfare, and the third at human rights.",
        "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    ]
    misconceptions = [
        "thinking_all_three_theories_use_identical_reasoning_to_arrive_at_conclusions",
        "believing_managers_must_choose_only_one_theory_and_completely_ignore_the_others",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_three_ethical_theories_triangle_svg(seed), "diagram_role": "context"},
    )


def q17_decision_making_good_vs_bad_decisions_distinction(seed: int) -> Dict[str, Any]:
    """17: Distinguishes between good and bad business decisions: thoughtful deliberation vs impulsive neglect of due process."""
    rng = random.Random(seed)
    subskill_id = "17_decision_making_good_vs_bad_decisions_distinction"

    correct = "Good decisions are carefully deliberated, align with ethical values, and consider stakeholder inputs; bad decisions are made impulsively without due process or factual vetting."
    distractors = [
        "Good decisions are made in five seconds without consulting anyone; bad decisions take months of research.",
        "Good decisions always result in criminal prosecution; bad decisions result in sustainable long-term profits.",
        "There is zero difference between good and bad decisions because market luck determines all commercial outcomes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What fundamental criteria distinguish 'good business decisions' from 'bad business decisions' in organizational governance?"
    )
    explanation = (
        "Good business decisions result from critical analysis, ethical deliberation, consulting key stakeholders, and "
        "following due process, yielding sustainable positive outcomes. Bad decisions are typically made on the spur of "
        "the moment, ignore essential data or stakeholder impacts, violate ethical codes, and lead to heavy regrets and losses."
    )
    hints = [
        "Are good decisions made impulsively or after careful deliberation and consultation?",
        "What characterizes a bad business decision: lack of due process and ignoring stakeholder impact?",
        "Good decisions are carefully deliberated and ethical; bad decisions are impulsive and ignore due process.",
    ]
    misconceptions = [
        "believing_making_decisions_instantly_without_data_is_a_sign_of_brilliant_leadership",
        "confusing_ethical_deliberation_with_unproductive_procrastination",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


def q18_good_business_decisions_characteristics_and_examples(seed: int) -> Dict[str, Any]:
    """18: Evaluates good business decisions: feasibility study, stakeholder consultation, and sustainable investment."""
    rng = random.Random(seed)
    subskill_id = "18_good_business_decisions_characteristics_and_examples"

    correct = "Conducting a comprehensive feasibility study and environmental impact assessment before expanding factory capacity, ensuring long-term profitability."
    distractors = [
        "Purchasing an uninspected factory in a flood zone on an emotional whim during a late-night telephone call.",
        "Appointing an unqualified relative as chief financial officer without checking their basic bookkeeping skills.",
        "Cancelling all worker safety equipment purchases to pay executive directors an unearned mid-year holiday bonus.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which scenario exemplifies a 'good business decision' that demonstrates sound ethical and professional governance?"
    )
    explanation = (
        "A good business decision is exemplified by rigorous advance planning: commissioning thorough feasibility studies, "
        "assessing environmental and safety impacts, evaluating financial cash flow projections, and consulting stakeholders, "
        "thereby creating sustainable value that the business will not regret."
    )
    hints = [
        "Which scenario reflects careful research, planning, and ethical responsibility?",
        "Does conducting feasibility and environmental studies lead to sound long-term decisions?",
        "Conducting feasibility studies and impact assessments before major capital investments exemplifies sound governance.",
    ]
    misconceptions = [
        "thinking_good_decisions_are_guaranteed_to_succeed_instantly_without_hard_work",
        "believing_ignoring_environmental_impact_is_a_sign_of_smart_business_acumen",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


def q19_bad_business_decisions_characteristics_and_consequences(seed: int) -> Dict[str, Any]:
    """19: Analyzes bad business decisions: spur-of-the-moment gambles, ignoring warnings, and ensuing financial/reputational ruin."""
    rng = random.Random(seed)
    subskill_id = "19_bad_business_decisions_characteristics_and_consequences"
    scenario = ENTERPRISE_ETHICS_BANK[3]

    correct = "Approving deceptive marketing claims without scientific verification to generate rapid sales, resulting in consumer boycotts and heavy regulatory fines."
    distractors = [
        "Conducting third-party laboratory verification before printing nutritional health claims on grocery packaging.",
        "Adhering to Advertising Regulatory Board (ARB) truth-in-advertising guidelines and correcting accidental misprints.",
        "Holding consultative focus groups with consumer safety advocates to verify product label transparency.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"At {scenario['firm_name']}, {scenario['ethical_dilemma']}. "
        f"Why would adopting this deceptive strategy represent an unambiguously 'bad business decision'?"
    )
    explanation = (
        "Bad decisions prioritize short-term profit while ignoring ethical principles, regulatory laws, and due process. "
        "The deceptive marketing will inevitably be exposed, triggering Consumer Protection Act (CPA) investigations, "
        "punitive fines, retail boycotts, and permanent destruction of consumer brand equity."
    )
    hints = [
        "What happens when a food retailer is caught lying to customers about product ingredients?",
        "Does deceitful marketing create sustainable growth or legal penalties and consumer outrage?",
        "Deceptive claims without verification invite regulatory sanctions, consumer boycotts, and brand ruin.",
    ]
    misconceptions = [
        "assuming_consumers_will_never_discover_false_advertising_claims",
        "believing_short_term_revenue_spikes_justify_destroying_long_term_brand_reputation",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


def q20_professional_business_practice_fair_wages_and_bcea(seed: int) -> Dict[str, Any]:
    """20: Evaluates ethical workplace practice: paying fair wages compliant with the Basic Conditions of Employment Act (BCEA)."""
    rng = random.Random(seed)
    subskill_id = "20_professional_business_practice_fair_wages_and_bcea"

    correct = "Remunerating workers with fair, living wages that meet or exceed statutory BCEA minimums, reflecting the economic value of their labour."
    distractors = [
        "Paying vulnerable workers in stale grocery scraps while withholding cash wages for three consecutive months.",
        "Deducting 60% of employees' wages for routine wear and tear on office carpet tiles.",
        "Ignoring the National Minimum Wage Act and forcing casual staff to work for R5 per hour.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How should a professional, responsible, and ethical business conduct its wage and remuneration policies "
        "under South African labour legislation?"
    )
    explanation = (
        "Ethical business practice requires paying employees fair, market-related wages that strictly comply with the "
        "Basic Conditions of Employment Act (BCEA) and National Minimum Wage Act. Compensating workers fairly acknowledges "
        "human dignity, boosts morale, and ensures workers can support their households."
    )
    hints = [
        "What South African legislation establishes minimum wage floors and fair working condition baselines?",
        "Does an ethical business pay living wages or exploit desperate job seekers with starvation pay?",
        "Paying fair wages compliant with BCEA and National Minimum Wage laws respects labour value.",
    ]
    misconceptions = [
        "believing_paying_below_minimum_wage_is_acceptable_if_unemployed_workers_accept_it_desperately",
        "assuming_fair_wages_depresses_company_productivity_rather_than_enhancing_it",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


def q21_professional_business_practice_overtime_and_leave(seed: int) -> Dict[str, Any]:
    """21: Analyzes overtime pay (1.5x / 2.0x) and statutory annual, sick, and family responsibility leave."""
    rng = random.Random(seed)
    subskill_id = "21_professional_business_practice_overtime_and_leave"

    correct = "Compensating overtime work at statutory rates (1.5x normal wage, 2.0x Sundays/holidays) and honoring statutory leave entitlements."
    distractors = [
        "Forcing workers to complete 30 hours of unpaid overtime each week under threat of instant termination.",
        "Cancelling all maternity and sick leave allowances on the grounds that biological illnesses are unprofessional.",
        "Refusing to allow workers to attend immediate family funerals, threatening to dock five days' pay.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Under the BCEA and principles of ethical business practice, what statutory standard governs overtime "
        "remuneration and employee leave entitlements?"
    )
    explanation = (
        "The BCEA legally mandates that overtime be voluntary, capped at 10 hours per week, and compensated at 1.5 times "
        "normal pay (or double pay for Sundays and public holidays). Furthermore, businesses must grant paid annual leave (21 consecutive days), "
        "sick leave, maternity leave, and family responsibility leave."
    )
    hints = [
        "What multiplier applies to overtime worked on standard days versus Sundays and public holidays?",
        "Can an ethical employer force employees to work unpaid overtime under threat of firing?",
        "Overtime must be paid at 1.5x (or 2.0x on Sundays/holidays), and statutory leave entitlements must be honored.",
    ]
    misconceptions = [
        "assuming_overtime_is_mandatory_and_can_be_demanded_without_additional_pay",
        "believing_employers_can_unilaterally_abolish_statutory_sick_leave",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


def q22_professional_business_practice_safe_dignified_environment(seed: int) -> Dict[str, Any]:
    """22: Evaluates workplace safety (OHSA compliance), ergonomic facilities, and freedom from harassment."""
    rng = random.Random(seed)
    subskill_id = "22_professional_business_practice_safe_dignified_environment"

    correct = "Maintaining safe, hygienic, and dignified working conditions compliant with OHSA, with strict zero-tolerance policies against harassment."
    distractors = [
        "Disabling safety emergency cut-off switches on manufacturing presses to accelerate production speed by 10%.",
        "Tolerating verbal abuse, sexual harassment, and racial slurs by top-performing sales executives.",
        "Forcing warehouse staff to lift 100 kg concrete bags manually without mechanical hoists or protective footwear.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What environment must an ethical and responsible enterprise provide for its workforce under the "
        "Occupational Health and Safety Act (OHSA) and constitutional labour principles?"
    )
    explanation = (
        "Ethical businesses must provide a work environment that is physically safe, clean, well-lit, and ergonomically "
        "sound. Furthermore, psychological dignity requires robust policies and grievance channels that eradicate sexual "
        "harassment, intimidation, bullying, and racial discrimination."
    )
    hints = [
        "What does the Occupational Health and Safety Act require regarding employee physical safety?",
        "Does a dignified workplace tolerate sexual harassment or racial slurs from top managers?",
        "Enterprises must provide safe, hygienic facilities and enforce zero tolerance for harassment.",
    ]
    misconceptions = [
        "believing_workplace_safety_is_the_sole_responsibility_of_the_labourer_without_employer_duties",
        "excusing_harassment_by_senior_managers_because_they_generate_high_profits",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


def q23_professional_business_practice_quality_goods_and_standards(seed: int) -> Dict[str, Any]:
    """23: Analyzes producing quality goods complying with SABS standards and the Consumer Protection Act (CPA)."""
    rng = random.Random(seed)
    subskill_id = "23_professional_business_practice_quality_goods_and_standards"

    correct = "Manufacturing and delivering goods that comply with SABS safety specifications, fit for purpose, and honoring consumer warranty rights under the CPA."
    distractors = [
        "Selling contaminated food items disguised with chemical preservatives to pass inspection.",
        "Refusing to repair or replace dangerous, defective appliances that catch fire in consumer homes.",
        "Falsifying SABS quality approval stamps on imported counterfeit electrical plugs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Under the Consumer Protection Act (CPA) and South African Bureau of Standards (SABS) frameworks, what is the "
        "ethical obligation of a business regarding product quality?"
    )
    explanation = (
        "Businesses have an ethical and statutory duty under the CPA to supply goods that are safe, durable, and suitable "
        "for their intended purpose, meeting accredited SABS specifications. Consumers have an implied warranty of quality, "
        "entitling them to repair, replacement, or refund for defective or hazardous merchandise."
    )
    hints = [
        "What national bureau sets safety and quality standards for goods in South Africa?",
        "What legal right do consumers have under the CPA if a purchased product is defective or dangerous?",
        "Goods must comply with SABS specifications, be fit for purpose, and honor CPA warranty rights.",
    ]
    misconceptions = [
        "believing_producers_bear_zero_liability_once_a_consumer_walks_out_of_the_store_with_defective_goods",
        "thinking_faking_sabs_quality_stamps_is_a_victimless_commercial_shortcut",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


def q24_professional_business_practice_intellectual_property_respect(seed: int) -> Dict[str, Any]:
    """24: Evaluates respect for intellectual property: honoring patents, registered trademarks, and avoiding plagiarism."""
    rng = random.Random(seed)
    subskill_id = "24_professional_business_practice_intellectual_property_respect"

    correct = "Respecting intellectual property laws by refusing to copy registered trademarks, infringe on patents, or steal proprietary business concepts."
    distractors = [
        "Copying a competitor's registered brand logo and changing one letter to mislead hurried shoppers.",
        "Downloading pirated unlicensed accounting software across all fifty corporate desktop computers.",
        "Stealing a former employer's confidential client database on a USB stick to launch a rival startup.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Why is respecting intellectual property (IP), trademarks, and patents a fundamental pillar of ethical business conduct?"
    )
    explanation = (
        "Intellectual property represents the creative innovation and capital investment of enterprises. Respecting IP rights "
        "fosters honest competition, protects consumer safety from substandard counterfeits, and complies with statutory "
        "trademark, copyright, and patent laws."
    )
    hints = [
        "Is copying a competitor's logo or stealing their secret recipes ethical business behaviour?",
        "What laws protect creative business innovations, brand names, and patents from unauthorized copying?",
        "Ethical firms respect IP laws by refusing to copy trademarks, infringe patents, or steal trade secrets.",
    ]
    misconceptions = [
        "assuming_copying_patents_and_trademarks_is_acceptable_if_the_competitor_is_a_big_corporation",
        "believing_intellectual_theft_is_not_a_real_crime_because_software_or_ideas_are_intangible",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


def q25_professional_business_practice_equal_opportunity_access(seed: int) -> Dict[str, Any]:
    """25: Analyzes equal opportunity access: merit-based promotions, non-discrimination, and transparent recruitment."""
    rng = random.Random(seed)
    subskill_id = "25_professional_business_practice_equal_opportunity_access"

    correct = "Providing all employees with equal access to training, resources, and career advancement based on transparent, merit-based criteria."
    distractors = [
        "Promoting only employees who attend the same private social club as the managing director.",
        "Excluding female employees from engineering development workshops based on gender stereotypes.",
        "Rejecting qualified candidates because of their tribal ethnicity or regional dialect.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How does an ethical enterprise ensure 'equal opportunity access' in its human resource promotion practices?"
    )
    explanation = (
        "Equal opportunity demands that job openings, training programmes, and promotions be awarded based on objective, "
        "merit-based criteria, demonstrated competence, and fair assessment. Eliminating bias, nepotism, and discrimination "
        "fosters staff loyalty, unlocks diverse talent, and upholds constitutional equality."
    )
    hints = [
        "How should promotions and training opportunities be allocated in an ethical business: merit or favouritism?",
        "Does equal opportunity mean judging workers on their competence rather than personal connections?",
        "Equal opportunity provides access to promotions and training based on transparent, merit-based criteria.",
    ]
    misconceptions = [
        "believing_nepotism_is_acceptable_in_commercial_companies_because_the_owner_can_do_whatever_they_want",
        "confusing_merit_based_equal_opportunity_with_arbitrary_management_patronage",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_ethics_vs_professionalism_quadrant_svg(seed), "diagram_role": "context"},
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_meaning_of_professional_behaviour": q01_meaning_of_professional_behaviour,
    "02_meaning_of_ethical_behaviour": q02_meaning_of_ethical_behaviour,
    "03_differences_between_professionalism_and_ethics": q03_differences_between_professionalism_and_ethics,
    "04_principles_of_ethics_competency": q04_principles_of_ethics_competency,
    "05_principles_of_ethics_integrity_and_honesty": q05_principles_of_ethics_integrity_and_honesty,
    "06_principles_of_ethics_respect_and_dignity": q06_principles_of_ethics_respect_and_dignity,
    "07_principles_of_ethics_objectivity_and_fairness": q07_principles_of_ethics_objectivity_and_fairness,
    "08_principles_of_ethics_confidentiality_and_popia": q08_principles_of_ethics_confidentiality_and_popia,
    "09_principles_of_ethics_transparency_and_full_disclosure": q09_principles_of_ethics_transparency_and_full_disclosure,
    "10_principles_of_ethics_conflict_of_interest_avoidance": q10_principles_of_ethics_conflict_of_interest_avoidance,
    "11_principles_of_ethics_caring_and_social_responsibility": q11_principles_of_ethics_caring_and_social_responsibility,
    "12_principles_of_ethics_environmental_sustainability": q12_principles_of_ethics_environmental_sustainability,
    "13_theories_of_ethics_consequentialist_theory": q13_theories_of_ethics_consequentialist_theory,
    "14_theories_of_ethics_common_good_approach": q14_theories_of_ethics_common_good_approach,
    "15_theories_of_ethics_rights_approach": q15_theories_of_ethics_rights_approach,
    "16_comparative_analysis_three_ethical_theories": q16_comparative_analysis_three_ethical_theories,
    "17_decision_making_good_vs_bad_decisions_distinction": q17_decision_making_good_vs_bad_decisions_distinction,
    "18_good_business_decisions_characteristics_and_examples": q18_good_business_decisions_characteristics_and_examples,
    "19_bad_business_decisions_characteristics_and_consequences": q19_bad_business_decisions_characteristics_and_consequences,
    "20_professional_business_practice_fair_wages_and_bcea": q20_professional_business_practice_fair_wages_and_bcea,
    "21_professional_business_practice_overtime_and_leave": q21_professional_business_practice_overtime_and_leave,
    "22_professional_business_practice_safe_dignified_environment": q22_professional_business_practice_safe_dignified_environment,
    "23_professional_business_practice_quality_goods_and_standards": q23_professional_business_practice_quality_goods_and_standards,
    "24_professional_business_practice_intellectual_property_respect": q24_professional_business_practice_intellectual_property_respect,
    "25_professional_business_practice_equal_opportunity_access": q25_professional_business_practice_equal_opportunity_access,
}

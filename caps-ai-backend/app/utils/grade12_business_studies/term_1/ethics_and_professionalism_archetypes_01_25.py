"""Grade 12 Business Studies - Term 1 - Topic 7: Ethics and professionalism.
Archetypes 01 to 25: Foundations of Ethics & Professionalism, King IV Governance, and Unethical Practices.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- Dynamic seed variance in diagram specs
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Dict

from .ethics_and_professionalism_common import (
    ETHICS_SCENARIOS,
    build_king_iv_governance_quadrant_svg,
    build_ethics_vs_professionalism_venn_svg,
    build_unethical_practices_remediation_matrix_svg,
    make_6pillar_question,
)


def generate_archetype_01(seed: int) -> Dict[str, Any]:
    """01_meaning_of_ethical_behaviour"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"At {scen['name']} in {scen['location']}, management reviews its corporate code of conduct. "
        f"What is the precise definition of 'ethical behaviour' in South African business practice?"
    )
    options = [
        "Acting according to a set of moral values and principles of right and wrong that are acceptable to society and within set business codes",
        "Maximizing short-term quarterly profits regardless of statutory environmental laws or labor standards",
        "Following arbitrary instructions of senior directors even if such commands infringe upon criminal statutes",
        "Imposing inflated prices on captive consumer markets during severe national economic emergencies",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_ethics_vs_professionalism_venn_svg(seed, highlight_zone="ethics")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-01-{seed % 1000:03d}",
        "caption": "Conceptual Definition: Business Ethics & Moral Codes",
    }

    return make_6pillar_question(
        subskill_id="01_meaning_of_ethical_behaviour",
        title="The Meaning & Foundation of Ethical Behaviour in Business",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Ethical behaviour refers to acting in accordance with a set of moral values and principles of right and wrong "
            "that are acceptable to society, guiding business decisions and operations honestly and fairly."
        ),
        hints=[
            "Recall the moral compass guiding businesses between right and wrong.",
            "Ethics reflects societal values and moral acceptability.",
            "Acting within morally acceptable values and principles of right and wrong defines ethical behaviour.",
        ],
        marking_schema=[
            {"point": "Define ethical behaviour as acting according to morally acceptable values", "marks": 1},
            {"point": "Cite adherence to principles of right and wrong within business codes", "marks": 1},
        ],
        misconception_tags=["ethics_as_mere_profit_maximization", "subjective_morality_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_02(seed: int) -> Dict[str, Any]:
    """02_meaning_of_professional_behaviour"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Managing Director {scen['managing_director']} emphasizes workplace professionalism among all employees at {scen['name']}. "
        f"What is the comprehensive meaning of 'professional behaviour' in the corporate environment?"
    )
    options = [
        "Upholding internationally accepted standards, competence, respectful communication, punctuality, appropriate appearance, and confidentiality",
        "Dressing in designer formal suits while refusing to complete assigned operational tasks or cooperate with colleagues",
        "Prioritizing personal private phone calls and social media browsing during paid working hours",
        "Sharing confidential customer credit ratings and commercial financial records with external acquaintances",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_ethics_vs_professionalism_venn_svg(seed, highlight_zone="professionalism")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-02-{seed % 1000:03d}",
        "caption": "Conceptual Definition: Workplace Professionalism & Standards",
    }

    return make_6pillar_question(
        subskill_id="02_meaning_of_professional_behaviour",
        title="The Meaning & Scope of Professional Behaviour in the Workplace",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Professionalism describes the expected standards, conduct, and levels of competence that businesses and society have "
            "of individuals in the workplace, encompassing appearance, etiquette, communication, punctuality, loyalty, and skill."
        ),
        hints=[
            "Professionalism covers how an individual employee conducts themselves on the job.",
            "Consider competence, work ethic, punctuality, appearance, and confidentiality.",
            "Adhering to expected conduct, competence, punctuality, and confidentiality constitutes professionalism.",
        ],
        marking_schema=[
            {"point": "Define professionalism as expected standards of conduct and competence", "marks": 1},
            {"point": "Enumerate dimensions: appearance, communication, etiquette, punctuality, and skill", "marks": 1},
        ],
        misconception_tags=["professionalism_as_mere_clothing", "conduct_without_competence_error"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_03(seed: int) -> Dict[str, Any]:
    """03_differences_ethical_vs_professional"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Which statement correctly captures the essential difference between ETHICAL BEHAVIOUR and PROFESSIONAL BEHAVIOUR "
        f"in South African enterprise management?"
    )
    options = [
        "Ethical behaviour focuses on moral principles of right/wrong governing the actions of the business; professional behaviour focuses on standards of conduct, competence, and appearance demonstrated by employees",
        "Ethical behaviour applies only to junior clerks; professional behaviour applies only to international audit firms",
        "Ethical behaviour means obeying police directives; professional behaviour means earning higher sales commissions",
        "Ethical behaviour forbids advertising products; professional behaviour requires evading value-added taxes",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_ethics_vs_professionalism_venn_svg(seed, highlight_zone="intersection")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-03-{seed % 1000:03d}",
        "caption": "Differentiating Ethics (Business Actions) vs Professionalism (Employee Conduct)",
    }

    return make_6pillar_question(
        subskill_id="03_differences_ethical_vs_professional",
        title="Distinguishing Between Ethical Behaviour and Professional Behaviour",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "The key difference: Ethics refers to the moral code of right and wrong guiding business actions and decisions, "
            "whereas professionalism refers to the standards of conduct, etiquette, competence, and appearance displayed by employees."
        ),
        hints=[
            "Who does each concept primarily characterize in business?",
            "Ethics governs the moral actions of the business; professionalism governs the conduct of employees.",
            "Ethics is the moral compass of the firm; professionalism is the conduct and competence of employees.",
        ],
        marking_schema=[
            {"point": "Differentiate ethical behaviour as moral principles guiding the business", "marks": 1},
            {"point": "Differentiate professional behaviour as standards of conduct displayed by employees", "marks": 1},
        ],
        misconception_tags=["ethics_professionalism_synonym_fallacy", "scope_inversion_error"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_04(seed: int) -> Dict[str, Any]:
    """04_examples_ethical_business_conduct"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Which scenario at {scen['name']} illustrates ETHICAL business conduct in alignment with South African national standards?"
    )
    options = [
        "Transparently communicating the truth during an operational crisis, honoring customer warranties, and paying suppliers strictly on agreed dates",
        "Colluding with regional competitors to fix the retail price of essential staple foods",
        "Falsifying customs documentation to avoid paying statutory import tariffs on raw materials",
        "Discharging untreated toxic industrial effluent into municipal wetlands during night hours",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_ethics_vs_professionalism_venn_svg(seed, highlight_zone="ethics")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-04-{seed % 1000:03d}",
        "caption": "Practical Demonstrations of Ethical Business Conduct",
    }

    return make_6pillar_question(
        subskill_id="04_examples_ethical_business_conduct",
        title="Practical Examples of Ethical Business Conduct in Action",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Examples of ethical business behaviour include telling the truth during crises, keeping promises to partners, "
            "fair supplier remuneration, avoiding price-fixing, and protecting the natural environment."
        ),
        hints=[
            "Look for honesty, fairness, transparency, and environmental care.",
            "Collusion, pollution, and tax falsification are unethical acts.",
            "Truthful crisis communication, honoring warranties, and prompt payments exemplify ethical conduct.",
        ],
        marking_schema=[
            {"point": "Identify truthful communication and honoring commitments as ethical conduct", "marks": 1},
            {"point": "Distinguish ethical business actions from illegal or exploitative practices", "marks": 1},
        ],
        misconception_tags=["compliance_vs_ethics_gap", "expediency_over_ethics"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_05(seed: int) -> Dict[str, Any]:
    """05_examples_unethical_business_conduct"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Management at {scen['name']} is scrutinized by statutory regulators. Which operational practice constitutes "
        f"a blatant UNETHICAL business act?"
    )
    options = [
        "Under-declaring taxable corporate revenues to SARS and using deceptive 'bait-and-switch' advertising to mislead consumers",
        "Paying employees overtime wages in compliance with the Basic Conditions of Employment Act",
        "Installing solar photovoltaic energy systems to reduce carbon emissions",
        "Conducting voluntary health check-ups and HIV wellness screenings for factory staff",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_ethics_vs_professionalism_venn_svg(seed, highlight_zone="ethics")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-05-{seed % 1000:03d}",
        "caption": "Identifying Unethical Business Actions & Practices",
    }

    return make_6pillar_question(
        subskill_id="05_examples_unethical_business_conduct",
        title="Identifying & Categorizing Unethical Business Practices",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Unethical business conduct includes tax evasion, false or deceptive advertising, price-fixing cartels, dumping pollutants, "
            "and hiring child labour. Compliant wages and solar installations are positive, ethical practices."
        ),
        hints=[
            "What business actions violate moral codes and statutory honesty?",
            "Think of tax fraud, false advertising, and environmental pollution.",
            "Under-declaring tax revenue and deceptive advertising are unethical business practices.",
        ],
        marking_schema=[
            {"point": "Identify tax under-declaration and deceptive advertising as unethical conduct", "marks": 1},
            {"point": "Differentiate unethical practices from standard compliant operational routines", "marks": 1},
        ],
        misconception_tags=["profit_justifies_unethical_means", "deceptive_marketing_tolerance"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_06(seed: int) -> Dict[str, Any]:
    """06_examples_professional_workplace_conduct"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Which employee action at {scen['name']} represents exemplary PROFESSIONAL workplace conduct?"
    )
    options = [
        "Arriving punctually for shifts, maintaining client confidentiality, communicating respectfully, and taking personal responsibility for errors",
        "Engaging in personal video calls during operational meetings while ignoring customer inquiries",
        "Borrowing company power tools for personal home renovation projects without management authorization",
        "Spreading malicious gossip regarding colleagues' private personal lives across social media networks",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_ethics_vs_professionalism_venn_svg(seed, highlight_zone="professionalism")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-06-{seed % 1000:03d}",
        "caption": "Practical Demonstrations of Professional Employee Conduct",
    }

    return make_6pillar_question(
        subskill_id="06_examples_professional_workplace_conduct",
        title="Exemplary Professional Behaviour in the Corporate Workspace",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Professional employee behaviour includes punctuality, maintaining client confidentiality, polite communication, "
            "effective use of work time, and taking accountability for mistakes."
        ),
        hints=[
            "How does a dedicated, competent professional behave at work?",
            "Look for punctuality, respectful speech, confidentiality, and accountability.",
            "Punctuality, respectful language, confidentiality, and accountability represent professional conduct.",
        ],
        marking_schema=[
            {"point": "Identify punctuality, confidentiality, and respectful communication as professional conduct", "marks": 1},
            {"point": "Distinguish professional conduct from time abuse and asset misuse", "marks": 1},
        ],
        misconception_tags=["casual_workplace_laxity", "denial_of_personal_accountability"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_07(seed: int) -> Dict[str, Any]:
    """07_examples_unprofessional_workplace_conduct"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"A line supervisor at {scen['name']} routinely screams insults at junior operators, takes extended two-hour lunch breaks, "
        f"and uses the business delivery vehicle for personal weekend holidays. How is this conduct classified?"
    )
    options = [
        "Unprofessional workplace behaviour violating expected standards of conduct, etiquette, and time discipline",
        "An effective strategic management approach that drives maximum operational productivity",
        "A recognized statutory right under the Basic Conditions of Employment Act",
        "An innovative intensive market penetration strategy designed to capture market share",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_ethics_vs_professionalism_venn_svg(seed, highlight_zone="professionalism")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-07-{seed % 1000:03d}",
        "caption": "Identifying Unprofessional Employee Misconduct",
    }

    return make_6pillar_question(
        subskill_id="07_examples_unprofessional_workplace_conduct",
        title="Identifying & Addressing Unprofessional Employee Behaviour",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Unprofessional behaviour by employees involves rude communication, abuse of work time (tardiness, extended breaks), "
            "unauthorized use of business resources, and creating a toxic work environment."
        ),
        hints=[
            "Does verbal abuse, extended lunch breaks, and vehicle misuse meet professional workplace standards?",
            "These represent personal employee misconduct violating professional conduct codes.",
            "Screaming insults, abusing time, and misusing assets represent unprofessional behaviour.",
        ],
        marking_schema=[
            {"point": "Classify verbal abuse, extended breaks, and asset misuse as unprofessional behaviour", "marks": 1},
            {"point": "Explain negative consequences on workplace morale and operational standards", "marks": 1},
        ],
        misconception_tags=["authoritarianism_confused_with_professionalism", "resource_misuse_normalization"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_08(seed: int) -> Dict[str, Any]:
    """08_king_iv_code_overview_governance"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"What is the primary objective of the King IV Code on Corporate Governance developed in South Africa, "
        f"and what standard does it demand from boards of directors at enterprises like {scen['name']}?"
    )
    options = [
        "To establish ethical and effective leadership to achieve good performance, effective control, sustainability, and trust",
        "To mandate that all South African businesses convert into state-owned departmental entities",
        "To replace the South African legal court system with informal corporate boardroom tribunals",
        "To eliminate all shareholder voting rights and declare executive directors immune from civil prosecution",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-08-{seed % 1000:03d}",
        "caption": "King IV Code: Ethical & Effective Leadership Mandate",
    }

    return make_6pillar_question(
        subskill_id="08_king_iv_code_overview_governance",
        title="The King IV Code: Corporate Governance & Ethical Leadership",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "The King IV Code defines corporate governance as the exercise of ethical and effective leadership by governing bodies "
            "to achieve four core governance outcomes: ethical culture, good performance, effective control, and legitimacy/trust."
        ),
        hints=[
            "Recall the work of former High Court Judge Mervyn King and the King Committee.",
            "What are the core governance outcomes demanded of company boards?",
            "King IV mandates ethical and effective leadership to achieve sustainability, control, and trust.",
        ],
        marking_schema=[
            {"point": "Define corporate governance under King IV as ethical and effective leadership", "marks": 1},
            {"point": "State governance outcomes: good performance, effective control, sustainability, trust", "marks": 1},
        ],
        misconception_tags=["king_code_as_mere_red_tape", "governance_without_ethics_illusion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_09(seed: int) -> Dict[str, Any]:
    """09_king_code_principle_transparency"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"How should {scen['name']} practically apply the King Code principle of TRANSPARENCY to improve "
        f"ethical business conduct and corporate governance?"
    )
    options = [
        "Ensure business decisions, staffing processes, and audited financial statements are openly accessible to shareholders and stakeholders",
        "Conduct secret board meetings in foreign jurisdictions and hide company debt in unlisted shadow accounts",
        "Refuse to provide shareholders with details of voting rights before the Annual General Meeting (AGM)",
        "Shred independent external forensic audit reports before tax authorities inspect company ledgers",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="transparency")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-09-{seed % 1000:03d}",
        "caption": "King Code Principle: Transparency in Decision-Making & Reporting",
    }

    return make_6pillar_question(
        subskill_id="09_king_code_principle_transparency",
        title="King Code Application: Transparency in Business Governance",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Transparency requires businesses to operate openly, ensuring decisions and staffing processes are clear, "
            "audited financial reports are accessible, and voting rights are disclosed to shareholders prior to AGMs."
        ),
        hints=[
            "What does 'transparency' mean in corporate governance?",
            "Hiding nothing from shareholders, investors, and the public.",
            "Open decision-making, clear staffing policies, and publishing audited reports fulfill transparency.",
        ],
        marking_schema=[
            {"point": "Explain application of transparency as open, clear communication of decisions", "marks": 1},
            {"point": "Highlight disclosure of audited financials and shareholder voting rights before AGMs", "marks": 1},
        ],
        misconception_tags=["selective_transparency_fallacy", "confidentiality_vs_transparency_blur"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_10(seed: int) -> Dict[str, Any]:
    """10_king_code_principle_accountability"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Which governance action best demonstrates that the board of directors at {scen['name']} has operationalized "
        f"the King Code principle of ACCOUNTABILITY?"
    )
    options = [
        "Appointing independent internal and external auditors, taking responsibility for decisions, and presenting accurate annual reports at the AGM",
        "Blaming junior warehouse staff whenever executive quarterly financial forecasts are not met",
        "Refusing to communicate with external institutional shareholders regarding annual losses",
        "Allowing executive directors to borrow unlimited interest-free company loans without board approval",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="accountability")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-10-{seed % 1000:03d}",
        "caption": "King Code Principle: Accountability & Audit Oversight",
    }

    return make_6pillar_question(
        subskill_id="10_king_code_principle_accountability",
        title="King Code Application: Accountability & Independent Audit Oversight",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Accountability means governing bodies must be answerable for their decisions and performance, appointing independent "
            "auditors, maintaining clear delegations of authority, and presenting truthful annual reports to shareholders at AGMs."
        ),
        hints=[
            "Accountability requires taking ownership of decisions and results.",
            "Consider independent auditors and transparent annual reporting at the AGM.",
            "Independent audits, taking responsibility for actions, and presenting accurate reports fulfill accountability.",
        ],
        marking_schema=[
            {"point": "Explain accountability as taking ownership and answerability for decisions", "marks": 1},
            {"point": "Cite appointment of independent auditors and truthful reporting at AGMs", "marks": 1},
        ],
        misconception_tags=["deflecting_board_responsibility", "rubber_stamp_auditing_error"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_11(seed: int) -> Dict[str, Any]:
    """11_king_code_principle_responsibility"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"To fulfill the King Code principle of RESPONSIBILITY at {scen['name']}, which strategic program "
        f"should Managing Director {scen['managing_director']} establish?"
    )
    options = [
        "Developing environmental remedial initiatives to curb pollution and funding community educational and health development projects",
        "Constructing luxury executive golf courses using funds dedicated to worker safety training",
        "Lobbying local government to allow unmonitored chemical discharge into public rivers",
        "Mandating that local community members pay toll fees to walk past the business factory premises",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="responsibility")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-11-{seed % 1000:03d}",
        "caption": "King Code Principle: Environmental & Social Responsibility",
    }

    return make_6pillar_question(
        subskill_id="11_king_code_principle_responsibility",
        title="King Code Application: Social & Ecological Responsibility",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Responsibility under King IV reflects the duty of the business toward society and the natural environment, "
            "developing programs to protect community wellbeing, reduce pollution, and advance sustainable development."
        ),
        hints=[
            "Responsibility focuses on the company's impact on society and the environment.",
            "Look for community development and environmental protection programs.",
            "Environmental remedial initiatives and community upliftment demonstrate responsibility.",
        ],
        marking_schema=[
            {"point": "Define responsibility as corporate duty toward community and natural environment", "marks": 1},
            {"point": "Recommend environmental remedial programs and community upliftment initiatives", "marks": 1},
        ],
        misconception_tags=["narrow_shareholder_primacy", "csr_as_purely_voluntary_favor"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_12(seed: int) -> Dict[str, Any]:
    """12_ways_to_conduct_ethical_business_practice"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Which comprehensive management policy ensures that {scen['name']} conducts professional, responsible, "
        f"ethical, and effective business practice over the long term?"
    )
    options = [
        "Adopting a signed code of conduct, hiring honest accountants, paying fair BCEA wages, paying taxes timeously, and auditing internal controls",
        "Operating on verbal agreements without bookkeeping records and paying employees cash in paper envelopes",
        "Setting prices 100% higher than competitors while cutting product quality standards in half",
        "Retrenching older workers whenever quarterly sales targets fall below speculative forecasts",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-12-{seed % 1000:03d}",
        "caption": "Pillars of Professional, Responsible & Ethical Business Practice",
    }

    return make_6pillar_question(
        subskill_id="12_ways_to_conduct_ethical_business_practice",
        title="Conducting Professional, Responsible & Ethical Business Practice",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Conducting professional and ethical business requires a holistic framework: transparent decision-making, "
            "honest financial officers, regular tax payments, codes of conduct, fair wages (BCEA), performance appraisals, and internal controls."
        ),
        hints=[
            "Approach business ethics holistically.",
            "Consider codes of conduct, honest accounting, fair wages, timely taxes, and internal controls.",
            "Codes of conduct, honest accounting, BCEA wages, and internal audits ensure ethical practice.",
        ],
        marking_schema=[
            {"point": "Enumerate measures: code of conduct, honest accountants, timely tax payments", "marks": 1},
            {"point": "Include fair employee remuneration under BCEA and robust internal controls", "marks": 1},
        ],
        misconception_tags=["fragmented_ethics_view", "checklist_compliance_illusion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_13(seed: int) -> Dict[str, Any]:
    """13_intellectual_property_and_patent_rights"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"A design engineer at {scen['name']} suggests copying a competitor's patented mechanical schematic "
        f"and selling it under a rebranded product label. What is the business's ethical obligation regarding intellectual property?"
    )
    options = [
        "Refrain from stealing competitor ideas or patents, respect intellectual property laws, and develop original internal innovations",
        "Copy the design immediately before the competitor notices and file a pre-emptive fraudulent patent claim",
        "Bribe municipal trademark registrars to cancel the competitor's registered patent protection",
        "Threaten the competitor with economic boycotts if they assert their intellectual property rights",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="fairness")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-13-{seed % 1000:03d}",
        "caption": "Ethical Duty: Respecting Intellectual Property & Patents",
    }

    return make_6pillar_question(
        subskill_id="13_intellectual_property_and_patent_rights",
        title="Intellectual Property Ethics: Respecting Competitor Patents & Copyrights",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses must not start ventures at someone else's expense or copy proprietary ideas, trademarks, or patents. "
            "Respecting intellectual property rights is a vital element of ethical and fair competition."
        ),
        hints=[
            "Is copying a rival's patented technology ethical or legal?",
            "Ethical businesses respect patents and develop their own original products.",
            "Respecting patents and refraining from intellectual property theft is an ethical duty.",
        ],
        marking_schema=[
            {"point": "State ethical obligation to respect competitor patents and intellectual property", "marks": 1},
            {"point": "Prohibit starting business ventures at another firm's expense or copying designs", "marks": 1},
        ],
        misconception_tags=["reverse_engineering_as_patent_theft_excuse", "ip_indifference"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_14(seed: int) -> Dict[str, Any]:
    """14_environmental_stewardship_green_policies"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"How should {scen['name']} embed ethical environmental stewardship into daily operations "
        f"to satisfy modern corporate governance standards?"
    )
    options = [
        "Implement green policies such as paper recycling, safe disposal of industrial waste, energy conservation, and solar power integration",
        "Incinerate plastic waste scrap in open factory courtyard bonfires to save municipal dumping fees",
        "Discharge oily workshop wash water into nearby municipal freshwater lakes",
        "Instruct employees to keep all machinery running continuously overnight to test battery resilience",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="responsibility")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-14-{seed % 1000:03d}",
        "caption": "Environmental Ethics: Green Policies & Waste Reduction",
    }

    return make_6pillar_question(
        subskill_id="14_environmental_stewardship_green_policies",
        title="Environmental Stewardship: Embedding Green Policies in Operations",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Ethical business practice requires taking care of the environment through green policies: recycling paper, "
            "responsible disposal of waste, energy efficiency, clean technology, and minimizing carbon footprints."
        ),
        hints=[
            "What green policies demonstrate ethical environmental responsibility?",
            "Consider recycling, safe waste disposal, and clean energy.",
            "Recycling, safe waste disposal, and renewable solar energy reflect ethical environmental care.",
        ],
        marking_schema=[
            {"point": "Recommend adopting green policies (recycling, responsible waste disposal)", "marks": 1},
            {"point": "Link environmental stewardship to corporate ethical responsibility under King IV", "marks": 1},
        ],
        misconception_tags=["eco_responsibility_as_luxury", "dumping_cost_optimization_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_15(seed: int) -> Dict[str, Any]:
    """15_workplace_equality_and_human_rights"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"In adhering to ethical business standards and the Employment Equity Act (EEA), how must management at {scen['name']} "
        f"treat employees across all operational divisions?"
    )
    options = [
        "Treat all workers equally regardless of race, gender, age, disability, or religion, and offer equal opportunities for career advancement",
        "Reserve senior executive board promotions exclusively for individuals sharing the managing director's religious faith",
        "Pay male technicians 40% higher wages than female technicians performing identical technical assembly work",
        "Bar disabled employees from accessing promotional training courses or entering the administrative building",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="fairness")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-15-{seed % 1000:03d}",
        "caption": "Ethical Workplace Practice: Equality & Non-Discrimination",
    }

    return make_6pillar_question(
        subskill_id="15_workplace_equality_and_human_rights",
        title="Ethical Workplace Standards: Equality, Human Rights & EEA Compliance",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Ethical practice requires treating all employees equally without discrimination based on race, gender, age, or disability, "
            "ensuring fair remuneration (equal pay for work of equal value) and adhering to the EEA."
        ),
        hints=[
            "Recall Section 9 of the Constitution (Equality) and the Employment Equity Act.",
            "Can an employer discriminate based on gender, race, or disability?",
            "Equal treatment and non-discriminatory advancement uphold ethical workplace standards.",
        ],
        marking_schema=[
            {"point": "State ethical duty to treat employees equally without discrimination", "marks": 1},
            {"point": "Ensure compliance with the Employment Equity Act across all tiers", "marks": 1},
        ],
        misconception_tags=["meritocracy_myth_used_for_bias", "gender_inequity_justification"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_16(seed: int) -> Dict[str, Any]:
    """16_customer_service_safety_transparency"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Under ethical consumer relations and the Consumer Protection Act (CPA), how should {scen['name']} "
        f"handle product safety and technical information provided to customers?"
    )
    options = [
        "Supply high-quality, safe goods, disclose all relevant product warnings on labels, and provide clear information for informed decisions",
        "Omit dangerous chemical warnings from packaging to prevent alarming prospective buyers",
        "Refuse to honor statutory 6-month product defect returns by claiming buyer beware (caveat emptor)",
        "Sell expired or contaminated merchandise at full price without informing consumers",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="transparency")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-16-{seed % 1000:03d}",
        "caption": "Consumer Ethics: Product Safety & Transparent Labeling",
    }

    return make_6pillar_question(
        subskill_id="16_customer_service_safety_transparency",
        title="Consumer Ethics: Product Quality, Safety & Honest Disclosure",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses have an ethical duty to supply safe, quality products, disclose ingredients and hazards clearly, "
            "respect consumer rights under the CPA, and enable customers to make informed purchasing choices."
        ),
        hints=[
            "What ethical responsibility does a seller owe to buyers regarding product safety?",
            "Consider honest labeling, hazard disclosures, and CPA warranty compliance.",
            "Supplying safe goods with transparent labeling allows informed consumer decisions.",
        ],
        marking_schema=[
            {"point": "State ethical obligation to provide safe, high-quality products", "marks": 1},
            {"point": "Ensure transparent disclosures and hazard warnings on packaging under CPA", "marks": 1},
        ],
        misconception_tags=["caveat_emptor_overriding_cpa", "safety_warning_omission"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_17(seed: int) -> Dict[str, Any]:
    """17_unethical_practice_unfair_advertising_meaning"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"{scen['name']} publishes newspaper advertisements promising a '50% storewide clearance discount,' "
        f"but sales clerks are instructed to mark up base prices by 60% before applying the discount. "
        f"What type of unethical business practice does this represent?"
    )
    options = [
        "Unfair (deceptive/false) advertising through misleading statements and price misrepresentation",
        "Unprofessional time abuse by retail sales personnel",
        "Rural price gouging in agricultural trading zones",
        "Tax evasion under the Value-Added Tax Act",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-17-{seed % 1000:03d}",
        "caption": "Unethical Practice: Deceptive & Unfair Advertising",
    }

    return make_6pillar_question(
        subskill_id="17_unethical_practice_unfair_advertising_meaning",
        title="Unethical Business Practices: The Meaning of Unfair Advertising",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Unfair (deceptive or false) advertising involves using misleading, exaggerated, or false statements regarding "
            "product features, quality, or discounts, deceiving consumers and distorting market competition."
        ),
        hints=[
            "What is it called when an advertisement uses false or deceptive discount claims?",
            "False or deceptive advertising is known as unfair advertising.",
            "Misleading claims and fake discounts represent unfair advertising.",
        ],
        marking_schema=[
            {"point": "Identify practice as unfair (deceptive/false) advertising", "marks": 1},
            {"point": "Explain misrepresentation of discounts and product claims to deceive consumers", "marks": 1},
        ],
        misconception_tags=["advertising_puffery_vs_fraud", "unethical_advertising_normalization"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_18(seed: int) -> Dict[str, Any]:
    """18_unethical_practice_unfair_advertising_challenges"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"How does engaging in unfair or deceptive advertising pose serious long-term CHALLENGES and risks "
        f"to the commercial viability of {scen['name']}?"
    )
    options = [
        "It destroys customer trust, damages corporate brand reputation, invites sanctions from the Advertising Standards Authority (ASA), and leads to consumer boycotts",
        "It automatically doubles quarterly shareholder dividend payouts and secures state subsidies",
        "It eliminates all production line overheads and reduces employee absenteeism to zero",
        "It provides full legal immunity against all civil claims in the South African High Court",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-18-{seed % 1000:03d}",
        "caption": "Challenges of Unfair Advertising: Loss of Trust & ASA Sanctions",
    }

    return make_6pillar_question(
        subskill_id="18_unethical_practice_unfair_advertising_challenges",
        title="Challenges Posed by Unfair Advertising to Enterprises",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Unfair advertising destroys consumer trust, damages brand reputation, causes customer disloyalty, "
            "and exposes the firm to penalties and mandatory corrective advertising orders from the ASA and National Consumer Commission."
        ),
        hints=[
            "What happens when customers discover they were lied to in advertisements?",
            "Consider broken customer trust, reputational ruin, and ASA sanctions.",
            "Loss of consumer trust, brand damage, and ASA sanctions are major challenges.",
        ],
        marking_schema=[
            {"point": "Explain destruction of consumer trust and long-term brand reputation damage", "marks": 1},
            {"point": "Cite legal sanctions and corrective orders from Advertising Standards Authority (ASA)", "marks": 1},
        ],
        misconception_tags=["short_term_sales_delusion", "underestimating_reputational_backlash"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_19(seed: int) -> Dict[str, Any]:
    """19_unethical_practice_unfair_advertising_remedies"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"What concrete strategy should {scen['name']} implement to DEAL WITH UNFAIR ADVERTISING and restore "
        f"commercial marketing integrity?"
    )
    options = [
        "Ensure all advertisements adhere to the Advertising Standards Authority (ASA) code, state clear and truthful pricing, and disclose essential product terms",
        "Delete consumer complaint comments from social media pages and threaten dissatisfied buyers with legal defamation suits",
        "Shift from newspaper advertising to unregistered offshore spam email bots",
        "Increase deceptive claims by adding fictitious celebrity endorsements",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-19-{seed % 1000:03d}",
        "caption": "Remediation Strategy: Complying with ASA Advertising Standards",
    }

    return make_6pillar_question(
        subskill_id="19_unethical_practice_unfair_advertising_remedies",
        title="Dealing with Unfair Advertising: ASA Compliance & Truthful Marketing",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses deal with unfair advertising by aligning marketing with the ASA Code of Advertising Practice, "
            "ensuring advertisements are honest, legal, and non-discriminatory, and disclosing all key terms and pricing truthfully."
        ),
        hints=[
            "How does a responsible company ensure its marketing is ethical and fair?",
            "Look for adherence to the Advertising Standards Authority (ASA) and honest pricing disclosures.",
            "Adhering to the ASA code and ensuring transparent product terms rectifies unfair advertising.",
        ],
        marking_schema=[
            {"point": "Recommend compliance with Advertising Standards Authority (ASA) code of conduct", "marks": 1},
            {"point": "Ensure all advertisements disclose complete, truthful product information and pricing", "marks": 1},
        ],
        misconception_tags=["doubling_down_on_deception", "treating_asa_as_optional"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_20(seed: int) -> Dict[str, Any]:
    """20_unethical_practice_rural_pricing_meaning"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"A retail chain operates the only grocery store in a remote village 80 km from the nearest town. "
        f"It charges rural pensioners 60% more for basic maize meal and cooking oil than in urban stores. "
        f"Which specific unethical business practice does this exploit?"
    )
    options = [
        "Unfair pricing of goods in rural areas by exploiting captive, isolated consumers who lack transport alternatives",
        "Sexual harassment in corporate executive boardrooms",
        "Abuse of work time by warehouse logistics drivers",
        "Tax evasion on imported luxury motor vehicles",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=2)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-20-{seed % 1000:03d}",
        "caption": "Unethical Practice: Price Gouging in Captive Rural Markets",
    }

    return make_6pillar_question(
        subskill_id="20_unethical_practice_rural_pricing_meaning",
        title="Unethical Business Practices: Unfair Pricing of Goods in Rural Areas",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Pricing of goods in rural areas becomes an unethical business practice when monopolistic shopkeepers exploit "
            "captive, low-income rural consumers who cannot easily travel to town, charging exorbitant markups on essential commodities."
        ),
        hints=[
            "Consider captive rural consumers who have only one local shop in the village.",
            "What unethical practice charges excessive prices to isolated rural communities?",
            "Exploiting isolated rural villagers through excessive markups constitutes unfair rural pricing.",
        ],
        marking_schema=[
            {"point": "Identify practice as unfair pricing of goods in rural areas", "marks": 1},
            {"point": "Explain exploitation of captive consumers lacking transport alternatives", "marks": 1},
        ],
        misconception_tags=["rural_markup_justified_as_pure_freight", "captive_market_abuse_denial"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_21(seed: int) -> Dict[str, Any]:
    """21_unethical_practice_rural_pricing_challenges"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"What serious commercial and social CHALLENGES arise when a business exploits rural consumers "
        f"through exorbitant pricing in isolated South African districts?"
    )
    options = [
        "Customer disloyalty, sales decline as villagers pool transport to buy in bulk in distant towns, and risks of Competition Commission investigations",
        "Guaranteed expansion into international export markets across Europe",
        "An immediate upgrade to Level 1 BBBEE contributor status",
        "Automatic exemption from all corporate tax filing requirements with SARS",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=2)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-21-{seed % 1000:03d}",
        "caption": "Challenges of Rural Price Gouging: Customer Disloyalty & Scrutiny",
    }

    return make_6pillar_question(
        subskill_id="21_unethical_practice_rural_pricing_challenges",
        title="Challenges Posed by Unfair Pricing in Rural Markets",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Unfair rural pricing leads to intense customer disloyalty, community resentment, declining sales (as consumers pool transport "
            "to buy from urban competitors), and potential prosecution for excessive pricing under the Competition Act."
        ),
        hints=[
            "How do rural consumers react over time to price gouging?",
            "They pool transport to buy in towns, boycott the store, and lodge complaints.",
            "Customer disloyalty, urban bulk-buying bypass, and regulatory scrutiny challenge rural gougers.",
        ],
        marking_schema=[
            {"point": "Explain customer resentment and disloyalty in rural communities", "marks": 1},
            {"point": "Cite sales loss as consumers pool transport to purchase in urban centers", "marks": 1},
        ],
        misconception_tags=["permanent_captive_market_myth", "underestimating_rural_consumer_agency"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_22(seed: int) -> Dict[str, Any]:
    """22_unethical_practice_rural_pricing_remedies"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Which practical recommendation enables {scen['name']} to DEAL WITH PRICING IN RURAL AREAS "
        f"responsibly while maintaining operational commercial sustainability?"
    )
    options = [
        "Charge fair market-related prices, collaborate with regional suppliers to share delivery logistics costs, and buy bulk to lower transport fees",
        "Threaten local spaza shop owners with violence if they sell products at lower prices",
        "Bribe municipal police officers to establish road blockades preventing rural residents from traveling to town",
        "Sell spoiled, expired foodstuffs to rural villagers while sending fresh products to urban centers",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=2)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-22-{seed % 1000:03d}",
        "caption": "Remediation Strategy: Fair Pricing & Shared Rural Logistics",
    }

    return make_6pillar_question(
        subskill_id="22_unethical_practice_rural_pricing_remedies",
        title="Dealing with Pricing in Rural Areas: Shared Logistics & Fair Pricing",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses address rural pricing challenges by charging fair, market-related prices, investigating cost-effective "
            "transport, sharing bulk delivery logistics with other shop owners, and avoiding predatory monopoly pricing."
        ),
        hints=[
            "How can a distributor keep rural prices fair and affordable?",
            "Look for shared transport logistics, bulk buying, and fair market-related margins.",
            "Charging fair prices and sharing bulk delivery logistics resolves rural pricing challenges.",
        ],
        marking_schema=[
            {"point": "Recommend charging fair, market-related prices in rural areas", "marks": 1},
            {"point": "Suggest shared transport logistics and bulk deliveries with suppliers to reduce costs", "marks": 1},
        ],
        misconception_tags=["rural_monopoly_fatalism", "inevitable_high_markup_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_23(seed: int) -> Dict[str, Any]:
    """23_unethical_practice_tax_evasion_meaning"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"The financial accountant at {scen['name']} maintains two sets of accounting ledgers: one showing true commercial revenues "
        f"and another submitted to the South African Revenue Service (SARS) concealing 40% of cash sales. "
        f"Which illegal, unethical practice does this constitute?"
    )
    options = [
        "Tax evasion (unlawful, deliberate falsification and non-declaration of tax liability to SARS)",
        "Tax avoidance (lawful utilization of tax legislation allowances to minimize tax liability)",
        "Unprofessional abuse of work time by accounting interns",
        "Market penetration through aggressive discounting of retail commodities",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=3)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-23-{seed % 1000:03d}",
        "caption": "Unethical Practice: Illegal Tax Evasion vs Lawful Avoidance",
    }

    return make_6pillar_question(
        subskill_id="23_unethical_practice_tax_evasion_meaning",
        title="Unethical Business Practices: The Meaning of Tax Evasion",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Tax evasion is the illegal, deliberate non-payment or under-declaration of tax liabilities to SARS through fraud, "
            "falsified records, or undeclared cash revenues. It is a serious criminal offense."
        ),
        hints=[
            "Is keeping a double set of books to hide income from SARS legal or illegal?",
            "Distinguish lawful tax planning under statutory allowances from fraudulent under-declaration.",
            "Eliminate options describing lawful tax planning or unrelated workplace misconduct.",
        ],
        marking_schema=[
            {"point": "Identify practice as illegal tax evasion", "marks": 1},
            {"point": "Define tax evasion as deliberate, fraudulent under-declaration of tax liability to SARS", "marks": 1},
        ],
        misconception_tags=["tax_evasion_vs_avoidance_confusion", "tax_fraud_as_clever_accounting"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_24(seed: int) -> Dict[str, Any]:
    """24_unethical_practice_tax_evasion_challenges"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"When SARS uncovers widespread tax evasion at an enterprise, what severe CHALLENGES and consequences "
        f"does {scen['name']} confront?"
    )
    options = [
        "Heavy financial penalties (up to 200%), criminal prosecution of directors, severe brand reputational ruin, and loss of commercial credit facilities",
        "Automatic government exemption from paying value-added tax for the subsequent five years",
        "An immediate increase in customer brand loyalty and higher stock market valuations",
        "The permanent cancellation of all employee salary deduction obligations",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=3)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-24-{seed % 1000:03d}",
        "caption": "Challenges of Tax Evasion: Heavy SARS Penalties & Criminal Liability",
    }

    return make_6pillar_question(
        subskill_id="24_unethical_practice_tax_evasion_challenges",
        title="Challenges Posed by Tax Evasion to Business Enterprises",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Tax evasion exposes businesses to severe SARS penalties (understatement penalties up to 200%), criminal prosecution "
            "of directors, frozen bank accounts, loss of business licenses, and catastrophic reputational ruin."
        ),
        hints=[
            "What punitive powers does SARS possess when tax fraud is detected?",
            "Think of heavy fines, criminal charges, asset seizures, and reputational damage.",
            "Heavy penalties, criminal prosecution, and brand destruction challenge tax-evading firms.",
        ],
        marking_schema=[
            {"point": "Cite heavy financial penalties and understatement interest imposed by SARS", "marks": 1},
            {"point": "Explain criminal prosecution of directors and severe corporate reputational ruin", "marks": 1},
        ],
        misconception_tags=["tax_evasion_as_victimless_crime", "sars_enforcement_impotence_myth"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_25(seed: int) -> Dict[str, Any]:
    """25_unethical_practice_tax_evasion_remedies"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"How should {scen['name']} DEAL WITH TAXATION AND TAX COMPLIANCE to ensure transparent, "
        f"lawful business practices?"
    )
    options = [
        "Submit correct tax returns to SARS on time, invoice and record all transactions accurately, and utilize the SARS Voluntary Disclosure Programme if historical omissions exist",
        "Bribe SARS auditing officials to delete outstanding tax assessment notices from government databases",
        "Move all company bank accounts into anonymous cryptocurrencies to avoid financial detection",
        "Discharge all chartered accountants and refuse to cooperate with statutory revenue inspectors",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=3)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-25-{seed % 1000:03d}",
        "caption": "Remediation Strategy: SARS Compliance & Voluntary Disclosure",
    }

    return make_6pillar_question(
        subskill_id="25_unethical_practice_tax_evasion_remedies",
        title="Dealing with Taxation: SARS Compliance & Transparent Invoicing",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses deal with taxation by submitting accurate returns to SARS timeously, keeping audited financial records, "
            "invoicing all transactions properly, staying abreast of tax legislation, and using the Voluntary Disclosure Programme (amnesty) to rectify past errors."
        ),
        hints=[
            "How does an ethical company handle its tax responsibilities with SARS?",
            "Look for timely submission of accurate returns, transparent invoicing, and voluntary disclosure.",
            "Submitting timely returns, accurate invoicing, and applying for voluntary disclosure ensures compliance.",
        ],
        marking_schema=[
            {"point": "Recommend timely submission of accurate tax returns and transparent invoicing", "marks": 1},
            {"point": "Suggest utilizing the SARS Voluntary Disclosure Programme (VDP) to rectify past omissions", "marks": 1},
        ],
        misconception_tags=["tax_evasion_concealment_loop", "voluntary_disclosure_denial"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


# ---------------------------------------------------------------------------
# Registry Map for 01-25
# ---------------------------------------------------------------------------

BUILDERS_01_25 = {
    "01_meaning_of_ethical_behaviour": generate_archetype_01,
    "02_meaning_of_professional_behaviour": generate_archetype_02,
    "03_differences_ethical_vs_professional": generate_archetype_03,
    "04_examples_ethical_business_conduct": generate_archetype_04,
    "05_examples_unethical_business_conduct": generate_archetype_05,
    "06_examples_professional_workplace_conduct": generate_archetype_06,
    "07_examples_unprofessional_workplace_conduct": generate_archetype_07,
    "08_king_iv_code_overview_governance": generate_archetype_08,
    "09_king_code_principle_transparency": generate_archetype_09,
    "10_king_code_principle_accountability": generate_archetype_10,
    "11_king_code_principle_responsibility": generate_archetype_11,
    "12_ways_to_conduct_ethical_business_practice": generate_archetype_12,
    "13_intellectual_property_and_patent_rights": generate_archetype_13,
    "14_environmental_stewardship_green_policies": generate_archetype_14,
    "15_workplace_equality_and_human_rights": generate_archetype_15,
    "16_customer_service_safety_transparency": generate_archetype_16,
    "17_unethical_practice_unfair_advertising_meaning": generate_archetype_17,
    "18_unethical_practice_unfair_advertising_challenges": generate_archetype_18,
    "19_unethical_practice_unfair_advertising_remedies": generate_archetype_19,
    "20_unethical_practice_rural_pricing_meaning": generate_archetype_20,
    "21_unethical_practice_rural_pricing_challenges": generate_archetype_21,
    "22_unethical_practice_rural_pricing_remedies": generate_archetype_22,
    "23_unethical_practice_tax_evasion_meaning": generate_archetype_23,
    "24_unethical_practice_tax_evasion_challenges": generate_archetype_24,
    "25_unethical_practice_tax_evasion_remedies": generate_archetype_25,
}

SUBSKILLS_01_25 = list(BUILDERS_01_25.keys())

"""Grade 12 Business Studies - Term 3 - Topic 3: Human rights inclusivity & environmental issues.
Archetypes 01 to 25: Constitutional Rights, Economic & Social Rights, and Diversity Dimensions.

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

from .human_rights_inclusivity_common import (
    WORKPLACE_SCENARIOS,
    build_human_rights_framework_pillars_svg,
    build_diversity_management_wheel_svg,
    make_6pillar_question,
)


def generate_archetype_01(seed: int) -> Dict[str, Any]:
    """01_constitutional_human_rights_framework"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"At {scen['name']} in {scen['location']}, management has initiated an audit of its employment policies "
        f"against Chapter 2 of the Constitution of the Republic of South Africa (Act 108 of 1996). "
        f"Which core principle forms the foundational basis of constitutional human rights in the South African workplace?"
    )
    options = [
        "Human rights are universal entitlements grounded in dignity, equality, fairness, and mutual respect for all individuals",
        "Human rights are employer-granted privileges conditional upon meeting quarterly productivity benchmarks",
        "Human rights apply exclusively to permanent white-collar executive management and technical specialists",
        "Human rights allow employers to unilaterally waive fair labour standards during high-demand peak trading seasons",
    ]
    correct_idx = 0
    # Shuffle options deterministically
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(correct_idx)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="civil")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-01-{seed % 1000:03d}",
        "caption": "Constitutional Pillars of Workplace Human Rights",
    }

    return make_6pillar_question(
        subskill_id="01_constitutional_human_rights_framework",
        title="Constitutional Workplace Human Rights Framework",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Human rights are universal, inalienable entitlements enshrined in the Bill of Rights (Act 108 of 1996). "
            "They apply to every human being regardless of status, based on human dignity, equality, and fairness."
        ),
        hints=[
            "Recall Chapter 2 of the South African Constitution (Bill of Rights).",
            "Consider whether human rights can be forfeited or earned through work output.",
            "Human rights are universal entitlements grounded in fundamental human dignity and equality.",
        ],
        marking_schema=[
            {"point": "Identify constitutional foundation of workplace human rights", "marks": 1},
            {"point": "Recognize universality grounded in dignity and equality", "marks": 1},
        ],
        misconception_tags=["conditional_rights_fallacy", "privilege_vs_right_confusion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_02(seed: int) -> Dict[str, Any]:
    """02_workplace_privacy_medical_records"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"A line supervisor at {scen['name']} discovers an employee's confidential medical report showing "
        f"chronic health conditions and shares the details with colleagues in the staff canteen. "
        f"Evaluate the supervisor's actions in terms of South African workplace human rights."
    )
    options = [
        "The supervisor committed a severe violation of the employee's constitutional right to privacy and medical confidentiality",
        "The supervisor acted correctly because colleagues have an inherent right to know all peer medical details",
        "The supervisor's disclosure is legally required under standard production line workflow procedures",
        "The supervisor acted lawfully provided the employee was absent from work for more than three consecutive days",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="civil")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-02-{seed % 1000:03d}",
        "caption": "Workplace Privacy & Confidentiality Safeguards",
    }

    return make_6pillar_question(
        subskill_id="02_workplace_privacy_medical_records",
        title="Workplace Right to Privacy & Health Confidentiality",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "The right to privacy protects personal information and medical status (including HIV/AIDS or chronic illnesses). "
            "Disclosing employee medical data without written consent violates constitutional privacy rights and POPIA."
        ),
        hints=[
            "Consider the constitutional right to privacy regarding sensitive health information.",
            "Can an employer or supervisor share health data in social or public workplace spaces?",
            "Medical records must remain strictly confidential between employee and designated medical personnel.",
        ],
        marking_schema=[
            {"point": "Identify violation of the constitutional right to privacy", "marks": 1},
            {"point": "Explain employer duty of medical record confidentiality", "marks": 1},
        ],
        misconception_tags=["public_health_overreach", "privacy_breach_tolerance"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_03(seed: int) -> Dict[str, Any]:
    """03_dignity_respect_workplace_communication"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"At {scen['name']}, a senior manager screams derogatory insults at junior operators in front of peers "
        f"and forces an administrative clerk to perform humiliating physical chores outside their scope. "
        f"Which workplace human right is directly infringed by this management behavior?"
    )
    options = [
        "The right to human dignity and respectful treatment in the workplace",
        "The right to collective bargaining and annual wage reviews",
        "The right to access audited company annual financial statements",
        "The right to form political study committees during operational shifts",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="civil")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-03-{seed % 1000:03d}",
        "caption": "Safeguarding Human Dignity in Workplace Operations",
    }

    return make_6pillar_question(
        subskill_id="03_dignity_respect_workplace_communication",
        title="Dignity & Respect in Workplace Communication",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Dignity requires employers to value employees regardless of socioeconomic status and never subject them to "
            "embarrassing, abusive, or degrading work or verbal treatment."
        ),
        hints=[
            "Analyze the psychological impact of abusive insults and demeaning chores.",
            "Which right ensures workers are treated with inherent self-worth and polite consideration?",
            "Treating workers with honor and preventing humiliation falls directly under dignity and respect.",
        ],
        marking_schema=[
            {"point": "Identify infringement of right to human dignity", "marks": 1},
            {"point": "Link dignity to respectful workplace communication and non-degrading duties", "marks": 1},
        ],
        misconception_tags=["authoritarian_management_myth", "dignity_dismissal"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_04(seed: int) -> Dict[str, Any]:
    """04_equity_equal_pay_for_equal_work"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"Two quality inspection technicians at {scen['name']} possess identical qualifications and performance ratings, "
        f"yet the male technician earns 30% more salary than his female peer. "
        f"Which statutory principle under the Employment Equity Act (EEA) and workplace human rights is violated?"
    )
    options = [
        "The principle of equity requiring equal remuneration for work of equal value without gender discrimination",
        "The employer prerogative to set arbitrary individual salaries based on personal friendships",
        "The market-clearing rate exception allowing lower pay based on traditional social roles",
        "The corporate confidentiality doctrine forbidding peer salary comparisons",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="civil")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-04-{seed % 1000:03d}",
        "caption": "Workplace Equity & Equal Pay Standards",
    }

    return make_6pillar_question(
        subskill_id="04_equity_equal_pay_for_equal_work",
        title="Workplace Equity: Equal Pay for Work of Equal Value",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Workplace equity guarantees that employees performing work of equal value receive equal pay. "
            "Arbitrary salary disparities based on gender or race violate both Section 6 of the EEA and the constitutional right to equality."
        ),
        hints=[
            "Check what the EEA mandates regarding equal tasks and compensation.",
            "Can gender or race justify a 30% difference for identical qualifications and duties?",
            "The principle is 'equal pay for work of equal value'.",
        ],
        marking_schema=[
            {"point": "Identify violation of workplace equity and equal pay for equal value", "marks": 1},
            {"point": "Reference Employment Equity Act anti-discrimination mandate", "marks": 1},
        ],
        misconception_tags=["gender_wage_gap_justification", "unregulated_wage_discretion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_05(seed: int) -> Dict[str, Any]:
    """05_freedom_of_speech_grievance_channels"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"Workers at {scen['name']} wish to report procedural bottlenecks and unfair treatment by shift coordinators. "
        f"How should the business practically uphold the right to freedom of speech and expression without worker victimization?"
    )
    options = [
        "Establish formal grievance procedures, suggestion boxes, and elected worker representative forums",
        "Discharge any worker who voices dissatisfaction in quarterly general feedback meetings",
        "Monitor private employee telephone conversations and confiscate all personal communication devices",
        "Instruct line managers to refuse to receive or record any workplace grievance tickets",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="civil")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-05-{seed % 1000:03d}",
        "caption": "Open Workplace Communication & Grievance Channels",
    }

    return make_6pillar_question(
        subskill_id="05_freedom_of_speech_grievance_channels",
        title="Freedom of Speech & Grievance Mechanisms",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses uphold freedom of speech by providing open communication channels, grievance boxes, and elected "
            "worker representatives, ensuring workers express opinions without fear of victimisation or dismissal."
        ),
        hints=[
            "How do ethical businesses facilitate two-way communication?",
            "Workers need secure platforms to raise concerns without fear of retaliation.",
            "Suggestion boxes, grievance committees, and worker forums safeguard freedom of expression.",
        ],
        marking_schema=[
            {"point": "Recommend grievance boxes and worker representation channels", "marks": 1},
            {"point": "Emphasize protection from victimization for expressing workplace opinions", "marks": 1},
        ],
        misconception_tags=["victimization_of_whistleblowers", "unilateral_speech_suppression"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_06(seed: int) -> Dict[str, Any]:
    """06_access_to_information_transparency"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"An employee at {scen['name']} submits a formal request to inspect their signed employment contract, "
        f"company leave policies, and the business's planned Corporate Social Investment (CSI) community projects. "
        f"What is the business's legal and ethical obligation regarding access to information?"
    )
    options = [
        "Provide reasonable access to relevant contracts, policies, labour acts, and CSI project briefings",
        "Refuse all requests because internal policies are trade secrets concealed from all staff",
        "Subject the employee to disciplinary sanctions for requesting employment documents",
        "Require the employee to pay substantial administrative fees before viewing their own contract",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="civil")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-06-{seed % 1000:03d}",
        "caption": "Access to Workplace Information & Transparency",
    }

    return make_6pillar_question(
        subskill_id="06_access_to_information_transparency",
        title="Access to Information & Workplace Transparency",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Workers have the constitutional right to access information that affects their work, including employment contracts, "
            "labour regulations (BCEA/EEA/SDA), internal policies, and CSI initiatives that impact them."
        ),
        hints=[
            "Consider Promotion of Access to Information Act (PAIA) and basic workplace human rights.",
            "Are employees entitled to see the rules and contracts that bind their own employment?",
            "Transparency about policies, contracts, and CSI is a constitutional requirement.",
        ],
        marking_schema=[
            {"point": "Identify employee entitlement to access employment documents and policies", "marks": 1},
            {"point": "Explain corporate obligation of transparency regarding relevant operational information", "marks": 1},
        ],
        misconception_tags=["information_hoarding_error", "contract_concealment_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_07(seed: int) -> Dict[str, Any]:
    """07_safety_protection_of_life_ohsa"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"At {scen['name']}, workers in hazardous sections are required to operate high-temperature machinery "
        f"without heat-resistant gloves, safety goggles, or emergency cut-off switches. "
        f"Which statutory duty under the Occupational Health and Safety Act (OHSA) has the employer violated?"
    )
    options = [
        "The duty to provide a safe, risk-free working environment equipped with appropriate protective gear",
        "The right to delegate all physical safety costs directly to hourly contracted operators",
        "The discretion to substitute verbal warnings for mandatory physical protective equipment",
        "The authority to ignore machine safety standards during rush delivery cycles",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="civil")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-07-{seed % 1000:03d}",
        "caption": "Occupational Health and Safety Protection Mandate",
    }

    return make_6pillar_question(
        subskill_id="07_safety_protection_of_life_ohsa",
        title="Safety, Security & Protection of Life in the Workplace",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Under OHSA and the constitutional right to safety, employers are legally obligated to maintain safe machinery, "
            "provide adequate Personal Protective Equipment (PPE) at no cost, and eliminate workplace hazards."
        ),
        hints=[
            "Recall employer obligations under the Occupational Health and Safety Act (OHSA).",
            "Can an employer force employees into unshielded dangerous machinery?",
            "Employers must provide free PPE and maintain safe, compliant working equipment.",
        ],
        marking_schema=[
            {"point": "Identify violation of duty to provide safe environment and free PPE", "marks": 1},
            {"point": "Cite compliance with Occupational Health and Safety Act", "marks": 1},
        ],
        misconception_tags=["cost_cutting_safety_compromise", "ppe_cost_shifting"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_08(seed: int) -> Dict[str, Any]:
    """08_economic_rights_forced_labour_choice"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"The managing director of {scen['name']} confiscates workers' national ID documents and locks factory exits, "
        f"threatening to withhold accrued wages if workers resign or choose alternative employment. "
        f"Which fundamental economic right of workers is being violated?"
    )
    options = [
        "Freedom from forced labour and the right to freely choose one's trade, occupation, or profession",
        "The right of the employer to enforce servitude through financial retention",
        "The managerial prerogative to hold personal identity documents as security deposits",
        "The right to enforce indefinite overtime without employee consent during peak quarters",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="economic")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-08-{seed % 1000:03d}",
        "caption": "Economic Freedom: Protection Against Forced Labour",
    }

    return make_6pillar_question(
        subskill_id="08_economic_rights_forced_labour_choice",
        title="Economic Rights: Freedom from Forced Labour & Choice of Work",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Section 13 and Section 22 of the Constitution guarantee freedom from forced labour and the right to freely choose "
            "an occupation. Confiscating documents and coercing continued labour is illegal human trafficking and forced labour."
        ),
        hints=[
            "Can an employer forcibly hold an employee against their will?",
            "Check the constitutional prohibition against servitude and forced labour.",
            "Every worker has the inalienable economic right to freely choose and terminate work according to law.",
        ],
        marking_schema=[
            {"point": "Identify violation of freedom from forced labour", "marks": 1},
            {"point": "Affirm worker right to freely choose and leave employment", "marks": 1},
        ],
        misconception_tags=["forced_retention_myth", "id_confiscation_justification"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_09(seed: int) -> Dict[str, Any]:
    """09_economic_rights_limitation_of_working_hours"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"Under the Basic Conditions of Employment Act (BCEA) and constitutional economic rights, "
        f"which statement correctly defines employee rights regarding working hours and leisure at {scen['name']}?"
    )
    options = [
        "Employees have the right to reasonable limitation of working hours, meal intervals, and weekly rest periods",
        "Employers may demand continuous 18-hour shifts without overtime compensation or meal breaks",
        "Overtime work is entirely compulsory for all staff without any contractual statutory limits",
        "Leisure time and annual leave are discretionary gifts granted only to senior executive directors",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="economic")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-09-{seed % 1000:03d}",
        "caption": "Limitation of Working Hours & Right to Leisure",
    }

    return make_6pillar_question(
        subskill_id="09_economic_rights_limitation_of_working_hours",
        title="Economic Rights: Working Hours Limitation & Leisure",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Economic rights include the right to leisure and reasonable limitation of working hours (maximum 45 ordinary hours "
            "per week, regulated overtime, daily/weekly rest periods under the BCEA)."
        ),
        hints=[
            "Recall the BCEA maximum ordinary hours per week (45 hours).",
            "Are workers entitled to rest periods, meal intervals, and overtime pay?",
            "Limitation of working hours protects physical health and ensures work-life balance.",
        ],
        marking_schema=[
            {"point": "Define economic right to reasonable limitation of working hours", "marks": 1},
            {"point": "Link to BCEA statutory protections and rest periods", "marks": 1},
        ],
        misconception_tags=["unlimited_overtime_fallacy", "leisure_right_denial"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_10(seed: int) -> Dict[str, Any]:
    """10_economic_rights_trade_union_strike"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"A group of technicians at {scen['name']} joins a registered trade union and follows all dispute procedures "
        f"under the Labour Relations Act (LRA) to embark on a protected strike over annual cost-of-living adjustments. "
        f"What protection does the law grant these workers?"
    )
    options = [
        "Workers cannot be dismissed for participating in a protected legal strike and have the right to join unions",
        "The employer may summarily dismiss all striking workers on the first day of picketing",
        "Trade union membership is prohibited for workers who earn above the national minimum wage",
        "The employer can withhold accrued pensions of any employee participating in a legal strike",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="economic")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-10-{seed % 1000:03d}",
        "caption": "Trade Union Rights & Protected Industrial Action",
    }

    return make_6pillar_question(
        subskill_id="10_economic_rights_trade_union_strike",
        title="Economic Rights: Trade Union Membership & Right to Strike",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Section 23 of the Constitution and the LRA guarantee the right to join a trade union and participate in protected "
            "strikes. Dismissing employees for participating in a procedural protected strike constitutes automatically unfair dismissal."
        ),
        hints=[
            "Recall Section 23 of the Bill of Rights (Labour Relations).",
            "Can an employer legally fire workers for engaging in a lawful protected strike?",
            "Workers have constitutional rights to union membership and protected industrial action.",
        ],
        marking_schema=[
            {"point": "Identify constitutional right to join trade unions and strike legally", "marks": 1},
            {"point": "Explain protection against unfair dismissal during protected strike action", "marks": 1},
        ],
        misconception_tags=["strike_dismissal_fallacy", "union_ban_myth"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_11(seed: int) -> Dict[str, Any]:
    """11_social_rights_clean_drinking_water"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"At {scen['name']}, taps in the manufacturing workshop dispense contaminated brown water, "
        f"and management tells workers to bring their own bottled water from home or go thirsty. "
        f"Which social right of employees is the business failing to promote?"
    )
    options = [
        "The social right of all workers to have access to clean, potable drinking water in the workplace",
        "The cultural right to hold traditional ceremonies on company premises",
        "The economic right to bargain collectively for quarterly dividends",
        "The civil right to inspect competitor pricing files",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="economic")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-11-{seed % 1000:03d}",
        "caption": "Provision of Clean Potable Water in the Workplace",
    }

    return make_6pillar_question(
        subskill_id="11_social_rights_clean_drinking_water",
        title="Social Rights: Access to Clean Drinking Water",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Under South African labour standards and social rights, employers must provide free, clean, potable drinking water "
            "readily accessible to all employees across the facility."
        ),
        hints=[
            "Consider the basic social necessities required for human bodily functioning and health.",
            "Is clean water an optional luxury or a non-negotiable workplace requirement?",
            "Every employee has the social right to clean drinking water on site.",
        ],
        marking_schema=[
            {"point": "Identify failure to provide clean, potable drinking water", "marks": 1},
            {"point": "Classify access to clean water as a fundamental workplace social right", "marks": 1},
        ],
        misconception_tags=["water_cost_shifting", "social_rights_trivialization"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_12(seed: int) -> Dict[str, Any]:
    """12_social_rights_skills_development_abet"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"{scen['name']} discovers that 30% of its newly recruited warehouse crew have limited literacy and numeracy. "
        f"How can the business promote their constitutional social rights in alignment with South African national objectives?"
    )
    options = [
        "Incorporate Adult Basic Education and Training (ABET) and accredited learnerships into company training plans",
        "Terminate the contracts of all workers who lack secondary school matric certificates",
        "Reassign illiterate workers to hazardous unpaid overtime duties without instruction",
        "Prohibit employees from attending after-hours community educational classes",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="economic")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-12-{seed % 1000:03d}",
        "caption": "Workplace Skills Development & ABET Programs",
    }

    return make_6pillar_question(
        subskill_id="12_social_rights_skills_development_abet",
        title="Social Rights: Skills Development & ABET Opportunities",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses promote social rights and redress historical educational disadvantages by providing Adult Basic Education "
            "and Training (ABET) and skills development learnerships funded via SETAs."
        ),
        hints=[
            "Recall national skills development priorities for previously disadvantaged employees.",
            "What structured adult education program addresses literacy and numeracy in South Africa?",
            "ABET programs uphold the social right to basic education in the corporate sphere.",
        ],
        marking_schema=[
            {"point": "Recommend implementing Adult Basic Education and Training (ABET)", "marks": 1},
            {"point": "Link basic skills development to promotion of employee social rights", "marks": 1},
        ],
        misconception_tags=["abet_dismissal_bias", "punitive_literacy_firing"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_13(seed: int) -> Dict[str, Any]:
    """13_social_rights_uif_registration_security"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"Management at {scen['name']} deducts 1% from employees' monthly wages for the Unemployment Insurance Fund (UIF) "
        f"but fails to contribute the matching 1% or remit funds to the Department of Employment and Labour. "
        f"How does this omission violate employee social security rights?"
    )
    options = [
        "It unlawfully denies workers safety-net benefits during temporary illness, maternity leave, or retrenchment",
        "It increases the enterprise's BBBEE ownership score by preserving liquid capital",
        "It exempts the company from participating in sectoral wage bargaining chambers",
        "It allows workers to claim double compensation under private medical aid schemes",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="economic")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-13-{seed % 1000:03d}",
        "caption": "Social Security & UIF Statutory Registration",
    }

    return make_6pillar_question(
        subskill_id="13_social_rights_uif_registration_security",
        title="Social Rights: Unemployment Insurance Fund (UIF) & Social Security",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Employers are legally obligated to register workers with the UIF and remit contributions. This provides social security "
            "protection in the event of unemployment, illness, maternity, or adoption leave."
        ),
        hints=[
            "What is the statutory purpose of the Unemployment Insurance Fund (UIF)?",
            "What happens to a worker who is retrenched if their employer never registered them with UIF?",
            "UIF non-compliance deprives workers of their constitutional right to social security.",
        ],
        marking_schema=[
            {"point": "Identify violation of statutory duty to register and remit UIF", "marks": 1},
            {"point": "Explain impact on worker social security during illness or unemployment", "marks": 1},
        ],
        misconception_tags=["uif_tax_confusion", "social_security_optionality"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_14(seed: int) -> Dict[str, Any]:
    """14_social_rights_health_services_wellness"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"To promote the social right to healthcare at {scen['name']}, HR Director {scen['hr_director']} "
        f"proposes an annual corporate wellness campaign. Which initiative directly supports this objective?"
    )
    options = [
        "Establishing an on-site primary clinic offering voluntary health screenings, blood pressure checks, and World AIDS Day awareness",
        "Requiring workers to pay a penalty if they visit a public clinic during their personal leave time",
        "Publishing the medical records of workers with chronic ailments on the staff notice board",
        "Eliminating sick leave allocations to encourage higher factory output rates",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="economic")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-14-{seed % 1000:03d}",
        "caption": "Workplace Health Clinics & Wellness Promotion",
    }

    return make_6pillar_question(
        subskill_id="14_social_rights_health_services_wellness",
        title="Social Rights: Healthcare Promotion & Wellness Campaigns",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses promote social health rights by establishing on-site clinics, providing access to basic health checks, "
            "and commemorating awareness days such as World AIDS Day with voluntary confidential testing."
        ),
        hints=[
            "Think of positive workplace wellness and healthcare support programs.",
            "How do top employers support preventative primary health on site?",
            "On-site clinics and health awareness campaigns promote workers' social right to health.",
        ],
        marking_schema=[
            {"point": "Recommend on-site health clinics and wellness check-ups", "marks": 1},
            {"point": "Include special health events such as World AIDS Day", "marks": 1},
        ],
        misconception_tags=["wellness_as_punishment", "health_right_apathy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_15(seed: int) -> Dict[str, Any]:
    """15_cultural_rights_religious_observance_holidays"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"A Muslim employee at {scen['name']} applies for unpaid leave or a shift swap to observe Eid-ul-Fitr. "
        f"How should the business handle this request to uphold constitutional cultural and religious rights?"
    )
    options = [
        "Accommodate religious observance requests fairly through shift swaps, leave scheduling, or flexible hours",
        "Immediately discipline the worker for adhering to a non-secular calendar",
        "Mandate that all religious observances take place outside ordinary weekend rest hours",
        "Deny the request and enforce punitive overtime on religious holy days",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="cultural")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-15-{seed % 1000:03d}",
        "caption": "Cultural Rights: Religious Observance & Holiday Accommodation",
    }

    return make_6pillar_question(
        subskill_id="15_cultural_rights_religious_observance_holidays",
        title="Cultural Rights: Religious Observance & Holy Day Accommodations",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Cultural and religious rights require businesses to respect diverse beliefs, accommodating holy days through "
            "flexible leave arrangements, shift swaps, and non-discriminatory workplace scheduling."
        ),
        hints=[
            "Check Section 15 of the Constitution (Freedom of religion, belief and opinion).",
            "How should management handle requests for religious holy days?",
            "Reasonable accommodation via shift swaps or leave scheduling respects cultural rights.",
        ],
        marking_schema=[
            {"point": "Recommend accommodating religious holidays through flexible scheduling", "marks": 1},
            {"point": "Uphold constitutional freedom of religion and cultural participation", "marks": 1},
        ],
        misconception_tags=["religious_intolerance_in_business", "rigid_scheduling_dogma"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_16(seed: int) -> Dict[str, Any]:
    """16_cultural_rights_dietary_canteen_accommodation"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"In updating staff canteen facilities at {scen['name']}, which policy best promotes cultural inclusivity "
        f"and mutual respect among a diverse workforce?"
    )
    options = [
        "Provide dedicated food options and preparation protocols accommodating Halaal, Kosher, and vegetarian diets",
        "Enforce a single uniform menu containing pork products for all staff without exception",
        "Prohibit employees from consuming cultural foods anywhere on commercial premises",
        "Charge premium penalty fees to workers who request religious dietary alternatives",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="cultural")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-16-{seed % 1000:03d}",
        "caption": "Cultural Accommodation in Canteen & Dining Services",
    }

    return make_6pillar_question(
        subskill_id="16_cultural_rights_dietary_canteen_accommodation",
        title="Cultural Rights: Dietary Needs in Workplace Canteens",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses promote cultural rights by providing diversified catering in staff canteens (such as Halaal, Kosher, "
            "and vegetarian options) and respecting traditional preparation guidelines."
        ),
        hints=[
            "How does food culture link to religious and cultural identity in South Africa?",
            "What dietary standards accommodate Muslim, Jewish, and vegetarian employees?",
            "Providing Halaal, Kosher, and vegetarian options fosters cultural respect.",
        ],
        marking_schema=[
            {"point": "Recommend providing distinct cultural dietary options (Halaal, Kosher, vegetarian)", "marks": 1},
            {"point": "Explain how catering diversity fosters respect and inclusion", "marks": 1},
        ],
        misconception_tags=["dietary_uniformity_bias", "canteen_cultural_exclusion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_17(seed: int) -> Dict[str, Any]:
    """17_equality_respect_dignity_business_implications"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"Which strategic organizational measure demonstrates that {scen['name']} has fully integrated the implications "
        f"of equality, respect, and dignity into its core business operations?"
    )
    options = [
        "Embedding equality values in the mission statement, enforcing anti-harassment policies, and recognizing exceptional performance",
        "Allowing senior line managers to use disciplinary pay deductions without formal hearings",
        "Restricting promotion pathways exclusively to candidates from one specific ethnic group",
        "Eliminating employee feedback reviews and abolishing workplace equity forums",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_diversity_management_wheel_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-17-{seed % 1000:03d}",
        "caption": "Institutionalizing Equality, Respect & Dignity",
    }

    return make_6pillar_question(
        subskill_id="17_equality_respect_dignity_business_implications",
        title="Implications of Equality, Respect & Dignity for Businesses",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Integrating equality and dignity requires businesses to reflect these values in their mission statement, implement "
            "comprehensive equity/anti-harassment policies, give respectful orders, and recognize employee contributions."
        ),
        hints=[
            "How do foundational values translate into company policy and leadership culture?",
            "Look for systemic integration: mission, policies, anti-harassment, and recognition.",
            "Equality and dignity must be embedded from the mission statement down to daily supervision.",
        ],
        marking_schema=[
            {"point": "Cite inclusion of equality values in mission statement and code of conduct", "marks": 1},
            {"point": "Mention zero-tolerance anti-harassment policies and performance recognition", "marks": 1},
        ],
        misconception_tags=["superficial_compliance_illusion", "dignity_rhetoric_vs_reality"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_18(seed: int) -> Dict[str, Any]:
    """18_diversity_meaning_and_dimensions"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"During an executive briefing at {scen['name']}, HR Director {scen['hr_director']} presents a strategy "
        f"on workplace diversity. What is the precise meaning of 'diversity in the workplace' in South Africa?"
    )
    options = [
        "A workforce comprising individuals of diverse races, genders, ages, cultures, languages, socioeconomic backgrounds, and abilities",
        "A staffing quota focused exclusively on recruiting candidates from a single geographic district",
        "An employment model where every staff member shares identical educational and religious backgrounds",
        "A temporary public relations initiative conducted only during national election cycles",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_diversity_management_wheel_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-18-{seed % 1000:03d}",
        "caption": "Seven Core Dimensions of Workplace Diversity",
    }

    return make_6pillar_question(
        subskill_id="18_diversity_meaning_and_dimensions",
        title="The Meaning & Dimensions of Workplace Diversity",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Diversity in the workplace refers to employing people from different backgrounds, including the seven core dimensions: "
            "poverty/socioeconomic status, race, gender, language, age, culture/religion, and disability."
        ),
        hints=[
            "Recall the 7 dimensions of diversity specified in the South African curriculum.",
            "Does diversity mean uniformity or a rich variety of human backgrounds?",
            "Diversity encompasses race, gender, age, language, culture, socioeconomic status, and disability.",
        ],
        marking_schema=[
            {"point": "Define diversity as workforce representation across diverse backgrounds", "marks": 1},
            {"point": "Enumerate dimensions (race, gender, age, disability, culture, language, poverty)", "marks": 1},
        ],
        misconception_tags=["one_dimensional_diversity", "tokenistic_diversity_view"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_19(seed: int) -> Dict[str, Any]:
    """19_diversity_poverty_socioeconomic_inclusion"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"Many newly hired manual workers at {scen['name']} face extreme household poverty and food insecurity. "
        f"Which practical strategy should the enterprise implement to deal effectively with poverty as a diversity issue?"
    )
    options = [
        "Provide subsidized canteen meals, free work uniforms/PPE, and sponsor community learnerships via SETA grants",
        "Deduct transport fees directly from wages to fund executive management luxury vehicle allowances",
        "Disqualify applicants who live in informal settlements from applying for advertised positions",
        "Prohibit lower-income employees from utilizing company break rooms and sanitation amenities",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_diversity_management_wheel_svg(seed, highlight_dimension="poverty")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-19-{seed % 1000:03d}",
        "caption": "Poverty Accommodation & Socioeconomic Empowerment",
    }

    return make_6pillar_question(
        subskill_id="19_diversity_poverty_socioeconomic_inclusion",
        title="Dealing with Poverty as a Workplace Diversity Issue",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses address poverty by providing subsidized meals, supplying free uniforms/PPE, offering fair living wages, "
            "and investing in SETA-accredited learnerships and Adult Basic Education."
        ),
        hints=[
            "What basic interventions ease immediate financial and physical hardships for poor workers?",
            "Consider subsidized meals, free PPE, fair wages, and learnership opportunities.",
            "Subsidized canteens, free uniforms, and learnerships empower socioeconomically disadvantaged workers.",
        ],
        marking_schema=[
            {"point": "Recommend subsidized meals and free protective clothing/uniforms", "marks": 1},
            {"point": "Suggest SETA learnerships and basic skills training for disadvantaged workers", "marks": 1},
        ],
        misconception_tags=["poverty_stigmatization", "economic_exclusion_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_20(seed: int) -> Dict[str, Any]:
    """20_diversity_race_affirmative_action_eea"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"In compliance with the Employment Equity Act (EEA) and BBBEE legislation, how should {scen['name']} "
        f"address racial diversity when recruiting for senior engineering and managerial vacancies?"
    )
    options = [
        "Implement affirmative action measures giving preference to qualified previously disadvantaged individuals (designated groups)",
        "Advertise vacancies exclusively within exclusive private clubs reserved for one racial demographic",
        "Reject candidates who hold qualifications from Historically Disadvantaged Universities",
        "Maintain existing mono-racial management tiers to prevent cultural adjustment friction",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_diversity_management_wheel_svg(seed, highlight_dimension="race")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-20-{seed % 1000:03d}",
        "caption": "Racial Transformation & Employment Equity Framework",
    }

    return make_6pillar_question(
        subskill_id="20_diversity_race_affirmative_action_eea",
        title="Racial Diversity: Employment Equity & Affirmative Action",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "To address racial diversity, businesses implement affirmative action under the EEA, appointing suitably qualified "
            "candidates from designated groups (Black people, including African, Coloured, Indian, as well as women and people with disabilities)."
        ),
        hints=[
            "What does the Employment Equity Act mandate regarding workplace demographics?",
            "Who are the designated groups entitled to affirmative action in South Africa?",
            "Affirmative action promotes representation of previously disadvantaged racial groups.",
        ],
        marking_schema=[
            {"point": "Recommend implementing affirmative action policies under the EEA", "marks": 1},
            {"point": "Give preferential appointment to qualified candidates from designated groups", "marks": 1},
        ],
        misconception_tags=["reverse_discrimination_myth", "tokenism_vs_genuine_transformation"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_21(seed: int) -> Dict[str, Any]:
    """21_diversity_gender_equal_opportunity"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"{scen['name']} has an executive committee consisting entirely of men. Several senior female managers "
        f"with proven leadership records are repeatedly bypassed for board promotions. "
        f"Which measure should the board take to deal effectively with gender diversity?"
    )
    options = [
        "Set clear numeric targets for female representation in executive leadership and enforce equitable promotion criteria",
        "Declare executive governance roles inherently unsuited to women due to family responsibilities",
        "Offer female candidates lateral administrative transfers with lower salary scales",
        "Abolish maternity and paternity leave to streamline operational attendance rosters",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_diversity_management_wheel_svg(seed, highlight_dimension="gender")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-21-{seed % 1000:03d}",
        "caption": "Gender Equity & Executive Inclusion Strategies",
    }

    return make_6pillar_question(
        subskill_id="21_diversity_gender_equal_opportunity",
        title="Gender Equity & Shattering the Corporate Glass Ceiling",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Dealing with gender diversity requires businesses to establish explicit targets for female promotion, eliminate "
            "glass-ceiling barriers, ensure equal pay, and offer equal leadership development pathways."
        ),
        hints=[
            "What organizational barrier prevents women from ascending to executive leadership?",
            "How do forward-thinking businesses actively dismantle the 'glass ceiling'?",
            "Setting transparent equity targets and promoting based on skills fosters gender equity.",
        ],
        marking_schema=[
            {"point": "Recommend setting gender equity targets for managerial and board positions", "marks": 1},
            {"point": "Enforce non-discriminatory promotion based on merit and equal remuneration", "marks": 1},
        ],
        misconception_tags=["patriarchal_leadership_stereotype", "glass_ceiling_denial"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_22(seed: int) -> Dict[str, Any]:
    """22_diversity_language_inclusive_communication"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"The workforce at {scen['name']} comprises native speakers of isiZulu, Sesotho, Afrikaans, and Xitsonga. "
        f"How should management address language diversity to ensure safety compliance and prevent worker exclusion?"
    )
    options = [
        "Translate critical safety signs and contracts into common home languages, utilize interpreters, and offer official business language courses",
        "Enforce a zero-tolerance fine whenever workers converse in indigenous languages during lunch breaks",
        "Draft all legal contracts using complex technical jargon without providing explanations",
        "Exclude employees who are not fluent in English from attending health and safety training briefings",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_diversity_management_wheel_svg(seed, highlight_dimension="language")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-22-{seed % 1000:03d}",
        "caption": "Language Inclusion & Multilingual Safety Communication",
    }

    return make_6pillar_question(
        subskill_id="22_diversity_language_inclusive_communication",
        title="Language Diversity & Multilingual Workplace Communication",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses manage language diversity by ensuring contracts and safety signs are explained in understandable languages, "
            "providing interpreters in meetings, and offering language training without suppressing indigenous language use during free time."
        ),
        hints=[
            "How does language barrier create safety risks in an industrial environment?",
            "What can management do to make contracts and safety rules clear to all linguistic groups?",
            "Multilingual signs, interpreters, and accessible contracts ensure language inclusion.",
        ],
        marking_schema=[
            {"point": "Recommend multilingual signage and interpreters for key meetings", "marks": 1},
            {"point": "Ensure contracts and safety rules are explained in accessible languages", "marks": 1},
        ],
        misconception_tags=["monolingual_superiority_fallacy", "language_censorship_in_breaks"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_23(seed: int) -> Dict[str, Any]:
    """23_diversity_age_intergenerational_mentorship"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"A technology upgrade at {scen['name']} causes tension between senior artisanal mechanics with decades of experience "
        f"and newly appointed digital technician apprentices. How can management capitalize on age diversity?"
    )
    options = [
        "Pair experienced senior staff with tech-savvy youth in structured cross-mentorship and mutual learning partnerships",
        "Immediately retrench all employees aged above 50 to lower payroll overheads",
        "Prohibit younger employees from voicing technical suggestions in operational meetings",
        "Establish segregated work shifts dividing employees strictly by chronological birth decade",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_diversity_management_wheel_svg(seed, highlight_dimension="age")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-23-{seed % 1000:03d}",
        "caption": "Age Diversity & Intergenerational Mentorship Dynamics",
    }

    return make_6pillar_question(
        subskill_id="23_diversity_age_intergenerational_mentorship",
        title="Age Diversity: Intergenerational Knowledge Transfer & Mentorship",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Age diversity is best managed by pairing experienced senior employees with young workers in mentorship programs, "
            "fostering mutual respect, technical knowledge transfer, and digital innovation."
        ),
        hints=[
            "How can seasoned artisans and digital youth complement each other?",
            "Consider mentorship and collaborative problem-solving across generations.",
            "Intergenerational mentorship bridges experience and modern technological skills.",
        ],
        marking_schema=[
            {"point": "Suggest pairing older mentors with younger apprentices", "marks": 1},
            {"point": "Explain mutual benefits of practical experience and fresh digital insights", "marks": 1},
        ],
        misconception_tags=["ageist_retrenchment_fallacy", "generational_segregation_error"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_24(seed: int) -> Dict[str, Any]:
    """24_diversity_disability_universal_accessibility"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"{scen['name']} plans to hire qualified software analysts and assembly specialists who use wheelchairs "
        f"or have visual impairments. What structural accommodations should the business implement?"
    )
    options = [
        "Install wheelchair access ramps, accessible restrooms, adapted workstations, and screen-reading assistive software",
        "Confine employees living with disabilities to remote storage sheds away from main business buildings",
        "Require disabled employees to construct their own physical access ramps at personal expense",
        "Exclude disabled candidates under the assumption that physical impairment equates to lack of cognitive competence",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_diversity_management_wheel_svg(seed, highlight_dimension="disability")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-24-{seed % 1000:03d}",
        "caption": "Universal Accessibility & Workplace Disability Support",
    }

    return make_6pillar_question(
        subskill_id="24_diversity_disability_universal_accessibility",
        title="Disability Inclusion: Reasonable Accommodation & Universal Access",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Accommodating people living with disabilities requires reasonable physical adjustments (ramps, wide doors, adapted toilets), "
            "assistive technology, specialized training for colleagues, and focusing on competence rather than impairment."
        ),
        hints=[
            "Recall the legal doctrine of reasonable accommodation for disabled employees.",
            "What physical and digital changes allow persons with disabilities to work effectively?",
            "Ramps, adapted facilities, and assistive software guarantee universal workplace access.",
        ],
        marking_schema=[
            {"point": "Recommend physical adaptations such as wheelchair ramps and accessible toilets", "marks": 1},
            {"point": "Focus on candidate skills and supply assistive tools and supportive workplace culture", "marks": 1},
        ],
        misconception_tags=["medical_model_ableism", "accommodation_cost_exaggeration"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_25(seed: int) -> Dict[str, Any]:
    """25_diversity_business_benefits_problem_solving"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"The board of directors at {scen['name']} questions the commercial return on investing in comprehensive "
        f"diversity initiatives. Which proven business benefit should HR Director {scen['hr_director']} highlight?"
    )
    options = [
        "Enhanced innovation, diverse problem-solving perspectives, superior customer satisfaction, and improved corporate reputation",
        "Guaranteed elimination of all employee wage payment obligations and overtime claims",
        "Automatic exemption from all South African corporate income taxation liabilities",
        "A complete cessation of all competition from regional industry competitors",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_diversity_management_wheel_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-25-{seed % 1000:03d}",
        "caption": "Strategic Organizational Benefits of Workplace Diversity",
    }

    return make_6pillar_question(
        subskill_id="25_diversity_business_benefits_problem_solving",
        title="Strategic Benefits of Workplace Diversity for Enterprise Performance",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Diversity enhances business performance by pooling varied perspectives, sparking innovation, improving problem solving, "
            "raising staff morale and loyalty, connecting with diverse consumer markets, and strengthening brand reputation."
        ),
        hints=[
            "How does a heterogeneous team outperform a homogenous one in complex problem-solving?",
            "Consider innovation, employee morale, consumer market connection, and investor appeal.",
            "Diversity drives innovation, creative problem solving, and superior market resonance.",
        ],
        marking_schema=[
            {"point": "Cite improved problem-solving ability, innovation, and diverse consumer insight", "marks": 1},
            {"point": "Explain gains in staff morale, loyalty, and brand reputation", "marks": 1},
        ],
        misconception_tags=["diversity_as_mere_cost", "homogeneity_efficiency_myth"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


# ---------------------------------------------------------------------------
# Registry Map for 01-25
# ---------------------------------------------------------------------------

BUILDERS_01_25 = {
    "01_constitutional_human_rights_framework": generate_archetype_01,
    "02_workplace_privacy_medical_records": generate_archetype_02,
    "03_dignity_respect_workplace_communication": generate_archetype_03,
    "04_equity_equal_pay_for_equal_work": generate_archetype_04,
    "05_freedom_of_speech_grievance_channels": generate_archetype_05,
    "06_access_to_information_transparency": generate_archetype_06,
    "07_safety_protection_of_life_ohsa": generate_archetype_07,
    "08_economic_rights_forced_labour_choice": generate_archetype_08,
    "09_economic_rights_limitation_of_working_hours": generate_archetype_09,
    "10_economic_rights_trade_union_strike": generate_archetype_10,
    "11_social_rights_clean_drinking_water": generate_archetype_11,
    "12_social_rights_skills_development_abet": generate_archetype_12,
    "13_social_rights_uif_registration_security": generate_archetype_13,
    "14_social_rights_health_services_wellness": generate_archetype_14,
    "15_cultural_rights_religious_observance_holidays": generate_archetype_15,
    "16_cultural_rights_dietary_canteen_accommodation": generate_archetype_16,
    "17_equality_respect_dignity_business_implications": generate_archetype_17,
    "18_diversity_meaning_and_dimensions": generate_archetype_18,
    "19_diversity_poverty_socioeconomic_inclusion": generate_archetype_19,
    "20_diversity_race_affirmative_action_eea": generate_archetype_20,
    "21_diversity_gender_equal_opportunity": generate_archetype_21,
    "22_diversity_language_inclusive_communication": generate_archetype_22,
    "23_diversity_age_intergenerational_mentorship": generate_archetype_23,
    "24_diversity_disability_universal_accessibility": generate_archetype_24,
    "25_diversity_business_benefits_problem_solving": generate_archetype_25,
}

SUBSKILLS_01_25 = list(BUILDERS_01_25.keys())


"""Grade 11 Business Studies - Term 3 - Topic 18: Citizenship & responsibilities.
Archetypes 01–25: Meaning of citizenship, constitutional rights and responsibilities, civic duties, corporate citizenship, and business community initiatives.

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

from app.utils.grade11_business_studies.term_3.citizenship_responsibilities_common import (
    ENTERPRISE_CITIZENSHIP_BANK,
    build_community_stakeholder_ecosystem_svg,
    build_corporate_citizenship_pyramid_svg,
    build_csi_impact_matrix_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 01–25
# ---------------------------------------------------------------------------

def build_01_meaning_and_concept_of_citizenship(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    city = sc["city"]

    prompt = (
        f"In an ethical governance workshop held in {city}, participants discuss civic engagement. "
        "Which statement BEST defines citizenship in a constitutional democracy?"
    )
    correct = "The legal status and reciprocal relationship between an individual and a state, granting constitutional rights, protections, and privileges while imposing civic duties and responsibilities."
    distractors = [
        "The permanent ownership of commercial real estate and industrial machinery in a metropolitan district.",
        "An employment contract signed between a worker and a multinational manufacturing conglomerate.",
        "A temporary tourist permit allowing individuals to visit national wildlife parks without paying entrance fees.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="01_meaning_and_concept_of_citizenship",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Citizenship denotes legal membership in a nation-state. It confers guaranteed constitutional rights and protections, "
            "matched by civic obligations such as obeying the law, paying taxes, and participating responsibly in society."
        ),
        hints=[
            "Citizenship establishes a legal relationship between the individual and the nation.",
            "It embodies a balance of rights and reciprocal civic responsibilities.",
            "It is not a commercial property title or tourist permit.",
        ],
        misconception_tags=["confuses_citizenship_with_property_ownership", "ignores_civic_responsibilities_dimension"],
        svg_diagram=svg,
    )


def build_02_constitutional_rights_of_citizens_equality_and_dignity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"Under South Africa's Bill of Rights, {company} must uphold human rights in all workplace operations. "
        "What do the constitutional rights to equality and human dignity guarantee to every citizen?"
    )
    correct = "The right to be treated equally before the law without unfair discrimination (based on race, gender, disability, or religion) and the inherent right to have one's human dignity respected and protected."
    distractors = [
        "The right to receive executive-level director salaries without performing any productive labour.",
        "The legal authority to unilaterally seize raw materials from competing enterprises without payment.",
        "The right to avoid all municipal property rates and industrial service charges.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="02_constitutional_rights_of_citizens_equality_and_dignity",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Sections 9 and 10 of the Constitution establish equality before the law (prohibiting unfair discrimination) and "
            "recognize the inherent dignity of every human being, forming the moral and legal bedrock of workplace relations."
        ),
        hints=[
            "Section 9 protects equality; Section 10 protects inherent human dignity.",
            "They prohibit unfair discrimination and mandate respectful, courteous treatment.",
            "Constitutional rights apply to every person equally.",
        ],
        misconception_tags=["confuses_equality_with_unearned_equal_pay", "overlooks_anti_discrimination_protections"],
        svg_diagram=svg,
    )


def build_03_constitutional_rights_of_citizens_freedom_of_speech_and_movement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"When communicating corporate policy at {company}, management respects constitutional freedoms. "
        "What are the parameters of the right to freedom of speech and expression, and freedom of movement?"
    )
    correct = "Citizens have the right to express ideas and move freely throughout South Africa, but freedom of expression strictly excludes hate speech, incitement to violence, and advocacy of hatred."
    distractors = [
        "Freedom of speech allows employees to publish deliberate defamatory falsehoods about colleagues without consequence.",
        "Freedom of movement permits citizens to trespass onto private military facilities without authorization.",
        "All forms of public communication are completely prohibited by South African commercial law.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="03_constitutional_rights_of_citizens_freedom_of_speech_and_movement",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Freedom of expression (Section 16) allows sharing ideas, artistic creativity, and press freedom, but explicitly excludes "
            "propaganda for war, incitement of imminent violence, and hate speech. Freedom of movement (Section 21) guarantees travel and residence rights."
        ),
        hints=[
            "Freedom of speech is protected but has clear limits: no hate speech or incitement to violence.",
            "Rights are balanced by responsibilities not to harm others.",
            "Freedom of movement guarantees residency and travel rights across provinces.",
        ],
        misconception_tags=["assumes_freedom_of_speech_protects_hate_speech", "believes_rights_are_limitless"],
        svg_diagram=svg,
    )


def build_04_constitutional_rights_of_citizens_education_and_healthcare(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    community = sc["community"]

    prompt = (
        f"In supporting the {community}, corporate social initiatives align with socio-economic rights. "
        "What do the constitutional rights to education, healthcare, food, and water entail?"
    )
    correct = "Every citizen has the right to basic education, and the right to have access to healthcare services, sufficient food and water, with the state required to progressively realize these rights."
    distractors = [
        "The unconditional entitlement to free luxury five-star resort vacations funded by commercial banks.",
        "A legal ban on private hospitals and private tutoring centres throughout the country.",
        "The requirement that all students must abandon schooling at age ten to work in commercial mines.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="04_constitutional_rights_of_citizens_education_and_healthcare",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Sections 27 and 29 of the Constitution guarantee basic education (an immediate right) and access to healthcare, "
            "food, water, and social security (progressively realized within available resources), addressing historical socio-economic deficits."
        ),
        hints=[
            "Section 29 guarantees the right to basic education.",
            "Section 27 protects access to healthcare services, food, water, and social assistance.",
            "Businesses often support these rights through CSI education and clinic investments.",
        ],
        misconception_tags=["confuses_basic_rights_with_luxury_entitlements", "ignores_progressive_realization_concept"],
        svg_diagram=svg,
    )


def build_05_constitutional_rights_of_citizens_fair_labour_practices_and_safety(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"Every employee at {company} is protected under Section 23 of the South African Constitution. "
        "What fundamental entitlements are guaranteed by the right to fair labour practices?"
    )
    correct = "The right to fair workplace conditions, the right to form and join trade unions, participate in union activities, and engage in protected collective bargaining."
    distractors = [
        "The right of employers to force staff to work 100 hours per week without overtime compensation.",
        "The right of workers to vandalize factory machinery whenever they disagree with supervisor instructions.",
        "The right of companies to blacklist trade union shop stewards from the provincial labour market.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="05_constitutional_rights_of_citizens_fair_labour_practices_and_safety",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Section 23 establishes the right of every worker to fair labour practices, trade union membership, strike action, "
            "and organizational rights, balanced by employers' rights to form employers' organizations and engage in collective bargaining."
        ),
        hints=[
            "Section 23 protects fair labour practices and trade union rights.",
            "It gives workers the right to join unions and engage in collective bargaining.",
            "It underpins key labour statutes like the LRA and BCEA.",
        ],
        misconception_tags=["assumes_fair_labour_allows_sabotage", "believes_employers_can_ban_unions"],
        svg_diagram=svg,
    )


def build_06_constitutional_rights_of_citizens_property_ownership_and_privacy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"In handling employee personal data and corporate assets at {company}, what do the rights to property and privacy protect?"
    )
    correct = "Citizens have the right to own private property without arbitrary deprivation, and the right to personal privacy, protecting communications and personal data from unlawful intrusion."
    distractors = [
        "The right to hack into competitors' private bank accounts and publish customer financial passwords online.",
        "The legal obligation of all citizens to surrender their residential homes to the state every five years.",
        "The absolute prohibition of all private business ownership across the South African economy.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="06_constitutional_rights_of_citizens_property_ownership_and_privacy",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Section 25 protects property from arbitrary confiscation, while Section 14 protects personal privacy (home, communications, "
            "and personal information, reinforced by the Protection of Personal Information Act - POPIA)."
        ),
        hints=[
            "Section 25 protects against arbitrary deprivation of property.",
            "Section 14 protects privacy of person, home, communications, and personal data.",
            "POPIA operationalizes privacy protections in business systems.",
        ],
        misconception_tags=["believes_privacy_permits_unlawful_hacking", "assumes_private_property_is_unprotected"],
        svg_diagram=svg,
    )


def build_07_responsibilities_corresponding_to_rights(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    city = sc["city"]

    prompt = (
        f"A community civic forum in {city} emphasizes that 'every right carries a corresponding responsibility.' "
        "Which pair correctly matches a constitutional right with its corresponding civic responsibility?"
    )
    correct = "The right to freedom of speech corresponds to the responsibility not to spread lies, defame others, or incite hatred; the right to education corresponds to the duty to attend school and study diligently."
    distractors = [
        "The right to property corresponds to the responsibility to seize neighbours' motor vehicles without payment.",
        "The right to equality corresponds to the responsibility to discriminate against people who hold different beliefs.",
        "The right to healthcare corresponds to the duty to destroy local clinic medical inventory.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="07_responsibilities_corresponding_to_rights",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Rights are inseparable from responsibilities: freedom of expression requires avoiding hate speech and slander; "
            "the right to property demands respecting others' property; the right to education requires diligent attendance and study."
        ),
        hints=[
            "Every constitutional right is balanced by a civic responsibility.",
            "Exercising rights must never infringe upon or violate the rights of others.",
            "Responsibility means treating others with fairness, dignity, and respect.",
        ],
        misconception_tags=["views_rights_as_entitlements_without_obligations", "inverts_rights_and_responsibilities"],
        svg_diagram=svg,
    )


def build_08_civic_responsibilities_tax_compliance_and_rule_of_law(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"Why is timely tax compliance and respect for the rule of law considered a foundational civic responsibility for {company} and its employees?"
    )
    correct = "Taxes fund public infrastructure, healthcare, education, and social grants, while respecting the rule of law maintains public order, commercial stability, and investor confidence."
    distractors = [
        "Paying taxes enables company directors to personally pocket all national government revenues.",
        "Respecting the rule of law causes widespread civil unrest and damages foreign trade relationships.",
        "Tax compliance is completely voluntary and has zero impact on public service delivery in South Africa.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="08_civic_responsibilities_tax_compliance_and_rule_of_law",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Tax compliance (PAYE, VAT, Corporate Income Tax) provides the revenue needed for state schools, roads, hospitals, "
            "and social welfare assistance. Upholding the rule of law creates stability, predictability, and social justice."
        ),
        hints=[
            "Taxes build national infrastructure, fund schools, and pay social grants.",
            "The rule of law ensures peace, commercial certainty, and justice.",
            "Tax evasion deprives communities of vital public services.",
        ],
        misconception_tags=["treats_taxation_as_optional_donation", "underestimates_rule_of_law_for_economic_growth"],
        svg_diagram=svg,
    )


def build_09_civic_responsibilities_environmental_stewardship_and_recycling(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"How do individual employees and {company} fulfill their civic responsibility toward environmental stewardship?"
    )
    correct = "Minimizing waste, actively recycling materials, conserving water and energy, preventing pollution, and promoting sustainable environmental practices in local communities."
    distractors = [
        "Dumping untreated toxic chemical waste into local municipal rivers during overnight rainstorms.",
        "Burning industrial plastic containers on public school sports fields to save on disposal fees.",
        "Refusing to comply with the National Environmental Management Act (NEMA) to maximize short-term profits.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="09_civic_responsibilities_environmental_stewardship_and_recycling",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Section 24 of the Constitution protects the environment for present and future generations. Responsible citizens and businesses "
            "practice waste reduction, recycling, carbon footprint reduction, and water conservation."
        ),
        hints=[
            "Environmental stewardship protects natural resources for future generations.",
            "Actions include recycling, waste reduction, renewable energy, and anti-pollution controls.",
            "Illegal dumping violates environmental law and harms community health.",
        ],
        misconception_tags=["condones_illegal_toxic_waste_dumping", "treats_environmental_care_as_trivial"],
        svg_diagram=svg,
    )


def build_10_role_of_professionals_community_service_and_pro_bono(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    city = sc["city"]

    prompt = (
        f"In professional firms across {city}, lawyers, doctors, and chartered accountants contribute to community development. "
        "What is the meaning and social impact of 'pro bono' professional services and community service?"
    )
    correct = "Providing skilled professional services free of charge to disadvantaged or marginalized individuals who cannot afford private fees, thereby widening access to justice, healthcare, and economic opportunity."
    distractors = [
        "Charging double market rates to indigent pensioners seeking emergency healthcare assistance.",
        "Publishing private client confessions on public billboards to promote commercial advertising.",
        "Refusing to assist anyone who does not hold a corporate share certificate in a mining consortium.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="10_role_of_professionals_community_service_and_pro_bono",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "'Pro bono' (for the public good) refers to voluntary professional services rendered without financial charge to indigent "
            "community members. Medical graduates also perform compulsory community service, bridging healthcare shortages in rural clinics."
        ),
        hints=[
            "Pro bono means professional work done free of charge for the public good.",
            "It gives vulnerable people access to legal, financial, and medical expertise.",
            "Community service programs deploy skilled professionals to underserved areas.",
        ],
        misconception_tags=["confuses_pro_bono_with_inflated_commercial_rates", "overlooks_public_interest_mandate"],
        svg_diagram=svg,
    )


def build_11_role_of_individual_citizens_volunteering_and_charity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    community = sc["community"]

    prompt = (
        f"Residents in {community} participate in volunteer initiatives and charitable drives. "
        "Which actions demonstrate responsible citizenship through community volunteering?"
    )
    correct = "Donating time to help library restoration, assisting elderly neighbours with groceries, supporting community soup kitchens, and organizing neighbourhood cleanup campaigns."
    distractors = [
        "Organizing illegal street barricades to extort money from passing delivery vehicles.",
        "Spreading unverified rumors online to cause panic in local primary schools.",
        "Demanding cash payment from neighbours before calling the emergency fire brigade during a fire.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="11_role_of_individual_citizens_volunteering_and_charity",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Individual citizens contribute to social cohesion through volunteerism: donating time to disaster relief, "
            "supporting soup kitchens, helping vulnerable neighbours, and participating in charitable fundraisers (e.g., charity fun runs)."
        ),
        hints=[
            "Volunteering involves giving time, skills, or care without expecting personal financial gain.",
            "Acts of kindness, charity drives, and neighbourhood cleanup strengthen communities.",
            "It builds social capital and fosters community resilience.",
        ],
        misconception_tags=["confuses_volunteerism_with_extortion", "views_civic_action_as_purely_transactional"],
        svg_diagram=svg,
    )


def build_12_meaning_and_concept_of_corporate_citizenship(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"Executive management at {company} formulates a Corporate Citizenship Charter. "
        "Which statement BEST explains the concept of corporate citizenship in modern enterprise management?"
    )
    correct = "Recognizing that businesses are legal persons and members of society with moral, social, and legal responsibilities to contribute positively to community wellbeing while pursuing sustainable profits."
    distractors = [
        "Operating as an offshore tax shelter to avoid contributing any revenue to the South African economy.",
        "Refusing to recognize the constitutional rights of South African citizens in employment matters.",
        "Ensuring that all enterprise revenues are transferred directly to foreign holding companies without local reinvestment.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="12_meaning_and_concept_of_corporate_citizenship",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Corporate citizenship views the enterprise as an integral social entity (a corporate citizen) that owes duties to society: "
            "acting ethically, respecting human rights, minimizing environmental harm, and investing in community socio-economic upliftment."
        ),
        hints=[
            "Businesses are part of society and must act as responsible citizens.",
            "Corporate citizenship balances profit goals with ethical and social accountability.",
            "It encompasses legal compliance, ethical conduct, and community investment.",
        ],
        misconception_tags=["assumes_businesses_owe_nothing_to_society", "confuses_corporate_citizenship_with_tax_evasion"],
        svg_diagram=svg,
    )


def build_13_balancing_shareholder_profit_with_community_wellbeing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"Under the King IV Report on Corporate Governance, how should the board of directors at {company} balance shareholder profit with community interests?"
    )
    correct = "By adopting a stakeholder-inclusive approach that balances short-term shareholder returns with long-term societal, environmental, and ethical sustainability."
    distractors = [
        "By maximizing short-term quarterly dividends at all costs, even if factory pollution poisons local community water reserves.",
        "By completely bankrupting the enterprise through donating 100% of all operating assets to charity.",
        "By transferring all corporate governance decisions to external social media opinion polls.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="13_balancing_shareholder_profit_with_community_wellbeing",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "King IV advocates a stakeholder-inclusive model: long-term shareholder value depends on healthy community relationships, "
            "environmental stewardship, and ethical leadership, rather than exploiting society for immediate short-term profit."
        ),
        hints=[
            "King IV promotes a stakeholder-inclusive approach.",
            "Businesses cannot survive in a failing community.",
            "Balancing financial returns with community wellbeing ensures long-term sustainability.",
        ],
        misconception_tags=["promotes_pure_short_term_profit_maximization", "believes_social_responsibility_requires_bankruptcy"],
        svg_diagram=svg,
    )


def build_14_reasons_for_business_social_involvement_bbbee_compliance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"How does compliance with the Broad-Based Black Economic Empowerment (B-BBEE) Act incentivize {company}'s involvement in social programs?"
    )
    correct = "The B-BBEE scorecard awards points for Socio-Economic Development (SED) contributions, skills development, and supplier development, enhancing government tender eligibility and commercial competitiveness."
    distractors = [
        "B-BBEE eliminates all competition by legally banning all other manufacturing companies from trading.",
        "B-BBEE forces companies to surrender their patents to foreign pharmaceutical monopolies.",
        "B-BBEE requires companies to pay 100% of their revenues as penalties to municipal councils.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="14_reasons_for_business_social_involvement_bbbee_compliance",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "B-BBEE legislation includes a dedicated Socio-Economic Development (SED) element on the scorecard. Businesses invest in community "
            "upliftment, education, and health programs to earn B-BBEE points, which are crucial for winning tenders and doing business in SA."
        ),
        hints=[
            "The B-BBEE scorecard measures Socio-Economic Development (SED) contributions.",
            "Earning SED points boosts the company's B-BBEE contributor level.",
            "A higher B-BBEE level improves eligibility for government contracts and corporate supply chains.",
        ],
        misconception_tags=["assumes_bbbee_has_no_socio_economic_pillar", "confuses_sed_points_with_penalties"],
        svg_diagram=svg,
    )


def build_15_reasons_for_business_social_involvement_skills_shortages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    focus_area = sc["focus_area"]

    prompt = (
        f"Facing severe local skills shortages, {company} invests heavily in {focus_area}. "
        "Why is investing in community skills programs a rational strategic decision for business?"
    )
    correct = "It expands the local pool of qualified artisans and technical specialists, lowers future recruitment and training costs, and improves long-term operational productivity."
    distractors = [
        "It guarantees that trained individuals will leave the country immediately to work overseas.",
        "It prevents all other competing firms from ever training apprentices in the province.",
        "It is conducted exclusively to conceal manufacturing accounting fraud from tax authorities.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="15_reasons_for_business_social_involvement_skills_shortages",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Skills shortages directly constrain business growth. By investing in community vocational schools, STEM labs, and apprenticeships, "
            "businesses build a sustainable pipeline of competent talent for their future operational workforce."
        ),
        hints=[
            "Investing in community training builds a skilled talent pipeline for the business.",
            "It addresses scarce technical skills shortages directly at grassroots level.",
            "It improves community employability while securing the company's future workforce.",
        ],
        misconception_tags=["views_training_as_unrecoverable_deadweight_loss", "ignores_talent_pipeline_benefits"],
        svg_diagram=svg,
    )


def build_16_reasons_for_business_social_involvement_hiv_aids_and_health(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"Why does {company} fund workplace wellness clinics and community healthcare campaigns addressing HIV/AIDS, TB, and lifestyle diseases?"
    )
    correct = "Healthy employees and communities reduce absenteeism, lower staff turnover and replacement costs, sustain factory productivity, and fulfill corporate moral duties."
    distractors = [
        "To secretly test employees and dismiss everyone diagnosed with any medical condition.",
        "To replace the Department of Health and take over all national state hospitals.",
        "To avoid paying employees wages while they receive free medical checkups.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="16_reasons_for_business_social_involvement_hiv_aids_and_health",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Health crises such as HIV/AIDS and chronic illnesses severely impact productivity through absenteeism and loss of experienced workers. "
            "Providing antiretroviral treatment, wellness screenings, and nutrition support preserves human capital and shows genuine care."
        ),
        hints=[
            "Healthcare support reduces absenteeism and staff turnover.",
            "Protecting worker health maintains factory productivity and team morale.",
            "It reflects ethical corporate responsibility toward vulnerable communities.",
        ],
        misconception_tags=["assumes_health_programs_are_used_to_fire_ill_workers", "overlooks_productivity_benefits_of_wellness"],
        svg_diagram=svg,
    )


def build_17_reasons_for_business_social_involvement_poverty_alleviation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    community = sc["community"]

    prompt = (
        f"Why do commercial enterprises invest in poverty alleviation and food security programs in surrounding areas like {community}?"
    )
    correct = "Poverty creates social instability, crime, and depressed consumer purchasing power; alleviating poverty fosters safer operational environments and expands local consumer markets."
    distractors = [
        "Poverty alleviation is legally prohibited by the South African Reserve Bank.",
        "Enterprises do this so that community members can work as unpaid slave labourers.",
        "Poverty alleviation guarantees that the business will never face market competition again.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="17_reasons_for_business_social_involvement_poverty_alleviation",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Widespread poverty undermines business security, drives social unrest, and limits consumer disposable income. "
            "Poverty alleviation initiatives (food security, entrepreneurship, infrastructure) stabilize society and create viable economic markets."
        ),
        hints=[
            "Businesses cannot thrive in failing, impoverished surrounding communities.",
            "Reducing poverty lowers crime risks, stabilizes operations, and builds purchasing power.",
            "It aligns commercial self-interest with societal wellbeing.",
        ],
        misconception_tags=["assumes_poverty_has_zero_impact_on_business", "views_poverty_alleviation_as_purely_state_duty"],
        svg_diagram=svg,
    )


def build_18_reasons_for_business_social_involvement_brand_reputation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"How does visible corporate social involvement enhance {company}'s market reputation and commercial value?"
    )
    correct = "It builds strong brand equity, attracts socially conscious consumers, improves investor confidence, and secures the 'social licence to operate' within host communities."
    distractors = [
        "It permits the company to sell expired food products without regulatory inspection.",
        "It eliminates the requirement to publish audited annual financial statements on the JSE.",
        "It forces all rival enterprises to close their retail branches in the province.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="18_reasons_for_business_social_involvement_brand_reputation",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A strong track record in corporate citizenship enhances brand trust, attracts ethical investors, differentiates the company "
            "from competitors, and earns goodwill from local communities, granting the essential 'social licence to operate'."
        ),
        hints=[
            "Good corporate citizenship builds brand reputation and customer loyalty.",
            "Ethical investors and ESG funds seek companies with strong social impact.",
            "It builds the community goodwill needed for peaceful long-term operations.",
        ],
        misconception_tags=["treats_reputation_as_licence_to_break_laws", "underestimates_brand_equity_value"],
        svg_diagram=svg,
    )


def build_19_business_contributions_job_creation_and_local_employment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    community = sc["community"]

    prompt = (
        f"What is the most direct and powerful economic contribution {company} makes to the residents of {community}?"
    )
    correct = "Creating sustainable jobs, offering local employment preferences, providing fair wages, and stimulating local retail trade through employee disposable income."
    distractors = [
        "Restricting employment exclusively to foreign expatriates holding temporary visitor visas.",
        "Closing all factories and moving all operations to uninhabited desert regions.",
        "Forcing local residents to pay toll fees to walk on public municipal sidewalks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="19_business_contributions_job_creation_and_local_employment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Job creation is the primary economic engine of business: employment provides steady household income, reduces dependency "
            "on state grants, uplifts family living standards, and circulates money through local township and rural businesses."
        ),
        hints=[
            "Job creation is the most direct way business reduces poverty.",
            "Local hiring circulates wages into neighbourhood shops and services.",
            "It gives community members dignity and economic independence.",
        ],
        misconception_tags=["overlooks_job_creation_as_primary_contribution", "confuses_employment_with_charity_grants"],
        svg_diagram=svg,
    )


def build_20_business_contributions_education_training_and_bursaries(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    csi_director = sc["csi_director"]

    prompt = (
        f"{csi_director} at {company} allocates 40% of the annual CSI budget to educational bursaries and teacher development. "
        "Why is educational investment regarded as high-impact corporate social investment?"
    )
    correct = "It breaks intergenerational cycles of poverty, equips youth with marketable skills, supports national economic growth, and builds a knowledgeable future society."
    distractors = [
        "It allows the business to legally replace primary school teachers with automated billboards.",
        "It guarantees that university bursary recipients will never need to write examinations.",
        "It forces schools to sell only the company's products in school tuck shops.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="20_business_contributions_education_training_and_bursaries",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Education is an empowering catalyst: funding school laboratories, bursaries, and teacher training delivers long-term "
            "transformational returns by giving young people the competencies needed for high-value employment and entrepreneurship."
        ),
        hints=[
            "Education has a multiplier effect: it breaks poverty cycles permanently.",
            "Bursaries and STEM labs equip young people with high-demand skills.",
            "It creates sustainable, long-term empowerment rather than temporary dependency.",
        ],
        misconception_tags=["treats_education_csi_as_commercial_marketing_only", "underestimates_long_term_educational_returns"],
        svg_diagram=svg,
    )


def build_21_business_contributions_infrastructure_development_and_donations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    community = sc["community"]

    prompt = (
        f"In {community}, {company} built community boreholes, paved access roads, and refurbished the local health clinic. "
        "How does corporate infrastructure investment transform underserved communities?"
    )
    correct = "It provides critical public amenities that the local municipality struggles to deliver, improving quality of life, public health, and local economic access."
    distractors = [
        "It transfers ownership of all public municipal roads into private toll roads owned by company executives.",
        "It prevents local ambulances and emergency services from accessing the community.",
        "It enables the company to cancel all employee medical aid benefits.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="21_business_contributions_infrastructure_development_and_donations",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Infrastructural development (clean water points, electrified clinics, access roads, bridge crossings) addresses severe basic "
            "service backlogs, creating lasting community value and improving health and safety."
        ),
        hints=[
            "Infrastructure investments provide tangible, enduring benefits (water, health, roads).",
            "They support community dignity and stimulate local commerce.",
            "They fill gaps where municipal delivery faces constraints.",
        ],
        misconception_tags=["confuses_infrastructure_csi_with_private_toll_extortion", "underestimates_tangible_amenities_impact"],
        svg_diagram=svg,
    )


def build_22_business_contributions_entrepreneurship_incubation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    initiative = sc["initiative"]

    prompt = (
        f"As part of its social responsibility, {company} implements the {initiative}. "
        "Why is small business incubation and entrepreneurial training a sustainable form of corporate citizenship?"
    )
    correct = "It fosters self-reliance, creates secondary employment, integrates small township suppliers into corporate value chains, and reduces dependency on handouts."
    distractors = [
        "It forces all micro-entrepreneurs to surrender their business profits to the host corporation.",
        "It eliminates all competition so that only the large corporation is permitted to trade.",
        "It requires small business owners to work uncompensated on night shifts at the factory.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="22_business_contributions_entrepreneurship_incubation",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Training micro-entrepreneurs and incorporating them into corporate supply chains provides sustainable livelihoods, "
            "generates new grassroots jobs, and creates economic resilience far beyond what passive cash donations can achieve."
        ),
        hints=[
            "Entrepreneurship incubation fosters self-reliance and grassroots job creation.",
            "Integrating small suppliers into value chains creates sustainable income.",
            "It replaces passive dependency with active enterprise growth.",
        ],
        misconception_tags=["assumes_incubation_is_exploitative_monopoly", "confuses_incubation_with_passive_grants"],
        svg_diagram=svg,
    )


def build_23_business_contributions_ethical_governance_and_environmental_care(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"Beyond philanthropy, how does {company} demonstrate corporate citizenship in its internal governance and operations?"
    )
    correct = "Practicing zero tolerance for corruption, paying fair living wages, adopting clean production technologies, conserving biodiversity, and reporting transparently under King IV."
    distractors = [
        "Paying bribes to municipal officials to bypass environmental pollution regulations.",
        "Concealing executive bonuses inside secret offshore bank accounts while cutting worker wages.",
        "Falsifying carbon emission statistics to pretend the factory operates without power.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="23_business_contributions_ethical_governance_and_environmental_care",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "True citizenship starts at home: operating with ethical integrity, eliminating corruption, paying living wages, "
            "investing in green clean technology, and being transparent with all stakeholders."
        ),
        hints=[
            "Corporate citizenship requires internal ethical consistency, not just external PR.",
            "Zero tolerance for bribery, fair labour practices, and environmental care are foundational.",
            "Transparent reporting under King IV builds credibility.",
        ],
        misconception_tags=["treats_bribery_as_normal_business_practice", "assumes_citizenship_is_only_external_pr"],
        svg_diagram=svg,
    )


def build_24_scenario_identification_business_community_initiatives(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    initiative = sc["initiative"]
    community = sc["community"]

    prompt = (
        f"{company} launched {initiative} in {community}. "
        "Which category of business contribution does this initiative represent?"
    )
    correct = "Corporate Social Investment (CSI), because the enterprise commits financial resources and expertise to uplift community skills, health, and basic infrastructure."
    distractors = [
        "Hostile takeover, because the enterprise intends to seize all private community homes.",
        "Criminal money laundering, because all community development projects are fraudulent.",
        "Routine commercial marketing, because community water boreholes are sold as luxury retail items.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="24_scenario_identification_business_community_initiatives",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Allocating corporate resources, technology, and funds to improve education, infrastructure, or health in host communities "
            "is the definition of Corporate Social Investment (CSI)."
        ),
        hints=[
            "Allocating corporate funds and resources to develop communities is CSI.",
            "It uplifts social infrastructure, skills, and welfare.",
            "It is distinct from commercial retail sales or hostile takeovers.",
        ],
        misconception_tags=["misidentifies_csi_as_hostile_takeover", "confuses_social_initiatives_with_fraud"],
        svg_diagram=svg,
    )


def build_25_distinguishing_csr_corporate_social_responsibility_vs_csi_investment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"The sustainability team at {company} clarifies the difference between CSR and CSI. "
        "Which statement correctly differentiates Corporate Social Responsibility (CSR) from Corporate Social Investment (CSI)?"
    )
    correct = "CSR is the broad overarching business philosophy and commitment to operate ethically and sustainably across all operations, while CSI refers to the specific projects, capital budgets, and resources invested directly in community development."
    distractors = [
        "CSR is illegal in South Africa, while CSI is mandatory for all citizens.",
        "CSR refers to paying executive dividends, while CSI refers to paying SARS corporate taxes.",
        "There is zero difference; CSR applies only to foreign charities, while CSI applies only to sports clubs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="25_distinguishing_csr_corporate_social_responsibility_vs_csi_investment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "CSR is the comprehensive strategy and ethical mindset guiding how a business conducts all its operations responsibly. "
            "CSI is the practical sub-component of CSR: the tangible financial funds, time, and physical resources invested in external community projects."
        ),
        hints=[
            "CSR is the overarching philosophy of responsible, ethical business conduct.",
            "CSI is the tangible money, time, and projects invested directly in community upliftment.",
            "CSI is the measurable investment arm of a company's broader CSR strategy.",
        ],
        misconception_tags=["inverts_csr_and_csi_definitions", "assumes_csr_and_csi_are_unrelated"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Dictionary of Archetype Builders 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_meaning_and_concept_of_citizenship": build_01_meaning_and_concept_of_citizenship,
    "02_constitutional_rights_of_citizens_equality_and_dignity": build_02_constitutional_rights_of_citizens_equality_and_dignity,
    "03_constitutional_rights_of_citizens_freedom_of_speech_and_movement": build_03_constitutional_rights_of_citizens_freedom_of_speech_and_movement,
    "04_constitutional_rights_of_citizens_education_and_healthcare": build_04_constitutional_rights_of_citizens_education_and_healthcare,
    "05_constitutional_rights_of_citizens_fair_labour_practices_and_safety": build_05_constitutional_rights_of_citizens_fair_labour_practices_and_safety,
    "06_constitutional_rights_of_citizens_property_ownership_and_privacy": build_06_constitutional_rights_of_citizens_property_ownership_and_privacy,
    "07_responsibilities_corresponding_to_rights": build_07_responsibilities_corresponding_to_rights,
    "08_civic_responsibilities_tax_compliance_and_rule_of_law": build_08_civic_responsibilities_tax_compliance_and_rule_of_law,
    "09_civic_responsibilities_environmental_stewardship_and_recycling": build_09_civic_responsibilities_environmental_stewardship_and_recycling,
    "10_role_of_professionals_community_service_and_pro_bono": build_10_role_of_professionals_community_service_and_pro_bono,
    "11_role_of_individual_citizens_volunteering_and_charity": build_11_role_of_individual_citizens_volunteering_and_charity,
    "12_meaning_and_concept_of_corporate_citizenship": build_12_meaning_and_concept_of_corporate_citizenship,
    "13_balancing_shareholder_profit_with_community_wellbeing": build_13_balancing_shareholder_profit_with_community_wellbeing,
    "14_reasons_for_business_social_involvement_bbbee_compliance": build_14_reasons_for_business_social_involvement_bbbee_compliance,
    "15_reasons_for_business_social_involvement_skills_shortages": build_15_reasons_for_business_social_involvement_skills_shortages,
    "16_reasons_for_business_social_involvement_hiv_aids_and_health": build_16_reasons_for_business_social_involvement_hiv_aids_and_health,
    "17_reasons_for_business_social_involvement_poverty_alleviation": build_17_reasons_for_business_social_involvement_poverty_alleviation,
    "18_reasons_for_business_social_involvement_brand_reputation": build_18_reasons_for_business_social_involvement_brand_reputation,
    "19_business_contributions_job_creation_and_local_employment": build_19_business_contributions_job_creation_and_local_employment,
    "20_business_contributions_education_training_and_bursaries": build_20_business_contributions_education_training_and_bursaries,
    "21_business_contributions_infrastructure_development_and_donations": build_21_business_contributions_infrastructure_development_and_donations,
    "22_business_contributions_entrepreneurship_incubation": build_22_business_contributions_entrepreneurship_incubation,
    "23_business_contributions_ethical_governance_and_environmental_care": build_23_business_contributions_ethical_governance_and_environmental_care,
    "24_scenario_identification_business_community_initiatives": build_24_scenario_identification_business_community_initiatives,
    "25_distinguishing_csr_corporate_social_responsibility_vs_csi_investment": build_25_distinguishing_csr_corporate_social_responsibility_vs_csi_investment,
}

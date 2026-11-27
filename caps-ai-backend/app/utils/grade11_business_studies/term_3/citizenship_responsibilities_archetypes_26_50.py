"""Grade 11 Business Studies - Term 3 - Topic 18: Citizenship & responsibilities.
Archetypes 26–50: Civil society, NGOs, CBOs, CSI focus areas, impact evaluation, triple bottom line, and synthesis.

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
# Archetype Builders 26–50
# ---------------------------------------------------------------------------

def build_26_meaning_and_scope_of_civil_society(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    city = sc["city"]

    prompt = (
        f"In public policy forums in {city}, participants discuss the role of 'Civil Society'. "
        "Which statement correctly defines civil society and outlines its organizational scope?"
    )
    correct = "The collective sphere of voluntary associations, non-governmental bodies, professional groups, faith-based organizations, and community movements operating independently from government and commercial business."
    distractors = [
        "The state armed forces and military police acting under direct ministerial executive orders.",
        "The consortium of commercial JSE-listed retail banking corporations.",
        "The municipal tax revenue collection department operating within provincial government.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="26_meaning_and_scope_of_civil_society",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Civil society encompasses all voluntary, non-governmental, and non-profit organizations where citizens organize "
            "collectively to advance shared interests, values, welfare, and democratic accountability."
        ),
        hints=[
            "Civil society refers to non-governmental, non-profit citizen organizations.",
            "It includes professional bodies, trade unions, religious groups, and NGOs.",
            "It operates in the space between the private business sector and the state.",
        ],
        misconception_tags=["confuses_civil_society_with_state_military", "confuses_civil_society_with_commercial_banks"],
        svg_diagram=svg,
    )


def build_27_role_of_civil_society_essential_service_provision(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    community = sc["community"]

    prompt = (
        f"In underserved areas like {community}, civil society organizations play an active role. "
        "How do civil society bodies contribute to essential public service delivery?"
    )
    correct = "They provide critical grassroots services where state capacity is limited, operating orphanages, victim support centres, mobile clinics, literacy classes, and disaster emergency relief."
    distractors = [
        "They levy corporate income taxes on local small businesses to build private airports.",
        "They arrest citizens who refuse to attend commercial trade fairs on weekends.",
        "They issue national driving licences and process passport renewals for foreign diplomats.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="27_role_of_civil_society_essential_service_provision",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Civil society organizations fill critical public delivery gaps: caring for vulnerable orphans, running shelters for domestic abuse survivors, "
            "providing supplementary food aid, and offering free community healthcare and tutoring."
        ),
        hints=[
            "Civil society steps in to deliver services when government resources are stretched.",
            "Examples: shelters, mobile health units, feeding schemes, and disaster relief.",
            "They focus on human welfare and social support.",
        ],
        misconception_tags=["confuses_civil_society_with_law_enforcement", "assumes_civil_society_charges_statutory_taxes"],
        svg_diagram=svg,
    )


def build_28_role_of_civil_society_advocacy_and_accountability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    city = sc["city"]

    prompt = (
        f"How does civil society in {city} protect democratic governance and corporate ethics?"
    )
    correct = "By acting as a public watchdog: monitoring government and corporate policies, exposing corruption, advocating for human rights, and holding leaders accountable through legal advocacy."
    distractors = [
        "By censoring all public newspaper reporting and arresting investigative journalists.",
        "By advising businesses on how to conceal environmental contamination from the public.",
        "By ensuring that no citizen is ever permitted to vote in national parliamentary elections.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="28_role_of_civil_society_advocacy_and_accountability",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Civil society serves as an essential constitutional watchdog: tracking government expenditure, exposing corporate environmental violations, "
            "advocating for marginalized voices, and launching public-interest litigation to defend citizen rights."
        ),
        hints=[
            "Civil society acts as an independent watchdog holding power to account.",
            "It exposes corruption, advocates for policy reforms, and protects citizen rights.",
            "Public-interest legal action and advocacy are key tools.",
        ],
        misconception_tags=["assumes_civil_society_promotes_censorship", "overlooks_watchdog_accountability_function"],
        svg_diagram=svg,
    )


def build_29_meaning_and_structure_of_ngos_non_governmental_organisations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"{company} collaborates with Non-Governmental Organisations (NGOs). "
        "What defines a Non-Governmental Organisation in terms of structure, legal identity, and purpose?"
    )
    correct = "A legally registered non-profit organization operating independently from government, funded by donors and grants, dedicated to social, humanitarian, educational, or environmental causes."
    distractors = [
        "A private profit-maximizing company that pays 100% of its operating revenues as dividends to offshore shareholders.",
        "A municipal police precinct responsible for enforcing local traffic speed regulations.",
        "A political party campaigning to win seats in national and provincial legislative elections.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="29_meaning_and_structure_of_ngos_non_governmental_organisations",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "An NGO is a formalized non-profit organization (NPO registered under Act 71 of 1997) independent of the state. "
            "It pursues social, environmental, health, or educational missions using donor funding, corporate grants, or philanthropy."
        ),
        hints=[
            "NGOs are formal non-profit organizations independent of the state.",
            "They operate on donor grants and philanthropy rather than commercial sales.",
            "Their primary objective is social mission and public benefit, not shareholder dividends.",
        ],
        misconception_tags=["confuses_ngos_with_profit_maximizing_corporations", "confuses_ngos_with_political_parties"],
        svg_diagram=svg,
    )


def build_30_role_and_functions_of_ngos_in_community_development(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    community = sc["community"]

    prompt = (
        f"In {community}, an educational NGO manages literacy projects and nutritional kitchens. "
        "What key functions do NGOs fulfill in sustainable community development?"
    )
    correct = "Mobilizing donor resources, managing structured social development projects, training community volunteers, conducting research, and delivering targeted social impact."
    distractors = [
        "Printing counterfeit South African banknotes to finance commercial mining operations.",
        "Enforcing compulsory military conscription for high school graduates.",
        "Banning community residents from opening private sole trader shops.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="30_role_and_functions_of_ngos_in_community_development",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "NGOs bring specialized expertise, governance structures, and international/corporate donor funding into communities, "
            "running structured programs in early childhood development, HIV/AIDS support, food security, and vocational training."
        ),
        hints=[
            "NGOs channel funding and professional skills into structured social projects.",
            "They train local leaders, manage health and education programs, and monitor results.",
            "They provide institutional structure to grassroots development.",
        ],
        misconception_tags=["assumes_ngos_engage_in_currency_forgery", "underestimates_project_management_capacity"],
        svg_diagram=svg,
    )


def build_31_funding_and_sustainability_challenges_of_ngos(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"When partnering with NGOs, {company}'s sustainability committee evaluates partner stability. "
        "What major operational and financial challenge do South African NGOs frequently confront?"
    )
    correct = "Heavy dependence on fluctuating external donor grants and corporate CSI allocations, leading to financial instability and vulnerability during economic recessions."
    distractors = [
        "Having excess cash reserves of billions of rand that they are legally prohibited from spending.",
        "Being required by law to pay 90% of their donor income as personal income tax to local municipalities.",
        "Facing mandatory closure by the South African Reserve Bank whenever they achieve a project objective.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="31_funding_and_sustainability_challenges_of_ngos",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "NGOs face persistent financial fragility: when corporate profits shrink during recessions, CSI grants decline, "
            "leaving NGOs struggling to cover operational overheads, retain skilled personnel, and sustain multi-year community projects."
        ),
        hints=[
            "NGOs depend heavily on donor grants, corporate sponsorships, and philanthropy.",
            "During economic downturns, corporate CSI budgets are often cut, threatening NGO survival.",
            "Long-term financial sustainability is a primary challenge for non-profits.",
        ],
        misconception_tags=["assumes_ngos_have_infinite_guaranteed_funding", "ignores_donor_dependency_vulnerabilities"],
        svg_diagram=svg,
    )


def build_32_meaning_and_structure_of_cbos_community_based_organisations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    community = sc["community"]

    prompt = (
        f"In {community}, local residents establish a Community-Based Organisation (CBO). "
        "What defines a Community-Based Organisation, and how does it originate?"
    )
    correct = "A grassroots, volunteer-driven non-profit initiative formed directly by local community residents to address immediate neighbourhood needs (e.g., local burial societies, soup kitchens, youth sports clubs)."
    distractors = [
        "A multinational pharmaceutical conglomerate headquartered in Switzerland with international shareholders.",
        "A national government agency that collects value-added tax (VAT) from commercial retail chains.",
        "A commercial airline company operating passenger flights between international airports.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="32_meaning_and_structure_of_cbos_community_based_organisations",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A CBO is a local grassroots association formed bottom-up by residents of a specific community. "
            "They are deeply embedded locally, rely largely on volunteers, and address immediate community challenges like crime prevention, care for the elderly, or youth development."
        ),
        hints=[
            "CBOs are grassroots and community-led: formed directly by local residents.",
            "They operate at neighbourhood level to solve immediate local challenges.",
            "Examples: local soup kitchens, neighbourhood watches, and youth soccer clubs.",
        ],
        misconception_tags=["confuses_cbos_with_multinational_corporations", "assumes_cbos_are_commercial_airlines"],
        svg_diagram=svg,
    )


def build_33_role_and_grassroots_impact_of_cbos(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    community = sc["community"]

    prompt = (
        f"Why are CBOs uniquely effective in executing social assistance in areas like {community}?"
    )
    correct = "They possess intimate local knowledge, enjoy direct trust with residents, understand immediate community priorities, and mobilize volunteer action rapidly without heavy administrative bureaucracy."
    distractors = [
        "They have billions of rand in foreign investment capital to construct international nuclear power plants.",
        "They operate with complete secrecy and refuse to allow local residents to join their programs.",
        "They are legally exempt from all criminal and civil law in South Africa.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="33_role_and_grassroots_impact_of_cbos",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "CBOs have unparalleled grassroots access: because they live in the community, they know which households are in distress, "
            "can deliver aid directly without bureaucratic delays, and enjoy high community trust."
        ),
        hints=[
            "CBOs understand the local ground reality because they live right there.",
            "Direct trust and minimal bureaucracy make them fast and authentic responders.",
            "They mobilize local volunteers effectively.",
        ],
        misconception_tags=["assumes_cbos_have_massive_corporate_reserves", "overlooks_local_trust_advantage"],
        svg_diagram=svg,
    )


def build_34_comparing_ngos_and_cbos_scope_and_governance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"When {company} decides where to allocate social funds, management compares NGOs and CBOs. "
        "Which statement accurately compares Non-Governmental Organisations (NGOs) and Community-Based Organisations (CBOs)?"
    )
    correct = "NGOs are typically formal, professional organizations operating on a regional or national scale with paid staff; while CBOs are grassroots, localized, volunteer-based groups operating within a single neighborhood."
    distractors = [
        "NGOs are commercial profit-maximizing banks, while CBOs are foreign government embassies.",
        "NGOs are illegal in South Africa, while CBOs are owned exclusively by the Department of Transport.",
        "There is zero difference between NGOs and CBOs; both must have 50,000 paid employees by law.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="34_comparing_ngos_and_cbos_scope_and_governance",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Scope and structure differentiate them: NGOs operate with formal governance, paid professionals, and regional/national reach, "
            "whereas CBOs operate strictly at local neighbourhood level, driven by community volunteers with limited formal infrastructure."
        ),
        hints=[
            "NGOs: formal, professional staff, larger scope (regional/national/international).",
            "CBOs: grassroots, volunteer-based, hyper-local scope (single community/suburb).",
            "Both are non-profit, but scale and professionalization differ.",
        ],
        misconception_tags=["inverts_ngo_and_cbo_scales", "assumes_both_are_commercial_entities"],
        svg_diagram=svg,
    )


def build_35_partnerships_between_business_ngos_and_government(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    community = sc["community"]

    prompt = (
        f"In developing {community}, {company} establishes a tripartite partnership with a registered NGO and the local municipality. "
        "What is the key advantage of tripartite development partnerships between Business, NGOs, and Government?"
    )
    correct = "It combines corporate capital and efficiency, NGO grassroots expertise and community trust, and government infrastructure and policy support, maximizing the scale and impact of social development."
    distractors = [
        "It guarantees that none of the three parties will ever be required to maintain financial audit records.",
        "It enables the corporation to take over all political powers of the national government.",
        "It ensures that local community members are completely excluded from participating in their own development.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_community_stakeholder_ecosystem_svg(seed)
    return make_6pillar_question(
        subskill_id="35_partnerships_between_business_ngos_and_government",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Tripartite partnerships pool strengths: Business provides funding, management, and technology; NGOs supply field experience "
            "and community trust; and Government offers regulatory approval, policy alignment, and public infrastructure integration."
        ),
        hints=[
            "Tripartite partnerships combine: Business funding + NGO expertise + Government infrastructure/policy.",
            "Working together avoids duplication of effort and pools complementary resources.",
            "It produces larger, more sustainable community development outcomes.",
        ],
        misconception_tags=["assumes_partnerships_aim_to_override_democracy", "ignores_resource_pooling_synergy"],
        svg_diagram=svg,
    )


def build_36_corporate_social_investment_csi_focus_areas_education(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"When directing CSI spend toward education, which initiatives reflect high-impact interventions by {company}?"
    )
    correct = "Supplying science and computer laboratories, providing tertiary bursaries for disadvantaged youth, training mathematics teachers, and upgrading early childhood development (ECD) facilities."
    distractors = [
        "Distributing promotional cigarette lighters and energy drinks to primary school pupils.",
        "Charging students admission fees to enter state-funded public classrooms.",
        "Purchasing luxury holiday homes for school governing body chairpersons.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="36_corporate_social_investment_csi_focus_areas_education",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Educational CSI focuses on improving educational quality: modern STEM and IT laboratories, educator upskilling, "
            "ECD support, and university bursaries in critical skills (engineering, accounting, science, IT)."
        ),
        hints=[
            "Effective educational CSI invests in laboratories, bursaries, teacher training, and ECD.",
            "It equips learners with critical skills for future employment.",
            "It excludes self-serving marketing or inappropriate promotional products.",
        ],
        misconception_tags=["distributes_inappropriate_promotional_items", "treats_education_csi_as_commercial_vending"],
        svg_diagram=svg,
    )


def build_37_corporate_social_investment_csi_focus_areas_healthcare_and_welfare(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    community = sc["community"]

    prompt = (
        f"How does {company} direct its CSI resources toward healthcare and welfare in {community}?"
    )
    correct = "Funding mobile health screening clinics, supplying medical equipment to local clinics, supporting HIV/AIDS nutrition and treatment programs, and establishing safe houses for vulnerable children."
    distractors = [
        "Selling prescription medications at triple price outside community clinic gates.",
        "Demanding cash deposits before allowing injured patients into public ambulances.",
        "Dumping unsterilized hospital syringes in community public parks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="37_corporate_social_investment_csi_focus_areas_healthcare_and_welfare",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Healthcare CSI investments improve community survival and wellness: funding mobile diagnostic clinics for rural areas, "
            "supporting home-based caregivers, donating incubators or testing kits, and backing orphan welfare programs."
        ),
        hints=[
            "Healthcare CSI funds mobile clinics, medical equipment, and nutrition programs.",
            "It supports primary healthcare in communities with limited state clinics.",
            "It improves community health and human dignity.",
        ],
        misconception_tags=["confuses_healthcare_csi_with_illegal_drug_trafficking", "neglects_primary_healthcare_value"],
        svg_diagram=svg,
    )


def build_38_corporate_social_investment_csi_focus_areas_environment_and_green_economy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"In advancing the green economy, which CSI environmental projects represent best practice for {company}?"
    )
    correct = "Establishing community solar microgrids, supporting township waste-picker recycling cooperatives, planting indigenous trees, and rehabilitating wetlands and urban river catchments."
    distractors = [
        "Deforesting protected nature reserves to build private golf courses for company directors.",
        "Pumping untreated industrial chemical effluents into municipal drinking dams.",
        "Refusing to participate in national carbon emissions reduction initiatives.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="38_corporate_social_investment_csi_focus_areas_environment_and_green_economy",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Environmental CSI supports ecological sustainability: funding solar renewable energy in rural villages, "
            "supporting grassroots recycling buy-back centres, tree planting in arid townships, and water conservation projects."
        ),
        hints=[
            "Green CSI promotes renewable energy, recycling cooperatives, and ecosystem restoration.",
            "It supports communities while protecting natural biodiversity.",
            "It aligns corporate responsibility with national climate and environmental goals.",
        ],
        misconception_tags=["condones_illegal_environmental_destruction", "dismisses_green_economy_investments"],
        svg_diagram=svg,
    )


def build_39_corporate_social_investment_csi_focus_areas_sports_arts_and_culture(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    community = sc["community"]

    prompt = (
        f"Why does {company} sponsor youth sports leagues, community choirs, and arts centres in {community}?"
    )
    correct = "It promotes healthy lifestyles, builds social cohesion, provides constructive recreational alternatives that combat youth substance abuse, and uncovers creative and athletic talent."
    distractors = [
        "It forces all participants to sign exclusive commercial recording contracts with company executives.",
        "It guarantees that the company will win every professional sports tournament in the country.",
        "It allows the enterprise to deduct sports expenses as personal director living subsidies.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="39_corporate_social_investment_csi_focus_areas_sports_arts_and_culture",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Sports and cultural CSI investments provide vital social infrastructure for youth: channeling energy into healthy recreation, "
            "fostering discipline and teamwork, steering youth away from drugs and crime, and celebrating heritage."
        ),
        hints=[
            "Sports and arts promote healthy youth development and social cohesion.",
            "They provide alternatives to substance abuse and crime in disadvantaged communities.",
            "They build community pride, teamwork, and cultural expression.",
        ],
        misconception_tags=["treats_sports_sponsorship_as_personal_director_perk", "underestimates_youth_diversion_impact"],
        svg_diagram=svg,
    )


def build_40_advantages_of_csi_for_the_business(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"What are the major commercial and strategic advantages for {company} when it invests in well-designed CSI programs?"
    )
    correct = "Enhanced brand reputation, customer loyalty, improved B-BBEE scorecard status, tax deductions on qualifying donations, and lower operational risks through community goodwill."
    distractors = [
        "Complete exemption from paying all employee wages and supplier invoices for five years.",
        "The legal right to bypass all South African labour laws and occupational health standards.",
        "Automatic guarantee that the business will never face market downturns or economic competition.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="40_advantages_of_csi_for_the_business",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "CSI delivers proven corporate benefits: strengthening brand equity, securing B-BBEE Socio-Economic Development points, "
            "qualifying for Section 18A tax deduction rebates on donations, and building positive host-community relationships."
        ),
        hints=[
            "Benefits for business: brand equity, customer trust, B-BBEE points, Section 18A tax rebates.",
            "Community goodwill protects operations from local unrest and vandalism.",
            "It creates competitive differentiation in tenders and consumer markets.",
        ],
        misconception_tags=["assumes_csi_exempts_business_from_wage_laws", "confuses_csi_rebates_with_total_tax_immunity"],
        svg_diagram=svg,
    )


def build_41_advantages_of_csi_for_the_community(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    community = sc["community"]

    prompt = (
        f"How do authentic Corporate Social Investment programs directly benefit local communities like {community}?"
    )
    correct = "They provide upgraded public amenities, bursaries and marketable skills training, job opportunities, primary healthcare access, and support for vulnerable community members."
    distractors = [
        "They force community members to surrender their homes to company shareholders.",
        "They eliminate all democratic municipal elections in the local district.",
        "They require residents to purchase commercial factory shares using their pension savings.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="41_advantages_of_csi_for_the_community",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Community benefits are direct and transformational: improved school classrooms, cleaner drinking water, "
            "access to healthcare, vocational skills that lead to employment, and dignified support for the vulnerable."
        ),
        hints=[
            "Community benefits: infrastructure, healthcare, education, job skills, and poverty relief.",
            "CSI elevates standard of living and creates sustainable human capital.",
            "It empowers communities toward self-reliance.",
        ],
        misconception_tags=["assumes_csi_causes_land_dispossession", "ignores_community_empowerment_outcomes"],
        svg_diagram=svg,
    )


def build_42_disadvantages_and_challenges_of_csi_for_business(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"What significant challenges or disadvantages does {company} face when managing extensive CSI expenditure?"
    )
    correct = "It diverts financial capital from core operations, community expectations can escalate beyond corporate capacity, and poorly planned projects risk failure, causing community resentment."
    distractors = [
        "It leads to the immediate seizure of the enterprise by international courts of arbitration.",
        "It forces the company to dismiss all skilled South African engineers and technicians.",
        "It guarantees that all enterprise computers will immediately crash and delete financial ledgers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="42_disadvantages_and_challenges_of_csi_for_business",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "CSI challenges include: heavy financial costs that reduce short-term profits, managing community dependency and escalating demands, "
            "and project sustainability risks if community stakeholders are not actively involved in project ownership."
        ),
        hints=[
            "CSI requires ongoing financial and managerial resources that compete with core business needs.",
            "Community demands can escalate, creating friction if not all expectations are met.",
            "Projects without community buy-in often fall into disrepair once corporate funding ends.",
        ],
        misconception_tags=["believes_csi_has_zero_costs_or_risks", "ignores_community_dependency_challenges"],
        svg_diagram=svg,
    )


def build_43_evaluating_authenticity_vs_greenwashing_in_csi(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"When auditing {company}'s social reports, the sustainability committee guards against 'greenwashing'. "
        "What is greenwashing, and how is it distinguished from authentic corporate citizenship?"
    )
    correct = "Greenwashing is using misleading PR and superficial marketing to exaggerate environmental or social responsibility without making real operational changes, whereas authentic citizenship involves verifiable, deep systemic community impact."
    distractors = [
        "Greenwashing is painting factory walls with green waterproof enamel paint to protect against rust.",
        "Greenwashing is planting green vegetables in community gardens during agricultural training.",
        "Greenwashing is a mandatory accounting standard required by the South African Revenue Service.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="43_evaluating_authenticity_vs_greenwashing_in_csi",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Greenwashing refers to deceptive public relations where a company portrays itself as environmentally and socially conscious "
            "through token donations, while continuing destructive or unethical operational practices behind the scenes."
        ),
        hints=[
            "Greenwashing is cosmetic PR that masks unsustainable business practices.",
            "Authentic CSI involves verifiable, measured, and sustainable community impact.",
            "Look for deceptive marketing versus real operational and social change.",
        ],
        misconception_tags=["takes_greenwashing_literally_as_painting", "confuses_greenwashing_with_authentic_csi"],
        svg_diagram=svg,
    )


def build_44_csi_project_planning_and_needs_analysis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    community = sc["community"]

    prompt = (
        f"Before launching a new community project in {community}, why must {company} conduct a thorough community needs analysis?"
    )
    correct = "To ensure the project addresses the actual, self-identified priorities of the community rather than imposing paternalistic corporate assumptions, securing local ownership and long-term sustainability."
    distractors = [
        "To gather private personal banking passwords of all local residents for financial marketing.",
        "To decide how to evict all local residents before building a private executive holiday lodge.",
        "To ensure that no community member is ever consulted or permitted to give input on the project.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="44_csi_project_planning_and_needs_analysis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A needs analysis engages local leadership, municipal councils, and residents to identify genuine challenges (e.g., water vs sports fields). "
            "Participatory planning ensures the community values and maintains the facility long after construction."
        ),
        hints=[
            "A needs analysis identifies what the community actually requires, not what the business assumes.",
            "Community participation builds ownership, pride, and ongoing maintenance.",
            "Paternalistic imposition of unwanted projects leads to vandalized, abandoned facilities.",
        ],
        misconception_tags=["advocates_paternalistic_imposition_without_consultation", "ignores_community_needs_analysis"],
        svg_diagram=svg,
    )


def build_45_monitoring_and_evaluating_csi_community_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    csi_spend = sc["csi_spend"]

    prompt = (
        f"Managing an annual {csi_spend}, why must {company} conduct rigorous Monitoring and Evaluation (M&E) on all CSI projects?"
    )
    correct = "To measure whether the project achieved its intended social objectives, verify that funds were spent efficiently and honestly, identify operational bottlenecks, and guide future funding allocations."
    distractors = [
        "To demand that community members repay all donated funds with high compound interest.",
        "To automatically cancel the business registration of all partnering charitable organizations.",
        "To ensure that project beneficiaries are forced to work unpaid on company assembly lines.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="45_monitoring_and_evaluating_csi_community_impact",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Monitoring and Evaluation (M&E) tracks inputs, outputs, and long-term developmental outcomes. It ensures transparency, "
            "prevents misuse of funds, measures return on social investment, and informs continuous project improvement."
        ),
        hints=[
            "M&E measures whether social spending actually made a measurable difference in people's lives.",
            "It ensures financial accountability and tracks tangible social outcomes.",
            "It guides continuous improvement and future CSI budget allocations.",
        ],
        misconception_tags=["treats_csi_as_high_interest_loans", "assumes_monitoring_is_unnecessary_for_charity"],
        svg_diagram=svg,
    )


def build_46_social_auditing_and_triple_bottom_line_reporting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"In compiling its annual integrated report, {company} applies the 'Triple Bottom Line' framework (King IV). "
        "What three dimensions of performance does the Triple Bottom Line assess?"
    )
    correct = "Profit (financial performance), People (social impact and human rights), and Planet (environmental stewardship and ecological sustainability)."
    distractors = [
        "Price, Promotion, and Placement (the commercial retail marketing mix).",
        "Police, Prisons, and Prosecutors (the state criminal justice system).",
        "Piecemeal wages, Personal loans, and Pension penalties (the payroll deductions structure).",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="46_social_auditing_and_triple_bottom_line_reporting",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Triple Bottom Line (3Ps: Profit, People, Planet) measures organizational success comprehensively: "
            "economic viability (profit), social justice and community development (people), and environmental conservation (planet)."
        ),
        hints=[
            "Triple Bottom Line = Profit, People, Planet.",
            "It evaluates economic, social, and environmental performance together.",
            "King IV mandates integrated reporting reflecting all three dimensions.",
        ],
        misconception_tags=["confuses_triple_bottom_line_with_marketing_ps", "confuses_triple_bottom_line_with_criminal_justice"],
        svg_diagram=svg,
    )


def build_47_scenario_diagnosis_irresponsible_business_practices(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"A manufacturing enterprise in {company}'s industrial park dumped untreated chemical sludge into a municipal stormwater canal, "
        "bribed safety inspectors, and paid workers below the national minimum wage. Which diagnosis accurately classifies this conduct?"
    )
    correct = "Gross failure of corporate citizenship: criminal violation of environmental laws (NEMA), corruption under anti-bribery legislation, and unlawful exploitation breaching the National Minimum Wage Act and BCEA."
    distractors = [
        "Exemplary adherence to King IV corporate governance standards and outstanding transformational CSI.",
        "Flawless application of Carroll's philanthropic pyramid and model community partnership.",
        "Standard B-BBEE compliance that earns maximum socio-economic development scorecard points.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="47_scenario_diagnosis_irresponsible_business_practices",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Polluting public waterways, bribery, and sub-minimum wages violate South African statutory law, destroy public trust, "
            "endanger public health, and represent the complete antithesis of ethical corporate citizenship."
        ),
        hints=[
            "Identify the severe violations: illegal toxic dumping, bribery, and sub-minimum wages.",
            "These violate NEMA, anti-corruption statutes, and the National Minimum Wage Act.",
            "They represent corporate delinquency, not corporate social responsibility.",
        ],
        misconception_tags=["fails_to_identify_gross_corporate_delinquency", "confuses_illegal_conduct_with_best_practice"],
        svg_diagram=svg,
    )


def build_48_scenario_diagnosis_effective_community_development_programs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    initiative = sc["initiative"]
    community = sc["community"]

    prompt = (
        f"{company} consulted local leaders in {community}, funded {initiative}, provided accredited artisan certifications, "
        "and integrated graduates as certified maintenance subcontractors. Why is this project recognized as a model CSI initiative?"
    )
    correct = "It demonstrates genuine community consultation, delivers accredited long-term skills, creates sustainable economic livelihoods within corporate value chains, and avoids paternalistic dependency."
    distractors = [
        "It proves that hand-outs of cash with zero monitoring are the only effective form of community investment.",
        "It bankrupts the enterprise while forcing community members to leave the province permanently.",
        "It ensures that no local residents are ever allowed to gain technical employment.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_csi_impact_matrix_svg(seed)
    return make_6pillar_question(
        subskill_id="48_scenario_diagnosis_effective_community_development_programs",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Model CSI initiatives combine stakeholder consultation, accredited capacity-building, and integration into economic value chains, "
            "empowering community members toward long-term financial independence and enterprise growth."
        ),
        hints=[
            "Participatory planning, accredited skills, and supplier integration create sustainable impact.",
            "It replaces temporary handouts with lasting economic empowerment.",
            "It aligns community needs directly with local enterprise opportunities.",
        ],
        misconception_tags=["confuses_sustainable_empowerment_with_handouts", "underestimates_value_chain_integration"],
        svg_diagram=svg,
    )


def build_49_strategic_integration_of_business_citizenship_and_national_development(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]

    prompt = (
        f"How does aligning {company}'s corporate citizenship strategy with national development goals (such as the National Development Plan - NDP) benefit South Africa?"
    )
    correct = "It synchronizes private sector capital, technology, and managerial capability with national priorities: eradicating poverty, reducing inequality, expanding infrastructure, and boosting youth employment."
    distractors = [
        "It transfers ownership of all private business inventory to international speculative hedge funds.",
        "It legally prohibits all South African companies from conducting foreign export trade.",
        "It guarantees that commercial businesses will never have to file annual financial tax returns.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="49_strategic_integration_of_business_citizenship_and_national_development",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Aligning corporate social investment with the National Development Plan (NDP) and Sustainable Development Goals (SDGs) ensures "
            "that corporate resources target the country's most critical socio-economic priorities: poverty reduction, quality education, healthcare, and employment."
        ),
        hints=[
            "Aligning business CSI with national goals (NDP) multiplies socio-economic impact.",
            "It focuses resources on poverty eradication, youth employment, and infrastructure.",
            "Private sector innovation reinforces national developmental objectives.",
        ],
        misconception_tags=["assumes_national_alignment_leads_to_expropriation", "underestimates_public_private_alignment"],
        svg_diagram=svg,
    )


def build_50_master_corporate_citizenship_and_social_responsibility_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_CITIZENSHIP_BANK)
    company = sc["company"]
    csi_director = sc["csi_director"]

    prompt = (
        f"To achieve enduring excellence in corporate citizenship, {csi_director} formulates an overarching social responsibility framework for {company}. "
        "Which integrated policy BEST reflects comprehensive mastery of citizenship and responsibilities?"
    )
    correct = "Harmonizing constitutional citizen rights and duties, practicing ethical internal governance (King IV), executing participatory sustainable CSI aligned with B-BBEE, partnering with civil society/NGOs/CBOs, and reporting transparently on the Triple Bottom Line."
    distractors = [
        "Relying solely on one-off token cash donations to sports teams while dumping hazardous waste and paying sub-minimum wages.",
        "Refusing all contact with host communities, civil society, and government while conducting commercial operations in total secrecy.",
        "Liquidating all corporate assets and distributing cash indiscriminately on street corners without needs analysis.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_corporate_citizenship_pyramid_svg(seed)
    return make_6pillar_question(
        subskill_id="50_master_corporate_citizenship_and_social_responsibility_synthesis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Comprehensive citizenship synthesizes all dimensions: constitutional rights and civic duties, internal ethical governance, "
            "participatory needs-driven CSI, collaboration with NGOs and CBOs, and transparent Triple Bottom Line (People, Planet, Profit) reporting."
        ),
        hints=[
            "Look for the comprehensive model that unites constitutional rights, ethical governance, participatory CSI, and Triple Bottom Line reporting.",
            "True citizenship balances financial success with social and environmental accountability.",
            "It creates sustainable shared value for business and society.",
        ],
        misconception_tags=["relies_on_superficial_pr_tokens", "neglects_triple_bottom_line_integration"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Dictionary of Archetype Builders 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_meaning_and_scope_of_civil_society": build_26_meaning_and_scope_of_civil_society,
    "27_role_of_civil_society_essential_service_provision": build_27_role_of_civil_society_essential_service_provision,
    "28_role_of_civil_society_advocacy_and_accountability": build_28_role_of_civil_society_advocacy_and_accountability,
    "29_meaning_and_structure_of_ngos_non_governmental_organisations": build_29_meaning_and_structure_of_ngos_non_governmental_organisations,
    "30_role_and_functions_of_ngos_in_community_development": build_30_role_and_functions_of_ngos_in_community_development,
    "31_funding_and_sustainability_challenges_of_ngos": build_31_funding_and_sustainability_challenges_of_ngos,
    "32_meaning_and_structure_of_cbos_community_based_organisations": build_32_meaning_and_structure_of_cbos_community_based_organisations,
    "33_role_and_grassroots_impact_of_cbos": build_33_role_and_grassroots_impact_of_cbos,
    "34_comparing_ngos_and_cbos_scope_and_governance": build_34_comparing_ngos_and_cbos_scope_and_governance,
    "35_partnerships_between_business_ngos_and_government": build_35_partnerships_between_business_ngos_and_government,
    "36_corporate_social_investment_csi_focus_areas_education": build_36_corporate_social_investment_csi_focus_areas_education,
    "37_corporate_social_investment_csi_focus_areas_healthcare_and_welfare": build_37_corporate_social_investment_csi_focus_areas_healthcare_and_welfare,
    "38_corporate_social_investment_csi_focus_areas_environment_and_green_economy": build_38_corporate_social_investment_csi_focus_areas_environment_and_green_economy,
    "39_corporate_social_investment_csi_focus_areas_sports_arts_and_culture": build_39_corporate_social_investment_csi_focus_areas_sports_arts_and_culture,
    "40_advantages_of_csi_for_the_business": build_40_advantages_of_csi_for_the_business,
    "41_advantages_of_csi_for_the_community": build_41_advantages_of_csi_for_the_community,
    "42_disadvantages_and_challenges_of_csi_for_business": build_42_disadvantages_and_challenges_of_csi_for_business,
    "43_evaluating_authenticity_vs_greenwashing_in_csi": build_43_evaluating_authenticity_vs_greenwashing_in_csi,
    "44_csi_project_planning_and_needs_analysis": build_44_csi_project_planning_and_needs_analysis,
    "45_monitoring_and_evaluating_csi_community_impact": build_45_monitoring_and_evaluating_csi_community_impact,
    "46_social_auditing_and_triple_bottom_line_reporting": build_46_social_auditing_and_triple_bottom_line_reporting,
    "47_scenario_diagnosis_irresponsible_business_practices": build_47_scenario_diagnosis_irresponsible_business_practices,
    "48_scenario_diagnosis_effective_community_development_programs": build_48_scenario_diagnosis_effective_community_development_programs,
    "49_strategic_integration_of_business_citizenship_and_national_development": build_49_strategic_integration_of_business_citizenship_and_national_development,
    "50_master_corporate_citizenship_and_social_responsibility_synthesis": build_50_master_corporate_citizenship_and_social_responsibility_synthesis,
}

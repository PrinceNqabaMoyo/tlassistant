"""Grade 11 Business Studies Term 1 Topic 5: Business sectors.
Archetypes 26 to 50 (Public vs Private Sectors, Formal vs Informal Sectors, Beneficiation, and Sector Case Studies).

Complies strictly with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_business_studies.term_1.business_sectors_common import (
    ENTERPRISE_SECTORS_BANK,
    build_formal_vs_informal_comparison_svg,
    build_public_vs_private_quadrant_svg,
    build_three_sectors_economic_chain_svg,
    make_6pillar_question,
)


def build_26_public_sector_meaning_and_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In South Africa, the state establishes entities such as Eskom, Transnet, public hospitals, and the South African Post Office. "
        "What defines the core purpose and funding of the PUBLIC SECTOR?"
    )
    correct = (
        "Enterprises and institutions owned and funded by the state through taxation to provide essential public services and infrastructure without a primary profit motive."
    )
    d1 = "Privately owned commercial retail companies funded by individual equity shareholders to maximize dividend yields."
    d2 = "Unregistered township survivalist micro-traders operating strictly on informal cash terms."
    d3 = "International non-governmental charities funded by foreign embassies to conduct wildlife research."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="26_public_sector_meaning_and_purpose",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The public sector encompasses state-owned enterprises, government departments, and municipal services. "
            "Its mission is public welfare, strategic infrastructure, and essential social goods funded primarily through taxes."
        ),
        hints=[
            "Who owns and finances entities like public schools, police, and Eskom?",
            "The government / state, using public tax funds.",
            "The public sector provides essential services and infrastructure for public benefit.",
        ],
        misconception_tags=["confusing_public_with_private_sector", "public_sector_mandate_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_public_vs_private_quadrant_svg(seed), "diagram_role": "context"},
    )


def build_27_private_sector_meaning_and_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Enterprises such as Shoprite, Sasol, Discovery, and local family-owned bakeries operate in the PRIVATE SECTOR. "
        "What is the foundational operational driver and funding model of the private sector?"
    )
    correct = (
        "Businesses owned and financed by private entrepreneurs and investors with the primary objective of earning commercial profit and growing capital."
    )
    d1 = "State departments financed through parliamentary treasury budget allocations to provide free municipal water."
    d2 = "Communal tribal trusts funded exclusively through statutory mining royalty transfers."
    d3 = "Government regulatory tribunals tasked with investigating corporate anti-competitive cartels."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="27_private_sector_meaning_and_purpose",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The private sector is driven by private initiative, enterprise, and capital investment. "
            "Businesses take commercial risks to deliver goods and services in exchange for profit, driving economic growth and tax revenue."
        ),
        hints=[
            "Who owns and takes financial risks in commercial stores and private corporations?",
            "Private individuals, entrepreneurs, and shareholders seeking a return on capital.",
            "The private sector is owned by private individuals and motivated by commercial profit.",
        ],
        misconception_tags=["private_sector_motive_misunderstanding", "confusing_private_with_state_initiatives"],
        diagram_spec={"kind": "inline_svg", "svg": build_public_vs_private_quadrant_svg(seed), "diagram_role": "context"},
    )


def build_28_public_vs_private_sector_comparative_roles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "How do the public sector and the private sector interact and support each other in the national South African economy?"
    )
    correct = (
        "The public sector provides legal governance, basic education, and national infrastructure (roads, ports, energy), "
        "enabling private enterprises to trade profitably, which in turn generates the tax revenue that funds public services."
    )
    d1 = "The public sector competes to bankrupt all private businesses and take over retail grocery shops."
    d2 = "The private sector pays zero taxes while the public sector operates private gold mines exclusively."
    d3 = "The two sectors are legally prohibited from ever trading or communicating under the Companies Act."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="28_public_vs_private_sector_comparative_roles",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "There is deep symbiosis between the sectors: state infrastructure (rail, ports, roads, electricity, courts) enables "
            "private commerce, while private corporate taxes and employee PAYE fund the state's budget."
        ),
        hints=[
            "What does each sector give to the other?",
            "State gives infrastructure, security, and laws; private business gives goods, jobs, and tax revenue.",
            "Both sectors depend on each other for economic functioning and sustainability.",
        ],
        misconception_tags=["antagonistic_sector_myth", "public_private_symbiosis_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_public_vs_private_quadrant_svg(seed), "diagram_role": "context"},
    )


def build_29_public_private_partnerships_ppp_infrastructure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A provincial government partners with a consortium of private civil engineering firms to build, finance, and operate "
        "a toll highway corridor for twenty years before handing it back to the state. What economic arrangement does this illustrate?"
    )
    correct = (
        "A Public-Private Partnership (PPP); combining state authority and public service with private sector capital, technical efficiency, and risk-sharing."
    )
    d1 = "An informal cash sector barter exchange operating without legal contracts."
    d2 = "A hostile corporate takeover where private engineers confiscate provincial land permanently."
    d3 = "A primary agricultural cooperative dividing land parcels among subsistence crop farmers."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="29_public_private_partnerships_ppp_infrastructure",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A PPP (Public-Private Partnership) is a contractual agreement between a public entity and a private enterprise, "
            "where the private party performs a public function or develops infrastructure, sharing financial, technical, and operational risks."
        ),
        hints=[
            "What is the term for a joint contract between the government and a private business to build infrastructure?",
            "PPP stands for Public-Private Partnership.",
            "PPPs combine public oversight with private sector capital and efficiency.",
        ],
        misconception_tags=["confusing_ppp_with_privatization", "infrastructure_contract_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_public_vs_private_quadrant_svg(seed), "diagram_role": "context"},
    )


def build_30_formal_sector_meaning_and_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A registered commercial manufacturing company in Durban has a CIPC company registration number, pays corporate tax "
        "to SARS, and files monthly UIF and PAYE returns. Which economic sector does it belong to, and what defines this sector?"
    )
    correct = (
        "The FORMAL SECTOR; legally registered, officially recorded in national GDP statistics, paying taxes, and adhering to statutory labour laws."
    )
    d1 = "The INFORMAL SECTOR; operating without official documentation, licenses, or statutory employment contracts."
    d2 = "The SUBSISTENCE SECTOR; producing small agricultural crops consumed solely by immediate family members."
    d3 = "The COMMUNAL SECTOR; governed strictly by customary tribal chieftains without monetary banking records."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="30_formal_sector_meaning_and_characteristics",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The formal sector comprises businesses that are legally registered (CIPC), pay taxes (SARS), have physical street addresses, "
            "comply with labour laws (BCEA, OHSA), and are officially measured in national economic statistics."
        ),
        hints=[
            "Identify the sector characterized by legal registration, tax compliance, and official records.",
            "Businesses with CIPC registration and SARS tax numbers belong to the formal sector.",
            "The formal sector is officially recognized, taxed, and monitored by the government.",
        ],
        misconception_tags=["confusing_formal_with_informal", "registration_criteria_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_formal_vs_informal_comparison_svg(seed), "diagram_role": "context"},
    )


def build_31_informal_sector_meaning_and_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A street vendor sells fresh fruit, mobile airtime, and snacks at a busy taxi rank in Soweto, operating without a "
        "CIPC company registration or commercial bank merchant terminal. What defines this INFORMAL SECTOR enterprise?"
    )
    correct = (
        "An unregistered, small-scale, cash-based business operating outside the formal tax and regulatory net, usually for self-employment survival."
    )
    d1 = "A state-owned monopoly subsidized by parliamentary fiscal budget votes."
    d2 = "A public company listed on the Johannesburg Stock Exchange with institutional shareholders."
    d3 = "A secondary industrial steel foundry operating heavy electric blast furnaces."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="31_informal_sector_meaning_and_characteristics",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The informal sector consists of economic activities that are not registered with the CIPC or SARS. "
            "They operate on cash, have minimal overheads, maintain no formal accounting ledgers, and provide vital survivalist self-employment."
        ),
        hints=[
            "What defines street hawkers, roadside car washes, and home-based spazas?",
            "Unregistered with CIPC, cash-based, and operating without formal corporate licenses.",
            "The informal sector comprises unregistered micro-enterprises providing grassroots self-employment.",
        ],
        misconception_tags=["informal_sector_illegality_fallacy", "unregistered_enterprise_definition_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_formal_vs_informal_comparison_svg(seed), "diagram_role": "context"},
    )


def build_32_informal_sector_socio_economic_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Why is the informal sector considered a vital socio-economic buffer in the South African economy?"
    )
    correct = (
        "It provides immediate survival income and self-employment for millions who cannot find formal work, "
        "and offers accessible, small-quantity goods in township communities."
    )
    d1 = "It pays sixty percent of all national corporate tax revenue directly to SARS."
    d2 = "It finances deep-level offshore oil and gas drilling platforms in the ocean."
    d3 = "It issues sovereign national bonds to foreign institutional investment funds."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="32_informal_sector_socio_economic_role",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Given high formal unemployment, the informal sector is a lifeline. It provides livelihoods, allows consumers to buy "
            "convenient, broken-bulk items near home, fosters entrepreneurial skills, and reduces extreme poverty."
        ),
        hints=[
            "How does street trading help families when formal factory jobs are scarce?",
            "It generates daily income to buy food and support dependents.",
            "The informal sector acts as a social safety net, absorbing unemployed jobseekers.",
        ],
        misconception_tags=["dismissing_informal_economic_value", "poverty_buffer_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_formal_vs_informal_comparison_svg(seed), "diagram_role": "context"},
    )


def build_33_informal_sector_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which operational impediment represents the most severe obstacle preventing informal street vendors and spaza shops "
        "from expanding into larger commercial enterprises?"
    )
    correct = (
        "Lack of access to commercial bank financing and trade credit, absence of permanent secure trading premises, and exposure to crime and weather."
    )
    d1 = "Excessive stock market listing compliance fees and audited quarterly shareholder reports."
    d2 = "Severe currency exchange transaction costs when trading on international commodity exchanges."
    d3 = "Mandatory statutory requirements to provide private corporate jet transport for management."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="33_informal_sector_challenges",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Informal operators face severe structural barriers: no formal credit histories to secure bank loans, no title deeds "
            "for collateral, exposure to rain/sun without premises, vulnerable cash storage attracting crime, and municipal confiscations."
        ),
        hints=[
            "Can an unregistered street vendor walk into a commercial bank and easily get a million-rand expansion loan?",
            "No, because they lack registered financials, tax returns, and collateral.",
            "Lack of finance, lack of secure premises, and lack of credit access restrict informal growth.",
        ],
        misconception_tags=["ignoring_informal_financial_barriers", "credit_access_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_formal_vs_informal_comparison_svg(seed), "diagram_role": "context"},
    )


def build_34_transition_from_informal_to_formal_sector(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A successful township catering business decides to formalize its operations. What specific steps must the owner "
        "take to transition from the informal sector to the formal sector?"
    )
    correct = (
        "Register the business with CIPC, obtain a SARS income tax number, open a business bank account, and secure necessary municipal health permits."
    )
    d1 = "Apply for a commercial pilot's license and purchase an ocean-going cargo vessel."
    d2 = "Transfer all personal savings into foreign offshore cryptocurrency exchanges without reporting."
    d3 = "Cease all commercial transactions and operate exclusively as an unregistered family charity."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="34_transition_from_informal_to_formal_sector",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Formalization requires legal registration with the Companies and Intellectual Property Commission (CIPC), registering "
            "for tax with SARS, complying with municipal health/zoning bylaws, and maintaining auditable financial banking records."
        ),
        hints=[
            "What legal and statutory bodies make a business official in South Africa?",
            "CIPC for company registration and SARS for tax registration.",
            "Registering with CIPC, SARS, and securing municipal permits establishes formal sector status.",
        ],
        misconception_tags=["misunderstanding_formalization_process", "cipc_sars_registration_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_formal_vs_informal_comparison_svg(seed), "diagram_role": "context"},
    )


def build_35_primary_sector_value_addition_beneficiation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Rather than exporting raw unrefined platinum ore to Europe, a South African industrial initiative refines and manufactures "
        "catalytic converters and platinum jewellery locally. What is this economic process called, and why is it beneficial?"
    )
    correct = (
        "Beneficiation (local value addition); it captures higher export revenue, establishes domestic manufacturing industries, and creates skilled technical jobs."
    )
    d1 = "Retrenchment; it shuts down domestic mines to reduce physical labour overheads."
    d2 = "Dumping; it sells raw commodities abroad at prices below the domestic cost of extraction."
    d3 = "Informalization; it transfers mineral rights to unregistered township street traders."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="35_primary_sector_value_addition_beneficiation",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Beneficiation refers to processing raw mined minerals or agricultural crops domestically into manufactured goods "
            "before exporting. This captures higher profits, builds industrial capability, and creates sustainable skilled employment."
        ),
        hints=[
            "What is the term for refining and processing raw minerals into manufactured goods within the country?",
            "Beneficiation adds value to raw mineral extraction before export.",
            "Local beneficiation retains economic wealth, industrial technology, and employment inside South Africa.",
        ],
        misconception_tags=["confusing_beneficiation_with_dumping", "value_addition_term_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_36_secondary_sector_technology_and_automation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"{enterprise['secondary_name']} invests in automated robotic welding arms and computerized numerical control (CNC) "
        f"cutting tools. How does technological automation transform the secondary manufacturing sector?"
    )
    correct = (
        "It elevates precision quality, speeds up production cycles, reduces material scrap wastage, and requires higher-skilled technician labour."
    )
    d1 = "It legally dissolves the factory's requirement to maintain fire insurance coverage."
    d2 = "It forces the enterprise to source raw materials exclusively from foreign oceanic islands."
    d3 = "It eliminates all electricity consumption across factory manufacturing lines."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="36_secondary_sector_technology_and_automation",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Modern secondary manufacturing leverages 4IR technologies: robotics, CNC machinery, and IoT sensors. "
            "This boosts unit productivity, ensures uniform quality standards, cuts waste, and shifts labour demand toward technical skills."
        ),
        hints=[
            "What are the benefits of using precision robotic machines on an assembly line?",
            "High precision, zero fatigue, faster output, less waste, and higher technical efficiency.",
            "Automation transforms manufacturing by raising speed, precision, and requiring skilled operators.",
        ],
        misconception_tags=["automation_is_only_a_cost", "4ir_manufacturing_impact_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_37_tertiary_sector_digital_transformation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"Commercial banks and retailers supporting {enterprise['tertiary_name']} adopt mobile tap-to-pay apps, "
        f"algorithmic credit scoring, and automated cloud warehousing. What does this digital transformation achieve in the tertiary sector?"
    )
    correct = (
        "It dramatically reduces transaction friction, expands market reach, enables 24/7 service delivery, and speeds up customer settlement."
    )
    d1 = "It eliminates the need for any physical raw materials in the primary agricultural sector."
    d2 = "It legally compels all retail shoppers to surrender their physical identity documents."
    d3 = "It automatically exempts commercial retailers from paying municipal business licenses."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="37_tertiary_sector_digital_transformation",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Digital technology revolutionizes tertiary services: mobile banking, e-commerce, cloud inventory management, and "
            "instant electronic fund transfers lower transaction costs, expand customer convenience, and accelerate commercial exchange."
        ),
        hints=[
            "How has mobile banking and online retail shopping changed the services industry?",
            "Transactions are instant, available 24/7, and frictionless.",
            "Digital transformation enhances speed, convenience, and reach across the tertiary sector.",
        ],
        misconception_tags=["underestimating_fintech_impact", "tertiary_digitization_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_38_petrol_station_case_intersectoral_linkages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A retail Shell / Engen service station at a busy highway intersection pumps petrol, sells vehicle engine oil, "
        "and operates an all-night convenience grocery mart. In which sector does this petrol station operate, and where does its fuel originate?"
    )
    correct = (
        "Operates in the TERTIARY SECTOR (retailing & services); selling refined fuel manufactured in the SECONDARY SECTOR (refineries) "
        "from crude oil extracted in the PRIMARY SECTOR (oil wells)."
    )
    d1 = "Operates in the PRIMARY SECTOR; pumping raw subterranean petroleum directly into consumer motor vehicle tanks."
    d2 = "Operates in the SECONDARY SECTOR; smelting vehicle engine parts on-site in the convenience mart."
    d3 = "Operates in the INFORMAL SECTOR; operating without health permits or wholesale supply contracts."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="38_petrol_station_case_intersectoral_linkages",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A petrol service station is a retailer (tertiary sector). It does not extract oil or refine petrol on-site; "
            "it sells refined petroleum (secondary sector) derived from crude oil extraction (primary sector), illustrating multi-sector linkages."
        ),
        hints=[
            "Does a petrol station pump raw unrefined crude oil or retail finished fuel to drivers?",
            "It retails finished fuel to consumers, making it a tertiary service business.",
            "Petrol stations retail goods produced by refineries from extracted crude oil.",
        ],
        misconception_tags=["misclassifying_petrol_stations_as_primary", "retail_distribution_classification_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_39_textile_and_apparel_case_sector_classification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Consider the enterprise chain: (1) Pecher Cotton Farms, (2) Fayi Clothing Manufacturers, and (3) Elegant Fashions retail boutiques. "
        "Which classification correctly matches each enterprise to its appropriate business sector?"
    )
    correct = (
        "1. Pecher Cotton Farms = Primary Sector; 2. Fayi Clothing Manufacturers = Secondary Sector; 3. Elegant Fashions = Tertiary Sector."
    )
    d1 = "1. Pecher Cotton Farms = Tertiary Sector; 2. Fayi Clothing Manufacturers = Primary Sector; 3. Elegant Fashions = Secondary Sector."
    d2 = "1. Pecher Cotton Farms = Secondary Sector; 2. Fayi Clothing Manufacturers = Tertiary Sector; 3. Elegant Fashions = Primary Sector."
    d3 = "1. Pecher Cotton Farms = Primary Sector; 2. Fayi Clothing Manufacturers = Primary Sector; 3. Elegant Fashions = Secondary Sector."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="39_textile_and_apparel_case_sector_classification",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Pecher Cotton Farms cultivates crops (Primary); Fayi Clothing weaves fabric and sews garments (Secondary); "
            "and Elegant Fashions retails garments to consumers (Tertiary)."
        ),
        hints=[
            "Farming = Primary. Manufacturing clothes = Secondary. Selling clothes in a store = Tertiary.",
            "Match each business activity to its corresponding economic sector.",
            "Farm (Primary) -> Factory (Secondary) -> Retail Store (Tertiary).",
        ],
        misconception_tags=["misclassifying_textile_value_chain", "case_study_sector_matching_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_40_mining_and_metallurgy_case_sector_classification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Trace the platinum value chain: (1) Anglo Platinum deep-level shafts, (2) Rustenburg Base Metal Refiners smelting ingots, "
        "and (3) De Beers Jewellery Boutiques retailing engagement rings. How are these operations classified?"
    )
    correct = (
        "1. Shafts = Primary (Extraction); 2. Refiners = Secondary (Processing / Metallurgy); 3. Boutiques = Tertiary (Retail & Services)."
    )
    d1 = "1. Shafts = Secondary; 2. Refiners = Primary; 3. Boutiques = Tertiary."
    d2 = "1. Shafts = Tertiary; 2. Refiners = Secondary; 3. Boutiques = Primary."
    d3 = "1. Shafts = Primary; 2. Refiners = Tertiary; 3. Boutiques = Secondary."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="40_mining_and_metallurgy_case_sector_classification",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Mining raw platinum is primary extraction; refining/smelting raw ore into pure metal and jewellery fabrication is "
            "secondary transformation; and retailing jewellery in shopping mall stores is tertiary service."
        ),
        hints=[
            "Mining = Primary. Smelting/Manufacturing = Secondary. Jewellery store = Tertiary.",
            "Extraction is primary; processing is secondary; retailing is tertiary.",
            "This classic chain demonstrates the progression through all three sectors.",
        ],
        misconception_tags=["mining_chain_misclassification", "smelting_sector_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_41_citrus_and_beverage_case_sector_classification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Examine the beverage supply chain: (1) Letsitele Citrus Orchards picking oranges, (2) Limpopo Juice Bottlers pasteurizing "
        "concentrate into cartons, and (3) Spar Supermarkets selling chilled juices. What is the correct sectoral classification?"
    )
    correct = (
        "1. Citrus Orchards = Primary Sector; 2. Juice Bottlers = Secondary Sector; 3. Spar Supermarkets = Tertiary Sector."
    )
    d1 = "1. Citrus Orchards = Secondary Sector; 2. Juice Bottlers = Tertiary Sector; 3. Spar Supermarkets = Primary Sector."
    d2 = "1. Citrus Orchards = Tertiary Sector; 2. Juice Bottlers = Primary Sector; 3. Spar Supermarkets = Secondary Sector."
    d3 = "1. Citrus Orchards = Primary Sector; 2. Juice Bottlers = Primary Sector; 3. Spar Supermarkets = Secondary Sector."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="41_citrus_and_beverage_case_sector_classification",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Orchard harvesting is agricultural extraction (Primary); bottling and pasteurization is food processing (Secondary); "
            "and supermarket retailing is distribution and commerce (Tertiary)."
        ),
        hints=[
            "Growing fruit = Primary. Bottling juice = Secondary. Selling juice in a supermarket = Tertiary.",
            "Follow the agricultural processing value chain from orchard to shelf.",
            "Orchard (Primary) -> Bottler (Secondary) -> Supermarket (Tertiary).",
        ],
        misconception_tags=["agro_processing_classification_error", "food_beverage_chain_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_42_scenario_identification_primary_activities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"Read the following case extract:\n"
        f"'{enterprise['primary_name']} focuses on {enterprise['primary_act']} Meanwhile, {enterprise['secondary_name']} "
        f"handles manufacturing, and {enterprise['tertiary_name']} handles retail distribution.'\n"
        f"Quote the activity belonging strictly to the PRIMARY SECTOR."
    )
    correct = enterprise['primary_act']
    d1 = enterprise['secondary_act']
    d2 = enterprise['tertiary_act']
    d3 = "Auditing financial statements and preparing corporate tax returns for SARS."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="42_scenario_identification_primary_activities",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            f"The activity '{enterprise['primary_act']}' deals directly with harvesting or extracting raw natural resources, "
            f"placing it strictly in the primary sector."
        ),
        hints=[
            "Which activity describes extracting, cultivating, or harvesting raw materials from nature?",
            "Look for farming, fishing, mining, or forestry extraction in the text.",
            "The extraction activity quoted from the case belongs to the primary sector.",
        ],
        misconception_tags=["misidentifying_primary_quote", "case_study_activity_mapping_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_43_scenario_identification_secondary_activities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"Read the case scenario:\n"
        f"'{enterprise['primary_name']} extracts raw inputs. Furthermore, {enterprise['secondary_name']} specializes in "
        f"{enterprise['secondary_act']} Finally, goods are delivered to retail outlets.'\n"
        f"Quote the activity belonging strictly to the SECONDARY SECTOR."
    )
    correct = enterprise['secondary_act']
    d1 = enterprise['primary_act']
    d2 = enterprise['tertiary_act']
    d3 = "Marketing promotional sales campaigns on national television broadcasts."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="43_scenario_identification_secondary_activities",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            f"The activity '{enterprise['secondary_act']}' involves manufacturing, transforming, or processing raw materials "
            f"into usable finished or intermediate goods, defining the secondary sector."
        ),
        hints=[
            "Which activity describes processing, assembling, manufacturing, or converting raw materials?",
            "Look for factory transformation or industrial processing in the scenario.",
            "The manufacturing/processing activity quoted belongs to the secondary sector.",
        ],
        misconception_tags=["misidentifying_secondary_quote", "processing_activity_identification_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_44_scenario_identification_tertiary_activities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"Read the enterprise summary:\n"
        f"'{enterprise['primary_name']} harvests inputs. {enterprise['secondary_name']} processes materials. "
        f"Lastly, {enterprise['tertiary_name']} is tasked with {enterprise['tertiary_act']}'\n"
        f"Quote the activity belonging strictly to the TERTIARY SECTOR."
    )
    correct = enterprise['tertiary_act']
    d1 = enterprise['primary_act']
    d2 = enterprise['secondary_act']
    d3 = "Operating open-cast coal draglines in coastal sedimentary basins."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="44_scenario_identification_tertiary_activities",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            f"The activity '{enterprise['tertiary_act']}' involves services, logistics, retailing, financing, or distribution "
            f"connecting products with consumers, placing it strictly in the tertiary sector."
        ),
        hints=[
            "Which activity describes service provision, retailing, transport, or commercial distribution?",
            "Look for marketing, sales, financing, transport, or warehousing in the text.",
            "The service/distribution activity quoted belongs to the tertiary sector.",
        ],
        misconception_tags=["misidentifying_tertiary_quote", "services_identification_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_45_cross_sectoral_matrix_classification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"Classify the operations of {enterprise['primary_name']}, {enterprise['secondary_name']}, and {enterprise['tertiary_name']}:\n"
        f"• Operation 1: {enterprise['primary_act']}\n"
        f"• Operation 2: {enterprise['secondary_act']}\n"
        f"• Operation 3: {enterprise['tertiary_act']}\n"
        f"Which classification correctly maps Operations 1, 2, and 3 to their sectors?"
    )
    correct = "Operation 1 = Primary Sector; Operation 2 = Secondary Sector; Operation 3 = Tertiary Sector."
    d1 = "Operation 1 = Secondary Sector; Operation 2 = Primary Sector; Operation 3 = Tertiary Sector."
    d2 = "Operation 1 = Tertiary Sector; Operation 2 = Secondary Sector; Operation 3 = Primary Sector."
    d3 = "Operation 1 = Primary Sector; Operation 2 = Tertiary Sector; Operation 3 = Secondary Sector."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="45_cross_sectoral_matrix_classification",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Operation 1 extracts/harvests natural resources (Primary); Operation 2 processes/manufactures goods (Secondary); "
            "and Operation 3 distributes, retails, and finances goods (Tertiary)."
        ),
        hints=[
            "Extraction = Primary. Manufacturing = Secondary. Services & retail = Tertiary.",
            "Map each operation to its corresponding economic classification.",
            "Operation 1 (Primary) -> Operation 2 (Secondary) -> Operation 3 (Tertiary).",
        ],
        misconception_tags=["matrix_mapping_inversion", "multi_sector_classification_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_46_sectoral_gdp_contribution_analysis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Economic data reveals that over the past century, South Africa's economy shifted from being dominated by agriculture "
        "and mining (primary) to being dominated by finance, trade, and retail (tertiary accounts for ~68% of GDP). "
        "What does this structural economic transition signify?"
    )
    correct = (
        "The economy has matured from an agrarian and mineral-extractive base into an advanced, diversified, services-driven modern economy."
    )
    d1 = "The country has completely run out of all underground minerals and arable agricultural farm soil."
    d2 = "The government has legally banned all physical manufacturing factories from operating."
    d3 = "All citizens are now legally required to work exclusively in commercial retail supermarkets."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="46_sectoral_gdp_contribution_analysis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "As economies develop, technological efficiency in agriculture and manufacturing allows more labour and capital "
            "to transition into financial services, communications, retail, healthcare, and tourism, expanding the tertiary sector share."
        ),
        hints=[
            "What does a growing tertiary sector share indicate about an economy's developmental stage?",
            "It signifies maturation into a modern, service-based and knowledge-driven economy.",
            "Economic development naturally shifts dominance from raw extraction to advanced services.",
        ],
        misconception_tags=["misinterpreting_structural_gdp_shifts", "economic_maturation_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_47_sectoral_employment_absorption_capacity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "When comparing the employment absorption capacity of the three sectors, why do primary agriculture and tertiary retail "
        "often absorb large numbers of low-skilled and semi-skilled workers compared to capital-intensive heavy secondary manufacturing?"
    )
    correct = (
        "Agriculture and retail involve labour-intensive activities (harvesting, packing, shelving, customer service) that require large workforces, "
        "whereas heavy manufacturing relies heavily on automated capital machinery."
    )
    d1 = "Heavy manufacturing is legally prohibited from employing human workers under South African labour statutes."
    d2 = "Agriculture pays higher executive salaries than commercial investment banks."
    d3 = "Retail supermarkets require all cashiers to hold postgraduate engineering degrees."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="47_sectoral_employment_absorption_capacity",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Sectors vary in labour-intensity. Agriculture (picking, weeding) and retail (merchandising, cashiering) can rapidly "
            "absorb semi-skilled entry-level job seekers, whereas automated manufacturing requires heavy capital investment and specialized technicians."
        ),
        hints=[
            "Why can farms and retail stores hire more entry-level workers than an automated car assembly plant?",
            "They are labour-intensive and have lower barriers to entry for semi-skilled labour.",
            "Labour-intensive sectors provide vital entry-level employment absorption.",
        ],
        misconception_tags=["labour_intensity_vs_capital_intensity_confusion", "employment_capacity_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_48_sustainable_practices_across_three_sectors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "How can environmental sustainability be actively implemented across all three business sectors?"
    )
    correct = (
        "Primary: drip irrigation and soil conservation; Secondary: renewable solar power and zero-waste recycling; "
        "Tertiary: paperless digital invoicing and electric delivery fleets."
    )
    d1 = "Primary: clear-cutting all indigenous forests; Secondary: releasing untreated toxic chemical waste; Tertiary: printing paper flyers."
    d2 = "Primary: abandoning all agriculture; Secondary: shutting all power grids; Tertiary: banning consumer retail trade."
    d3 = "Primary: mining with high explosives in residential suburbs; Secondary: burning plastic scrap; Tertiary: burning unsold stock."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="48_sustainable_practices_across_three_sectors",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Environmental sustainability requires tailored sector actions: eco-farming and water conservation in the primary sector; "
            "clean manufacturing and emission filters in the secondary sector; and digital paperless systems and green logistics in tertiary."
        ),
        hints=[
            "Identify green, sustainable practices appropriate for farming, manufacturing, and retail.",
            "Soil conservation for farming, solar/recycling for factories, and paperless/electric logistics for retail.",
            "Sustainability applies across all three sectors through resource efficiency and waste minimization.",
        ],
        misconception_tags=["viewing_sustainability_as_single_sector", "green_economy_practices_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_49_government_support_programmes_across_sectors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "The South African Department of Trade, Industry and Competition (DTIC) and the Land Bank provide targeted sectoral support. "
        "Which pairing correctly matches a state support programme with its intended economic sector?"
    )
    correct = (
        "Primary Sector: Land Bank agricultural concession loans and drought relief; Secondary Sector: DTIC Manufacturing Competitiveness Enhancement Programme (MCEP)."
    )
    d1 = "Primary Sector: Luxury yacht export tax write-offs; Secondary Sector: Spaza shop micro-lending lottery grants."
    d2 = "Tertiary Sector: Subsidized underground coal dragline excavator rentals; Primary Sector: Airline frequent flyer miles."
    d3 = "Secondary Sector: Free seed corn for urban residential backyard gardens; Primary Sector: Shopping mall escalator rebates."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="49_government_support_programmes_across_sectors",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Government designs targeted interventions: the Land Bank finances primary agricultural development, while the DTIC's "
            "industrial financing programmes (e.g. MCEP, Black Industrialist Scheme) support secondary manufacturing upgrading."
        ),
        hints=[
            "Which institution supports farmers, and which department supports factory manufacturers?",
            "Land Bank supports agriculture (primary); DTIC supports industrial manufacturing (secondary).",
            "State incentives are aligned to specific sectoral development goals.",
        ],
        misconception_tags=["misidentifying_government_programmes", "sectoral_incentive_allocation_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_50_master_intersectoral_value_chain_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"An integrated South African conglomerate owns timber plantations in Sabie, a furniture factory in Witbank, "
        f"and retail showrooms across Gauteng.\n"
        f"• Timber felling faces unseasonal forestry wildfires.\n"
        f"• The furniture factory experiences daily load shedding Stage 4.\n"
        f"• The retail showrooms face rising commercial shopping mall lease rents.\n"
        f"What is the most coordinated strategic response across all three sectoral divisions?"
    )
    correct = (
        "Primary: Implement satellite thermal firebreaks; Secondary: Install industrial rooftop solar and battery storage; "
        "Tertiary: Shift towards omni-channel e-commerce to reduce dependency on expensive physical shopping mall leases."
    )
    d1 = "Primary: Sell all timber land; Secondary: Halt manufacturing permanently; Tertiary: Default on all bank credit facilities."
    d2 = "Primary: Double chemical fertilizer usage; Secondary: Dismantle all safety guards; Tertiary: Double retail showroom markups."
    d3 = "Primary: Clear-cut all trees immediately; Secondary: Revert to manual hand saws; Tertiary: Close all customer showrooms."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="50_master_intersectoral_value_chain_synthesis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "An integrated conglomerate manages sector-specific vulnerabilities: fire protection in forestry (primary), "
            "renewable energy for factory continuity (secondary), and digital e-commerce diversification to bypass retail rent pressure (tertiary)."
        ),
        hints=[
            "Identify the constructive, strategic remedy for each sector's crisis.",
            "Protect forests with firebreaks, power factories with solar, and counter high mall rents with e-commerce.",
            "A master intersectoral strategy addresses primary ecological, secondary power, and tertiary distribution risks.",
        ],
        misconception_tags=["fragmented_conglomerate_strategy", "panicked_cross_sector_response"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


# ---------------------------------------------------------------------------
# Master Registry for Subskills 26 to 50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_public_sector_meaning_and_purpose": build_26_public_sector_meaning_and_purpose,
    "27_private_sector_meaning_and_purpose": build_27_private_sector_meaning_and_purpose,
    "28_public_vs_private_sector_comparative_roles": build_28_public_vs_private_sector_comparative_roles,
    "29_public_private_partnerships_ppp_infrastructure": build_29_public_private_partnerships_ppp_infrastructure,
    "30_formal_sector_meaning_and_characteristics": build_30_formal_sector_meaning_and_characteristics,
    "31_informal_sector_meaning_and_characteristics": build_31_informal_sector_meaning_and_characteristics,
    "32_informal_sector_socio_economic_role": build_32_informal_sector_socio_economic_role,
    "33_informal_sector_challenges": build_33_informal_sector_challenges,
    "34_transition_from_informal_to_formal_sector": build_34_transition_from_informal_to_formal_sector,
    "35_primary_sector_value_addition_beneficiation": build_35_primary_sector_value_addition_beneficiation,
    "36_secondary_sector_technology_and_automation": build_36_secondary_sector_technology_and_automation,
    "37_tertiary_sector_digital_transformation": build_37_tertiary_sector_digital_transformation,
    "38_petrol_station_case_intersectoral_linkages": build_38_petrol_station_case_intersectoral_linkages,
    "39_textile_and_apparel_case_sector_classification": build_39_textile_and_apparel_case_sector_classification,
    "40_mining_and_metallurgy_case_sector_classification": build_40_mining_and_metallurgy_case_sector_classification,
    "41_citrus_and_beverage_case_sector_classification": build_41_citrus_and_beverage_case_sector_classification,
    "42_scenario_identification_primary_activities": build_42_scenario_identification_primary_activities,
    "43_scenario_identification_secondary_activities": build_43_scenario_identification_secondary_activities,
    "44_scenario_identification_tertiary_activities": build_44_scenario_identification_tertiary_activities,
    "45_cross_sectoral_matrix_classification": build_45_cross_sectoral_matrix_classification,
    "46_sectoral_gdp_contribution_analysis": build_46_sectoral_gdp_contribution_analysis,
    "47_sectoral_employment_absorption_capacity": build_47_sectoral_employment_absorption_capacity,
    "48_sustainable_practices_across_three_sectors": build_48_sustainable_practices_across_three_sectors,
    "49_government_support_programmes_across_sectors": build_49_government_support_programmes_across_sectors,
    "50_master_intersectoral_value_chain_synthesis": build_50_master_intersectoral_value_chain_synthesis,
}

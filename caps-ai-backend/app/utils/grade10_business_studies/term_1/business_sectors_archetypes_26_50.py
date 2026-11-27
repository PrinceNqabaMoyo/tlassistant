"""Grade 10 Business Studies Term 1 Topic 5: Business Sectors.
Subskills 26–50: Informal Sector Impact, Public vs Private Sectors, Mixed Economy, PPPs, and Master Case.

Strictly compliant with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_business_studies.term_1.business_sectors_common import (
    make_business_sectors_question,
    num_fmt,
    rand_fmt,
)

COMPANIES = [
    "Khumalo Agri-Enterprises",
    "Mokoena Solar Fabricators",
    "Van der Merwe Freight & Logistics",
    "Naidoo & Chetty Timber Mills",
    "Baloyi Deep-Sea Fisheries",
    "Hendricks Steel Works CC",
    "Sipho's Commercial Landscaping",
    "Sithole Textile Manufacturers",
    "Venter Mineral Quarrying",
    "Dlamini Food Processing Ltd",
]


# ---------------------------------------------------------------------------
# Subskills 26–35: Informal Sector Role, Contrasting Sectors, Mixed Economy & Public Sector
# ---------------------------------------------------------------------------

def build_26_informal_sector_importance_poverty_alleviation_and_job_creation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="26_informal_sector_importance_poverty_alleviation_and_job_creation",
        title="Economic Role of the Informal Sector: Job Creation and Poverty Alleviation",
        prompt=(
            f"Over 2.9 million South Africans work in the informal sector, representing approximately one in every six employed individuals. "
            "Why is the INFORMAL SECTOR recognized in the National Development Plan (NDP) as vital for economic development?"
        ),
        correct="It provides immediate livelihoods, generates self-employment for unemployed individuals, and directly contributes to household poverty alleviation.",
        distractors=[
            "It generates over 95% of all national corporate tax revenue collected by the South African Revenue Service.",
            "It is the only sector legally permitted to operate commercial nuclear power reactors.",
            "It eliminates the need for any formal schooling or basic literacy among the national population.",
        ],
        solution_steps=[
            "Recall the statistics from the CAPS case study: 2.9 million workers; 1 in 6 jobs in South Africa.",
            "Identify the socio-economic benefit: Provides survival income and micro-entrepreneurship opportunities for the unemployed.",
            "The NDP projects the informal sector to generate nearly two million additional jobs by 2030.",
        ],
        hints=[
            "Why is the informal sector crucial in a country with high unemployment?",
            "It provides livelihoods and survival income for millions of people.",
            "It creates self-employment and helps reduce poverty.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Formal Corporate Employers", "Informal Community Livelihoods (2.9M Jobs)"),
        misconception_tags=["informal_sector_poverty_alleviation"],
    )


def build_27_informal_sector_types_spaza_shops_street_vendors_and_home_services(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="27_informal_sector_types_spaza_shops_street_vendors_and_home_services",
        title="Types of Informal Sector Enterprises in South Africa",
        prompt=(
            f"In many South African townships and suburbs, informal businesses flourish across diverse trades. "
            "Which group of enterprises exemplifies typical INFORMAL SECTOR businesses under standard South African principles?"
        ),
        correct="Spaza shops, street vendors, mobile car washes, backyard hairdressers, and informal gardeners.",
        distractors=[
            "Commercial banks, private hospitals, pharmaceutical manufacturers, and gold mining corporations.",
            "Provincial revenue services, municipal magistrate courts, and national defense forces.",
            "State-owned electricity generators and commercial deep-water container harbor terminals.",
        ],
        solution_steps=[
            "Review typical examples of informal businesses in CAPS:",
            "Spaza shops, pavement fruit vendors, mobile car washers, informal hairdressers, and gardeners.",
            "Contrast with formal corporations (banks/mines) and public sector entities (hospitals/police).",
        ],
        hints=[
            "Which businesses are typically small, home-based or pavement operations?",
            "Spaza shops, street hawkers, and informal car washes.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Formal Shopping Mall Retailers", "Spaza Shops & Street Vendors"),
        misconception_tags=["types_of_informal_enterprises"],
    )


def build_28_contrasting_formal_vs_informal_sectors_across_core_criteria(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="28_contrasting_formal_vs_informal_sectors_across_core_criteria",
        title="Differentiating Formal from Informal Sectors across Core Criteria",
        prompt=(
            f"An economic research report compares formal corporations with informal micro-enterprises in South Africa. "
            "Which statement accurately CONTRASTS the formal sector with the informal sector?"
        ),
        correct="Formal businesses are registered with CIPC and pay taxes to SARS, whereas informal businesses are unregistered and do not pay tax on business profits.",
        distractors=[
            "Formal businesses are illegal under the constitution, whereas informal businesses are managed directly by Cabinet ministers.",
            "Formal businesses operate exclusively on weekends, whereas informal businesses never open before midnight.",
            "Formal businesses pay wages exclusively in maize meal, whereas informal businesses issue gold bullion certificates.",
        ],
        solution_steps=[
            "Compare the fundamental legal and fiscal distinction:",
            "Formal sector = Registered with CIPC + pays corporate tax to SARS.",
            "Informal sector = Unregistered with CIPC + does not pay tax on business profits.",
            "Confirm this foundational criterion distinguishing the two sectors in CAPS.",
        ],
        hints=[
            "What is the single most important legal difference between formal and informal businesses?",
            "Registration with CIPC and paying profit tax to SARS.",
            "Formal businesses register and pay tax; informal businesses do not.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "CIPC & SARS Tax-Compliant Enterprise", "Unregistered Cash-Flow Micro Trader"),
        misconception_tags=["formal_vs_informal_distinction"],
    )


def build_29_labor_protection_contrast_bcea_coida_uif_vs_informal_vulnerability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="29_labor_protection_contrast_bcea_coida_uif_vs_informal_vulnerability",
        title="Labor Protections: BCEA, COIDA, UIF vs Informal Worker Vulnerability",
        prompt=(
            f"Thandi works as a cashier in a registered supermarket, while her brother works as an assistant at an informal car wash. "
            "How does legal LABOR PROTECTION differ between their respective jobs?"
        ),
        correct="Thandi is protected by the BCEA, COIDA, and UIF with regulated hours and leave, whereas her brother has no statutory labor protection and is vulnerable to exploitation.",
        distractors=[
            "Both workers receive identical state-guaranteed pensions and free overseas travel vouchers.",
            "Thandi has zero legal protection, whereas her brother is governed directly by parliamentary decrees.",
            "Neither worker is permitted to earn South African currency banknotes.",
        ],
        solution_steps=[
            "Examine formal employment (supermarket): Covered by statutory legislation (BCEA, COIDA, UIF).",
            "Examine informal employment (car wash): Unregistered, no employment contract, no sick leave, no UIF.",
            "Conclude that informal workers face severe vulnerability due to the absence of statutory labor enforcement.",
        ],
        hints=[
            "Who receives UIF, paid sick leave, and regulated working hours?",
            "Formal workers under the Basic Conditions of Employment Act.",
            "Informal workers have no statutory protections and can easily be exploited.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Formal Supermarket Cashier (BCEA/UIF)", "Informal Car Wash Assistant (Unprotected)"),
        misconception_tags=["labor_protection_formal_vs_informal"],
    )


def build_30_calculating_economic_contribution_formal_gdp_vs_informal_estimates(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="30_calculating_economic_contribution_formal_gdp_vs_informal_estimates",
        title="Measuring Output: Official GDP Statistics vs Informal Estimates",
        prompt=(
            f"Statisticians at Statistics South Africa (Stats SA) calculate annual Gross Domestic Product (GDP). "
            "Why is it difficult to accurately measure the informal sector's contribution to national GDP?"
        ),
        correct="Because informal businesses do not submit audited financial accounts, file tax returns, or register their cash transactions with authorities.",
        distractors=[
            "Because all informal businesses are located in Antarctica outside South African airspace.",
            "Because informal sector traders are legally prohibited from handling physical money.",
            "Because measuring the economy is illegal under the South African Companies Act.",
        ],
        solution_steps=[
            "Analyze data collection for GDP: Formal firms submit tax returns, customs filings, and financial statements.",
            "Analyze informal dynamics: Cash-based transactions, no registered books, unrecorded sales.",
            "Economists must rely on household surveys and rough estimates rather than verified records.",
        ],
        hints=[
            "Why can't government track how much a street hawker earns?",
            "There are no tax returns, receipts, or official accounting records.",
            "Unrecorded cash transactions make accurate GDP calculation difficult.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Audited Formal Financials (Official GDP)", "Unrecorded Cash Hawkers (Estimated Output)"),
        misconception_tags=["informal_gdp_measurement_difficulty"],
    )


def build_31_transition_pathways_supporting_informal_businesses_to_formalize(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="31_transition_pathways_supporting_informal_businesses_to_formalize",
        title="Support Mechanisms and Pathways for Informal Businesses to Formalize",
        prompt=(
            f"South African economic policy aims to strengthen the informal sector and help viable micro-enterprises grow. "
            "Which government initiative BEST supports informal entrepreneurs transitioning into the formal economy?"
        ),
        correct="Providing accessible business training, affordable micro-finance, serviced trading stalls, and simplified low-cost CIPC registration routes.",
        distractors=[
            "Imposing immediate heavy criminal prison sentences on all street vendors who sell fruit.",
            "Confiscating all informal stock and banning all self-employment across the country.",
            "Forcing all informal workers to purchase commercial aircraft.",
        ],
        solution_steps=[
            "Identify policy goals: The National Development Plan aims to enable, dynamicize, and grow the informal sector.",
            "Constructive interventions: Skills development, micro-credit loans, safe municipal market stalls, and easy registration.",
            "Enablement creates sustainable enterprises that naturally graduate into the tax-paying formal sector.",
        ],
        hints=[
            "How can government help an informal hawker grow into a formal business?",
            "Provide business skills training, micro-loans, safe trading stalls, and easy registration.",
            "Support and enabling policies encourage formalization.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Graduated Formal Business Entity", "Supported Emerging Informal Trader"),
        misconception_tags=["supporting_informal_sector_transition"],
    )


def build_32_south_africas_mixed_economy_dual_ownership_structure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="32_south_africas_mixed_economy_dual_ownership_structure",
        title="South Africa's Mixed Economy: Dual Ownership Structure",
        prompt=(
            f"South Africa's economic system features both privately owned enterprises seeking profits and state-owned enterprises providing public services. "
            "How is an economic system with this dual ownership structure classified in CAPS?"
        ),
        correct="A mixed economy, where both the private sector and the public sector share ownership, production, and distribution of goods and services.",
        distractors=[
            "A pure command communist system, where all private property is completely abolished.",
            "An unregulated pure laissez-faire capitalist system, where government provides zero public infrastructure.",
            "A feudal agrarian barter economy with zero formal currency or commercial legislation.",
        ],
        solution_steps=[
            "Define a mixed economy: An economy combining elements of both market capitalism and state ownership.",
            "Private sector drives consumer choice, enterprise, and profit; Public sector manages basic infrastructure and public goods.",
            "South Africa's constitution establishes a mixed economy balancing private initiative with public welfare.",
        ],
        hints=[
            "What do you call an economy that blends private business with government ownership?",
            "A mixed economy.",
            "Both private individuals and the state own and operate businesses.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "State Electricity Utility (Public)", "Private Commercial Bank (Private)"),
        misconception_tags=["mixed_economy_definition"],
    )


def build_33_public_sector_definition_government_ownership_and_state_organs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="33_public_sector_definition_government_ownership_and_state_organs",
        title="Public Sector Definition: Government Ownership and State Organs",
        prompt=(
            f"The state operates public schools, general hospitals, municipal water utilities, and the South African Police Service. "
            "How does CAPS define the PUBLIC SECTOR of the economy?"
        ),
        correct="The part of the economy owned, managed, and controlled by the government to provide public goods, services, and infrastructure for citizen welfare.",
        distractors=[
            "The part of the economy owned by private shareholders seeking maximum dividend payouts.",
            "The sector comprising unregistered street vendors selling seasonal craft merchandise.",
            "The international corporate sector managed by foreign multinational mining conglomerates.",
        ],
        solution_steps=[
            "Recall the definition of the public sector: State-owned, government-managed part of the economy.",
            "Scope: Encompasses national, provincial, and local government departments as well as state-owned enterprises (SOCs/SOEs).",
            "Primary purpose: Serving public interest and delivering social infrastructure rather than generating commercial profit.",
        ],
        hints=[
            "Who owns and runs the public sector?",
            "The government (state).",
            "It delivers public goods and services to citizens.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "National Water & Energy Utilities", "Privately Financed Corporations"),
        misconception_tags=["public_sector_definition"],
    )


def build_34_public_sector_purpose_public_goods_infrastructure_and_equality(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="34_public_sector_purpose_public_goods_infrastructure_and_equality",
        title="Purpose of the Public Sector: Public Goods, Infrastructure, and Equality",
        prompt=(
            f"In South Africa, the state finances national highways, water treatment reservoirs, and public healthcare clinics. "
            "According to the curriculum, what is the core PURPOSE of the public sector?"
        ),
        correct="To provide public goods and services, build foundational infrastructure, improve citizens' standard of living, and promote equitable wealth distribution.",
        distractors=[
            "To maximize quarterly cash dividend payouts to private international hedge funds.",
            "To force all private businesses into mandatory commercial bankruptcy.",
            "To eliminate all mathematical and commercial subjects from school curriculums.",
        ],
        solution_steps=[
            "Review the curriculum purposes of the public sector:",
            "1. Meet basic needs by providing public goods (water, electricity, roads).",
            "2. Improve general standard of living.",
            "3. Ensure more equal distribution of wealth and infrastructure.",
            "4. Intervene to prevent market monopolies and provide economic stability.",
        ],
        hints=[
            "Why does the government run water plants, hospitals, and roads?",
            "To meet the basic needs of all citizens and provide foundational infrastructure.",
            "Public welfare, equality, and infrastructure delivery define its purpose.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "Public Healthcare & Infrastructure", "Commercial Retail Outlets"),
        misconception_tags=["public_sector_purpose_mandate"],
    )


def build_35_public_sector_three_spheres_national_provincial_and_local_government(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="35_public_sector_three_spheres_national_provincial_and_local_government",
        title="Three Spheres of Government in the Public Sector",
        prompt=(
            f"Public sector services in South Africa are delivered across three distinct governmental spheres. "
            "Which group correctly identifies these THREE SPHERES of government?"
        ),
        correct="National government, Provincial government, and Local (municipal) government.",
        distractors=[
            "Primary government, Secondary government, and Tertiary government.",
            "Formal government, Informal government, and Corporate government.",
            "Wholesale government, Retail government, and International government.",
        ],
        solution_steps=[
            "Recall South Africa's constitutional governance structure:",
            "1. National sphere (Parliament, national ministries/departments e.g. Basic Education, Health).",
            "2. Provincial sphere (9 provincial governments managing regional services).",
            "3. Local sphere (Metropolitan, district, and local municipalities providing water, sanitation, bylaws).",
            "Confirm: National, Provincial, and Local.",
        ],
        hints=[
            "What are the three levels of government in South Africa?",
            "National (country-wide), Provincial (provinces), and Local (municipalities).",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "National, Provincial & Municipal Organs", "Independent Private Businesses"),
        misconception_tags=["three_spheres_of_government"],
    )


# ---------------------------------------------------------------------------
# Subskills 36–45: SOCs/Parastatals, Private Sector, PPPs, and Sector Mapping
# ---------------------------------------------------------------------------

def build_36_state_owned_companies_socs_soes_parastatals_role_in_energy_and_transport(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="36_state_owned_companies_socs_soes_parastatals_role_in_energy_and_transport",
        title="State-Owned Companies (SOCs / Parastatals): Energy and Infrastructure",
        prompt=(
            f"Entities like Eskom, Transnet, Rand Water, SAA, and the SABC are owned and controlled by the state. "
            "How does CAPS classify these enterprises, and what is their role?"
        ),
        correct="State-Owned Companies (SOCs/SOEs) or parastatals, established to provide strategic public services, bulk energy, transport, and broadcasting for the nation.",
        distractors=[
            "Private close corporations, designed to generate untaxed cash profits for municipal mayors.",
            "Informal street hawkers, operating without written company charters or bank facilities.",
            "Foreign diplomatic embassies, representing overseas governments on South African soil.",
        ],
        solution_steps=[
            "Identify the entities: Eskom (electricity), Transnet (ports/rail), SABC (broadcasting), Rand Water (bulk water).",
            "Classify under CAPS: State-Owned Companies (SOCs), State-Owned Enterprises (SOEs), or parastatals.",
            "Recognize their strategic mission: Delivering essential bulk public infrastructure across South Africa.",
        ],
        hints=[
            "What do you call state-owned giants like Eskom, Transnet, and SABC?",
            "State-Owned Companies (SOCs), SOEs, or parastatals.",
            "They are government-owned entities providing strategic national infrastructure.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "Eskom, Transnet & SABC (Parastatals)", "Private Logistics & Media Operators"),
        misconception_tags=["state_owned_companies_parastatals"],
    )


def build_37_private_sector_definition_private_ownership_and_profit_motive(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="37_private_sector_definition_private_ownership_and_profit_motive",
        title="Private Sector Definition: Private Ownership and the Profit Motive",
        prompt=(
            f"Thousands of sole traders, partnerships, close corporations, and private companies ((Pty) Ltd) operate across South Africa. "
            "How does CAPS define the PRIVATE SECTOR of the economy?"
        ),
        correct="The sector consisting of businesses owned, financed, and managed by private individuals and organizations seeking to generate profit.",
        distractors=[
            "The sector consisting of government police stations and national army air force bases.",
            "The sector comprising exclusively state-owned municipal sewage filtration works.",
            "The sector that is prohibited by constitutional law from selling goods for money.",
        ],
        solution_steps=[
            "Define the private sector: Driven by private initiative and individual capital investment.",
            "Identify the driving force: The profit motive — businesses aim to earn returns for owners/shareholders.",
            "Includes all forms of private ownership (sole proprietorships, CCs, private and public profit companies).",
        ],
        hints=[
            "Who owns and runs private businesses?",
            "Private individuals and entrepreneurs.",
            "Their primary aim is to generate profit and create wealth.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "Government Departments & Utilities", "Privately Financed Enterprise Network"),
        misconception_tags=["private_sector_definition_profit_motive"],
    )


def build_38_private_sector_purpose_consumer_choice_innovation_and_wealth_creation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="38_private_sector_purpose_consumer_choice_innovation_and_wealth_creation",
        title="Purpose and Role of the Private Sector in a Mixed Economy",
        prompt=(
            f"Why is a dynamic PRIVATE SECTOR essential in South Africa's mixed economy?"
        ),
        correct="It offers consumer choice, drives technological innovation, creates private-sector jobs, generates tax revenue, and fosters national wealth creation.",
        distractors=[
            "It replaces the national parliament and drafts all constitutional criminal statutes.",
            "It ensures that zero goods are ever sold in supermarkets on weekends.",
            "It requires all school teachers to become underground coal miners.",
        ],
        solution_steps=[
            "Review the curriculum purposes of the private sector:",
            "1. Offers a large variety of goods and services to satisfy consumer demand.",
            "2. Creates wealth, employment, and income for citizens.",
            "3. Drives competition, efficiency, and technological innovation.",
            "4. Pays taxes on profits to fund public services.",
        ],
        hints=[
            "What benefits do private companies bring to shoppers and the country?",
            "A huge variety of products, innovation, jobs, and wealth creation.",
            "Private enterprise powers consumer choice and economic growth.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "Basic Public Service Framework", "Competitive Consumer Market Ecosystem"),
        misconception_tags=["private_sector_purpose_wealth_creation"],
    )


def build_39_contrasting_public_vs_private_sectors_ownership_aims_and_funding(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="39_contrasting_public_vs_private_sectors_ownership_aims_and_funding",
        title="Differentiating Public from Private Sectors: Ownership, Aims, and Funding",
        prompt=(
            f"An economic study analyzes the fundamental differences between state enterprises and private corporations. "
            "Which summary accurately CONTRASTS the public sector with the private sector?"
        ),
        correct="The public sector is owned by the state and funded by taxes/state budgets to provide public welfare, while the private sector is owned by individuals and funded by private capital to generate profit.",
        distractors=[
            "The public sector aims exclusively to make maximum profit, while the private sector gives all goods away for free.",
            "The public sector is unregistered and informal, while the private sector is managed directly by municipal police.",
            "There is zero difference; both terms describe non-profit community sports clubs.",
        ],
        solution_steps=[
            "Contrast across three pillars:",
            "1. Ownership: State (Public) vs Private individuals/shareholders (Private).",
            "2. Primary Aim: Service delivery/welfare (Public) vs Profit generation (Private).",
            "3. Funding: Taxes and public budgets (Public) vs Owner equity and private loans (Private).",
            "Select the option accurately capturing these three core dimensions.",
        ],
        hints=[
            "Look at ownership, aims, and funding:",
            "Public = State-owned, tax-funded, public welfare.",
            "Private = Privately owned, private capital, profit-driven.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "Tax-Funded Public Services", "Capital-Funded Private Enterprises"),
        misconception_tags=["contrasting_public_private_sectors"],
    )


def build_40_public_private_partnerships_ppps_definition_and_infrastructure_delivery(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="40_public_private_partnerships_ppps_definition_and_infrastructure_delivery",
        title="Public-Private Partnerships (PPPs): Collaborative Infrastructure Delivery",
        prompt=(
            f"The Gautrain rapid rail network and the N4 toll road were constructed through contracts where private consortia financed, built, and operate public infrastructure alongside government. "
            "How does CAPS define a PUBLIC-PRIVATE PARTNERSHIP (PPP)?"
        ),
        correct="A contractual agreement where a private enterprise performs a public service or develops state infrastructure, sharing risks and resources with the state.",
        distractors=[
            "An illegal price-fixing cartel formed to defraud consumers and evade income taxes.",
            "A complete government expropriation where private company founders are exiled.",
            "A charity sports tournament organized by local high school soccer teams.",
        ],
        solution_steps=[
            "Recall the definition of a Public-Private Partnership (PPP): A formal contractual agreement between a public institution and private sector.",
            "The private sector provides expertise, innovation, and capital to deliver public services or infrastructure (e.g. Gautrain, toll roads).",
            "Combines private sector efficiency with public sector service mandates.",
        ],
        hints=[
            "What do you call a project where government and private business team up to build a railway or highway?",
            "A Public-Private Partnership (PPP).",
            "It combines private finance and management with public infrastructure needs.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "Department of Transport (State)", "Gautrain Concessionaire (PPP Bridge)"),
        misconception_tags=["public_private_partnerships_ppp"],
    )


def build_41_privatisation_concept_rationale_and_economic_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="41_privatisation_concept_rationale_and_economic_impact",
        title="Privatisation: Concept, Rationale, and Economic Impact",
        prompt=(
            f"When the government sold a 51% stake in South African Airways (SAA) to the Takatso Consortium, it transferred partial ownership into private hands. "
            "How does CAPS define the concept of PRIVATISATION?"
        ),
        correct="The sale or transfer of state-owned enterprises, assets, or public functions into private sector ownership and management.",
        distractors=[
            "The permanent nationalization and seizure of all private banks by the government.",
            "The mandatory closing of all informal spaza shops by local municipal councils.",
            "The act of printing new commemorative coins by the national reserve bank.",
        ],
        solution_steps=[
            "Define privatisation: Selling state-owned companies/assets to private investors.",
            "Identify the rationale: Reducing state financial burden, injecting private capital, improving operational efficiency.",
            "Contrast with nationalisation (which transfers private businesses into state ownership).",
        ],
        hints=[
            "What is it called when the state sells a government company to private investors?",
            "Think of the shift from public state ownership into private sector management.",
            "It transfers state assets into private ownership.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "State Asset Divestment (Privatisation)", "Private Investor Management"),
        misconception_tags=["privatisation_definition_concept"],
    )


def build_42_corporate_social_responsibility_csr_in_the_private_sector(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="42_corporate_social_responsibility_csr_in_the_private_sector",
        title="Corporate Social Responsibility (CSR) in the Private Sector",
        prompt=(
            f"{co} allocates 2% of annual net profit to fund local science bursaries and clean up polluted riverbanks. "
            "How does CAPS define CORPORATE SOCIAL RESPONSIBILITY (CSR)?"
        ),
        correct="The continuing commitment by businesses to behave ethically, improve community well-being, and protect the natural environment beyond pure profit-making.",
        distractors=[
            "A statutory requirement forcing businesses to pay 100% of their revenues to competitor firms.",
            "An illegal accounting mechanism used to hide cash profits from company auditors.",
            "A mandatory court penalty issued exclusively to businesses found guilty of criminal fraud.",
        ],
        solution_steps=[
            "Define CSR: Businesses taking responsibility for their impact on society and the environment.",
            "Recognize that private firms contribute to community development, education, and ecological sustainability.",
            "CSR enhances corporate reputation, creates community goodwill, and fosters long-term sustainability.",
        ],
        hints=[
            "What does Corporate Social Responsibility (CSR) require from private businesses?",
            "Think about how businesses uplift communities and protect the environment beyond profit.",
            "It refers to businesses giving back to uplift communities and protect the environment.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "Public Social Upliftment Mandate", "Private Corporate CSR Programs"),
        misconception_tags=["corporate_social_responsibility_csr"],
    )


def build_43_identifying_public_vs_private_enterprises_from_south_african_cases(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="43_identifying_public_vs_private_enterprises_from_south_african_cases",
        title="Classifying South African Enterprises as Public or Private Sector",
        prompt=(
            f"Review three enterprises operating in South Africa:\n"
            "Enterprise 1: Eskom (national electricity transmission grid)\n"
            "Enterprise 2: Vodacom (telecommunications network listed on the JSE)\n"
            "Enterprise 3: City of Cape Town Water & Sanitation Department\n"
            "Which sequence correctly classifies Enterprises 1, 2, and 3 into Public or Private sectors?"
        ),
        correct="1: Public sector; 2: Private sector; 3: Public sector.",
        distractors=[
            "1: Private sector; 2: Public sector; 3: Private sector.",
            "1: Private sector; 2: Private sector; 3: Public sector.",
            "1: Public sector; 2: Public sector; 3: Private sector.",
        ],
        solution_steps=[
            "Enterprise 1: Eskom = State-owned enterprise (SOE/parastatal) -> Public sector.",
            "Enterprise 2: Vodacom = Privately owned public company listed on JSE -> Private sector.",
            "Enterprise 3: Municipal Water Department = Local government department -> Public sector.",
            "Confirm the sequence: Public -> Private -> Public.",
        ],
        hints=[
            "Eskom = State-owned (Public).",
            "Vodacom = Commercial company (Private).",
            "Municipal Water = City government (Public).",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "Eskom & Municipal Water (Public)", "Vodacom JSE Listed (Private)"),
        misconception_tags=["identifying_public_private_cases"],
    )


def build_44_cross_classification_matrix_sector_ownership_and_formality_mapping(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="44_cross_classification_matrix_sector_ownership_and_formality_mapping",
        title="Cross-Classification Matrix: Sector, Formality, and Ownership",
        prompt=(
            f"A roadside stall operates without CIPC registration, selling hand-carved wooden sculptures crafted from harvested forest timber. "
            "How is this enterprise cross-classified across (1) Business Sector, (2) Formality, and (3) Ownership?"
        ),
        correct="Secondary sector (manufacturing sculptures); Informal sector (unregistered/untaxed); Private sector (privately owned by the artisan).",
        distractors=[
            "Primary sector (extracting raw timber); Formal sector (registered with CIPC); Public sector (owned and funded by the state).",
            "Tertiary sector (retail distribution); Formal sector (registered tax entity); Public sector (municipal trading entity).",
            "Secondary sector (manufacturing sculptures); Informal sector (unregistered stall); Public sector (municipally owned).",
        ],
        solution_steps=[
            "1. Business Sector: Carving wood into sculptures transforms raw timber into finished artwork -> Secondary sector.",
            "2. Formality: Roadside stall, unregistered, untaxed -> Informal sector.",
            "3. Ownership: Owned by a private individual for personal livelihood -> Private sector.",
            "Confirm the cross-classification: Secondary + Informal + Private.",
        ],
        hints=[
            "Break down the three separate classification questions:",
            "Carving wood into art = Secondary (manufacturing).",
            "Roadside stall without papers = Informal.",
            "Run by an individual for livelihood = Private.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Formal Art Gallery (Tertiary/Formal/Private)", "Woodcarver Stall (Secondary/Informal/Private)"),
        misconception_tags=["cross_classification_sector_matrix"],
    )


def build_45_challenges_faced_by_businesses_in_each_of_the_three_sectors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="45_challenges_faced_by_businesses_in_each_of_the_three_sectors",
        title="Operational Challenges across Primary, Secondary, and Tertiary Sectors",
        prompt=(
            f"Farms face unpredictable droughts; factories face sudden electricity load shedding; retail stores face customer shoplifting and consumer credit defaults. "
            "What common economic truth does this illustrate about the three business sectors?"
        ),
        correct="Each sector faces unique operational challenges in the external environment, and a disruption in one sector rapidly ripples through the entire economic supply chain.",
        distractors=[
            "Primary farms never face any weather challenges because agriculture is immune to rain.",
            "Secondary factories operate without needing any electrical power or raw materials.",
            "Retail stores are completely protected against theft by constitutional immunity.",
        ],
        solution_steps=[
            "Analyze challenges: Primary = weather/drought/resource exhaustion; Secondary = power outages/breakdowns; Tertiary = customer defaults/theft.",
            "Acknowledge systemic impact: Drought limits wheat harvest; bakeries lack flour; supermarkets run out of bread.",
            "Demonstrates that cross-sector challenges require integrated risk management.",
        ],
        hints=[
            "Does drought affect only farmers, or does it eventually hit factories and supermarkets too?",
            "Each sector faces distinct challenges, but disruptions ripple across all three.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Drought Challenges (Primary)", "Load Shedding Bottlenecks (Secondary)", "Retail Demand Shocks (Tertiary)"),
        misconception_tags=["challenges_across_three_sectors"],
    )


# ---------------------------------------------------------------------------
# Subskills 46–50: Synthesis, Linkages, and Master Case
# ---------------------------------------------------------------------------

def build_46_mechanization_and_capital_intensity_in_primary_vs_secondary_sectors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="46_mechanization_and_capital_intensity_in_primary_vs_secondary_sectors",
        title="Capital Intensity and Technological Mechanization in Production",
        prompt=(
            f"{co} replaced manual hand-picking with automated mechanical combine harvesters on its farms and installed robotic packaging arms in its food factory. "
            "How does capital mechanization alter the relationship between labor and machinery in the primary and secondary sectors?"
        ),
        correct="It increases output speed and precision, but shifts employment demand toward highly skilled technicians while reducing unskilled manual labor.",
        distractors=[
            "It permanently eliminates the need for any electricity or mechanical maintenance.",
            "It forces all farm crops to grow overnight without sunlight or water.",
            "It converts the business into an unregistered informal spaza shop.",
        ],
        solution_steps=[
            "Evaluate mechanization: Introducing combine harvesters and robotic assembly.",
            "Analyze economic impact: Dramatic productivity gains, higher quality consistency.",
            "Labor impact: Reduces unskilled manual jobs while creating specialized technical maintenance roles.",
        ],
        hints=[
            "What happens when machines replace manual labor?",
            "Output increases, but fewer unskilled workers are needed.",
            "It shifts labor demand towards skilled technicians.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Automated Combine Harvesting", "Robotic Packaging Factory", "Digital Inventory Supermarkets"),
        misconception_tags=["mechanization_capital_intensity"],
    )


def build_47_informal_spaza_shop_supply_links_to_formal_fmcg_manufacturers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="47_informal_spaza_shop_supply_links_to_formal_fmcg_manufacturers",
        title="Supply Interdependence: Informal Retailers and Formal Manufacturers",
        prompt=(
            f"Over 100 000 township spaza shops purchase billions of Rands of bread, soap, and soft drinks weekly from formal wholesalers like Mega City Cash & Carry and manufacturers like Tiger Brands. "
            "What does this commercial flow reveal about the relationship between the FORMAL and INFORMAL sectors?"
        ),
        correct="The formal and informal sectors are deeply interdependent; informal retailers serve as the vital 'last-mile' distribution network for formal FMCG manufacturers.",
        distractors=[
            "The informal sector produces 100% of its own manufactured goods with zero contact with formal firms.",
            "Formal manufacturers are prohibited by national law from selling goods to anyone living in townships.",
            "Spaza shops operate entirely on international bitcoin with zero connection to the South African Rand.",
        ],
        solution_steps=[
            "Observe the economic reality: Spaza shops buy stock manufactured by formal FMCG corporations (Tiger Brands, Unilever, Pioneer Foods).",
            "Identify the role of spazas: Distributing products directly into residential township neighborhoods where formal supermarkets are scarce.",
            "Conclude that formal manufacturers depend heavily on informal spazas for vast sales volumes.",
        ],
        hints=[
            "Where do spaza shops buy the bread and soap they sell?",
            "From formal wholesalers and big manufacturing brands.",
            "Informal retailers provide the last-mile distribution for formal manufacturers.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Tiger Brands & Unilever (Formal FMCG)", "Township Spaza Shop Network (Informal Last-Mile)"),
        misconception_tags=["formal_informal_supply_interdependence"],
    )


def build_48_state_owned_enterprise_operational_failures_and_private_sector_disruption(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="48_state_owned_enterprise_operational_failures_and_private_sector_disruption",
        title="Public Infrastructure Bottlenecks and Private Sector Impact",
        prompt=(
            f"When rolling electricity blackouts and port congestion delayed railway freight wagons at Transnet and Eskom, private mining houses and manufacturers suffered billions in lost export revenue. "
            "How does public sector infrastructure performance impact private sector business viability?"
        ),
        correct="Private sector enterprises rely fundamentally on reliable public infrastructure; failures in state utilities directly undermine private productivity, export capability, and profitability.",
        distractors=[
            "Private sector businesses are completely unaffected by whether electricity or freight trains operate.",
            "State utility breakdowns automatically double the profit margins of private manufacturing factories.",
            "Private mining companies operate without using electricity, water, or freight transport.",
        ],
        solution_steps=[
            "Analyze the connection: Private factories need electricity (Eskom) and port freight logistics (Transnet) to export.",
            "Identify public infrastructure as the foundation of economic activity.",
            "When public utilities falter, private production drops, costs rise, and national exports suffer.",
        ],
        hints=[
            "What happens to a private factory when the electricity goes off and ports are congested?",
            "Production halts and goods cannot be exported.",
            "Private businesses depend on reliable public infrastructure.",
        ],
        seed=seed,
        diagram_type="continuum",
        continuum_vals=(co, "Eskom & Transnet Infrastructure (Public)", "Private Mining & Industrial Exporters"),
        misconception_tags=["public_infrastructure_private_impact"],
    )


def build_49_municipal_by_laws_and_zoning_regulations_for_informal_traders(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="49_municipal_by_laws_and_zoning_regulations_for_informal_traders",
        title="Municipal Bylaws and Zoning Regulations for Informal Traders",
        prompt=(
            f"Although informal traders do not pay profit taxes to SARS, local municipalities issue trading permits and designate demarcated street trading zones with health inspections. "
            "Why must informal businesses comply with municipal BYLAWS and health regulations?"
        ),
        correct="To ensure pedestrian safety, prevent hygiene hazards in food handling, maintain urban order, and avoid confiscation of stock by municipal law enforcement.",
        distractors=[
            "Because municipal bylaws automatically convert informal traders into multi-billion Rand banks.",
            "Because complying with bylaws exempts traders from ever paying for raw fruit inventory.",
            "Because municipal trading permits grant street hawkers diplomatic immunity from all laws.",
        ],
        solution_steps=[
            "Identify the legal reality: Informal does not mean lawless.",
            "Municipalities regulate public spaces, pavement congestion, waste disposal, and food hygiene through bylaws.",
            "Informal traders must hold valid permits and trade in designated zones to operate peacefully.",
        ],
        hints=[
            "Can a street hawker set up a fire and cook food anywhere on the road?",
            "No, municipal bylaws regulate where traders can operate and enforce food safety.",
            "Compliance prevents fines, health hazards, and stock confiscation.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Zoned Municipal Formal Trading Bays", "Permit-Compliant Informal Street Traders"),
        misconception_tags=["municipal_bylaws_informal_trading"],
    )


def build_50_master_comprehensive_business_sectors_audit_and_economic_flow_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="50_master_comprehensive_business_sectors_audit_and_economic_flow_case",
        title="Comprehensive Business Sectors Audit and Macro-Economic Integration",
        prompt=(
            f"An integrated economic survey assesses South Africa's economy across: (1) Primary, Secondary, Tertiary sectors, (2) Formal vs Informal sectors, and (3) Public vs Private sectors. "
            "Which synthesis accurately captures the foundational CAPS doctrine governing BUSINESS SECTORS?"
        ),
        correct="The economy operates through interdependent sectors: primary extracts, secondary manufactures, and tertiary distributes; within a mixed economy where formal and informal enterprises, alongside public and private entities, collaborate to drive national employment and GDP.",
        distractors=[
            "The economy functions with zero connection between sectors, where primary agriculture operates without tools and tertiary retail sells non-existent imaginary goods.",
            "All South African businesses operate exclusively inside the informal public sector with zero private ownership or registered companies.",
            "The three sectors were abolished by constitutional decree in 1994 and replaced with a single government office.",
        ],
        solution_steps=[
            "Review the complete Business Sectors framework in Grade 10 CAPS:",
            "1. Three business sectors: Primary (extracts), Secondary (manufactures), Tertiary (distributes/services).",
            "2. Non-linear supply chain interdependence linking all three sectors.",
            "3. Dual economy: Formal (taxed, regulated, GDP) vs Informal (livelihoods, survival, unrecorded).",
            "4. Mixed economy: Public sector (state welfare/infrastructure) vs Private sector (profit, choice, investment).",
            "5. Collaborative models: Public-Private Partnerships (PPPs) bridging infrastructure needs.",
            "Select the comprehensive synthesis reflecting the unified CAPS doctrine.",
        ],
        hints=[
            "This master question unifies all three pillars of the Business Sectors curriculum.",
            "Remember: Primary extracts -> Secondary manufactures -> Tertiary services; Formal vs Informal; Public vs Private in a mixed economy.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Primary Natural Extraction", "Secondary Industrial Processing", "Tertiary Commercial Distribution"),
        misconception_tags=["master_business_sectors_synthesis"],
    )


# ---------------------------------------------------------------------------
# Master Builders Map for Subskills 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_informal_sector_importance_poverty_alleviation_and_job_creation": build_26_informal_sector_importance_poverty_alleviation_and_job_creation,
    "27_informal_sector_types_spaza_shops_street_vendors_and_home_services": build_27_informal_sector_types_spaza_shops_street_vendors_and_home_services,
    "28_contrasting_formal_vs_informal_sectors_across_core_criteria": build_28_contrasting_formal_vs_informal_sectors_across_core_criteria,
    "29_labor_protection_contrast_bcea_coida_uif_vs_informal_vulnerability": build_29_labor_protection_contrast_bcea_coida_uif_vs_informal_vulnerability,
    "30_calculating_economic_contribution_formal_gdp_vs_informal_estimates": build_30_calculating_economic_contribution_formal_gdp_vs_informal_estimates,
    "31_transition_pathways_supporting_informal_businesses_to_formalize": build_31_transition_pathways_supporting_informal_businesses_to_formalize,
    "32_south_africas_mixed_economy_dual_ownership_structure": build_32_south_africas_mixed_economy_dual_ownership_structure,
    "33_public_sector_definition_government_ownership_and_state_organs": build_33_public_sector_definition_government_ownership_and_state_organs,
    "34_public_sector_purpose_public_goods_infrastructure_and_equality": build_34_public_sector_purpose_public_goods_infrastructure_and_equality,
    "35_public_sector_three_spheres_national_provincial_and_local_government": build_35_public_sector_three_spheres_national_provincial_and_local_government,
    "36_state_owned_companies_socs_soes_parastatals_role_in_energy_and_transport": build_36_state_owned_companies_socs_soes_parastatals_role_in_energy_and_transport,
    "37_private_sector_definition_private_ownership_and_profit_motive": build_37_private_sector_definition_private_ownership_and_profit_motive,
    "38_private_sector_purpose_consumer_choice_innovation_and_wealth_creation": build_38_private_sector_purpose_consumer_choice_innovation_and_wealth_creation,
    "39_contrasting_public_vs_private_sectors_ownership_aims_and_funding": build_39_contrasting_public_vs_private_sectors_ownership_aims_and_funding,
    "40_public_private_partnerships_ppps_definition_and_infrastructure_delivery": build_40_public_private_partnerships_ppps_definition_and_infrastructure_delivery,
    "41_privatisation_concept_rationale_and_economic_impact": build_41_privatisation_concept_rationale_and_economic_impact,
    "42_corporate_social_responsibility_csr_in_the_private_sector": build_42_corporate_social_responsibility_csr_in_the_private_sector,
    "43_identifying_public_vs_private_enterprises_from_south_african_cases": build_43_identifying_public_vs_private_enterprises_from_south_african_cases,
    "44_cross_classification_matrix_sector_ownership_and_formality_mapping": build_44_cross_classification_matrix_sector_ownership_and_formality_mapping,
    "45_challenges_faced_by_businesses_in_each_of_the_three_sectors": build_45_challenges_faced_by_businesses_in_each_of_the_three_sectors,
    "46_mechanization_and_capital_intensity_in_primary_vs_secondary_sectors": build_46_mechanization_and_capital_intensity_in_primary_vs_secondary_sectors,
    "47_informal_spaza_shop_supply_links_to_formal_fmcg_manufacturers": build_47_informal_spaza_shop_supply_links_to_formal_fmcg_manufacturers,
    "48_state_owned_enterprise_operational_failures_and_private_sector_disruption": build_48_state_owned_enterprise_operational_failures_and_private_sector_disruption,
    "49_municipal_by_laws_and_zoning_regulations_for_informal_traders": build_49_municipal_by_laws_and_zoning_regulations_for_informal_traders,
    "50_master_comprehensive_business_sectors_audit_and_economic_flow_case": build_50_master_comprehensive_business_sectors_audit_and_economic_flow_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

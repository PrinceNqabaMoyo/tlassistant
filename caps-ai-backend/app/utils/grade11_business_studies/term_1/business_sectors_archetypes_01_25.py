"""Grade 11 Business Studies Term 1 Topic 5: Business sectors.
Archetypes 01 to 25 (Three Sectors, Forward/Backward Linkages, and Sectoral Interdependence).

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
    build_three_sectors_economic_chain_svg,
    make_6pillar_question,
)


def build_01_primary_sector_extraction_meaning_and_scope(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"In analyzing national economic production, how is the PRIMARY SECTOR defined, as represented by operations "
        f"such as {enterprise['primary_name']} in {enterprise['primary_city']}?"
    )
    correct = (
        "The economic sector dealing directly with the extraction, harvesting, and cultivation of raw materials and natural resources."
    )
    d1 = "The industrial sector that transforms raw components into finished commercial consumer goods."
    d2 = "The service industry that facilitates the distribution, marketing, and retailing of manufactured merchandise."
    d3 = "The statutory regulatory body responsible for auditing commercial banking compliance."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="01_primary_sector_extraction_meaning_and_scope",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The primary sector extracts or harvests natural resources directly from the earth, soil, oceans, and forests. "
            "It provides the foundational raw materials required by secondary manufacturing industries."
        ),
        hints=[
            "Focus on the initial stage of economic production: nature and natural resources.",
            "Does the primary sector manufacture finished cars or extract raw minerals and timber?",
            "The primary sector extracts raw materials from the earth, oceans, and agriculture.",
        ],
        misconception_tags=["confusing_primary_with_secondary", "raw_extraction_definition_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_02_primary_sector_key_industries(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which of the following groupings contains ONLY authentic South African industries operating within the PRIMARY SECTOR?"
    )
    correct = "Commercial agriculture, deep-level gold mining, commercial forestry plantations, and marine pelagic fishing."
    d1 = "Automotive assembly plants, textile weaving factories, civil construction, and oil refining."
    d2 = "Commercial banking, retail supermarkets, transport logistics, and eco-tourism hospitality."
    d3 = "Software app development, corporate auditing firms, patent attorneys, and stock exchanges."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="02_primary_sector_key_industries",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The primary sector strictly encompasses industries extracting or cultivating natural resources: agriculture (crops/livestock), "
            "mining (coal, gold, platinum, iron ore), forestry (timber plantations), and fishing (marine and freshwater harvesting)."
        ),
        hints=[
            "Identify industries that harvest directly from the earth, soil, or sea.",
            "Exclude manufacturing factories (secondary) and retail/banking services (tertiary).",
            "Agriculture, mining, forestry, and fishing are the four cornerstone primary industries.",
        ],
        misconception_tags=["misclassifying_secondary_as_primary", "sectoral_industry_mapping_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_03_primary_sector_economic_contribution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"Enterprises like {enterprise['primary_name']} operate in the primary sector. What is the fundamental contribution "
        f"of the primary sector to the broader South African economy?"
    )
    correct = (
        "Providing foundational raw materials for domestic manufacturing, generating vital export foreign exchange, and providing rural employment."
    )
    d1 = "Manufacturing advanced microprocessors and consumer home entertainment electronics."
    d2 = "Underwriting commercial insurance policies and issuing mortgage financing to urban homeowners."
    d3 = "Regulating statutory court litigation and managing central municipal property registries."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="03_primary_sector_economic_contribution",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The primary sector anchors the economy by providing raw inputs for factories, earning foreign currency through "
            "bulk mineral and agricultural exports, and employing large workforces in rural and regional mining communities."
        ),
        hints=[
            "How does raw resource extraction support manufacturing and the national balance of trade?",
            "It supplies raw inputs to factories, creates rural jobs, and earns foreign currency from exports.",
            "Without primary extraction, domestic factories have no raw inputs and export revenues contract.",
        ],
        misconception_tags=["underestimating_primary_macro_role", "export_earning_attribution_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_04_primary_sector_operational_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"What operational challenge is unique to primary sector operations such as {enterprise['primary_name']}?"
    )
    correct = (
        "Heavy vulnerability to natural weather disasters (droughts, floods), biological pests, and the eventual depletion of non-renewable mineral reserves."
    )
    d1 = "High commercial shopping mall rental costs and consumer retail credit card fraud."
    d2 = "Machine breakdowns on high-speed consumer electronic packaging assembly lines."
    d3 = "Stock exchange listing fees and software digital piracy in software gaming platforms."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="04_primary_sector_operational_challenges",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Primary industries face environmental and ecological vulnerabilities: droughts, floods, crop disease, and mineral "
            "exhaustion, as well as unpredictable fluctuations in global commodity prices on international resource exchanges."
        ),
        hints=[
            "What risks threaten farmers and mining houses that do not affect retail stores or banks?",
            "Droughts, soil degradation, animal diseases, and exhausting underground mineral seams.",
            "Weather volatility and resource depletion are distinctive primary sector challenges.",
        ],
        misconception_tags=["confusing_retail_challenges_with_primary", "ecological_risk_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_05_secondary_sector_manufacturing_meaning_and_scope(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"Consider {enterprise['secondary_name']} in {enterprise['secondary_city']}. Which definition accurately captures "
        f"the core economic function of the SECONDARY SECTOR?"
    )
    correct = (
        "The economic sector that processes, transforms, and manufactures raw materials from the primary sector into finished or semi-finished goods."
    )
    d1 = "The agricultural sector dedicated to planting organic grain crops and managing citrus orchards."
    d2 = "The tertiary sector specializing in passenger airline travel and hotel booking reservations."
    d3 = "The statutory legislative department that enforces national labour minimum wages."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="05_secondary_sector_manufacturing_meaning_and_scope",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The secondary sector takes raw natural materials (e.g. timber, raw cotton, crude oil, iron ore) and uses machinery, "
            "human labour, and technology to convert them into usable semi-finished or finished manufactured products."
        ),
        hints=[
            "What happens in a factory or assembly plant?",
            "Raw inputs are transformed into physical finished or semi-finished goods.",
            "The secondary sector adds value by processing raw materials into manufactured products.",
        ],
        misconception_tags=["confusing_secondary_with_tertiary", "manufacturing_definition_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_06_secondary_sector_key_industries(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which of the following groupings consists EXCLUSIVELY of industries operating within the SECONDARY SECTOR?"
    )
    correct = "Vehicle manufacturing, civil construction and engineering, food canning factories, and chemical synthesis plants."
    d1 = "Deep-sea trawling, commercial cattle ranching, forestry plantations, and coal extraction."
    d2 = "Commercial banking institutions, retail clothing boutiques, passenger bus transport, and insurance underwriters."
    d3 = "Software consulting agencies, marketing research firms, real estate brokerages, and tourism lodges."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="06_secondary_sector_key_industries",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The secondary sector includes all manufacturing, fabrication, assembly, construction, and processing industries. "
            "Farming/mining is primary; banking/retailing/transport is tertiary."
        ),
        hints=[
            "Identify industries where raw materials are physically converted or constructed into new products.",
            "Car assembly, food canning, chemical processing, and building construction are secondary.",
            "Secondary industries involve factories, construction sites, and manufacturing plants.",
        ],
        misconception_tags=["misidentifying_secondary_industries", "processing_vs_service_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_07_secondary_sector_economic_contribution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"How does the secondary sector, exemplified by {enterprise['secondary_name']}, generate substantial economic "
        f"value addition within South Africa?"
    )
    correct = (
        "By transforming low-value bulk raw commodities into high-value engineered finished goods, fostering technical skills and industrial capital."
    )
    d1 = "By harvesting wild fish stocks from marine coastal conservation zones."
    d2 = "By providing short-term payday loans to civil servants through micro-lending offices."
    d3 = "By regulating municipal zoning rights for township residential settlements."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="07_secondary_sector_economic_contribution",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Value addition is the hallmark of the secondary sector. Turning raw iron ore into steel or raw wood into furniture "
            "multiplies commercial value, creates skilled manufacturing jobs, and builds domestic productive capacity."
        ),
        hints=[
            "What happens to the price of raw timber when it is crafted into finished designer furniture?",
            "Its commercial value multiplies significantly through value addition.",
            "The secondary sector drives industrialization, adds economic value, and develops technical skills.",
        ],
        misconception_tags=["downplaying_value_addition", "industrialization_benefit_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_08_secondary_sector_operational_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"Which operational disruption represents a chronic challenge specific to secondary manufacturing businesses "
        f"such as {enterprise['secondary_name']}?"
    )
    correct = (
        "Frequent electrical load shedding, machinery breakdowns, rising municipal water/electricity tariffs, and shop-floor labour strikes."
    )
    d1 = "A sudden decline in deep-ocean diamond gravel reserves along the seabed."
    d2 = "Customer default rates on unsecured retail store credit cards."
    d3 = "Cancellation of international diplomatic passport travel privileges."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="08_secondary_sector_operational_challenges",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Secondary manufacturers depend heavily on continuous electricity, water, raw material supplies, and machinery. "
            "Power cuts shut down assembly lines, machine failures cause bottlenecks, and labour strikes halt production schedules."
        ),
        hints=[
            "What factors immediately paralyze a manufacturing factory or assembly plant?",
            "Electricity blackouts, machine breakdowns, surging municipal tariffs, and factory strike action.",
            "Energy dependency and machine maintenance are critical operational challenges for manufacturers.",
        ],
        misconception_tags=["misidentifying_manufacturing_challenges", "load_shedding_sectoral_impact_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_09_tertiary_sector_services_meaning_and_scope(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"In the national value chain, how is the TERTIARY SECTOR defined, as represented by operations such as "
        f"{enterprise['tertiary_name']} in {enterprise['tertiary_city']}?"
    )
    correct = (
        "The economic sector comprising service industries that facilitate the transportation, distribution, financing, and sale of goods to businesses and consumers."
    )
    d1 = "The agricultural sector focused on clearing virgin land for commercial sunflower cultivation."
    d2 = "The heavy industrial sector focused on smelting raw bauxite ore into aluminum ingots."
    d3 = "The geological exploration sector focused on mapping offshore petroleum and natural gas basins."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="09_tertiary_sector_services_meaning_and_scope",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The tertiary sector provides services rather than physical raw materials or manufactured goods. It distributes, "
            "transports, finances, insures, stores, and retails goods produced by the secondary sector to end-users."
        ),
        hints=[
            "Does the tertiary sector extract minerals, build cars, or provide commercial services?",
            "It provides services: retailing, transport, banking, logistics, insurance.",
            "The tertiary sector facilitates commerce and delivers services to businesses and consumers.",
        ],
        misconception_tags=["confusing_tertiary_with_secondary", "service_economy_definition_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_10_tertiary_sector_key_industries(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which of the following groupings consists SOLELY of industries operating within the TERTIARY SECTOR?"
    )
    correct = "Commercial retail supermarkets, passenger transport logistics, commercial banking, hospitality and tourism, and insurance."
    d1 = "Iron ore open-cast mining, forestry plantations, sheep farming, and commercial fishing."
    d2 = "Cement manufacturing, automotive assembly, clothing factories, and steel fabrication."
    d3 = "Gold smelting, oil refining, brick making, and heavy machinery foundry casting."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="10_tertiary_sector_key_industries",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The tertiary sector includes all service and distribution industries: retail, wholesale, banking, insurance, transport, "
            "tourism, entertainment, healthcare, education, and legal services. Mining is primary; manufacturing is secondary."
        ),
        hints=[
            "Identify industries where services and distribution are the core offering.",
            "Supermarkets, banks, bus companies, hotels, and insurance brokers belong to the tertiary sector.",
            "The tertiary sector provides the commercial infrastructure and services supporting everyday life.",
        ],
        misconception_tags=["misidentifying_tertiary_industries", "goods_vs_services_boundary_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_11_tertiary_sector_economic_contribution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"In modern South Africa, the tertiary sector accounts for over 65% of national GDP. Why is the tertiary sector, "
        f"exemplified by {enterprise['tertiary_name']}, crucial to economic stability?"
    )
    correct = (
        "It connects producers with consumers, facilitates trade through financial and transport networks, and absorbs large numbers of employees."
    )
    d1 = "It extracts non-renewable minerals to settle national foreign debt balances."
    d2 = "It eliminates all manufacturing machinery requirements across the economy."
    d3 = "It legally replaces the national currency with corporate store vouchers."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="11_tertiary_sector_economic_contribution",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The tertiary sector is the engine of distribution and exchange. Without banks to fund trade, trucks to transport goods, "
            "insurers to manage risk, and retailers to sell products, manufactured goods would pile up unsold at factories."
        ),
        hints=[
            "What would happen to factory goods if there were no trucks, stores, or banks?",
            "Goods could not be financed, transported, or sold to customers.",
            "The tertiary sector enables goods to reach consumers and provides majority employment.",
        ],
        misconception_tags=["viewing_services_as_non_productive", "tertiary_gdp_importance_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_12_tertiary_sector_operational_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"Which commercial threat is a characteristic challenge confronting tertiary sector businesses like "
        f"{enterprise['tertiary_name']}?"
    )
    correct = (
        "High retail shopping mall rentals, shifting consumer buying preferences, retail shoplifting, and bad debt credit defaults."
    )
    d1 = "Depletion of rich subterranean gold reefs below four thousand meters."
    d2 = "Severe crop infestation by locust swarms across northern agricultural provinces."
    d3 = "Blast furnace refractory lining corrosion in industrial steel foundries."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="12_tertiary_sector_operational_challenges",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Tertiary businesses deal directly with consumers and high overheads: shopping center leases, retail crime, "
            "uncollectable customer debts, rapid changes in consumer tastes, and e-commerce competition."
        ),
        hints=[
            "What challenges do shopping mall retailers and service businesses face daily?",
            "High lease rentals, shoplifting, credit card defaults, and changing consumer fashion.",
            "Locusts are primary; blast furnaces are secondary; retail leases and bad debts are tertiary.",
        ],
        misconception_tags=["misattributing_sectoral_challenges", "retail_risk_factors_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_13_economic_chain_of_production_flow(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"Trace the sequential economic chain of production linking the three enterprises below:\n"
        f"1. {enterprise['primary_name']} ({enterprise['primary_act']})\n"
        f"2. {enterprise['secondary_name']} ({enterprise['secondary_act']})\n"
        f"3. {enterprise['tertiary_name']} ({enterprise['tertiary_act']})\n"
        f"Which sequence represents the correct production flow from start to finish?"
    )
    correct = "Primary (Extraction) -> Secondary (Manufacturing / Processing) -> Tertiary (Distribution, Services & Retail)."
    d1 = "Tertiary (Retail) -> Primary (Extraction) -> Secondary (Manufacturing)."
    d2 = "Secondary (Manufacturing) -> Tertiary (Services) -> Primary (Extraction)."
    d3 = "Primary (Extraction) -> Tertiary (Retail) -> Secondary (Manufacturing)."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="13_economic_chain_of_production_flow",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The economic chain of production starts with primary extraction of raw materials, moves to secondary manufacturing "
            "where materials are converted into goods, and ends in the tertiary sector where goods are distributed and retailed."
        ),
        hints=[
            "Where does a wooden table or cotton shirt begin, and where does it end?",
            "It begins in the soil/forest (primary), is crafted in a factory (secondary), and sold in a shop (tertiary).",
            "The chain of production moves sequentially: Primary -> Secondary -> Tertiary.",
        ],
        misconception_tags=["scrambling_chain_of_production", "value_chain_sequence_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_14_forward_linkages_concept_and_mechanisms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"In economic sector analysis, what defines a FORWARD LINKAGE between business enterprises?"
    )
    correct = (
        "A relationship where a business sells its output forward to another business in the same or downstream sector to be used as an input or retailed."
    )
    d1 = "A relationship where a business imports obsolete machinery from overseas competitors."
    d2 = "A legal agreement requiring businesses to pay annual royalties to municipal mayors."
    d3 = "A contract where a business purchases raw materials from a preceding supplier."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="14_forward_linkages_concept_and_mechanisms",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A forward linkage occurs when an enterprise sells its goods or services forward along the production chain to another "
            "firm that uses them for further processing, assembly, or retailing (e.g. farm selling milk forward to cheese dairy)."
        ),
        hints=[
            "Does a forward link involve selling output forward or buying inputs backward?",
            "Forward links involve selling outputs forward to downstream users or retailers.",
            "Selling output to the next stage of the production chain constitutes a forward linkage.",
        ],
        misconception_tags=["confusing_forward_with_backward_linkage", "linkage_direction_inversion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_15_forward_linkage_forestry_to_timber_to_retail(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Consider the forestry value chain in South Africa:\n"
        "• Stage 1: Sabie Pine Plantations harvest timber logs.\n"
        "• Stage 2: Lowveld Sawmills cut timber into standardized planks.\n"
        "• Stage 3: Highveld Furniture Makers build dining room tables.\n"
        "• Stage 4: HomeLiving Stores retail the tables to homeowners.\n"
        "Which statement accurately describes the forward linkages operating in this chain?"
    )
    correct = (
        "Stage 1 sells logs forward to Stage 2 sawmills, which sell planks forward to Stage 3 furniture makers, who sell finished tables forward to Stage 4 retailers."
    )
    d1 = "Stage 4 retailers sell timber logs backward to Stage 1 forestry plantations to grow more pine seedlings."
    d2 = "Stage 3 furniture makers buy finished dining tables from Stage 4 retail consumers."
    d3 = "Stage 2 sawmills sell retail mortgages directly to Stage 1 tree fellers."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="15_forward_linkage_forestry_to_timber_to_retail",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Forward linkages follow the flow of physical goods: logs flow from plantation to sawmill, cut planks flow to furniture "
            "factory, and finished furniture flows forward to retail stores for consumer purchase."
        ),
        hints=[
            "Follow the flow of wood from the forest to the homeowner's dining room.",
            "Raw logs move forward to the sawmill, planks move forward to the factory, and tables move forward to retail.",
            "Each forward link represents selling an output to a subsequent stage in the economic chain.",
        ],
        misconception_tags=["inverting_production_flow", "forestry_value_chain_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_16_forward_linkage_agriculture_to_food_processing_to_retail(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In the agro-processing sector, cotton farmers harvest raw cotton bolls in Limpopo. How does this primary activity "
        f"create forward linkages throughout the secondary and tertiary sectors?"
    )
    correct = (
        "Raw cotton is sold forward to textile weaving mills (secondary), processed fabric is sold forward to clothing manufacturers (secondary), "
        "and finished garments are sold forward to fashion boutiques (tertiary)."
    )
    d1 = "Raw cotton is sold backward to municipal sewage purification plants to manufacture paper currency."
    d2 = "Finished garments are sold backward to cotton farmers to use as organic fertilizer in fields."
    d3 = "Fashion boutiques sell raw seed cotton directly to international commercial airlines."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="16_forward_linkage_agriculture_to_food_processing_to_retail",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The forward linkage carries raw cotton into textile spinning/weaving (secondary), then into clothing fabrication "
            "(secondary), and finally into retail fashion stores (tertiary) for sale to end-consumers."
        ),
        hints=[
            "How does raw cotton become a dress or shirt hanging on a retail rack?",
            "Farm sells raw cotton -> Mill weaves fabric -> Factory sews shirts -> Boutique sells shirts.",
            "This sequential downstream flow of goods exemplifies classic forward linkages.",
        ],
        misconception_tags=["confusing_agro_processing_steps", "downstream_linkage_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_17_forward_linkage_mining_to_smelting_to_industrial(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "An open-cast iron ore mine in Sishen, Northern Cape, extracts millions of tons of raw iron ore annually. "
        "Which sequence illustrates an authentic forward linkage connecting this mine to downstream industries?"
    )
    correct = (
        "Mine sells iron ore forward to Saldanha steel smelters (Secondary) -> Smelter sells structural steel forward to "
        "automotive body plants (Secondary) -> Automotive plant sells vehicles forward to car dealerships (Tertiary)."
    )
    d1 = "Mine sells iron ore backward to car dealerships to display in retail showroom windows."
    d2 = "Car dealerships sell motor vehicles backward to steel smelters to melt down into raw iron ore."
    d3 = "Automotive plants sell structural steel backward to Sishen mining trucks as diesel fuel."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="17_forward_linkage_mining_to_smelting_to_industrial",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Raw iron ore flows forward from the mine to the steel mill, structural steel flows forward to the car plant, "
            "and assembled cars flow forward to dealerships for retail distribution."
        ),
        hints=[
            "Trace the progression of iron ore: mine -> steel mill -> car factory -> dealership.",
            "Raw extraction moves forward into smelting, manufacturing, and commercial dealership sale.",
            "Each transaction moves the product forward along the industrial value chain.",
        ],
        misconception_tags=["misidentifying_mineral_value_chain", "metal_fabrication_linkage_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_18_backward_linkages_concept_and_mechanisms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In economic inter-industry analysis, what is the precise meaning of a BACKWARD LINKAGE?"
    )
    correct = (
        "A relationship where a business purchases inputs, capital equipment, raw materials, or specialized services "
        "from businesses in preceding or supporting sectors."
    )
    d1 = "A relationship where a business donates surplus revenue to political election campaign parties."
    d2 = "A relationship where a business sells finished products directly to retail consumers on credit."
    d3 = "A transaction where an enterprise liquidates its assets to pay outstanding employee retrenchment packages."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="18_backward_linkages_concept_and_mechanisms",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A backward linkage exists when a business buys machinery, raw materials, parts, or commercial services from "
            "suppliers located earlier in the supply chain or in supporting tertiary industries."
        ),
        hints=[
            "Does a backward linkage involve buying inputs from suppliers or selling outputs to customers?",
            "Backward linkages look upstream to the suppliers and service providers who supply the business.",
            "Purchasing machinery, raw materials, or services represents a backward linkage.",
        ],
        misconception_tags=["confusing_backward_with_forward_linkage", "procurement_linkage_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_19_backward_linkage_primary_buying_secondary_machinery(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"A commercial mining company in {enterprise['primary_city']} purchases hydraulic excavators, underground drill rigs, "
        f"and conveyor belts from a heavy engineering firm in Gauteng. What type of economic linkage does this represent?"
    )
    correct = (
        "A backward linkage; the primary sector enterprise buys manufactured capital machinery from the secondary sector."
    )
    d1 = "A forward linkage; the mining enterprise sells raw gold ore forward to the excavator manufacturer."
    d2 = "A horizontal cartel; the two enterprises agree to fix retail prices in the tertiary sector."
    d3 = "An informal transaction; the purchase is unrecorded and exempt from corporate taxation."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="19_backward_linkage_primary_buying_secondary_machinery",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "When a primary mining firm procures heavy equipment from a secondary manufacturer, it creates a backward linkage "
            "from the perspective of the mine, demonstrating that primary extraction relies on secondary manufactured tools."
        ),
        hints=[
            "The mine is buying equipment from a factory to carry out its operations.",
            "Buying capital inputs upstream from another sector is a backward linkage.",
            "Primary extraction depends on secondary manufacturing for machinery and equipment.",
        ],
        misconception_tags=["confusing_capital_purchase_with_forward_link", "backward_linkage_application_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_20_backward_linkage_secondary_buying_tertiary_services(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"{enterprise['secondary_name']} contracts a specialist IT cybersecurity firm and an insurance broker to safeguard "
        f"its factory data and machinery. What economic linkage does this demonstrate?"
    )
    correct = (
        "A backward linkage to the tertiary sector; a secondary manufacturing enterprise purchases specialized commercial services to support operations."
    )
    d1 = "A forward linkage to the primary sector; the factory sells finished goods to agricultural farmworkers."
    d2 = "An intra-sector primary transaction; both companies extract minerals from communal tribal lands."
    d3 = "A hostile takeover; the IT company seizes ownership of the factory's physical premises."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="20_backward_linkage_secondary_buying_tertiary_services",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Secondary manufacturers depend on tertiary services (banking, insurance, software, freight transport). "
            "Procuring these services represents a backward linkage from the manufacturer to the service provider."
        ),
        hints=[
            "The manufacturer is buying insurance and IT support from service providers.",
            "Purchasing services to support factory operations is a backward linkage into the tertiary sector.",
            "Secondary factories depend on tertiary service industries for operational enablement.",
        ],
        misconception_tags=["service_procurement_linkage_confusion", "misclassifying_service_inputs"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_21_backward_linkage_tertiary_buying_secondary_fixtures(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"{enterprise['tertiary_name']} orders customized industrial refrigeration display cabinets and checkout counters "
        f"from a commercial metal fabrication workshop. What linkage does this represent?"
    )
    correct = (
        "A backward linkage; a tertiary retail enterprise purchases manufactured capital fixtures from the secondary sector."
    )
    d1 = "A forward linkage; the retail supermarket sells fresh groceries forward to the refrigeration factory."
    d2 = "An informal transaction; retail store counters are legally categorized as primary agricultural produce."
    d3 = "A statutory monopoly; the fabrication workshop assumes control over municipal property rates."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="21_backward_linkage_tertiary_buying_secondary_fixtures",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "When retailers and service firms buy store equipment, shelves, or delivery trucks from manufacturers, "
            "they create backward linkages into the secondary manufacturing sector."
        ),
        hints=[
            "A retail store is buying fixtures and refrigerators from a manufacturer.",
            "Procuring capital goods from a manufacturing plant is an upstream backward linkage.",
            "Tertiary businesses create backward linkages when buying secondary manufactured equipment.",
        ],
        misconception_tags=["confusing_capital_procurement_with_sales", "tertiary_backward_link_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_22_interdependence_within_primary_sector(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A commercial dairy cattle farmer in the Free State purchases bales of lucerne and silage feed from a neighboring "
        "grain and fodder farmer. What type of economic relationship does this illustrate?"
    )
    correct = (
        "Interdependence within the same sector (intra-sector primary linkage); primary producers relying on each other's agricultural output."
    )
    d1 = "A forward linkage connecting primary agriculture directly to a tertiary retail banking institution."
    d2 = "A secondary manufacturing merger between two pharmaceutical chemical laboratories."
    d3 = "A public-private partnership between Eskom and a municipal passenger transport board."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="22_interdependence_within_primary_sector",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Interdependence exists not only between different sectors, but also within the same sector. A livestock farmer "
            "relying on a feed crop farmer is a classic example of intra-sector primary interdependence."
        ),
        hints=[
            "Both businesses operate in the primary sector: cattle farming and fodder farming.",
            "They trade with each other inside the primary sector.",
            "This demonstrates interdependence within the same sector (intra-sector linkage).",
        ],
        misconception_tags=["ignoring_intra_sector_links", "cross_sector_misclassification"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_23_interdependence_within_secondary_sector(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A vehicle assembly factory in Gqeberha purchases automotive batteries, safety windscreen glass, and radial tyres "
        "from independent component factories located in the same industrial park. What economic concept does this reflect?"
    )
    correct = (
        "Interdependence within the secondary sector; a manufacturer relies on other specialized manufacturers for intermediate parts."
    )
    d1 = "An informal sector transaction; intermediate parts are legally exempt from manufacturing quality standards."
    d2 = "A forward linkage to the primary sector; car factories sell vehicles to open-cast iron ore mines."
    d3 = "A tertiary retail agreement; battery makers retail tyres directly to car commuters on public highways."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="23_interdependence_within_secondary_sector",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Manufacturing is highly fragmented and specialized. Final assembly plants depend on Tier-1 component manufacturers "
            "for batteries, glass, electronics, and tyres, demonstrating secondary sector intra-dependence."
        ),
        hints=[
            "Both the vehicle assembler and the battery maker are secondary manufacturing firms.",
            "They depend on each other's manufactured products to complete the final vehicle.",
            "This exemplifies interdependence within the secondary sector.",
        ],
        misconception_tags=["confusing_intra_secondary_with_primary", "intermediate_component_linkage_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_24_interdependence_within_tertiary_sector(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_SECTORS_BANK)
    prompt = (
        f"{enterprise['tertiary_name']} contracts an insurance underwriting corporation to insure its inventory and an "
        f"independent commercial road freight carrier to transport goods between regional depots. What does this demonstrate?"
    )
    correct = (
        "Interdependence within the tertiary sector; service enterprises rely on other service firms (insurance, banking, freight) to operate."
    )
    d1 = "A primary extraction alliance; retail shops harvest wild timber logs to build delivery trucks."
    d2 = "A secondary processing venture; insurance companies smelt gold bullion into currency coins."
    d3 = "An informal cash economy transaction; freight logistics carriers are legally classified as spaza shops."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="24_interdependence_within_tertiary_sector",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Tertiary businesses (retailers) depend heavily on other tertiary businesses (banks, insurers, advertising agencies, "
            "telecom providers, freight carriers) to execute their commercial activities, illustrating intra-tertiary interdependence."
        ),
        hints=[
            "Both the retail store and the insurance company/freight company are tertiary service firms.",
            "Retailers require banking, insurance, and freight transport to conduct commerce.",
            "This illustrates interdependence within the tertiary sector.",
        ],
        misconception_tags=["confusing_intra_tertiary_with_secondary", "service_collaboration_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


def build_25_intersectoral_synergy_and_bottleneck_risks(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A severe prolonged drought damages sugarcane crops in KwaZulu-Natal (Primary). Sugar refineries (Secondary) run out of "
        "raw cane, causing acute sugar shortages that halt commercial beverage bottling plants and bakery supermarket shelves (Tertiary). "
        "What fundamental economic principle does this chain reaction demonstrate?"
    )
    correct = (
        "Intersectoral interdependence; a failure or bottleneck in the primary sector causes catastrophic operational disruptions across secondary and tertiary sectors."
    )
    d1 = "Sectoral independence; primary sector weather crises have zero financial impact on secondary factories or retail supermarkets."
    d2 = "Monetary inflation; the Reserve Bank automatically doubles the currency supply whenever crop yields fall."
    d3 = "Formalization; agricultural droughts force all commercial enterprises to convert into state-owned public monopolies."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="25_intersectoral_synergy_and_bottleneck_risks",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Business sectors are interdependent links in a single economic chain. Disruption at the primary extraction stage "
            "starves secondary manufacturers of inputs, which in turn leaves tertiary retailers with empty shelves."
        ),
        hints=[
            "Trace the domino effect: drought hits farms -> factories have no sugar -> shops have no baked goods or drinks.",
            "A breakdown in one sector cripples the downstream sectors that rely on it.",
            "This domino effect proves the deep interrelationship and interdependence among the three sectors.",
        ],
        misconception_tags=["sectoral_isolation_fallacy", "supply_chain_domino_effect_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_three_sectors_economic_chain_svg(seed), "diagram_role": "context"},
    )


# ---------------------------------------------------------------------------
# Master Registry for Subskills 01 to 25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_primary_sector_extraction_meaning_and_scope": build_01_primary_sector_extraction_meaning_and_scope,
    "02_primary_sector_key_industries": build_02_primary_sector_key_industries,
    "03_primary_sector_economic_contribution": build_03_primary_sector_economic_contribution,
    "04_primary_sector_operational_challenges": build_04_primary_sector_operational_challenges,
    "05_secondary_sector_manufacturing_meaning_and_scope": build_05_secondary_sector_manufacturing_meaning_and_scope,
    "06_secondary_sector_key_industries": build_06_secondary_sector_key_industries,
    "07_secondary_sector_economic_contribution": build_07_secondary_sector_economic_contribution,
    "08_secondary_sector_operational_challenges": build_08_secondary_sector_operational_challenges,
    "09_tertiary_sector_services_meaning_and_scope": build_09_tertiary_sector_services_meaning_and_scope,
    "10_tertiary_sector_key_industries": build_10_tertiary_sector_key_industries,
    "11_tertiary_sector_economic_contribution": build_11_tertiary_sector_economic_contribution,
    "12_tertiary_sector_operational_challenges": build_12_tertiary_sector_operational_challenges,
    "13_economic_chain_of_production_flow": build_13_economic_chain_of_production_flow,
    "14_forward_linkages_concept_and_mechanisms": build_14_forward_linkages_concept_and_mechanisms,
    "15_forward_linkage_forestry_to_timber_to_retail": build_15_forward_linkage_forestry_to_timber_to_retail,
    "16_forward_linkage_agriculture_to_food_processing_to_retail": build_16_forward_linkage_agriculture_to_food_processing_to_retail,
    "17_forward_linkage_mining_to_smelting_to_industrial": build_17_forward_linkage_mining_to_smelting_to_industrial,
    "18_backward_linkages_concept_and_mechanisms": build_18_backward_linkages_concept_and_mechanisms,
    "19_backward_linkage_primary_buying_secondary_machinery": build_19_backward_linkage_primary_buying_secondary_machinery,
    "20_backward_linkage_secondary_buying_tertiary_services": build_20_backward_linkage_secondary_buying_tertiary_services,
    "21_backward_linkage_tertiary_buying_secondary_fixtures": build_21_backward_linkage_tertiary_buying_secondary_fixtures,
    "22_interdependence_within_primary_sector": build_22_interdependence_within_primary_sector,
    "23_interdependence_within_secondary_sector": build_23_interdependence_within_secondary_sector,
    "24_interdependence_within_tertiary_sector": build_24_interdependence_within_tertiary_sector,
    "25_intersectoral_synergy_and_bottleneck_risks": build_25_intersectoral_synergy_and_bottleneck_risks,
}

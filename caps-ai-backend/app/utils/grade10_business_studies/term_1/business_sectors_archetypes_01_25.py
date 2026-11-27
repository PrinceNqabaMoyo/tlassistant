"""Grade 10 Business Studies Term 1 Topic 5: Business Sectors.
Subskills 01–25: Primary, Secondary, Tertiary Sectors, Supply Chain Interdependence, and Formal vs Informal Sectors.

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
# Subskills 01–10: Primary, Secondary, and Tertiary Sector Definitions & Industries
# ---------------------------------------------------------------------------

def build_01_primary_sector_definition_extraction_and_natural_resources(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="01_primary_sector_definition_extraction_and_natural_resources",
        title="Primary Sector Definition: Extraction of Natural Resources",
        prompt=(
            f"{co} operates in an industry focused directly on earth's natural reserves. "
            "How does CAPS define the PRIMARY SECTOR of the economy?"
        ),
        correct="The sector that deals with the extraction, collection, and harvesting of raw materials and natural resources directly from nature.",
        distractors=[
            "The sector that processes and transforms raw materials into manufactured consumer goods.",
            "The sector that provides commercial services such as retail banking, tourism, and insurance.",
            "The sector that consists exclusively of non-profit community sports clubs.",
        ],
        solution_steps=[
            "Recall the definition of the primary sector: It deals with extraction/harvesting from nature.",
            "Examples include agriculture, mining, fishing, and forestry.",
            "Confirm that gathering raw materials in their natural state defines the primary sector.",
        ],
        hints=[
            "Which sector takes resources directly from nature (soil, earth, oceans)?",
            "Extraction of raw materials defines the primary sector.",
            "Manufacturing belongs to secondary; services belong to tertiary.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Natural Resource Extraction", "Manufacturing Plant", "Retail Distribution"),
        misconception_tags=["primary_sector_definition"],
    )


def build_02_primary_sector_agricultural_farming_and_crop_cultivation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="02_primary_sector_agricultural_farming_and_crop_cultivation",
        title="Primary Sector: Agricultural Farming and Crop Cultivation",
        prompt=(
            f"Farms in the Free State cultivate maize, wheat, and sunflower seeds, supplying grains to food processors. "
            "Why is commercial agricultural farming classified in the PRIMARY SECTOR?"
        ),
        correct="Because it cultivates and harvests natural plant crops directly from the soil as unrefined raw materials.",
        distractors=[
            "Because it bakes bread inside high-tech electric ovens at industrial bakeries.",
            "Because it transports packaged groceries to suburban supermarket shelves.",
            "Because it operates as a state-owned banking monopoly.",
        ],
        solution_steps=[
            "Analyze agricultural activity: Growing and harvesting maize and wheat from the soil.",
            "Identify that farming cultivates natural biological resources without industrial processing.",
            "Classify agriculture as a cornerstone primary sector industry.",
        ],
        hints=[
            "Farming grows crops directly from the natural soil.",
            "Harvesting unrefined raw crops belongs to the primary sector.",
            "Processing grains into flour happens later in the secondary sector.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Free State Maize Farm", "Sasko Milling Factory", "Checkers Supermarket"),
        misconception_tags=["agricultural_farming_primary_sector"],
    )


def build_03_primary_sector_mining_quarrying_and_mineral_extraction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="03_primary_sector_mining_quarrying_and_mineral_extraction",
        title="Primary Sector: Mining, Quarrying, and Mineral Extraction",
        prompt=(
            f"Gold, platinum, coal, and iron ore extracted from underground shafts across Gauteng, Limpopo, and Mpumalanga. "
            "Which business sector encompasses MINING and mineral extraction?"
        ),
        correct="Primary sector, because minerals are extracted directly from beneath the earth's surface.",
        distractors=[
            "Secondary sector, because gold ore is already a finished luxury wrist watch.",
            "Tertiary sector, because mining provides commercial advertising advice to consumers.",
            "Informal sector, because multi-billion Rand mining corporations pay zero taxes.",
        ],
        solution_steps=[
            "Identify the nature of mining: Extracting unrefined ore deposits from the earth.",
            "Match to CAPS sector classification: Extracting natural minerals belongs to the primary sector.",
            "Secondary processing (smelting/refining) happens afterwards in industrial factories.",
        ],
        hints=[
            "Digging coal, gold, and iron out of the ground is mineral extraction.",
            "Extraction from the earth is the hallmark of the primary sector.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Underground Platinum Mine", "Smelting & Refining Plant", "Precious Metal Dealers"),
        misconception_tags=["mining_mineral_extraction_primary"],
    )


def build_04_primary_sector_forestry_and_commercial_timber_harvesting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="04_primary_sector_forestry_and_commercial_timber_harvesting",
        title="Primary Sector: Forestry and Commercial Timber Harvesting",
        prompt=(
            f"Plantations in Mpumalanga plant, nurture, and fell pine and eucalyptus trees, shipping raw logs to sawmills. "
            "Which business sector includes commercial FORESTRY operations?"
        ),
        correct="Primary sector, as it involves cultivating and felling raw natural timber resources.",
        distractors=[
            "Secondary sector, because raw tree logs are already assembled dining room tables.",
            "Tertiary sector, because trees provide shaded parking services to holiday tourists.",
            "Public sector, because all forests in the world are owned exclusively by local police.",
        ],
        solution_steps=[
            "Analyze forestry activities: Planting, growing, and cutting down raw timber trees.",
            "Recognize that growing and harvesting trees deals with natural biological resources.",
            "Confirm that commercial forestry forms part of the primary sector.",
        ],
        hints=[
            "Felling raw logs from plantations is timber harvesting.",
            "Harvesting natural raw materials belongs to the primary sector.",
            "Turning logs into furniture occurs in the secondary sector.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Pine Tree Plantation", "Industrial Sawmill & Paper Mill", "Builders Warehouse Retail"),
        misconception_tags=["forestry_timber_primary_sector"],
    )


def build_05_primary_sector_marine_fishing_and_aquaculture(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="05_primary_sector_marine_fishing_and_aquaculture",
        title="Primary Sector: Marine Fishing and Aquaculture Harvesting",
        prompt=(
            f"Trawlers operating along the Atlantic coast catch hake and sardines, landing fresh fish at harbor docks. "
            "Why is commercial marine FISHING classified in the PRIMARY SECTOR?"
        ),
        correct="Because it harvests living marine natural resources directly from the ocean in their raw state.",
        distractors=[
            "Because it cans fish in tomato sauce and prints barcode labels in industrial factories.",
            "Because it prepares cooked fish and chips inside beachfront restaurant kitchens.",
            "Because marine trawlers operate exclusively under informal hawking permits.",
        ],
        solution_steps=[
            "Identify the nature of fishing: Catching wild or farmed fish from natural ocean waters.",
            "Recognize that catching fish extracts a raw natural resource without manufacturing it.",
            "Classify commercial fishing within the primary sector.",
        ],
        hints=[
            "Catching fish from the ocean extracts resources directly from nature.",
            "Harvesting natural marine life belongs to the primary sector.",
            "Canning and frying fish belongs to secondary and tertiary sectors.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Ocean Deep-Sea Trawlers", "Sardine Canning Factory", "Supermarket Seafood Counter"),
        misconception_tags=["fishing_aquaculture_primary_sector"],
    )


def build_06_secondary_sector_definition_manufacturing_and_transformation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="06_secondary_sector_definition_manufacturing_and_transformation",
        title="Secondary Sector Definition: Manufacturing and Processing",
        prompt=(
            f"{co} takes unrefined raw materials and uses machinery to convert them into finished commercial goods. "
            "How does CAPS define the SECONDARY SECTOR of the economy?"
        ),
        correct="The sector that transforms raw materials from the primary sector into finished or semi-finished products through manufacturing and processing.",
        distractors=[
            "The sector that extracts unrefined iron ore and raw crude oil from deep subterranean shafts.",
            "The sector that provides personal grooming, hospitality, and life assurance services.",
            "The sector that operates exclusively as non-governmental welfare charities.",
        ],
        solution_steps=[
            "Recall the definition of the secondary sector: Transforms raw inputs into new, useful products.",
            "Often referred to as the manufacturing or industrial sector.",
            "Plays a critical role because raw resources in their natural state require processing to be functional.",
        ],
        hints=[
            "Which sector takes raw materials and makes them into finished goods?",
            "Processing, manufacturing, and construction belong to the secondary sector.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Raw Cotton Farm", "Textile Weaving Factory", "Fashion Boutique Retailer"),
        misconception_tags=["secondary_sector_definition"],
    )


def build_07_secondary_sector_food_processing_and_milling_factories(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="07_secondary_sector_food_processing_and_milling_factories",
        title="Secondary Sector: Food Processing and Milling Factories",
        prompt=(
            f"Sasko Flour Mills buys wheat grain from Free State farmers and grinds it into refined baker's flour, which is then baked into bread. "
            "Which business sector does Sasko's milling and baking operation represent?"
        ),
        correct="Secondary sector, because it processes and transforms agricultural raw materials into edible finished products.",
        distractors=[
            "Primary sector, because wheat plants grow in outdoor agricultural soil.",
            "Tertiary sector, because eating bread provides digestive nutritional services to consumers.",
            "Public sector, because all bread in South Africa is baked inside municipal town halls.",
        ],
        solution_steps=[
            "Analyze Sasko's activities: Milling wheat into flour and baking flour into bread.",
            "Recognize this as industrial transformation: Taking primary raw grain and manufacturing food products.",
            "Classify flour milling and commercial bread baking under the secondary sector.",
        ],
        hints=[
            "Transforming wheat into flour and bread is factory processing.",
            "Industrial manufacturing and food processing belong to the secondary sector.",
            "Do not confuse growing wheat (primary) with baking bread (secondary).",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Wheat Harvesting Farm", "Sasko Flour & Bread Mill", "Pick 'n Pay Supermarket"),
        misconception_tags=["food_processing_secondary_sector"],
    )


def build_08_secondary_sector_industrial_construction_and_civil_engineering(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="08_secondary_sector_industrial_construction_and_civil_engineering",
        title="Secondary Sector: Industrial Construction and Civil Engineering",
        prompt=(
            f"WBHO Construction uses cement, steel rods, and bricks to build multi-story office towers and bridges. "
            "Why is the CONSTRUCTION industry classified in the SECONDARY SECTOR?"
        ),
        correct="Because it combines and transforms raw and manufactured building materials into physical structures and infrastructure.",
        distractors=[
            "Because building contractors harvest unplanted bricks directly from agricultural trees.",
            "Because completed office towers provide life insurance policies to corporate tenants.",
            "Because construction workers are exempt from all South African building safety bylaws.",
        ],
        solution_steps=[
            "Analyze construction: Taking processed inputs (cement, steel, bricks) and assembling physical structures.",
            "Recall CAPS sector classification: Construction is explicitly grouped under the secondary sector.",
            "Construction creates tangible physical assets through assembly and engineering.",
        ],
        hints=[
            "Building bridges, roads, and skyscrapers transforms materials into structures.",
            "Construction is part of the secondary (industrial) sector.",
            "It converts building materials into physical buildings.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Cement & Steel Quarrying", "Civil Engineering & Construction", "Commercial Office Leasing"),
        misconception_tags=["construction_secondary_sector"],
    )


def build_09_secondary_sector_heavy_metal_fabrication_and_assembly(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="09_secondary_sector_heavy_metal_fabrication_and_assembly",
        title="Secondary Sector: Heavy Metal Fabrication and Automotive Assembly",
        prompt=(
            f"At the Toyota manufacturing plant in Prospecton, Durban, steel coils, engines, and glass are assembled into motor vehicles. "
            "Which business sector includes automotive manufacturing and metal fabrication?"
        ),
        correct="Secondary sector, because it transforms metal components and industrial parts into completed vehicles.",
        distractors=[
            "Primary sector, because motor vehicles run on diesel refined from crude fossil petroleum.",
            "Tertiary sector, because car salesmen drive completed vehicles to showroom display floors.",
            "Informal sector, because vehicle assembly plants employ thousands of unionized artisans.",
        ],
        solution_steps=[
            "Analyze the operation: Automotive assembly transforms metal, glass, and electrical parts into cars.",
            "Recognize this as heavy manufacturing: A key secondary sector industry.",
            "Distinguish car manufacturing (secondary) from car selling/financing (tertiary).",
        ],
        hints=[
            "Assembling cars in a factory is manufacturing.",
            "Manufacturing and assembly belong to the secondary sector.",
            "Selling the car at a dealership belongs to the tertiary sector.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Iron Ore & Coal Mining", "Automotive Assembly Plant", "Vehicle Dealership Showroom"),
        misconception_tags=["automotive_assembly_secondary_sector"],
    )


def build_10_tertiary_sector_definition_services_and_distribution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="10_tertiary_sector_definition_services_and_distribution",
        title="Tertiary Sector Definition: Commercial Services and Distribution",
        prompt=(
            f"{co} provides consulting, logistics, and retail distribution to commercial enterprises. "
            "How does CAPS define the TERTIARY SECTOR of the economy?"
        ),
        correct="The sector that provides services to other businesses and consumers, facilitating the transport, storage, and sale of goods.",
        distractors=[
            "The sector that grows sugarcane crops and harvests raw citrus fruit orchards.",
            "The sector that smelts iron ore into steel girders inside coal-fired blast furnaces.",
            "The sector that is prohibited by law from charging money for any delivered service.",
        ],
        solution_steps=[
            "Recall the definition of the tertiary sector: Also known as the service industry.",
            "Provides intangible commercial and personal services (banking, retail, transport, health, hospitality).",
            "Bridges the gap between producers and consumers by handling distribution, storage, and financing.",
        ],
        hints=[
            "Which sector provides services rather than physical goods?",
            "Retail, transport, banking, and insurance make up the tertiary sector.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Timber Forestry Harvest", "Cardboard Box Factory", "Commercial Logistics Depots"),
        misconception_tags=["tertiary_sector_definition"],
    )


# ---------------------------------------------------------------------------
# Subskills 11–20: Tertiary Industries, Interdependence & Supply Chain Flow
# ---------------------------------------------------------------------------

def build_11_tertiary_sector_wholesale_and_retail_trade_operations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="11_tertiary_sector_wholesale_and_retail_trade_operations",
        title="Tertiary Sector: Wholesale and Retail Trade Operations",
        prompt=(
            f"Supermarkets such as Shoprite, Checkers, and Woolworths purchase packaged food from manufacturers and sell individual items to consumers. "
            "Why is the RETAIL and WHOLESALE trade classified in the TERTIARY SECTOR?"
        ),
        correct="Because it offers trading and distribution services, making manufactured goods accessible and convenient for end-consumers to purchase.",
        distractors=[
            "Because supermarket cashiers cultivate wheat grains beneath indoor tiled floors.",
            "Because retail stores manufacture plastic shopping bags inside customer checkout aisles.",
            "Because supermarkets operate exclusively as state-owned parastatal utilities.",
        ],
        solution_steps=[
            "Analyze retail activities: Buying finished products and selling them to shoppers.",
            "Notice that retailers do not manufacture goods; they provide the service of distribution and accessibility.",
            "Classify wholesale and retail trade firmly in the tertiary (service) sector.",
        ],
        hints=[
            "Do supermarkets grow wheat or manufacture canned soup?",
            "No, they provide the service of stocking and selling finished goods.",
            "Retail and wholesale trade belong to the tertiary sector.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Dairy Cattle Farming", "Pasteurized Milk Packaging", "Shoprite & Checkers Supermarkets"),
        misconception_tags=["retail_wholesale_tertiary_sector"],
    )


def build_12_tertiary_sector_commercial_banking_and_financial_services(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="12_tertiary_sector_commercial_banking_and_financial_services",
        title="Tertiary Sector: Commercial Banking and Financial Services",
        prompt=(
            f"Financial institutions like Standard Bank, FNB, and Old Mutual provide business loans, credit card processing, and insurance coverage. "
            "Which business sector encompasses BANKING and financial services?"
        ),
        correct="Tertiary sector, because financial institutions provide essential monetary and risk-management services to enterprises and consumers.",
        distractors=[
            "Primary sector, because commercial banks harvest gold bullion directly from river beds.",
            "Secondary sector, because automated teller machines (ATMs) print plastic banknotes on site.",
            "Informal sector, because registered commercial banks operate without CIPC company licences.",
        ],
        solution_steps=[
            "Identify the business activity: Providing loans, transaction processing, and insurance.",
            "Recognize that banking is an intangible financial service supporting the entire economy.",
            "Classify banking and financial services within the tertiary sector.",
        ],
        hints=[
            "Banking, insurance, and investment are financial services.",
            "The service industry is the tertiary sector.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Gold Mining Extraction", "Refined Bullion Processing", "Standard Bank & FNB Treasury"),
        misconception_tags=["banking_financial_services_tertiary"],
    )


def build_13_tertiary_sector_hospitality_tourism_and_recreation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="13_tertiary_sector_hospitality_tourism_and_recreation",
        title="Tertiary Sector: Hospitality, Tourism, and Recreation",
        prompt=(
            f"Game lodges in the Kruger National Park, beachfront hotels in Cape Town, and guided safari tours provide lodging and leisure experiences to travelers. "
            "Why is the TOURISM and HOSPITALITY industry classified in the TERTIARY SECTOR?"
        ),
        correct="Because it delivers experiential, accommodation, catering, and recreational services to clients rather than extracting or manufacturing tangible goods.",
        distractors=[
            "Because safari rangers harvest wild elephants to extract ivory tusks for manufacturing.",
            "Because beachfront hotels manufacture luxury passenger cruise ships on their swimming pool decks.",
            "Because the tourism industry operates exclusively during nighttime hours.",
        ],
        solution_steps=[
            "Analyze hospitality and tourism: Delivering accommodation, dining, entertainment, and leisure.",
            "Note the intangible service nature: Clients pay for an experience and personal service.",
            "Confirm that tourism is one of South Africa's largest tertiary sector industries.",
        ],
        hints=[
            "Hotels and safari lodges provide accommodation and holiday services.",
            "They do not extract raw materials or manufacture goods.",
            "Hospitality and tourism are key components of the tertiary sector.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Conservation Land Reserves", "Eco-Lodge Construction", "Kruger Safari Hospitality"),
        misconception_tags=["tourism_hospitality_tertiary_sector"],
    )


def build_14_tertiary_sector_transport_logistics_and_freight_warehousing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="14_tertiary_sector_transport_logistics_and_freight_warehousing",
        title="Tertiary Sector: Transport, Logistics, and Freight Warehousing",
        prompt=(
            f"Transnet freight rail and private fleet operators transport coal from Mpumalanga mines to Richards Bay Harbor, storing it in export terminals. "
            "Which business sector includes freight TRANSPORTATION and cargo storage?"
        ),
        correct="Tertiary sector, because transportation and warehousing provide the vital service of moving and storing goods across the supply chain.",
        distractors=[
            "Primary sector, because freight locomotives burn diesel refined from crude oil.",
            "Secondary sector, because shipping containers are made of welded corrugated steel.",
            "Informal sector, because Transnet is an unregistered backyard sole proprietorship.",
        ],
        solution_steps=[
            "Evaluate freight transport: Moving bulk commodities from extraction site to processing plant or export dock.",
            "Recognize this as a distribution service: Transportation facilitates the trade of goods.",
            "Classify transport and logistics under the tertiary sector.",
        ],
        hints=[
            "Moving goods by train, ship, or truck is a transport service.",
            "Freight logistics and warehousing belong to the tertiary sector.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Mpumalanga Coal Colliery", "Power Generation Turbines", "Transnet Freight Logistics"),
        misconception_tags=["transport_logistics_tertiary_sector"],
    )


def build_15_interdependence_linear_supply_chain_primary_to_secondary_to_tertiary(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="15_interdependence_linear_supply_chain_primary_to_secondary_to_tertiary",
        title="Supply Chain Interdependence: From Farm to Table",
        prompt=(
            f"Trace the economic journey of a loaf of bread: (1) Wheat grown on a farm -> (2) Milled into flour and baked at an industrial bakery -> (3) Sold at a supermarket. "
            "What fundamental economic principle is demonstrated by this progression?"
        ),
        correct="Linear supply chain interdependence, where the primary sector provides raw materials, the secondary sector manufactures goods, and the tertiary sector distributes them.",
        distractors=[
            "Macroeconomic monetary policy, where the central bank dictates the price of baking yeast.",
            "Corporate liquidation proceedings, where insolvent businesses surrender their delivery vans.",
            "Informal hawking regulations, where municipal police confiscate uninspected bread.",
        ],
        solution_steps=[
            "Step 1: Wheat farm = Primary sector (extraction/harvesting).",
            "Step 2: Bakery = Secondary sector (manufacturing/processing).",
            "Step 3: Supermarket = Tertiary sector (retail distribution to consumers).",
            "Conclude that the three sectors form an interdependent chain of production.",
        ],
        hints=[
            "Farm (Primary) -> Bakery (Secondary) -> Supermarket (Tertiary).",
            "This classic progression shows how the three sectors link together.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Wheat Harvesting Estate", "Sasko Industrial Bakery", "Pick 'n Pay Supermarket"),
        misconception_tags=["linear_supply_chain_interdependence"],
    )


def build_16_interdependence_non_linear_backward_and_forward_linkages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="16_interdependence_non_linear_backward_and_forward_linkages",
        title="Non-Linear Interdependence: Backward and Forward Economic Linkages",
        prompt=(
            f"While the primary sector supplies raw materials to factories, farms also purchase tractors and fertilizer from the secondary sector, and use commercial banks from the tertiary sector. "
            "Why is the relationship between the three business sectors described as NON-LINEAR?"
        ),
        correct="Because the primary and secondary sectors also depend backwards on each other and rely continuously on tertiary services for financing and logistics.",
        distractors=[
            "Because primary sector farms are legally banned from using any modern mechanical equipment.",
            "Because secondary factories sell all manufactured products directly to wild ocean fish.",
            "Because tertiary banking institutions operate without receiving any money from depositors.",
        ],
        solution_steps=[
            "Analyze the flow: It is not a one-way street.",
            "The primary sector needs secondary products (tractors, fertilizer, tools) to farm.",
            "All three sectors need tertiary services (banking, transport, communications, insurance).",
            "Confirm that complex two-way linkages create non-linear economic interdependence.",
        ],
        hints=[
            "Does the primary sector only push goods forward, or does it also buy things back?",
            "Farms buy tractors (secondary) and bank accounts (tertiary).",
            "Two-way reliance makes the relationship non-linear and multidirectional.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Commercial Crop Plantation", "Agricultural Machinery Factory", "Rural Cooperative Credit Bank"),
        misconception_tags=["non_linear_economic_linkages"],
    )


def build_17_interdependence_primary_sector_reliance_on_secondary_machinery(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="17_interdependence_primary_sector_reliance_on_secondary_machinery",
        title="Primary Sector Reliance on Secondary Manufactured Inputs",
        prompt=(
            f"Deep-level gold mines require hydraulic drill rigs, conveyor belts, and automated ventilation shafts manufactured by heavy engineering companies. "
            "How does this demonstrate the PRIMARY sector's reliance on the SECONDARY sector?"
        ),
        correct="Primary sector extraction cannot function efficiently without manufactured machinery, tools, and industrial equipment produced by the secondary sector.",
        distractors=[
            "Mines are legally mandated to manufacture their own drilling rigs inside underground rock faces.",
            "Secondary manufacturing plants operate without using any metal, coal, or raw mineral inputs.",
            "Heavy engineering plants purchase completed motor vehicles from underground miners.",
        ],
        solution_steps=[
            "Identify the inputs used by mines: Hydraulic drills, steel cables, conveyor machinery.",
            "Note where these originate: Manufactured by industrial factories in the secondary sector.",
            "Demonstrate backward linkage: Without secondary equipment, primary extraction would halt.",
        ],
        hints=[
            "How can a miner extract rock without drills and machinery?",
            "The primary sector relies on secondary factories to make its tools and equipment.",
            "This shows how extraction depends directly on manufacturing.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Gold Mining Extraction", "Heavy Industrial Drill Foundry", "Mining Logistics Depots"),
        misconception_tags=["primary_reliance_secondary_machinery"],
    )


def build_18_interdependence_secondary_sector_reliance_on_tertiary_services(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="18_interdependence_secondary_sector_reliance_on_tertiary_services",
        title="Secondary Sector Reliance on Tertiary Commercial Services",
        prompt=(
            f"A textile factory in Port Elizabeth produces denim jeans. To operate, it relies on commercial insurance against factory fires, banking overdrafts, and courier freight trucks. "
            "How does this illustrate the SECONDARY sector's dependence on the TERTIARY sector?"
        ),
        correct="Manufacturing enterprises cannot manage risk, finance inventory, or distribute completed goods without specialized tertiary services.",
        distractors=[
            "Textile factories extract raw cotton plants directly from their tiled office floors.",
            "Commercial banks manufacture denim cloth inside automated deposit safes.",
            "Insurance companies physically stitch jeans using heavy industrial sewing needles.",
        ],
        solution_steps=[
            "Observe the factory's needs: Fire insurance, bank credit, freight transport.",
            "Identify the sector providing these solutions: Tertiary sector (service industry).",
            "Conclude that manufacturing requires financial, risk-mitigation, and transport infrastructure to operate.",
        ],
        hints=[
            "Can a factory sell jeans if trucks won't transport them and banks won't process payments?",
            "Secondary factories depend on tertiary banking, insurance, and freight.",
            "Services are vital for manufacturing operations.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Cotton Growing Estate", "Denim Apparel Factory", "Freight Logistics & Banking"),
        misconception_tags=["secondary_reliance_tertiary_services"],
    )


def build_19_classifying_business_scenarios_into_primary_secondary_tertiary(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="19_classifying_business_scenarios_into_primary_secondary_tertiary",
        title="Classifying Business Scenarios across the Three Sectors",
        prompt=(
            f"Review three businesses:\n"
            "Business 1: A commercial citrus orchard exporting raw oranges\n"
            "Business 2: A canning factory that turns oranges into marmalade jam\n"
            "Business 3: A logistics trucking company delivering jam jars to retail stores\n"
            "Which sequence correctly classifies Businesses 1, 2, and 3 into their respective sectors?"
        ),
        correct="1: Primary sector; 2: Secondary sector; 3: Tertiary sector.",
        distractors=[
            "1: Secondary sector; 2: Primary sector; 3: Tertiary sector.",
            "1: Tertiary sector; 2: Secondary sector; 3: Primary sector.",
            "1: Primary sector; 2: Tertiary sector; 3: Secondary sector.",
        ],
        solution_steps=[
            "Business 1: Citrus orchard felling/harvesting raw fruit = Primary sector.",
            "Business 2: Canning factory transforming fruit into marmalade = Secondary sector.",
            "Business 3: Logistics company transporting goods = Tertiary sector.",
            "Confirm the sequence: Primary -> Secondary -> Tertiary.",
        ],
        hints=[
            "Match each business to its sector:",
            "Orchard growing fruit = Primary.",
            "Factory cooking marmalade = Secondary.",
            "Trucks delivering jars = Tertiary.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Citrus Fruit Orchard", "Marmalade Canning Plant", "Refrigerated Freight Fleet"),
        misconception_tags=["classifying_three_sectors_scenarios"],
    )


def build_20_economic_contribution_of_the_three_sectors_to_gdp(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="20_economic_contribution_of_the_three_sectors_to_gdp",
        title="Measuring the Economic Contribution of Sectors to National GDP",
        prompt=(
            f"Economists analyze the contribution of agriculture, manufacturing, and financial services to South Africa's Gross Domestic Product (GDP). "
            "Why is classifying economic activity into primary, secondary, and tertiary sectors essential for national planning?"
        ),
        correct="To measure the exact contribution of each sector and industry to GDP, identify growth areas, and guide government economic policy.",
        distractors=[
            "To ensure that only primary sector businesses are allowed to employ human workers.",
            "To eliminate the tertiary sector and force all citizens to work exclusively in agriculture.",
            "To abolish national currency and replace it with physical sacks of wheat grains.",
        ],
        solution_steps=[
            "Understand why sectors are measured: GDP measures the total monetary value of finished goods and services produced.",
            "Tracking sector output helps governments see which sectors are expanding (e.g. finance/services) or contracting.",
            "Informs national infrastructure investment, training grants, and trade policy.",
        ],
        hints=[
            "Why does the government measure how much mining, manufacturing, and banking contribute to GDP?",
            "To see which industries are growing, creating jobs, and driving the economy.",
            "Sector data guides national policy and resource allocation.",
        ],
        seed=seed,
        diagram_type="flow",
        flow_vals=(co, "Mining & Agriculture (GDP)", "Industrial Manufacturing (GDP)", "Finance, Retail & Trade (GDP)"),
        misconception_tags=["measuring_sector_contribution_gdp"],
    )


# ---------------------------------------------------------------------------
# Subskills 21–25: Formal vs Informal Sectors (Definitions, Differences, Importance)
# ---------------------------------------------------------------------------

def build_21_formal_sector_definition_cipc_registration_and_tax_compliance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="21_formal_sector_definition_cipc_registration_and_tax_compliance",
        title="Formal Sector Definition: CIPC Registration and Tax Compliance",
        prompt=(
            f"{co} is registered with the Companies and Intellectual Property Commission (CIPC), files audited financial statements, and pays corporate tax to SARS. "
            "How does CAPS define the FORMAL SECTOR of the economy?"
        ),
        correct="The sector consisting of registered businesses that comply with statutory laws, pay taxes on profits to SARS, and are monitored by government.",
        distractors=[
            "The sector consisting of home-based street hawkers who pay zero taxes and keep no accounting books.",
            "The sector that operates without any employees and relies exclusively on volunteer hobbyists.",
            "The sector consisting exclusively of government police stations and army barracks.",
        ],
        solution_steps=[
            "Recall the definition of the formal sector: Registered with CIPC, registered for tax with SARS.",
            "Subject to government regulations, labor laws, and official statistics.",
            "Includes small, medium, and large incorporated enterprises.",
        ],
        hints=[
            "What makes a business part of the formal sector?",
            "Legal registration with CIPC and paying taxes to SARS.",
            "Formal businesses are monitored by the state and comply with the law.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Registered Commercial Enterprise", "Unregistered Street Spaza Shop"),
        misconception_tags=["formal_sector_definition"],
    )


def build_22_formal_sector_characteristics_regular_wages_and_bcea_protection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="22_formal_sector_characteristics_regular_wages_and_bcea_protection",
        title="Formal Sector Characteristics: Predictable Wages and Labor Protection",
        prompt=(
            f"Workers employed in formal businesses enjoy set working hours, regular monthly pay slips, Unemployment Insurance Fund (UIF) contributions, and paid leave. "
            "Which legislation primarily protects workers in the FORMAL SECTOR?"
        ),
        correct="Basic Conditions of Employment Act (BCEA) and Compensation for Occupational Injuries and Diseases Act (COIDA).",
        distractors=[
            "The Prevention of Illegal Eviction and Unlawful Occupation of Land Act.",
            "The National Road Traffic and Speed Limit Enforcement Regulations.",
            "The Traditional Healers and Herbalist Registration Charter.",
        ],
        solution_steps=[
            "Identify key labor laws in the formal sector: BCEA (working hours, leave, pay slips) and COIDA (workplace injury compensation).",
            "Employees are also covered by UIF (unemployment benefits).",
            "This statutory protection differentiates formal employment from unprotected informal work.",
        ],
        hints=[
            "Which act sets basic working conditions like hours, leave, and overtime?",
            "The Basic Conditions of Employment Act (BCEA).",
            "COIDA covers workplace injuries and UIF covers unemployment.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "BCEA-Protected Corporate Workforce", "Unprotected Informal Casual Workers"),
        misconception_tags=["formal_sector_labor_protection"],
    )


def build_23_formal_sector_importance_gdp_measurement_and_tax_revenue(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="23_formal_sector_importance_gdp_measurement_and_tax_revenue",
        title="Economic Importance of the Formal Sector",
        prompt=(
            f"Why is the FORMAL SECTOR vital for the sustainable functioning of the South African state?"
        ),
        correct="It generates vital company and personal income tax revenues for state budgets, provides stable skilled jobs, and its output is accurately measured in GDP.",
        distractors=[
            "It eliminates all need for public hospitals and municipal road maintenance.",
            "It forces all university graduates to work as uncompensated volunteer interns.",
            "It forbids South African citizens from ever traveling outside provincial borders.",
        ],
        solution_steps=[
            "Identify benefits of the formal sector: Taxes paid on profits and personal income fund schools, hospitals, and roads.",
            "Provides skilled and semi-skilled employment with retirement pensions and healthcare.",
            "Formal outputs are officially recorded in national GDP statistics.",
        ],
        hints=[
            "Where does the government get the tax money to build schools and roads?",
            "From formal sector company taxes and employee PAYE income taxes.",
            "The formal sector powers national revenue and measured GDP.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Tax-Paying Formal Corporation", "Cash-Based Informal Micro-Enterprise"),
        misconception_tags=["formal_sector_importance"],
    )


def build_24_informal_sector_definition_unregistered_and_self_employment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="24_informal_sector_definition_unregistered_and_self_employment",
        title="Informal Sector Definition: Unregistered Self-Employment",
        prompt=(
            f"A street vendor sells fresh fruit and loose cigarettes from a pavement stall outside a train station without CIPC registration or paying profit taxes to SARS. "
            "How does CAPS define the INFORMAL SECTOR of the economy?"
        ),
        correct="The sector comprising unregistered, self-employed small-scale businesses that do not pay taxes on their profits to SARS and operate outside formal regulation.",
        distractors=[
            "The sector comprising multinational public mining companies listed on the Johannesburg Stock Exchange.",
            "The sector comprising state-owned electricity and railway parastatal corporations.",
            "The sector that is exclusively managed by provincial high court magistrates.",
        ],
        solution_steps=[
            "Recall the definition of the informal sector: Not registered with CIPC, do not pay profit taxes to SARS.",
            "Operated by self-employed individuals, often driven by the need for survival amidst unemployment.",
            "Includes street vendors, hawkers, spaza shops, and home-based service providers.",
        ],
        hints=[
            "What characterizes informal businesses?",
            "They are not registered with CIPC and do not pay income/profit tax to SARS.",
            "They are typically small, self-employed survivalist enterprises.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Licensed City Supermarket", "Pavement Fresh Fruit Vendor"),
        misconception_tags=["informal_sector_definition"],
    )


def build_25_informal_sector_characteristics_irregular_earnings_and_long_hours(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_business_sectors_question(
        subskill="25_informal_sector_characteristics_irregular_earnings_and_long_hours",
        title="Informal Sector Characteristics: Irregular Earnings and Long Hours",
        prompt=(
            f"An informal hairdresser operates from a backyard corrugated-iron salon, working 12 hours a day, 7 days a week, earning fluctuating cash income with no sick pay or UIF. "
            "What key characteristics of INFORMAL SECTOR employment are reflected here?"
        ),
        correct="Long, unregulated working hours, unpredictable fluctuating income, and complete absence of statutory labor benefits or social safety nets.",
        distractors=[
            "Guaranteed annual executive performance stock bonuses and three months paid sabbatical leave.",
            "Strict adherence to maximum 40-hour workweeks under mandatory trade union oversight.",
            "Automatic life-long salary payments backed by the national reserve bank treasury.",
        ],
        solution_steps=[
            "Identify the working conditions: 12-hour days, 7 days a week, cash fluctuations, no sick leave, no UIF.",
            "Recall CAPS textbook characteristics of the informal sector: Irregular income, long hours, no labor protection.",
            "Workers bear total personal risk with zero statutory safety nets.",
        ],
        hints=[
            "Do informal vendors get paid sick leave or guaranteed monthly salaries?",
            "No, their earnings fluctuate daily based on cash sales.",
            "They work long hours without legal protections like UIF.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Salaried Salon Stylist (BCEA)", "Backyard Informal Hairdresser"),
        misconception_tags=["informal_sector_employment_characteristics"],
    )


# ---------------------------------------------------------------------------
# Master Builders Map for Subskills 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_primary_sector_definition_extraction_and_natural_resources": build_01_primary_sector_definition_extraction_and_natural_resources,
    "02_primary_sector_agricultural_farming_and_crop_cultivation": build_02_primary_sector_agricultural_farming_and_crop_cultivation,
    "03_primary_sector_mining_quarrying_and_mineral_extraction": build_03_primary_sector_mining_quarrying_and_mineral_extraction,
    "04_primary_sector_forestry_and_commercial_timber_harvesting": build_04_primary_sector_forestry_and_commercial_timber_harvesting,
    "05_primary_sector_marine_fishing_and_aquaculture": build_05_primary_sector_marine_fishing_and_aquaculture,
    "06_secondary_sector_definition_manufacturing_and_transformation": build_06_secondary_sector_definition_manufacturing_and_transformation,
    "07_secondary_sector_food_processing_and_milling_factories": build_07_secondary_sector_food_processing_and_milling_factories,
    "08_secondary_sector_industrial_construction_and_civil_engineering": build_08_secondary_sector_industrial_construction_and_civil_engineering,
    "09_secondary_sector_heavy_metal_fabrication_and_assembly": build_09_secondary_sector_heavy_metal_fabrication_and_assembly,
    "10_tertiary_sector_definition_services_and_distribution": build_10_tertiary_sector_definition_services_and_distribution,
    "11_tertiary_sector_wholesale_and_retail_trade_operations": build_11_tertiary_sector_wholesale_and_retail_trade_operations,
    "12_tertiary_sector_commercial_banking_and_financial_services": build_12_tertiary_sector_commercial_banking_and_financial_services,
    "13_tertiary_sector_hospitality_tourism_and_recreation": build_13_tertiary_sector_hospitality_tourism_and_recreation,
    "14_tertiary_sector_transport_logistics_and_freight_warehousing": build_14_tertiary_sector_transport_logistics_and_freight_warehousing,
    "15_interdependence_linear_supply_chain_primary_to_secondary_to_tertiary": build_15_interdependence_linear_supply_chain_primary_to_secondary_to_tertiary,
    "16_interdependence_non_linear_backward_and_forward_linkages": build_16_interdependence_non_linear_backward_and_forward_linkages,
    "17_interdependence_primary_sector_reliance_on_secondary_machinery": build_17_interdependence_primary_sector_reliance_on_secondary_machinery,
    "18_interdependence_secondary_sector_reliance_on_tertiary_services": build_18_interdependence_secondary_sector_reliance_on_tertiary_services,
    "19_classifying_business_scenarios_into_primary_secondary_tertiary": build_19_classifying_business_scenarios_into_primary_secondary_tertiary,
    "20_economic_contribution_of_the_three_sectors_to_gdp": build_20_economic_contribution_of_the_three_sectors_to_gdp,
    "21_formal_sector_definition_cipc_registration_and_tax_compliance": build_21_formal_sector_definition_cipc_registration_and_tax_compliance,
    "22_formal_sector_characteristics_regular_wages_and_bcea_protection": build_22_formal_sector_characteristics_regular_wages_and_bcea_protection,
    "23_formal_sector_importance_gdp_measurement_and_tax_revenue": build_23_formal_sector_importance_gdp_measurement_and_tax_revenue,
    "24_informal_sector_definition_unregistered_and_self_employment": build_24_informal_sector_definition_unregistered_and_self_employment,
    "25_informal_sector_characteristics_irregular_earnings_and_long_hours": build_25_informal_sector_characteristics_irregular_earnings_and_long_hours,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

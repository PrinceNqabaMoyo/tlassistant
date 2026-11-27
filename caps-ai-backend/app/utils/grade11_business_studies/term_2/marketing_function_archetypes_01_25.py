"""Grade 11 Business Studies - Term 2 - Topic 15: The marketing function.
Archetypes 01–25: Marketing definition & role, marketing activities (storage, transport, grading, risk, finance),
product categories, product development process, and packaging purposes.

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

from app.utils.grade11_business_studies.term_2.marketing_function_common import (
    SA_MARKETING_SCENARIOS,
    build_distribution_channels_flow_svg,
    build_marketing_mix_4ps_wheel_svg,
    build_product_lifecycle_bell_curve_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 01–25
# ---------------------------------------------------------------------------

def build_01_marketing_definition_and_core_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]
    founder = sc["founder"]

    prompt = (
        f"{founder}, managing director of {brand}, reviews the enterprise's marketing strategy. "
        "Which statement accurately defines marketing and its core value-creation role in business?"
    )
    correct = "The coordinated activities undertaken to identify customer needs, promote buying and selling, and connect consumers with value-adding products."
    distractors = [
        "A statutory administrative process for calculating and filing corporate tax returns with the South African Revenue Service.",
        "An informal scheme designed to bypass municipal building zoning permits and commercial health regulations.",
        "A speculative financial algorithm used exclusively for foreign currency derivatives trading on international stock exchanges.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Marketing Function: Definition & Core Role",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Marketing encompasses all activities undertaken by an enterprise to identify target market needs, create customer value, "
            "and promote the buying and selling of goods or services, creating enduring customer loyalty and driving commercial growth."
        ),
        subskill_id="01_marketing_definition_and_core_role",
        hints=[
            "Recall the definition of marketing: activities to identify needs, promote, and sell goods/services.",
            "Marketing connects potential consumers with the offerings of the business.",
            "It is not a tax return filing or a speculative currency trading algorithm.",
        ],
        misconception_tags=["confuses_marketing_with_tax_filing", "narrows_marketing_only_to_selling"],
        svg_diagram=svg,
    )


def build_02_marketing_function_responsibilities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In coordinating business operations at {brand}, how does the marketing function collaborate with the production function?"
    )
    correct = "It conveys customer needs and feedback to production so that goods are manufactured to exact consumer expectations and quality standards."
    distractors = [
        "It forces production engineers to stop operating machinery whenever commodity prices fluctuate on global markets.",
        "It prohibits production managers from purchasing raw materials from local South African suppliers.",
        "It handles the legal prosecution of employees who arrive late for factory shifts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Marketing Function: Interdepartmental Responsibilities",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The marketing function acts as the voice of the customer. By sharing market research and customer preferences with the production department, "
            "it ensures products are designed and manufactured with the right features, sizes, and quality standards."
        ),
        subskill_id="02_marketing_function_responsibilities",
        hints=[
            "How does customer research help the factory make the right goods?",
            "Marketing informs production about what customers want and how products should be designed.",
            "This interdepartmental link prevents manufacturing goods that nobody wants to buy.",
        ],
        misconception_tags=["isolates_marketing_from_production", "assumes_marketing_controls_legal_prosecution"],
        svg_diagram=svg,
    )


def build_03_marketing_activities_standardisation_grading(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In managing inventory at {brand}, the quality team applies 'standardisation' and 'grading'. "
        "What is the difference between standardisation and grading in marketing activities?"
    )
    correct = "Standardisation ensures manufactured goods meet identical uniform specifications; grading classifies natural agricultural goods into quality tiers."
    distractors = [
        "Standardisation applies only to municipal water bills, while grading applies only to high school report cards.",
        "Standardisation means charging the highest possible price, while grading means charging zero price.",
        "Standardisation is illegal under South African consumer law, while grading is mandatory for all retail shops.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Marketing Activities: Standardisation vs Grading",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Standardisation produces identical manufactured products according to pre-determined size, weight, and specifications. "
            "Grading is applied to natural agricultural produce (fruits, eggs, grain) that cannot be manufactured identically, sorting them by size, freshness, and quality grade."
        ),
        subskill_id="03_marketing_activities_standardisation_grading",
        hints=[
            "Standardisation produces identical goods (e.g. televisions, cars, bolts).",
            "Grading sorts natural produce (e.g. Grade A eggs, Choice grade apples) into quality classes.",
            "Manufactured goods are standardised; natural harvested goods are graded.",
        ],
        misconception_tags=["confuses_grading_with_school_marks", "believes_standardisation_and_grading_are_identical"],
        svg_diagram=svg,
    )


def build_04_marketing_activities_storage_warehousing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"Why is the marketing activity of 'Storage' essential for {brand} when mass-producing goods?"
    )
    correct = "It preserves finished goods safely and bridges the time gap between production and consumer consumption, ensuring continuous market supply."
    distractors = [
        "It permanently eliminates the necessity for the enterprise to pay for freight transport or distribution.",
        "It legally transfers ownership of unsold inventory to the Department of Trade, Industry and Competition.",
        "It forces retail consumers to pay for goods six months before they are physically manufactured.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_distribution_channels_flow_svg(seed=seed, highlight="single_tier")
    return make_6pillar_question(
        title="Marketing Activities: Storage & Warehousing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Goods are often produced continuously or seasonally in large batches before consumers purchase them. "
            "Storage provides safe, temperature-controlled facilities that protect products from spoilage, theft, and damage, bridging the gap until demand arises."
        ),
        subskill_id="04_marketing_activities_storage_warehousing",
        hints=[
            "What happens between the day goods are made in a factory and the day a consumer buys them?",
            "Storage preserves and protects products until consumers are ready to purchase them.",
            "It bridges the time lag between production and consumption.",
        ],
        misconception_tags=["underestimates_storage_in_supply_continuity", "assumes_storage_eliminates_transport_needs"],
        svg_diagram=svg,
    )


def build_05_marketing_activities_transport_logistics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"{brand} produces goods in one province but distributes to retail outlets across South Africa and SADC markets. "
        "Which role does the marketing activity of 'Transport' fulfill in commerce?"
    )
    correct = "It physically moves goods from manufacturing centers to consumer markets, overcoming geographical distance and enabling export trade."
    distractors = [
        "It guarantees that commercial vehicles are exempt from all South African national traffic and toll laws.",
        "It replaces the marketing communication policy by eliminating the need to advertise or brand products.",
        "It allows manufacturers to avoid paying import customs duties on raw materials."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_distribution_channels_flow_svg(seed=seed, highlight="two_tier")
    return make_6pillar_question(
        title="Marketing Activities: Transport & Logistics",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Transport bridges geographical space. Using road, rail, air, sea, or pipelines, transport ensures products "
            "reach retail shelves when needed, expanding local enterprises into national and global export markets."
        ),
        subskill_id="05_marketing_activities_transport_logistics",
        hints=[
            "Think about how products move from rural farms or coastal ports to inland supermarket shelves.",
            "Transport bridges the physical distance between producers and consumers.",
            "It enables regional, national, and international trade.",
        ],
        misconception_tags=["assumes_transport_grants_traffic_exemptions", "confuses_logistics_with_advertising"],
        svg_diagram=svg,
    )


def build_06_marketing_activities_financing_mechanisms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In executing marketing campaigns and inventory holding for {brand}, the financial manager secures funding. "
        "Why is 'Financing' classified as a vital marketing activity?"
    )
    correct = "Because capital is required to purchase raw materials, finance debtor credit terms, fund promotional campaigns, and hold inventory."
    distractors = [
        "Because financing allows the enterprise to pay zero corporate income tax on retail sales revenues.",
        "Because commercial banks provide free unbacked money to any business that prints promotional flyers.",
        "Because financing guarantees that customer product returns will be completely forbidden by law.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="price")
    return make_6pillar_question(
        title="Marketing Activities: Financing Mechanisms",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Marketing operations tie up capital: holding warehouse stock, funding promotional advertising, and offering 30-day credit to retailers. "
            "Financing provides the liquid working capital to sustain these activities until sales cash flows materialize."
        ),
        subskill_id="06_marketing_activities_financing_mechanisms",
        hints=[
            "Why does marketing require financing?",
            "Promotional campaigns, warehouse inventory, and debtor credit terms all require upfront capital.",
            "Financing supports the cash flow needs of marketing operations.",
        ],
        misconception_tags=["assumes_financing_is_only_an_accounting_task", "confuses_financing_with_tax_evasion"],
        svg_diagram=svg,
    )


def build_07_marketing_activities_risk_bearing_insurance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"While transporting and storing large volumes of inventory, {brand} faces risks of transit accidents, fire, and theft. "
        "How does the marketing activity of 'Risk Bearing' operate to protect the enterprise?"
    )
    correct = "By transferring and sharing potential financial losses with commercial insurance companies in exchange for regular premium payments."
    distractors = [
        "By forcing factory employees to personally repay the cost of any goods destroyed in accidental warehouse fires.",
        "By guaranteeing that no natural disaster or storm will ever damage commercial property in South Africa.",
        "By demanding that the South African Reserve Bank compensate the enterprise for any drop in sales demand.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_distribution_channels_flow_svg(seed=seed, highlight="two_tier")
    return make_6pillar_question(
        title="Marketing Activities: Risk Bearing & Insurance",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Entrepreneurs bear risk when holding stock. Unexpected losses (fire, theft, goods damaged in transit, price drops) could bankrupt a firm. "
            "Through insurance contracts, businesses share this risk with insurers, capping potential losses to affordable premiums."
        ),
        subskill_id="07_marketing_activities_risk_bearing_insurance",
        hints=[
            "Who shares the financial risk of goods being stolen or burned in transit?",
            "Insurance companies share risk in exchange for monthly premium payments.",
            "Risk bearing protects the enterprise against catastrophic loss.",
        ],
        misconception_tags=["assumes_employees_personally_underwrite_inventory_losses", "believes_insurance_prevents_physical_accidents"],
        svg_diagram=svg,
    )


def build_08_marketing_activities_buying_and_selling(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"At the core of {brand}'s commercial operations is the marketing activity of 'Buying and Selling'. "
        "What does buying and selling represent in the broader economic marketing cycle?"
    )
    correct = "The reciprocal exchange of raw inputs and finished goods for monetary consideration, transferring ownership from seller to buyer."
    distractors = [
        "An informal barter arrangement where modern retail stores only accept livestock in exchange for electronics.",
        "A statutory requirement forcing consumers to surrender their personal savings accounts to manufacturers.",
        "An automated government allocation system where the state dictates which citizens receive specific goods.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_distribution_channels_flow_svg(seed=seed, highlight="direct")
    return make_6pillar_question(
        title="Marketing Activities: Buying & Selling Exchange",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Buying and selling is the core transaction of marketing. The enterprise buys raw materials and equipment, "
            "transforms them into finished products, and sells them to consumers or intermediaries in exchange for money, transferring legal ownership."
        ),
        subskill_id="08_marketing_activities_buying_and_selling",
        hints=[
            "What happens during a commercial transaction?",
            "Goods and services are exchanged for money, transferring ownership.",
            "It is the fundamental market exchange mechanism.",
        ],
        misconception_tags=["confuses_market_transactions_with_state_allocation", "assumes_modern_commerce_is_pure_barter"],
        svg_diagram=svg,
    )


def build_09_product_policy_meaning_and_scope(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"The executive marketing team of {brand} formulates the 'Product Policy'. "
        "Why is the product policy considered the foundational component of the marketing mix?"
    )
    correct = "Because without a viable product that delivers utility, features, quality, and benefits to consumers, no business can exist or be marketed."
    distractors = [
        "Because South African advertising law requires companies to spend 90% of their revenue on television commercials.",
        "Because product policy allows companies to operate without packaging, pricing, or distribution channels.",
        "Because it legally forces all retail supermarket chains to purchase stock from the manufacturer on credit.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Product Policy: Meaning & Foundational Role",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The curriculum states: 'when there is no product, there is no business.' The product policy is the first component "
            "of the marketing mix, determining the design, features, quality, brand name, and packaging that satisfy customer needs."
        ),
        subskill_id="09_product_policy_meaning_and_scope",
        hints=[
            "Remember: 'If there is no product, there is no business.'",
            "The product policy governs what is produced, its design, quality, and packaging.",
            "It forms the foundation upon which pricing, place, and promotion are built.",
        ],
        misconception_tags=["assumes_advertising_is_more_fundamental_than_the_product", "ignores_product_policy_scope"],
        svg_diagram=svg,
    )


def build_10_product_categories_industrial_goods(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In classifying products in the South African economy, what defines 'Industrial Goods'?"
    )
    correct = "Goods used by businesses in the manufacturing process to produce other goods (e.g. raw minerals, factory machinery, replacement spare parts)."
    distractors = [
        "Low-priced convenience snacks purchased on impulse by schoolchildren during lunch breaks.",
        "Luxury diamond jewellery purchased exclusively for personal wedding ceremonies.",
        "Funeral insurance policies taken out to cover family bereavement expenses.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Product Categories: Industrial Goods",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Industrial goods are B2B goods used by manufacturers to produce finished goods or facilitate factory operations. "
            "Examples include machine tools, industrial compressors, conveyor belts, and raw bulk agricultural commodities."
        ),
        subskill_id="10_product_categories_industrial_goods",
        hints=[
            "Who buys industrial goods and what do they use them for?",
            "Businesses buy industrial goods to manufacture other finished products.",
            "Examples include spare parts, equipment, and industrial machinery.",
        ],
        misconception_tags=["confuses_industrial_goods_with_consumer_convenience_items", "confuses_industrial_goods_with_luxury_jewellery"],
        svg_diagram=svg,
    )


def build_11_product_categories_convenience_goods(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"Which characteristics and consumer buying behaviors define 'Convenience Goods' in South African retail?"
    )
    correct = "Low-priced staple goods bought frequently with minimal shopping effort or brand comparison (e.g. bread, milk, soft drinks)."
    distractors = [
        "Expensive luxury items that consumers search for months to purchase from international designer houses.",
        "Industrial blast furnaces used in steel mills to smelt iron ore.",
        "Professional legal consulting services rendered in the High Court of South Africa.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Product Categories: Convenience Goods",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Convenience goods are everyday essentials purchased regularly with little deliberation. "
            "They are widely distributed, low in price, and have high substitute availability (e.g. bread, milk, chocolate bars)."
        ),
        subskill_id="11_product_categories_convenience_goods",
        hints=[
            "Think of items you grab quickly at a supermarket or spaza shop without deep thinking.",
            "They are inexpensive, bought frequently, and widely available.",
            "Bread, milk, and soft drinks are classic convenience goods.",
        ],
        misconception_tags=["confuses_convenience_goods_with_shopping_goods", "confuses_convenience_goods_with_speciality_luxury"],
        svg_diagram=svg,
    )


def build_12_product_categories_shopping_goods(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"How do 'Shopping Goods' differ from convenience goods in terms of consumer purchase behavior?"
    )
    correct = "They are higher-priced, bought less frequently, and consumers actively compare prices, quality, style, and warranty across multiple stores."
    distractors = [
        "They are distributed for free to all municipal residents by government welfare agencies.",
        "They are consumed entirely within 5 seconds of purchase and cannot be stored.",
        "They are purchased exclusively by large mining corporations for underground shaft excavation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Product Categories: Shopping Goods",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Shopping goods (clothing, televisions, household appliances, motor vehicles) represent significant consumer expenditure. "
            "Shoppers visit several retailers comparing features, quality, warranties, and prices before committing to a purchase."
        ),
        subskill_id="12_product_categories_shopping_goods",
        hints=[
            "What do consumers do before buying a TV, refrigerator, or motor car?",
            "They visit different shops and compare prices, quality, and warranties.",
            "Shopping goods require active comparison and represent higher financial outlay.",
        ],
        misconception_tags=["assumes_shopping_goods_involve_zero_comparison", "confuses_shopping_goods_with_convenience_goods"],
        svg_diagram=svg,
    )


def build_13_product_categories_speciality_goods(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"Which defining characteristics distinguish 'Speciality Goods' in the consumer goods classification?"
    )
    correct = "High brand identification, premium pricing, and unique characteristics where buyers refuse substitutes and make special purchasing efforts."
    distractors = [
        "Basic staple groceries that consumers buy without caring about brand names or product origin.",
        "Second-hand discarded materials collected from municipal refuse landfill sites.",
        "Generic unbranded stationery distributed to primary school classrooms.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Product Categories: Speciality Goods",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Speciality goods possess unique brand attributes, prestige, or craftsmanship (designer fashion, luxury timepieces, sports cars). "
            "Consumers exhibit strong brand loyalty, will not accept substitutes, and are willing to travel long distances or pay premium prices."
        ),
        subskill_id="13_product_categories_speciality_goods",
        hints=[
            "Think of luxury designer brands or high-end bespoke craftsmanship.",
            "Consumers know exactly what brand they want and refuse generic substitutes.",
            "They are willing to make special purchasing efforts and pay premium prices.",
        ],
        misconception_tags=["assumes_speciality_goods_have_high_substitute_elasticity", "confuses_speciality_with_generic_goods"],
        svg_diagram=svg,
    )


def build_14_product_categories_services_and_unsought(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In consumer product classification, how are 'Services' and 'Unsought Goods' distinguished?"
    )
    correct = "Services are intangible value-adding activities; unsought goods are products consumers do not actively seek until an urgent necessity arises."
    distractors = [
        "Services are physical metal objects, while unsought goods are digital computer software games.",
        "Services are only provided by foreign governments, while unsought goods are banned by South African law.",
        "Services require zero human labour, while unsought goods are bought every morning by all consumers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Product Categories: Services & Unsought Goods",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Services are intangible activities (hairdressing, banking, medical care). Unsought goods are products consumers "
            "do not normally think of buying until prompted by fear, danger, or sudden need (funeral policies, fire extinguishers, emergency medical kits)."
        ),
        subskill_id="14_product_categories_services_and_unsought",
        hints=[
            "Recall what makes services unique: they are intangible (cannot be physically held).",
            "When do people buy fire extinguishers or funeral policies? When a need or risk arises.",
            "Unsought goods require strong promotional effort because consumers don't actively shop for them daily.",
        ],
        misconception_tags=["confuses_services_with_physical_goods", "assumes_unsought_goods_have_high_spontaneous_demand"],
        svg_diagram=svg,
    )


def build_15_product_development_importance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"Why is continuous product development strategically vital for {brand} to survive and thrive in competitive markets?"
    )
    correct = "To replace declining mature products, meet changing consumer preferences, differentiate from competitors, and maintain revenue growth."
    distractors = [
        "To allow company directors to eliminate all quality control inspections from the factory.",
        "To legally force commercial competitors to surrender their registered trademarks to the state.",
        "To ensure that all factory workers receive identical wages regardless of experience or qualification.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_product_lifecycle_bell_curve_svg(seed=seed, active_stage="Intro")
    return make_6pillar_question(
        title="Product Development: Strategic Importance",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Products follow a life cycle and eventually face obsolescence. Continuous product development allows enterprises "
            "to introduce innovative offerings to replace older items facing sales decline, keeping the brand competitive, relevant, and profitable."
        ),
        subskill_id="15_product_development_importance",
        hints=[
            "Consider what happens to a company that never updates its product line when consumer tastes change.",
            "Sales eventually decline as competitor products surpass older offerings.",
            "Continuous product development sustains competitive advantage and replaces aging products.",
        ],
        misconception_tags=["assumes_mature_products_maintain_demand_indefinitely", "ignores_product_life_cycle_obsolescence"],
        svg_diagram=svg,
    )


def build_16_product_design_step1_idea_generation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In Step 1 of the product design process at {brand} ('Generating a new idea'), "
        "what are the primary internal and external sources of innovative product ideas?"
    )
    correct = "Customer feedback surveys, staff brainstorming, competitor market gap analysis, SWOT analysis, and analyzing emerging socio-economic trends."
    distractors = [
        "Copying patented competitor designs illegally and attempting to sell them under identical names.",
        "Waiting for government ministers to mandate specific consumer products through emergency decree.",
        "Ordering arbitrary random raw materials from overseas suppliers without checking market demand.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_product_lifecycle_bell_curve_svg(seed=seed, active_stage="Intro")
    return make_6pillar_question(
        title="Product Design Steps: Step 1 Idea Generation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Step 1 focuses on generating creative, problem-solving concepts. Ideas arise from market research, listening to customer complaints, "
            "employee suggestion schemes, competitor gap identification, and creative thinking techniques (SCAMPER, brainstorming)."
        ),
        subskill_id="16_product_design_step1_idea_generation",
        hints=[
            "Where do great new business product ideas come from?",
            "Listening to customer needs, market research, SWOT analysis, and creative problem solving.",
            "Avoid illegal copying or passive waiting for state decrees.",
        ],
        misconception_tags=["relies_on_unlawful_patent_copying", "believes_ideas_cannot_be_systematically_generated"],
        svg_diagram=svg,
    )


def build_17_product_design_step2_screening_eval(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"Why must the design team at {brand} execute Step 2: 'Screen and evaluate the idea' before investing capital in new concepts?"
    )
    correct = "To critically evaluate ideas against market demand, technical feasibility, and profit potential, discarding unworkable or unprofitable concepts early."
    distractors = [
        "To immediately print 50,000 product labels before verifying whether the item can be manufactured.",
        "To legally register the idea with CIPC before confirming whether consumers want to purchase it.",
        "To fire any employee whose creative concept was not approved on the very first round.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_product_lifecycle_bell_curve_svg(seed=seed, active_stage="Intro")
    return make_6pillar_question(
        title="Product Design Steps: Step 2 Idea Screening & Evaluation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Not every creative idea is commercially viable. Screening evaluates ideas against strategic goals, production capabilities, "
            "regulatory compliance, and profitability margins, weeding out high-risk or unviable concepts before major capital is committed."
        ),
        subskill_id="17_product_design_step2_screening_eval",
        hints=[
            "Why screen new ideas before spending money to manufacture prototypes?",
            "It filters out unworkable, unprofitable, or unrealistic ideas early.",
            "Screening saves money by concentrating resources on high-potential concepts.",
        ],
        misconception_tags=["assumes_all_generated_ideas_must_be_manufactured", "neglects_profitability_screening_criteria"],
        svg_diagram=svg,
    )


def build_18_product_design_step3_concept_testing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In Step 3: 'Testing and developing the concept' for {brand}, what key factors are evaluated by the marketing and engineering teams?"
    )
    correct = "Assessing whether the product delivers real customer benefits, can be produced cost-effectively, and will generate profit within a reasonable period."
    distractors = [
        "Calculating the personal home mortgage payments of junior assembly line operators.",
        "Demanding that municipal safety officers approve the concept without viewing technical drawings.",
        "Ensuring that the product cannot be used by any consumer living in the Southern Hemisphere.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_product_lifecycle_bell_curve_svg(seed=seed, active_stage="Intro")
    return make_6pillar_question(
        title="Product Design Steps: Step 3 Concept Development & Testing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Concept testing presents a detailed description or model of the proposed product to target consumers. "
            "It measures customer reactions, verifies perceived benefits, and evaluates production cost estimates to confirm economic viability."
        ),
        subskill_id="18_product_design_step3_concept_testing",
        hints=[
            "What happens during concept testing?",
            "You test how potential buyers respond to the product concept and benefits.",
            "You analyze if it can be produced cost-effectively and profitably.",
        ],
        misconception_tags=["confuses_concept_testing_with_personal_finances", "ignores_consumer_benefit_verification"],
        svg_diagram=svg,
    )


def build_19_product_design_step4_business_analysis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"During Step 4: 'Business analysis' of the new product development process at {brand}, "
        "which financial and quantitative metrics must management determine?"
    )
    correct = "Projected sales volumes, production costs, break-even point, target profit margins, and recommended retail selling prices."
    distractors = [
        "The historical gold price fluctuations during the nineteenth century in the Witwatersrand basin.",
        "The total number of private motor vehicles parked in the shopping mall parking lot on public holidays.",
        "The personal clothing brand preferences of external municipal safety inspectors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="price")
    return make_6pillar_question(
        title="Product Design Steps: Step 4 Business Analysis",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Business analysis is the quantitative stress-test of the product. Planners project market demand, calculate the break-even threshold "
            "(units needed to cover fixed and variable costs), determine target selling prices, and model forecast profitability."
        ),
        subskill_id="19_product_design_step4_business_analysis",
        hints=[
            "What quantitative numbers are calculated in a business analysis?",
            "Projected sales, production costs, break-even point, and profit margins.",
            "This step confirms whether the venture makes financial sense before production tooling.",
        ],
        misconception_tags=["confuses_business_analysis_with_historical_trivia", "ignores_break_even_calculations_in_design"],
        svg_diagram=svg,
    )


def build_20_product_design_step5_market_testing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In Step 5: 'Market testing', {brand} releases a small trial batch of the product to select retail stores in one region. "
        "What is the operational purpose of conducting market testing prior to a full national rollout?"
    )
    correct = "To test customer responses, evaluate marketing messages in real retail conditions, and identify needed product refinements before full commercial launch."
    distractors = [
        "To allow competitors to purchase the entire trial batch and reverse-engineer the product without paying royalties.",
        "To legally evade paying Value Added Tax (VAT) on commercial sales revenue.",
        "To prove that advertising and packaging have zero impact on consumer purchasing decisions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_distribution_channels_flow_svg(seed=seed, highlight="single_tier")
    return make_6pillar_question(
        title="Product Design Steps: Step 5 Market Testing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Market testing introduces a physical prototype or pilot batch to a limited geographic sample market. "
            "Feedback on taste, usability, packaging, and price acceptance allows fine-tuning before committing massive funds to national commercialisation."
        ),
        subskill_id="20_product_design_step5_market_testing",
        hints=[
            "Why launch in a small test area before spending millions on a nationwide campaign?",
            "It tests consumer reaction and retail performance in realistic conditions.",
            "Necessary adjustments to product or packaging can be made before full rollout.",
        ],
        misconception_tags=["believes_market_testing_is_intended_for_competitor_espionage", "assumes_testing_confers_tax_evasion"],
        svg_diagram=svg,
    )


def build_21_product_design_step6_technical_implementation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"Step 6 of the design process is 'Technical implementation'. "
        f"What operational activities occur in this engineering phase at {brand}?"
    )
    correct = "Converting concepts into detailed CAD drawings, establishing assembly line workflows, programming machinery, and setting quality control standards."
    distractors = [
        "Sending unsolicited direct marketing emails to overseas investors requesting immediate cash donations.",
        "Shredding all engineering safety manuals and operating factory machines without circuit breakers.",
        "Terminating all supply contracts with local logistics freight transport companies.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Product Design Steps: Step 6 Technical Implementation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Technical implementation transitions the design from concept to manufacturing reality. Engineers generate precision CAD drawings, "
            "set up factory tooling, schedule production routing, and embed rigorous quality control checkpoints."
        ),
        subskill_id="21_product_design_step6_technical_implementation",
        hints=[
            "What happens when engineers prepare the factory to actually manufacture a product?",
            "CAD drawings, assembly line setup, tooling, and quality control systems are put in place.",
            "It turns drawings and prototypes into an industrial production process.",
        ],
        misconception_tags=["confuses_technical_implementation_with_spam_emailing", "ignores_engineering_and_tooling_prerequisites"],
        svg_diagram=svg,
    )


def build_22_product_design_step7_commercialisation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"At Step 7: 'Commercialisation', {brand} executes the full commercial rollout of its new product line. "
        "Which operational tasks and marketing requirements define the commercialisation phase?"
    )
    correct = "Commencing mass manufacturing, executing packaging and distribution to retail shelves, and launching major promotional campaigns."
    distractors = [
        "Immediately recalling all products from retail shelves and closing the manufacturing plant.",
        "Refusing to distribute goods to stores while demanding that customers build their own factory equipment.",
        "Transferring company ownership to municipal waste disposal contractors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_product_lifecycle_bell_curve_svg(seed=seed, active_stage="Intro")
    return make_6pillar_question(
        title="Product Design Steps: Step 7 Commercialisation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Commercialisation is the official market launch. It requires heavy capital expenditure to fund mass production, "
            "package units, dispatch inventory to retail distribution channels, and execute coordinated advertising to drive consumer awareness."
        ),
        subskill_id="22_product_design_step7_commercialisation",
        hints=[
            "What is commercialisation? Bringing the product to market at full scale.",
            "Full-scale production, packaging, shipping to retailers, and major marketing campaigns.",
            "This stage requires significant capital investment to launch successfully.",
        ],
        misconception_tags=["confuses_commercialisation_with_product_recall", "underestimates_capital_needed_for_launch"],
        svg_diagram=svg,
    )


def build_23_product_design_step8_review_adjustment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"Following the first 6 months of market launch, {brand} conducts Step 8: 'Product review and price adjustment'. "
        "Why is continuous post-launch review and price adjustment essential?"
    )
    correct = "To audit actual sales against financial forecasts, identify production bottlenecks, refine features, and adjust prices to maximize profitability."
    distractors = [
        "To permanently freeze all product designs so that no improvements can ever be made for the next 100 years.",
        "To increase prices by 500% overnight to punish early-adopter customers who bought initial units.",
        "To legally prohibit retail consumers from reviewing or discussing the product on social media.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_product_lifecycle_bell_curve_svg(seed=seed, active_stage="Growth")
    return make_6pillar_question(
        title="Product Design Steps: Step 8 Review & Price Adjustment",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Post-launch review closes the product development loop. Evaluating actual sales volumes against forecasts highlights areas "
            "where product quality, packaging, or pricing must be recalibrated to sustain growth and optimize profitability."
        ),
        subskill_id="23_product_design_step8_review_adjustment",
        hints=[
            "What should a company do after launching a new product?",
            "Review performance against targets, gather market feedback, and adjust prices/features.",
            "Post-launch evaluation ensures long-term commercial sustainability.",
        ],
        misconception_tags=["assumes_products_never_need_post_launch_adjustments", "believes_customer_reviews_can_be_legally_banned"],
        svg_diagram=svg,
    )


def build_24_packaging_purpose_and_protection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In designing product packaging for {brand}, the logistics director emphasizes physical protection and preservation. "
        "Which functions demonstrate the protective purpose of product packaging?"
    )
    correct = "Preventing breakage, safeguarding against bacterial contamination and moisture, preventing product tampering, and extending shelf life."
    distractors = [
        "Permanently increasing the physical weight of transport containers to trigger municipal highway overload fines.",
        "Concealing defective manufacturing parts from municipal consumer protection inspectors.",
        "Allowing chemical leaks into public stormwater drains to clean factory floors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Product Packaging: Protection & Preservation Purpose",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The primary operational purpose of packaging is physical containment and protection. It shields goods from transit breakage, "
            "seals against moisture and bacterial spoiling, prevents theft and tampering, and maintains freshness for consumers."
        ),
        subskill_id="24_packaging_purpose_and_protection",
        hints=[
            "Why are eggs packaged in moulded cartons or medicines in tamper-evident sealed bottles?",
            "Packaging protects against breakage, moisture, bacteria, and tampering.",
            "It preserves product integrity from factory to home.",
        ],
        misconception_tags=["views_packaging_only_as_decorative_artwork", "assumes_packaging_is_used_to_hide_defects"],
        svg_diagram=svg,
    )


def build_25_packaging_purpose_marketing_and_sabs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"Beyond physical protection, packaging at {brand} serves as a powerful marketing communication tool and compliance medium. "
        "Which aspects illustrate the promotional and statutory role of packaging under South African regulations?"
    )
    correct = "Attracting consumer attention on retail shelves, displaying brand trademarks, and presenting mandatory SABS ingredient and allergen disclosures."
    distractors = [
        "Concealing product ingredients from allergic consumers to prevent shoppers from asking questions.",
        "Displaying misleading medical claims that have not been tested or approved by regulatory health authorities.",
        "Guaranteeing that retail stores are legally prohibited from displaying competing brands on adjacent shelves.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Product Packaging: Marketing & SABS Statutory Compliance",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Packaging is a 'silent salesperson'. Attractive design, distinctive colours, and clear brand trademarks differentiate products on supermarket shelves. "
            "Furthermore, South African law (SABS / Consumer Protection Act) mandates accurate listing of ingredients, nutritional data, and manufacturer details."
        ),
        subskill_id="25_packaging_purpose_marketing_and_sabs",
        hints=[
            "How does packaging sell the product on a crowded supermarket shelf?",
            "It attracts visual attention and builds brand recognition.",
            "South African standards require listing ingredients, weight, and manufacturer contact details.",
        ],
        misconception_tags=["assumes_ingredient_disclosure_is_optional", "confuses_packaging_with_monopolistic_shelf_rights"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Registry Mapping 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_marketing_definition_and_core_role": build_01_marketing_definition_and_core_role,
    "02_marketing_function_responsibilities": build_02_marketing_function_responsibilities,
    "03_marketing_activities_standardisation_grading": build_03_marketing_activities_standardisation_grading,
    "04_marketing_activities_storage_warehousing": build_04_marketing_activities_storage_warehousing,
    "05_marketing_activities_transport_logistics": build_05_marketing_activities_transport_logistics,
    "06_marketing_activities_financing_mechanisms": build_06_marketing_activities_financing_mechanisms,
    "07_marketing_activities_risk_bearing_insurance": build_07_marketing_activities_risk_bearing_insurance,
    "08_marketing_activities_buying_and_selling": build_08_marketing_activities_buying_and_selling,
    "09_product_policy_meaning_and_scope": build_09_product_policy_meaning_and_scope,
    "10_product_categories_industrial_goods": build_10_product_categories_industrial_goods,
    "11_product_categories_convenience_goods": build_11_product_categories_convenience_goods,
    "12_product_categories_shopping_goods": build_12_product_categories_shopping_goods,
    "13_product_categories_speciality_goods": build_13_product_categories_speciality_goods,
    "14_product_categories_services_and_unsought": build_14_product_categories_services_and_unsought,
    "15_product_development_importance": build_15_product_development_importance,
    "16_product_design_step1_idea_generation": build_16_product_design_step1_idea_generation,
    "17_product_design_step2_screening_eval": build_17_product_design_step2_screening_eval,
    "18_product_design_step3_concept_testing": build_18_product_design_step3_concept_testing,
    "19_product_design_step4_business_analysis": build_19_product_design_step4_business_analysis,
    "20_product_design_step5_market_testing": build_20_product_design_step5_market_testing,
    "21_product_design_step6_technical_implementation": build_21_product_design_step6_technical_implementation,
    "22_product_design_step7_commercialisation": build_22_product_design_step7_commercialisation,
    "23_product_design_step8_review_adjustment": build_23_product_design_step8_review_adjustment,
    "24_packaging_purpose_and_protection": build_24_packaging_purpose_and_protection,
    "25_packaging_purpose_marketing_and_sabs": build_25_packaging_purpose_marketing_and_sabs,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

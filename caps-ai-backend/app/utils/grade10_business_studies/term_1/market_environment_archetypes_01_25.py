"""Grade 10 Business Studies Term 1 Topic 2: The Market Environment.
Subskills 01–25: Core Definitions, Customers, Suppliers, Intermediaries, Competitors, Porter's Five Forces, and Civil Society.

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

from app.utils.grade10_business_studies.term_1.market_environment_common import (
    make_market_env_question,
    num_fmt,
    rand_fmt,
)

COMPANIES = [
    "Khumalo Fresh Produce CC",
    "Mokoena CleanTech (Pty) Ltd",
    "Van der Merwe Logistics Ltd",
    "Naidoo & Chetty Distributors",
    "Baloyi Cold-Chain Freight (Pty) Ltd",
    "Hendricks Marine Fabrication CC",
    "Sipho's Gardening Services",
    "Sithole Clothing Manufacturers",
    "Venter Industrial Engineering",
    "Dlamini Solar Energy Systems",
]


# ---------------------------------------------------------------------------
# Subskills 01–10: Definitions, Degree of Control, Customers, Suppliers, Intermediaries
# ---------------------------------------------------------------------------

def build_01_market_environment_definition_and_immediate_external_operating_sphere(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="01_market_environment_definition_and_immediate_external_operating_sphere",
        title="Market Environment Definition and Operating Sphere",
        prompt=(
            f"{co} is examining the forces operating just beyond its factory gates. "
            "How does CAPS define the MARKET ENVIRONMENT of a business?"
        ),
        correct="The immediate external environment consisting of customers, suppliers, intermediaries, and competitors that directly impacts the operating ability of the business.",
        distractors=[
            "The internal departmental framework consisting exclusively of employees and factory machinery.",
            "The broad macroeconomic landscape consisting of national tax rates, inflation, and statutory legislation.",
            "The international diplomatic community governing cross-border customs peace treaties.",
        ],
        solution_steps=[
            "Recall the three business environments: micro (internal), market (immediate external), and macro (broad external).",
            "Define the market environment: the immediate external components directly affecting operations.",
            "Identify its core components: consumers/customers, suppliers, intermediaries, competitors, and civil society.",
        ],
        hints=[
            "Focus on the immediate external environment surrounding the business.",
            "Customers, suppliers, and competitors operate in this sphere.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Suburban retail customers", "Local packaging suppliers", "Regional distribution agents", "Direct town retail rivals"),
        misconception_tags=["market_environment_definition"],
    )


def build_02_market_environment_degree_of_influence_vs_full_control(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="02_market_environment_degree_of_influence_vs_full_control",
        title="Degree of Control Over the Market Environment",
        prompt=(
            f"The marketing executive at {co} wants to dictate the exact retail prices charged by competitors and force customers to buy company products. "
            "Why is this impossible, and what extent of CONTROL does a business have over its market environment?"
        ),
        correct="A business has limited control; it cannot dictate market behavior, but can influence components through advertising, pricing, and contracts.",
        distractors=[
            "A business has complete, 100% full control over all external suppliers, consumers, and rival competitors.",
            "A business has zero influence whatsoever and must passively accept bankruptcy whenever competitors open.",
            "A business possesses statutory police powers to arrest consumers who purchase goods from competitors.",
        ],
        solution_steps=[
            "Distinguish between control degrees: Micro = full control; Market = limited control (influence); Macro = zero control.",
            "Explain influence: A business cannot force customers to buy, but can influence them via marketing, quality, and loyalty programs.",
            "Conclude that the market environment is characterized by limited control and the power of influence.",
        ],
        hints=[
            "Can a business force customers to buy or order competitors to close down?",
            "No, a business cannot control the market environment directly.",
            "The business has limited control and must rely on influence.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Free-market consumers", "Independent material suppliers", "Third-party supermarket retailers", "Active commercial competitors"),
        misconception_tags=["market_environment_degree_of_control"],
    )


def build_03_consumers_definition_market_demand_and_changing_preferences(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="03_consumers_definition_market_demand_and_changing_preferences",
        title="Consumers: Market Demand and Changing Customer Preferences",
        prompt=(
            f"{co} noticed that customers are shifting away from traditional sugar-heavy snacks toward organic, gluten-free alternatives. "
            "What fundamental market environment reality does this shift illustrate regarding CONSUMERS?"
        ),
        correct="Consumers' tastes and preferences change over time, requiring businesses to adapt their products to satisfy evolving market demands.",
        distractors=[
            "Consumers are legally mandated to purchase the exact same product formulations for fifty consecutive years.",
            "Consumers form part of the internal micro environment and report directly to the factory foreman.",
            "Changing customer tastes have zero impact on business sales revenue or profitability.",
        ],
        solution_steps=[
            "Identify the consumer role: Consumers are the end-users who possess purchasing power.",
            "Recognize consumer dynamics: Buyer preferences, dietary trends, and lifestyle habits constantly change.",
            "Conclude that businesses must continuously monitor customer demand to remain competitive.",
        ],
        hints=[
            "Do consumer buying habits stay frozen forever?",
            "Customer preferences and tastes change as trends and lifestyles evolve.",
            "Businesses must adapt their products to match changing consumer tastes.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Health-conscious urban consumers", "Organic certified farm suppliers", "Health food store retailers", "Imported organic snack brands"),
        misconception_tags=["consumer_preferences_market_demand"],
    )


def build_04_customer_loyalty_and_conducting_market_research(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="04_customer_loyalty_and_conducting_market_research",
        title="Customer Retention and Conducting Market Research",
        prompt=(
            f"If customers are dissatisfied with the quality or service provided by {co}, what is their immediate market response, and how can the business prevent this?"
        ),
        correct="Dissatisfied customers will switch to competitors; the business must conduct market research and maintain high standards to retain customer loyalty.",
        distractors=[
            "Customers will be forced by law to continue buying from the company under threat of court fines.",
            "Customers will immediately apply for employment in the company's human resources department.",
            "Dissatisfied customers have no alternatives because South African law prohibits market competition.",
        ],
        solution_steps=[
            "Analyze market behavior: In a competitive market, buyers possess freedom of choice.",
            "Identify the consequence of dissatisfaction: Customers defect to rivals selling similar or better products.",
            "State the business solution: Undertake regular market research to understand customer grievances and preserve loyalty.",
        ],
        hints=[
            "What do shoppers do when a shop treats them badly or sells poor goods?",
            "They take their money to a competitor.",
            "Market research and quality retention keep customers loyal.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Discerning retail shoppers", "Accredited packaging vendors", "Direct shopfronts & web stores", "Rival consumer retail chains"),
        misconception_tags=["customer_loyalty_market_research"],
    )


def build_05_suppliers_role_inputs_raw_materials_and_procurement_contracts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="05_suppliers_role_inputs_raw_materials_and_procurement_contracts",
        title="Role of Suppliers and Sourcing Raw Materials",
        prompt=(
            f"{co} sources raw steel, industrial paint, and specialized bolts from accredited commercial vendors. "
            "How does CAPS define the role of SUPPLIERS in the market environment?"
        ),
        correct="Individuals or businesses that provide the enterprise with raw materials, inventory, equipment, or services needed to produce goods.",
        distractors=[
            "Government inspectors who audit company financial books to calculate corporate tax assessments.",
            "Retail supermarket shoppers who purchase single units of finished goods for family consumption.",
            "Shop floor trade union shop stewards who represent factory artisans during disciplinary appeals.",
        ],
        solution_steps=[
            "Identify the definition of suppliers: External entities providing operational inputs.",
            "Highlight the inputs provided: Raw materials, stock, components, and tools essential for production.",
            "Distinguish suppliers (input providers) from consumers (output buyers) and regulators (rule makers).",
        ],
        hints=[
            "Suppliers provide the raw materials and inputs needed to make products.",
            "Without suppliers, a business has no raw materials to produce goods.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Raw Steel Mills Ltd", "Regional Industrial Wholesalers", "Engineering End-Users"),
        misconception_tags=["suppliers_definition_role"],
    )


def build_06_supplier_reliability_impact_on_pricing_quality_and_delivery_time(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="06_supplier_reliability_impact_on_pricing_quality_and_delivery_time",
        title="Impact of Supplier Reliability on Business Operations",
        prompt=(
            f"A key supplier to {co} delivered defective packaging three weeks late at an inflated price. "
            "What impact does supplier unreliability have on a manufacturing business?"
        ),
        correct="It disrupts production schedules, inflates operational costs, damages customer trust, and prevents the business from reaching its objectives.",
        distractors=[
            "It automatically increases company profits because late deliveries are rewarded by the receiver of revenue.",
            "It transforms the business into a non-profit community-based organisation (CBO).",
            "It forces all competitors in the region to close down immediately.",
        ],
        solution_steps=[
            "Examine the consequences of late, poor-quality, and expensive supplies.",
            "Production halts due to lack of packaging; finished goods cannot be shipped to customers on time.",
            "Customer trust is damaged, orders are lost, and overall profitability plummets.",
        ],
        hints=[
            "What happens to a factory when parts arrive weeks late and defective?",
            "Production halts, costs escalate, and customer satisfaction drops.",
            "Reliable suppliers are critical to achieving business goals.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Unreliable Carton Suppliers", "Metro Distributors", "Retail Consumers"),
        misconception_tags=["supplier_reliability_consequences"],
    )


def build_07_intermediaries_definition_and_bridging_producer_consumer_gap(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="07_intermediaries_definition_and_bridging_producer_consumer_gap",
        title="Definition of Intermediaries and Bridging the Market Gap",
        prompt=(
            f"Because {co} is situated in an industrial zone far from residential suburbs, it relies on wholesalers and retail stores to distribute its merchandise. "
            "How does CAPS define INTERMEDIARIES in the market environment?"
        ),
        correct="Agents, businesses, or middlemen that distribute, transport, and sell goods, bridging the gap between producers and consumers.",
        distractors=[
            "Factory workers who weld steel beams on the internal production line.",
            "Government officials who issue municipal trade permits and liquor licences.",
            "Commercial banks that provide long-term mortgage bonds to property developers.",
        ],
        solution_steps=[
            "Define intermediaries: Entities operating between the producer and the final consumer.",
            "Identify their primary function: Distributing goods, breaking bulk, and making products accessible to buyers.",
            "They bridge the geographic, temporal, and logistical gap between manufacturers and end-users.",
        ],
        hints=[
            "Intermediaries stand between the manufacturer and the shopper.",
            "They include wholesalers, retailers, agents, and transport carriers.",
            "Their role is to bridge the gap between producer and consumer.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Primary Material Producers", "National Retail Supermarkets", "Household Consumers"),
        misconception_tags=["intermediaries_definition_function"],
    )


def build_08_types_of_intermediaries_wholesalers_and_bulk_distribution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="08_types_of_intermediaries_wholesalers_and_bulk_distribution",
        title="Types of Intermediaries: Wholesalers and Bulk Breaking",
        prompt=(
            f"Metro Cash & Carry purchases thousands of cases of merchandise directly from {co}'s factory and resells them in smaller quantities to spaza shops and small retailers. "
            "What type of intermediary is Metro Cash & Carry, and what is its primary function?"
        ),
        correct="A wholesaler, which buys goods in bulk from producers and breaks bulk by selling smaller quantities to retailers.",
        distractors=[
            "A retail end-consumer, who consumes all purchased cases inside personal family homes.",
            "A government regulator, who inspects workplace health and safety compliance.",
            "A commercial supplier, who sells unrefined iron ore to manufacturing foundries.",
        ],
        solution_steps=[
            "Identify the business model: Buying in bulk from manufacturers and selling in smaller lots to retailers.",
            "Recognize this role: Wholesalers break bulk and provide regional warehousing.",
            "Distinguish wholesalers (sell to retailers/traders) from retailers (sell to end-users).",
        ],
        hints=[
            "Buying in huge bulk and selling smaller batches to shopkeepers is the role of a wholesaler.",
            "Wholesalers break bulk so small retailers don't have to buy whole factory shipping containers.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Bulk Agro Processors", "Metro Wholesale Depots", "Local Spaza Retailers"),
        misconception_tags=["wholesalers_bulk_breaking"],
    )


def build_09_types_of_intermediaries_retailers_and_direct_consumer_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="09_types_of_intermediaries_retailers_and_direct_consumer_sales",
        title="Types of Intermediaries: Retailers and Direct Consumer Access",
        prompt=(
            f"Stores like Pick 'n Pay, Spar, Woolworths, and Builders Warehouse stock goods purchased from wholesalers or producers and sell single units to members of the public. "
            "What category of intermediaries do these stores represent?"
        ),
        correct="Retailers, who purchase goods from producers or wholesalers and sell individual units directly to final consumers.",
        distractors=[
            "Primary mining houses, who extract mineral deposits from underground shafts.",
            "Statutory industrial regulators, who enforce aviation and railway safety rules.",
            "Trade union federations, who conduct wage bargaining negotiations for factory workers.",
        ],
        solution_steps=[
            "Review the examples: Pick 'n Pay, Spar, Woolworths, Builders Warehouse.",
            "Identify their position in the supply chain: Selling directly to individual end-consumers.",
            "Classify them as retailers within the intermediary component of the market environment.",
        ],
        hints=[
            "Where do ordinary shoppers go to buy groceries and hardware?",
            "Retailers sell individual goods directly to final consumers.",
            "Supermarkets like Spar and Pick 'n Pay are classic retailers.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Commercial Farm Cooperatives", "Spar & Pick 'n Pay Supermarkets", "Suburban Family Shoppers"),
        misconception_tags=["retailers_intermediary_classification"],
    )


def build_10_types_of_intermediaries_agents_and_brokers_earning_commission(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="10_types_of_intermediaries_agents_and_brokers_earning_commission",
        title="Types of Intermediaries: Commercial Agents and Brokers",
        prompt=(
            f"{co} hired an export agent who connects foreign buyers with the company and negotiates sales contracts in return for a 5% fee on each completed deal. "
            "How do commercial AGENTS and BROKERS function as intermediaries?"
        ),
        correct="They facilitate transactions by bringing buyers and sellers together without taking permanent ownership of the goods, earning a commission fee.",
        distractors=[
            "They purchase 100% of the factory's inventory and store it indefinitely in government vaults.",
            "They operate as trade union representatives during employee unfair dismissal disputes.",
            "They establish municipal zoning laws governing factory building heights and chimney smoke.",
        ],
        solution_steps=[
            "Examine the agent's role: Connecting buyers and sellers for a percentage fee (commission).",
            "Recall the definition of agents and brokers: Intermediaries who facilitate sales without owning the underlying inventory.",
            "They earn commission by negotiating deals between producers and buyers.",
        ],
        hints=[
            "Do agents buy the stock for themselves or do they earn commission by connecting buyers and sellers?",
            "Agents and brokers facilitate transactions on behalf of others in exchange for a fee.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Domestic Manufacturers", "Commission Sales Brokers", "Institutional Buyers"),
        misconception_tags=["agents_brokers_commission_function"],
    )


# ---------------------------------------------------------------------------
# Subskills 11–20: Logistics, Competitors, Porter's Five Forces, Civil Society Intro
# ---------------------------------------------------------------------------

def build_11_transport_and_logistics_intermediaries_supply_chain_movement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="11_transport_and_logistics_intermediaries_supply_chain_movement",
        title="Transport and Logistics Intermediaries in the Supply Chain",
        prompt=(
            f"{co} contracts third-party freight trucking companies to transport delicate perishable stock from rural packhouses to city distribution depots. "
            "Why are transport and logistics services classified as INTERMEDIARIES in the market environment?"
        ),
        correct="They physically bridge the geographical distance between producers and markets, ensuring goods reach customers safely and on schedule.",
        distractors=[
            "They formulate the internal mission statement and dress code for factory office clerks.",
            "They issue mandatory South African currency banknotes on behalf of the central reserve bank.",
            "They act as legal magistrates presiding over regional civil magistrate court hearings.",
        ],
        solution_steps=[
            "Understand the logistical challenge: Moving goods across physical distances from producer to consumer.",
            "Recognize transport operators as service intermediaries: They provide the physical link connecting supply with demand.",
            "Confirm that freight and logistics bridge spatial and time gaps in the distribution channel.",
        ],
        hints=[
            "How do products travel from a distant farm or factory to city stores?",
            "Freight and courier operators bridge the physical distance.",
            "Transportation services are key logistical intermediaries.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Rural Agricultural Packhouses", "Cold-Chain Logistics Operators", "Metropolitan Supermarkets"),
        misconception_tags=["transport_logistics_intermediaries"],
    )


def build_12_competitors_definition_and_market_rivalry_dynamics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="12_competitors_definition_and_market_rivalry_dynamics",
        title="Definition of Competitors and Market Rivalry",
        prompt=(
            f"In the same shopping precinct where {co} operates, two other enterprises sell similar merchandise to the same target customers. "
            "How does CAPS define COMPETITORS, and how does healthy competition benefit consumers?"
        ),
        correct="Businesses that sell similar or identical goods/services; competition benefits consumers by keeping prices low and driving up product quality.",
        distractors=[
            "Internal staff members who compete for annual performance bonuses within the same office.",
            "Government taxation inspectors who compete to extract maximum revenue fines from small firms.",
            "Suppliers who refuse to sell raw materials unless paid exclusively in foreign gold bullion.",
        ],
        solution_steps=[
            "Define competitors: Businesses offering more or less the same goods and services to the same target market.",
            "Analyze consumer impact: When firms compete for buyers, they are forced to lower prices, improve quality, and enhance customer service.",
            "Conclude that competition curbs monopolistic exploitation and delivers better value to shoppers.",
        ],
        hints=[
            "Competitors sell similar goods to the same target audience.",
            "Why is competition good for ordinary shoppers?",
            "Rivalry forces businesses to lower prices and improve quality.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Budget-conscious local families", "Competitive flour & sugar millers", "Independent neighborhood grocers", "Aggressive local retail competitors"),
        misconception_tags=["competitors_definition_consumer_benefit"],
    )


def build_13_competitor_monitoring_pricing_strategies_and_product_differentiation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="13_competitor_monitoring_pricing_strategies_and_product_differentiation",
        title="Competitor Monitoring and Product Differentiation Strategies",
        prompt=(
            f"To defend its market share against aggressive price-cutting by rivals, {co} conducts regular competitor analysis and introduces unique, eco-friendly product features. "
            f"What strategic approach is {co} applying to manage competitive pressure?"
        ),
        correct="Product differentiation and competitor monitoring, providing distinctive value that persuades customers not to switch to rival brands.",
        distractors=[
            "Unlawful industrial sabotage, such as vandalizing competitors' store windows during night hours.",
            "Ignoring competitor activity completely and doubling selling prices without improving quality.",
            "Liquidating the enterprise and surrendering all business bank accounts to competitors.",
        ],
        solution_steps=[
            "Analyze the business action: Monitoring competitor moves and creating unique, eco-friendly features.",
            "Recognize product differentiation: Making products uniquely attractive so buyers perceive superior value.",
            "Differentiating offerings protects market share without getting trapped in a destructive price war.",
        ],
        hints=[
            "Making products stand out with unique features is called product differentiation.",
            "Monitoring rivals helps businesses stay ahead of market trends.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="porters",
        porters_vals=(co, "Moderate buyer loyalty", "Competitive bulk suppliers", "Alternative plastic packaging", "Emerging local artisan brands"),
        misconception_tags=["competitor_monitoring_differentiation"],
    )


def build_14_porters_five_forces_introduction_and_bargaining_power_of_buyers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="14_porters_five_forces_introduction_and_bargaining_power_of_buyers",
        title="Porter's Five Forces: Bargaining Power of Buyers",
        prompt=(
            f"Under Michael Porter's Five Forces model, when do BUYERS (consumers) hold HIGH bargaining power over a business like {co}?"
        ),
        correct="When there are many competing sellers offering identical products and buyers can switch between brands easily at zero cost.",
        distractors=[
            "When the business is a complete monopoly and no other supplier of the good exists on the continent.",
            "When government legislation makes it illegal for consumers to inspect prices before purchasing.",
            "When buyers have zero alternative products and must purchase from one single seller.",
        ],
        solution_steps=[
            "Recall Porter's Five Forces: Buyer power, Supplier power, Substitutes, New entrants, Competitive rivalry.",
            "Evaluate buyer power: Buyers have high leverage when they have many choices, low switching costs, and complete price transparency.",
            "In this scenario, buyers can dictate terms or switch easily to rivals if prices increase.",
        ],
        hints=[
            "When do shoppers have the upper hand over a shopkeeper?",
            "When there are dozens of shops selling the exact same item and switching is easy.",
            "High competition and low switching costs give buyers immense bargaining power.",
        ],
        seed=seed,
        diagram_type="porters",
        porters_vals=(co, "High (many alternative retail shops)", "Moderate (multiple certified vendors)", "Low (few direct substitute goods)", "Moderate (low capital startup barrier)"),
        misconception_tags=["porters_five_forces_buyer_power"],
    )


def build_15_porters_five_forces_bargaining_power_of_suppliers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="15_porters_five_forces_bargaining_power_of_suppliers",
        title="Porter's Five Forces: Bargaining Power of Suppliers",
        prompt=(
            f"{co} relies on a specialized chemical ingredient that is produced by only ONE licensed chemical supplier in South Africa. "
            "According to Porter's model, what degree of bargaining power does this supplier possess, and why?"
        ),
        correct="High bargaining power, because the supplier has a monopoly, faces no substitutes, and can dictate prices and delivery terms.",
        distractors=[
            "Zero bargaining power, because buyers can force the supplier to give the chemicals away for free.",
            "Low bargaining power, because all chemical suppliers are legally required to operate at a financial loss.",
            "Irrelevant power, because suppliers operate in the macro environment rather than the market environment.",
        ],
        solution_steps=[
            "Analyze supplier conditions: Only one licensed producer exists in the entire country.",
            "Apply Porter's principle: When inputs are scarce and switching to another supplier is impossible, supplier power is high.",
            "The supplier can unilaterally increase prices or reduce supply without fearing customer loss.",
        ],
        hints=[
            "What happens when only one single company sells the raw material you desperately need?",
            "That supplier holds all the leverage and power.",
            "Supplier bargaining power is high when there are no alternatives.",
        ],
        seed=seed,
        diagram_type="porters",
        porters_vals=(co, "Moderate consumer demand", "High (sole monopoly supplier)", "Low (no chemical substitutes)", "Low (strict licensing requirements)"),
        misconception_tags=["porters_five_forces_supplier_power"],
    )


def build_16_porters_five_forces_threat_of_substitute_products(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="16_porters_five_forces_threat_of_substitute_products",
        title="Porter's Five Forces: Threat of Substitute Products",
        prompt=(
            f"If {co} manufactures dairy cow milk, consumers can easily choose soy milk, oat milk, almond milk, or powdered creamer when cow milk prices rise. "
            "In Porter's Five Forces model, what does this alternative product threat represent?"
        ),
        correct=f"Threat of substitute products, which limits what {co} can charge because customers can switch to different goods fulfilling the same need.",
        distractors=[
            "Threat of internal trade union strikes on the dairy bottling line.",
            "Bargaining power of municipal electricity meter readers.",
            "Involuntary taxation increases imposed by the provincial treasury.",
        ],
        solution_steps=[
            "Distinguish direct competitors from substitutes: Direct competitors sell cow milk; substitutes are alternative products fulfilling the same purpose (e.g. oat milk, soy milk).",
            "Identify the threat: When prices rise, buyers switch across categories to substitutes.",
            "Confirm that substitutes impose a ceiling on the prices a business can charge.",
        ],
        hints=[
            "Plant-based milks serve the same function as cow milk.",
            "Different products that satisfy the same consumer need are substitutes.",
            "The threat of substitute products limits pricing power.",
        ],
        seed=seed,
        diagram_type="porters",
        porters_vals=(co, "High price sensitivity", "Established dairy farmers", "High (oat, soy, and almond milks)", "Low (capital intensive dairy farming)"),
        misconception_tags=["porters_five_forces_substitutes"],
    )


def build_17_porters_five_forces_threat_of_new_entrants(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="17_porters_five_forces_threat_of_new_entrants",
        title="Porter's Five Forces: Threat of New Entrants",
        prompt=(
            f"Starting a home-based car wash or mobile lawn mowing service requires minimal startup capital and zero specialized equipment. "
            "According to Porter's Five Forces model, how does this affect the THREAT OF NEW ENTRANTS in that industry?"
        ),
        correct="The threat of new entrants is very high because barriers to entry are low, allowing new competitors to enter the market easily.",
        distractors=[
            "The threat of new entrants is zero because new businesses are prohibited from registering on Mondays.",
            "The threat of new entrants is low because car washing requires nuclear engineering patents.",
            "The threat of new entrants only exists in foreign international export markets.",
        ],
        solution_steps=[
            "Analyze barriers to entry: Low initial capital requirements and no complex legal or technological hurdles.",
            "Evaluate threat level: When it is easy to start a business, many new competitors enter the market.",
            "Conclude that low barriers to entry result in a high threat of new entrants, intensifying competition.",
        ],
        hints=[
            "If anyone can easily start a rival business with very little money, is entry easy or hard?",
            "Low barriers to entry mean anyone can start up.",
            "This makes the threat of new entrants very high.",
        ],
        seed=seed,
        diagram_type="porters",
        porters_vals=(co, "High customer mobility", "Standard equipment vendors", "Low substitute pressure", "Very High (minimal startup capital needed)"),
        misconception_tags=["porters_five_forces_new_entrants"],
    )


def build_18_porters_five_forces_competitive_rivalry_among_existing_firms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="18_porters_five_forces_competitive_rivalry_among_existing_firms",
        title="Porter's Five Forces: Competitive Rivalry Among Existing Firms",
        prompt=(
            f"In the South African telecommunications sector, major networks like Vodacom, MTN, Telkom, and Cell C engage in intense price wars, advertising blitzes, and loyalty promotions. "
            "Which of Porter's Five Forces is illustrated by this continuous battle between existing industry players?"
        ),
        correct="Competitive rivalry among existing firms, which represents the intensity of competition and promotional battles between current players.",
        distractors=[
            "Bargaining power of factory equipment suppliers exclusively.",
            "Threat of community-based sports clubs taking over communication satellites.",
            "Internal micro-environment organogram reporting conflicts.",
        ],
        solution_steps=[
            "Analyze the scenario: Established companies (Vodacom, MTN, Telkom) fighting for subscribers.",
            "Match to Porter's model: Rivalry among existing competitors sits at the center of the Five Forces framework.",
            "Intense rivalry manifests through advertising campaigns, price discounting, and product innovation.",
        ],
        hints=[
            "Existing giants fighting each other for market share represents industry rivalry.",
            "Rivalry among existing firms is the central force in Porter's model.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="porters",
        porters_vals=(co, "High subscriber choice", "Global network infrastructure vendors", "Emerging fibre broadband options", "Low (expensive spectrum licenses)"),
        misconception_tags=["porters_five_forces_rivalry"],
    )


def build_19_civil_society_role_in_the_market_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="19_civil_society_role_in_the_market_environment",
        title="Role of Civil Society Organisations in the Market Environment",
        prompt=(
            f"Beyond commercial businesses, the market environment includes civil society organisations like CBOs, NGOs, and consumer advocacy groups. "
            "Why are these civil society organisations considered part of the MARKET ENVIRONMENT?"
        ),
        correct="They mobilize resources to meet community needs, influence consumer buying behavior, and safeguard social welfare without aiming for commercial profit.",
        distractors=[
            "They operate as secret commercial holding companies designed to evade corporate company tax.",
            "They are internal departments of the business reporting to the chief financial officer.",
            "They exist solely to manufacture heavy industrial diesel engines for international export.",
        ],
        solution_steps=[
            "Understand civil society in CAPS: Non-profit community entities operating in the immediate external market.",
            "Identify their impact: They supply essential services, influence public opinion, and advocate for ethical business practices.",
            "Recognize that businesses must interact with and respect civil society stakeholders in their operating environment.",
        ],
        hints=[
            "Civil society includes non-profit organizations working for community welfare.",
            "They influence consumer awareness, social development, and business reputation.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Ethical community consumers", "Fair-trade certified suppliers", "Social welfare food distributors", "Commercial food retail outlets"),
        misconception_tags=["civil_society_market_role"],
    )


def build_20_community_based_organisations_cbos_local_socio_economic_upliftment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="20_community_based_organisations_cbos_local_socio_economic_upliftment",
        title="Community-Based Organisations (CBOs): Local Socio-Economic Upliftment",
        prompt=(
            f"A local community initiative near {co} provides youth skills training, soup kitchens, and neighborhood anti-crime patrols to promote local self-sufficiency. "
            "Which category of civil society organisation does this represent, and what is its core focus?"
        ),
        correct="Community-Based Organisations (CBOs), established by local residents to provide social upliftment, combat crime/unemployment, and build self-sufficiency.",
        distractors=[
            "Commercial banks, established to provide vehicle asset financing loans at variable interest rates.",
            "Government statutory regulators, established to fine businesses for safety transgressions.",
            "Private corporate monopolies, established to eliminate all consumer choice.",
        ],
        solution_steps=[
            "Review the definition of CBOs: Local grassroots groups formed by community members.",
            "Identify their focal areas: Local social upliftment, tackling unemployment, crime, illiteracy, and HIV/AIDS.",
            "Confirm that local self-sufficiency initiatives are categorized as CBOs.",
        ],
        hints=[
            "Local organizations tackling neighborhood crime, poverty, and skills are CBOs.",
            "CBO stands for Community-Based Organisation.",
            "Their goal is community upliftment and self-sufficiency.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Local neighborhood residents", "Community seed & tool donors", "Grassroots feeding schemes", "Commercial retail food sellers"),
        misconception_tags=["cbos_definition_purpose"],
    )


# ---------------------------------------------------------------------------
# Subskills 21–25: NGOs, Regulators, Trade Unions
# ---------------------------------------------------------------------------

def build_21_non_governmental_organisations_ngos_community_welfare_and_services(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="21_non_governmental_organisations_ngos_community_welfare_and_services",
        title="Non-Governmental Organisations (NGOs): Welfare and Essential Services",
        prompt=(
            f"Organisations such as Gift of the Givers, the Red Cross, and SPCA operate separately from government to address humanitarian crises and social welfare. "
            "How does CAPS classify these bodies, and why do they form part of the market environment?"
        ),
        correct="Non-Governmental Organisations (NGOs), which operate independently of government to provide vital social services, disaster relief, and welfare.",
        distractors=[
            "Wholesale intermediaries, who sell industrial machinery to mining houses for profit.",
            "Private equity cartels, who manipulate international stock exchange indices.",
            "Internal company departments, who manage the factory shift roster.",
        ],
        solution_steps=[
            "Identify the characteristics: Non-profit, independent from state control, dedicated to social welfare and disaster relief.",
            "Classify under CAPS: Non-Governmental Organisations (NGOs).",
            "They operate in the market environment by mobilizing resources and supplying critical community support.",
        ],
        hints=[
            "Gift of the Givers and the Red Cross are world-renowned examples of NGOs.",
            "NGO stands for Non-Governmental Organisation.",
            "They are non-profit humanitarian entities operating independently of government.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Humanitarian beneficiaries", "Corporate social donors", "Relief aid distribution channels", "Commercial aid contractors"),
        misconception_tags=["ngos_definition_welfare"],
    )


def build_22_differentiating_cbos_vs_ngos_in_the_market_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="22_differentiating_cbos_vs_ngos_in_the_market_environment",
        title="Differentiating CBOs from NGOs in the Market Environment",
        prompt=(
            f"During a community engagement forum, {co} examined partnerships with both local grassroots initiatives and broader welfare charities. "
            "What is the key DISTINCTION between a Community-Based Organisation (CBO) and a Non-Governmental Organisation (NGO)?"
        ),
        correct="CBOs are local grassroots bodies formed by residents to solve specific neighborhood issues, whereas NGOs often operate regionally or nationally addressing broader humanitarian and welfare causes.",
        distractors=[
            "CBOs are multi-national public corporations seeking profit, whereas NGOs are secret military regulators.",
            "CBOs are run by provincial premier cabinets, whereas NGOs are run by foreign commercial banks.",
            "There is zero difference; both terms refer to commercial supermarket franchisors.",
        ],
        solution_steps=[
            "Compare scope and structure: CBOs are local, neighborhood-focused grassroots organizations.",
            "NGOs typically operate on a larger scale (regional, national, or international) addressing broader social causes.",
            "Both are non-profit, but CBOs originate directly from community residents for local upliftment.",
        ],
        hints=[
            "Consider the geographical scope: CBOs are local neighborhood grassroots groups.",
            "NGOs generally have wider regional or national reaches.",
            "Both serve social welfare, but CBOs are specifically community-originated.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Community beneficiaries", "Charitable philanthropic funds", "Grassroots & national distribution", "Commercial welfare competitors"),
        misconception_tags=["differentiating_cbos_and_ngos"],
    )


def build_23_regulators_protecting_consumers_and_workers_from_exploitation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="23_regulators_protecting_consumers_and_workers_from_exploitation",
        title="Role of Regulators in Preventing Market Exploitation",
        prompt=(
            f"Government bodies establish rules and inspect business practices to ensure firms do not exploit consumers through price gouging or endanger workers with hazardous conditions. "
            "What component of the market environment do these monitoring bodies represent?"
        ),
        correct="Regulators, which enforce statutory rules and industry standards to prevent the exploitation of consumers, employees, and the environment.",
        distractors=[
            "Commercial advertising agencies, designed to produce television commercial jingles.",
            "Private courier delivery companies, designed to transport carton packages across town.",
            "Subordinate factory clerks, designed to record shift attendance on paper cards.",
        ],
        solution_steps=[
            "Define regulators: Statutory bodies set up by government to oversee business conduct.",
            "Identify their mandate: Protecting vulnerable stakeholders (consumers, workers) from corporate exploitation.",
            "Examples include industry ombudsmen, the Competition Commission, and health inspectors.",
        ],
        hints=[
            "Who ensures businesses don't cheat consumers or exploit workers?",
            "Government regulatory bodies monitor business compliance.",
            "This component is known as Regulators.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Protected consumer public", "Compliant commercial suppliers", "Monitored market distribution", "Regulated industry competitors"),
        misconception_tags=["regulators_purpose_protection"],
    )


def build_24_statutory_regulatory_bodies_sabs_standards_and_consumer_protection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="24_statutory_regulatory_bodies_sabs_standards_and_consumer_protection",
        title="Statutory Regulatory Bodies: SABS Standards and Consumer Safety",
        prompt=(
            f"{co} must submit its manufactured electrical appliances to the South African Bureau of Standards (SABS) for laboratory testing before selling them to retail stores. "
            "What role does the SABS perform as a regulator in the market environment?"
        ),
        correct="It sets and enforces national quality and safety standards, verifying that products are safe for public consumption.",
        distractors=[
            "It lends billions of Rands in unsecured cash to struggling manufacturing businesses.",
            "It conducts retail advertising campaigns to increase consumer demand for appliances.",
            "It acts as a trade union defending factory workers during wage strike negotiations.",
        ],
        solution_steps=[
            "Identify the agency: South African Bureau of Standards (SABS).",
            "Recall its function: Developing, maintaining, and testing technical quality and safety standards.",
            "SABS certification assures consumers that goods are tested, reliable, and safe to operate.",
        ],
        hints=[
            "What does the SABS stamp on a product mean?",
            "The South African Bureau of Standards certifies quality and safety standards.",
            "It ensures goods meet rigorous national safety benchmarks.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Safety-conscious consumers", "SABS-approved raw component vendors", "Accredited retail electronics stockists", "Uncertified gray-market competitors"),
        misconception_tags=["sabs_standards_regulators"],
    )


def build_25_trade_unions_protecting_worker_rights_and_wage_negotiations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="25_trade_unions_protecting_worker_rights_and_wage_negotiations",
        title="Trade Unions: Protecting Worker Rights and Collective Bargaining",
        prompt=(
            f"Factory artisans at {co} belong to an organised labor union that negotiates annual salary increases and provides legal representation during disciplinary hearings. "
            "How does CAPS define the purpose of TRADE UNIONS in the market environment?"
        ),
        correct="Organised bodies of workers established to protect members' rights, negotiate fair wages and safe working conditions, and prevent unfair dismissal.",
        distractors=[
            "Commercial banking institutions that issue high-interest mortgage bonds to property developers.",
            "Private advertising agencies that design glossy billboard promotions for luxury vehicles.",
            "Export logistics brokers who arrange customs clearing documentation at sea harbors.",
        ],
        solution_steps=[
            "Define trade unions: Employee associations formed to protect and advance worker interests.",
            "List core union functions: Collective wage bargaining, enforcing health/safety standards, representing workers in labor disputes.",
            "Unions operate in the market environment as powerful stakeholders influencing business wage costs and labor stability.",
        ],
        hints=[
            "What organisation represents employees during wage disputes and disciplinary hearings?",
            "Trade unions represent workers and protect their labor rights.",
            "They negotiate salaries and defend members against unfair treatment.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Unionized factory workforce", "Industrial supply houses", "Retail product stockists", "Non-unionized competitor plants"),
        misconception_tags=["trade_unions_purpose_rights"],
    )


# ---------------------------------------------------------------------------
# Master Builders Map for Subskills 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_market_environment_definition_and_immediate_external_operating_sphere": build_01_market_environment_definition_and_immediate_external_operating_sphere,
    "02_market_environment_degree_of_influence_vs_full_control": build_02_market_environment_degree_of_influence_vs_full_control,
    "03_consumers_definition_market_demand_and_changing_preferences": build_03_consumers_definition_market_demand_and_changing_preferences,
    "04_customer_loyalty_and_conducting_market_research": build_04_customer_loyalty_and_conducting_market_research,
    "05_suppliers_role_inputs_raw_materials_and_procurement_contracts": build_05_suppliers_role_inputs_raw_materials_and_procurement_contracts,
    "06_supplier_reliability_impact_on_pricing_quality_and_delivery_time": build_06_supplier_reliability_impact_on_pricing_quality_and_delivery_time,
    "07_intermediaries_definition_and_bridging_producer_consumer_gap": build_07_intermediaries_definition_and_bridging_producer_consumer_gap,
    "08_types_of_intermediaries_wholesalers_and_bulk_distribution": build_08_types_of_intermediaries_wholesalers_and_bulk_distribution,
    "09_types_of_intermediaries_retailers_and_direct_consumer_sales": build_09_types_of_intermediaries_retailers_and_direct_consumer_sales,
    "10_types_of_intermediaries_agents_and_brokers_earning_commission": build_10_types_of_intermediaries_agents_and_brokers_earning_commission,
    "11_transport_and_logistics_intermediaries_supply_chain_movement": build_11_transport_and_logistics_intermediaries_supply_chain_movement,
    "12_competitors_definition_and_market_rivalry_dynamics": build_12_competitors_definition_and_market_rivalry_dynamics,
    "13_competitor_monitoring_pricing_strategies_and_product_differentiation": build_13_competitor_monitoring_pricing_strategies_and_product_differentiation,
    "14_porters_five_forces_introduction_and_bargaining_power_of_buyers": build_14_porters_five_forces_introduction_and_bargaining_power_of_buyers,
    "15_porters_five_forces_bargaining_power_of_suppliers": build_15_porters_five_forces_bargaining_power_of_suppliers,
    "16_porters_five_forces_threat_of_substitute_products": build_16_porters_five_forces_threat_of_substitute_products,
    "17_porters_five_forces_threat_of_new_entrants": build_17_porters_five_forces_threat_of_new_entrants,
    "18_porters_five_forces_competitive_rivalry_among_existing_firms": build_18_porters_five_forces_competitive_rivalry_among_existing_firms,
    "19_civil_society_role_in_the_market_environment": build_19_civil_society_role_in_the_market_environment,
    "20_community_based_organisations_cbos_local_socio_economic_upliftment": build_20_community_based_organisations_cbos_local_socio_economic_upliftment,
    "21_non_governmental_organisations_ngos_community_welfare_and_services": build_21_non_governmental_organisations_ngos_community_welfare_and_services,
    "22_differentiating_cbos_vs_ngos_in_the_market_environment": build_22_differentiating_cbos_vs_ngos_in_the_market_environment,
    "23_regulators_protecting_consumers_and_workers_from_exploitation": build_23_regulators_protecting_consumers_and_workers_from_exploitation,
    "24_statutory_regulatory_bodies_sabs_standards_and_consumer_protection": build_24_statutory_regulatory_bodies_sabs_standards_and_consumer_protection,
    "25_trade_unions_protecting_worker_rights_and_wage_negotiations": build_25_trade_unions_protecting_worker_rights_and_wage_negotiations,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

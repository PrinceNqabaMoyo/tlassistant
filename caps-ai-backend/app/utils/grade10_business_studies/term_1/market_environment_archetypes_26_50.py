"""Grade 10 Business Studies Term 1 Topic 2: The Market Environment.
Subskills 26–50: Trade Union Actions, Strategic Allies, Opportunities vs Threats, SWOT Analysis, and Master Case.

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
# Subskills 26–35: Industrial Action, Strategic Allies, Opportunities & Threats
# ---------------------------------------------------------------------------

def build_26_trade_unions_industrial_action_strikes_and_go_slows(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="26_trade_unions_industrial_action_strikes_and_go_slows",
        title="Trade Union Industrial Action: Strikes and Go-Slows",
        prompt=(
            f"When annual wage negotiations reached a deadlock at {co}, unionized workers initiated a 'go-slow,' followed by a protected strike. "
            "How does CAPS define a 'go-slow' and a 'strike' within industrial relations?"
        ),
        correct="A go-slow occurs when employees report to work but deliberately slow down productivity; a strike occurs when employees completely refuse to work until demands are met.",
        distractors=[
            "A go-slow means employees work 24 hours without sleep; a strike means the employer increases wages by 500%.",
            "A go-slow occurs when customers stop buying products; a strike occurs when banks seize company machinery.",
            "Both terms refer exclusively to traffic congestion experienced by transport delivery trucks.",
        ],
        solution_steps=[
            "Recall curriculum definitions of industrial actions:",
            "Strike: Workers collectively refuse to work to force employers to meet their demands.",
            "Go-slow: Workers report to duty but deliberately work at a drastically reduced pace.",
            "Recognize both as legal industrial bargaining tools exercised by registered trade unions.",
        ],
        hints=[
            "What is the difference between working very slowly and not working at all?",
            "A go-slow means working at a deliberately slower pace.",
            "A strike means refusing to work altogether.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Affected retail consumers", "Industrial component suppliers", "Wholesale supply channels", "Non-striking industry rivals"),
        misconception_tags=["trade_union_strike_go_slow"],
    )


def build_27_strategic_allies_resource_sharing_and_joint_ventures(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="27_strategic_allies_resource_sharing_and_joint_ventures",
        title="Strategic Allies: Resource Pooling and Joint Ventures",
        prompt=(
            f"{co} partnered with an established transport company and a software firm to jointly bid for a multi-million Rand national logistics tender. "
            "How does CAPS define STRATEGIC ALLIES in the market environment?"
        ),
        correct="Businesses that combine resources, expertise, and technology to undertake joint projects that benefit all partners in the alliance.",
        distractors=[
            "Rival firms that engage in unlawful price fixing to force consumers into bankruptcy.",
            "Government taxation offices that audit business financial statements annually.",
            "Local community non-profit clubs that manage neighborhood weekend sports leagues.",
        ],
        solution_steps=[
            "Define strategic allies: Independent businesses entering collaborative partnerships.",
            "State the purpose: Combining capital, technical skills, and distribution networks to undertake ventures none could do alone.",
            "Confirm that strategic alliances enhance competitive advantage and access to lucrative tenders.",
        ],
        hints=[
            "Businesses partnering together to share expertise and bid on big projects are strategic allies.",
            "They pool resources to achieve mutual commercial benefits.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Corporate tender clients", "Collaborative joint suppliers", "Integrated logistics intermediaries", "Excluded single-firm competitors"),
        misconception_tags=["strategic_allies_definition"],
    )


def build_28_strategic_alliances_exploring_new_markets_and_competitive_advantage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="28_strategic_alliances_exploring_new_markets_and_competitive_advantage",
        title="Strategic Alliances: Accessing New Markets and Synergy",
        prompt=(
            f"By forming an alliance with a major coastal distributor, {co} gained immediate access to export harbors and retail channels in neighboring SADC countries. "
            f"What primary strategic advantage did {co} unlock through this alliance?"
        ),
        correct="Rapid market penetration and shared distribution networks, unlocking competitive advantage without bearing massive solo infrastructure costs.",
        distractors=[
            "Immediate statutory exemption from all national environmental and safety laws.",
            "The legal right to seize the property and bank accounts of rival domestic manufacturers.",
            "Automatic conversion of all company debt into unconditional foreign aid grants.",
        ],
        solution_steps=[
            "Evaluate the business outcome: Gaining immediate access to harbor facilities and cross-border retail channels.",
            "Identify the strategic benefit: Low-risk market expansion achieved by leveraging a partner's established infrastructure.",
            "Alliances create synergy, allowing firms to compete effectively against large multinational corporations.",
        ],
        hints=[
            "What benefit does a partner with established trucks and harbor warehouses provide?",
            "Rapid access to new markets without huge solo capital investments.",
            "Shared networks generate mutual competitive advantage.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Raw Component Producers", "Coastal Alliance Distributor", "Export Retail Buyers"),
        misconception_tags=["strategic_alliance_market_penetration"],
    )


def build_29_identifying_market_environment_components_from_scenarios(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="29_identifying_market_environment_components_from_scenarios",
        title="Classifying Components of the Market Environment from a Scenario",
        prompt=(
            f"Read the scenario for {co}:\n"
            "'Sipho buys gardening tools from Jan Garden Accessories (JGA). He sells his landscaping services to local homeowners. Zane opened a rival service down the street offering steep discounts.'\n"
            "Which sequence correctly classifies JGA, the homeowners, and Zane in the market environment?"
        ),
        correct="JGA is a Supplier; Homeowners are Consumers/Customers; Zane is a Competitor.",
        distractors=[
            "JGA is a Competitor; Homeowners are Intermediaries; Zane is a Supplier.",
            "JGA is an Intermediary; Homeowners are Regulators; Zane is a Trade Union.",
            "JGA is a Consumer; Homeowners are Suppliers; Zane is a Strategic Ally.",
        ],
        solution_steps=[
            "Analyze JGA: Sipho buys tools/materials from JGA -> Supplier providing inputs.",
            "Analyze Homeowners: Sipho sells services to them -> Consumers/Customers buying outputs.",
            "Analyze Zane: Zane offers the same service in the same area at discount prices -> Competitor.",
            "Confirm the sequence: Supplier -> Consumer -> Competitor.",
        ],
        hints=[
            "Break down who does what:",
            "Where Sipho buys tools = Supplier.",
            "Who buys Sipho's service = Customer.",
            "Who opens a rival service = Competitor.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Local suburban homeowners", "Jan Garden Accessories (JGA)", "Direct landscaping service channels", "Zane's Discount Gardening"),
        misconception_tags=["scenario_market_component_classification"],
    )


def build_30_external_opportunities_definition_and_business_growth_catalysts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="30_external_opportunities_definition_and_business_growth_catalysts",
        title="Definition and Scope of External Market Opportunities",
        prompt=(
            f"The local municipality announced a new commercial business park with reduced utility rates just as a major competitor in the precinct closed down. "
            f"How does CAPS classify these external developments, and what do they represent for {co}?"
        ),
        correct="External opportunities, which are favorable conditions in the external environment that can contribute to business growth and success.",
        distractors=[
            "Internal weaknesses, demonstrating severe managerial incompetence on the factory floor.",
            "Statutory penalties, requiring the company to surrender its commercial trade licence.",
            "Physical resource depreciation, reflecting wear and tear on delivery utility bakkies.",
        ],
        solution_steps=[
            "Analyze the events: Lower utility rates and a competitor closing down.",
            "Recall the definition of opportunities: External factors contributing or capable of contributing to business success.",
            "Recognize that alert entrepreneurs exploit these favorable external conditions to expand market share.",
        ],
        hints=[
            "Is a competitor closing down and utility rates dropping favorable or harmful?",
            "Favorable external conditions are called opportunities.",
            "Opportunities enable business growth and expanded market share.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Expanding commercial clients", "Reliable input suppliers", "New business park storefronts", "Departed competitor's customer base"),
        misconception_tags=["external_opportunities_definition"],
    )


def build_31_external_threats_definition_and_business_risk_factors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="31_external_threats_definition_and_business_risk_factors",
        title="Definition and Scope of External Market Threats",
        prompt=(
            f"{co} faces high local crime rates, rising fuel prices, and a well-funded national chain opening a giant store across the road. "
            "How does CAPS define THREATS in the external environment?"
        ),
        correct="Unfavorable factors in the external environment that stand in the way of the business achieving its goals and objectives.",
        distractors=[
            "Internal strengths, showcasing the exceptional talent of company machine operators.",
            "Ethical standards, forming the dress code of the administrative secretarial team.",
            "Technological software licences, protecting proprietary database algorithms.",
        ],
        solution_steps=[
            "Analyze the events: Crime, fuel spikes, and a powerful new retail rival opening nearby.",
            "Recall the definition of threats: External obstacles or challenges that can hinder or prevent the business from reaching its goals.",
            "Businesses must formulate proactive strategies to mitigate threats before they erode profitability.",
        ],
        hints=[
            "Are rising fuel costs, crime, and new giant rivals good or bad for the business?",
            "External challenges that endanger business success are classified as threats.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="porters",
        porters_vals=(co, "Price-sensitive local consumers", "Fuel and material vendors", "Low-cost national chain goods", "High (giant national chain entry)"),
        misconception_tags=["external_threats_definition"],
    )


def build_32_differentiating_opportunities_vs_threats_from_scenarios(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="32_differentiating_opportunities_vs_threats_from_scenarios",
        title="Distinguishing Opportunities from Threats in Business Scenarios",
        prompt=(
            f"Review two market developments affecting {co}:\n"
            f"Development X: f'Load shedding increases demand for the solar backup systems manufactured by {co}.'\n"
            "Development Y: 'Kay Electronics starts importing cheap counterfeit solar kits in the same township.'\n"
            "Which classification correctly categorizes Development X and Development Y?"
        ),
        correct="Development X is an Opportunity; Development Y is a Threat.",
        distractors=[
            "Development X is a Threat; Development Y is an Opportunity.",
            "Both Development X and Development Y are internal strengths.",
            "Development X is a physical resource; Development Y is a financial resource.",
        ],
        solution_steps=[
            f"Analyze Development X: Load shedding creates soaring demand for {co}'s solar systems -> Positive external factor = Opportunity.",
            "Analyze Development Y: Counterfeit rival selling in the same area -> Negative external competitor risk = Threat.",
            "Confirm that Development X is an Opportunity and Development Y is a Threat.",
        ],
        hints=[
            "Increased demand for your product is a major opportunity.",
            "A rival undercutting you with cheap imports is a serious threat.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Households seeking load shedding relief", "Battery & solar panel manufacturers", "Direct installation teams", "Kay Electronics (cheap imports)"),
        misconception_tags=["opportunities_threats_differentiation"],
    )


def build_33_swot_analysis_framework_internal_vs_external_quadrants(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="33_swot_analysis_framework_internal_vs_external_quadrants",
        title="SWOT Analysis Framework: Internal vs External Quadrants",
        prompt=(
            f"During a strategic planning retreat, {co} conducts a SWOT analysis. "
            "Which quadrants of the SWOT matrix represent factors arising from the EXTERNAL (Market & Macro) environments?"
        ),
        correct="Opportunities and Threats (O & T), which originate externally outside the direct control of the enterprise.",
        distractors=[
            "Strengths and Weaknesses (S & W), which reflect internal factors within the micro environment.",
            "Strengths and Opportunities (S & O), which both represent internal financial capital reserves.",
            "Weaknesses and Threats (W & T), which both represent internal factory machine breakdowns.",
        ],
        solution_steps=[
            "Recall the structure of a SWOT matrix:",
            "Internal (Micro Environment) = Strengths (positive) and Weaknesses (negative).",
            "External (Market & Macro Environments) = Opportunities (positive) and Threats (negative).",
            "Identify Opportunities and Threats as the two external quadrants.",
        ],
        hints=[
            "Which two letters in SWOT come from the outside world?",
            "S & W are internal (Micro).",
            "O & T are external (Market and Macro).",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Growing consumer demographic (O)", "Reliable eco suppliers (O)", "Online delivery channels (O)", "Aggressive new competitors (T)"),
        misconception_tags=["swot_internal_external_matrix"],
    )


def build_34_mapping_market_factors_into_swot_opportunities_and_threats(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="34_mapping_market_factors_into_swot_opportunities_and_threats",
        title="Mapping Market Environment Factors into SWOT Quadrants",
        prompt=(
            f"{co} identified four factors:\n"
            "1. Highly skilled, loyal workforce\n"
            "2. Antiquated, breakdown-prone machinery\n"
            "3. Competitor going into liquidation\n"
            "4. Surge in imported raw material prices\n"
            "How should these four factors be mapped onto the SWOT matrix?"
        ),
        correct="1: Strength; 2: Weakness; 3: Opportunity; 4: Threat.",
        distractors=[
            "1: Opportunity; 2: Threat; 3: Strength; 4: Weakness.",
            "1: Threat; 2: Strength; 3: Weakness; 4: Opportunity.",
            "1: Weakness; 2: Opportunity; 3: Threat; 4: Strength.",
        ],
        solution_steps=[
            "Factor 1: Skilled loyal workforce = internal positive -> Strength (S).",
            "Factor 2: Old breakdown machinery = internal negative -> Weakness (W).",
            "Factor 3: Competitor liquidation = external positive -> Opportunity (O).",
            "Factor 4: Raw material price surge = external negative -> Threat (T).",
            "Confirm the mapping: 1=S, 2=W, 3=O, 4=T.",
        ],
        hints=[
            "Map each factor to its corresponding letter in S-W-O-T:",
            "Skilled staff = Strength; Old machines = Weakness.",
            "Rival closing = Opportunity; Material price hike = Threat.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Unserved shoppers from closed rival (O)", "Price-spiking material vendors (T)", "Retail distribution outlets (O)", "Remaining industry rivals (T)"),
        misconception_tags=["mapping_swot_factors"],
    )


def build_35_turning_market_threats_into_strategic_opportunities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="35_turning_market_threats_into_strategic_opportunities",
        title="Converting External Threats into Strategic Opportunities",
        prompt=(
            f"When municipal water shortages threatened to shut down {co}'s car cleaning operations, management invested in borehole filtration and waterless chemical washes. "
            "How does this demonstrate strategic management in the market environment?"
        ),
        correct="Turning a severe external threat into an innovative opportunity that establishes a competitive advantage and attracts eco-friendly customers.",
        distractors=[
            "Breaching provincial water bylaws and incurring maximum criminal fines.",
            "Permanently closing the enterprise and surrendering all equipment to local competitors.",
            "Ignoring the water crisis and waiting for government to deliver free bottled water.",
        ],
        solution_steps=[
            "Analyze the business response: Facing a water shutdown (threat), the firm introduced waterless technology (innovation).",
            "Recognize strategic adaptation: Proactive businesses don't surrender to threats; they innovate to turn them into new revenue opportunities.",
            "The waterless service solves the operational crisis and attracts environmentally conscious consumers.",
        ],
        hints=[
            "How did the firm respond to water shortages?",
            "Instead of closing, they adopted waterless washing techniques.",
            "This turned an environmental threat into a marketable competitive advantage.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Eco-conscious vehicle owners", "Waterless chemical suppliers", "Mobile on-site service vans", "Water-dependent traditional rivals"),
        misconception_tags=["turning_threats_into_opportunities"],
    )


# ---------------------------------------------------------------------------
# Subskills 36–45: Customer Complaints, Long-Term Contracts, Intermediary Strategy
# ---------------------------------------------------------------------------

def build_36_managing_customer_complaints_and_preventing_loss_to_competitors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="36_managing_customer_complaints_and_preventing_loss_to_competitors",
        title="Customer Service Strategy: Resolving Grievances and Retaining Loyalty",
        prompt=(
            f"Several clients complained about delayed deliveries from {co}. "
            "What proactive strategy should the business implement to prevent losing these customers to market competitors?"
        ),
        correct="Acknowledge errors promptly, rectify delays with delivery guarantees, and improve dispatch communication to restore customer trust.",
        distractors=[
            "Threaten complaining customers with defamation lawsuits and refuse all future service.",
            "Immediately shut down the business and transfer all customer records to competitors.",
            "Deny that any delays occurred and delete all customer service phone numbers.",
        ],
        solution_steps=[
            "Analyze customer behavior in the market environment: Dissatisfied customers easily switch to competing firms.",
            "Apply customer relationship management (CRM): Swift resolution, transparent communication, and service guarantees.",
            "Effective complaint handling retains customer goodwill and prevents revenue loss.",
        ],
        hints=[
            "How should a reputable business handle customer complaints?",
            "Listen, apologize, fix the issue, and provide delivery guarantees.",
            "Restoring customer trust prevents defecting to competitors.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Dissatisfied delivery clients", "Packaging & box suppliers", "Logistics dispatch fleet", "Local courier competitors"),
        misconception_tags=["managing_customer_complaints"],
    )


def build_37_securing_long_term_supplier_contracts_at_fixed_prices(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="37_securing_long_term_supplier_contracts_at_fixed_prices",
        title="Supplier Relations: Negotiating Long-Term Fixed-Price Contracts",
        prompt=(
            f"To protect itself against unpredictable raw material price spikes, {co} signed a two-year supply agreement with its key agricultural supplier at a pre-agreed fixed price. "
            "What strategic benefit does this agreement provide in the market environment?"
        ),
        correct="Guaranteed supply continuity and predictable cost budgeting, shielding the business from sudden supplier price inflation.",
        distractors=[
            "Complete legal takeover and ownership of the supplier's farm property.",
            "Exemption from paying corporate income tax to the South African Revenue Service.",
            "The right to sell defective merchandise directly to public hospitals.",
        ],
        solution_steps=[
            "Identify the strategy: Long-term contract with fixed pricing.",
            "Analyze the market benefit: Prevents unexpected cost increases and guarantees uninterrupted supply of raw materials.",
            "Long-term supplier relationships build mutual trust and stabilize operating budgets.",
        ],
        hints=[
            "Why sign a two-year contract with a supplier at a fixed price?",
            "It locks in costs and prevents suppliers from raising prices unpredictably.",
            "It guarantees supply continuity and stabilizes production budgets.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Long-Term Contracted Farm", "Regional Cold-Storage Depots", "Contract Retail Clients"),
        misconception_tags=["long_term_supplier_contracts"],
    )


def build_38_selecting_effective_intermediaries_for_optimal_market_reach(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="38_selecting_effective_intermediaries_for_optimal_market_reach",
        title="Distribution Strategy: Selecting Effective Intermediaries",
        prompt=(
            f"{co} manufactures specialty organic sauces. It evaluates whether to sell exclusively through independent boutique delis or major national supermarket chains like Shoprite and Pick 'n Pay. "
            "What factor must management consider when selecting INTERMEDIARIES for distribution?"
        ),
        correct="Whether the intermediary's geographic reach, customer demographic, and reputation align with the target market of the product.",
        distractors=[
            "Whether the intermediary's managing director shares the same birthday as the company founder.",
            "Whether the intermediary is exempt from South African company registration laws.",
            "Whether the intermediary promises to purchase zero stock and sell exclusively to competitors.",
        ],
        solution_steps=[
            "Evaluate distribution channel criteria: Target market alignment, store reputation, shelf placement, and geographic reach.",
            "Match product profile (organic specialty sauce) with suitable retail partners (boutique delis vs mass supermarkets).",
            "Effective intermediary selection ensures the product reaches the intended consumer base efficiently.",
        ],
        hints=[
            "How do you choose where to sell your product?",
            "Look at where your target customers shop and the retailer's market reach.",
            "The intermediary must match your product's target demographic.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Organic Spice & Tomato Growers", "Boutique Delis & Pick 'n Pay", "Health-Conscious Foodies"),
        misconception_tags=["selecting_intermediaries_channel_fit"],
    )


def build_39_countering_new_market_entrants_through_quality_and_branding(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="39_countering_new_market_entrants_through_quality_and_branding",
        title="Competitive Strategy: Defending Market Share Against New Entrants",
        prompt=(
            f"When a new competitor opened across the road offering cheap cut-price services, {co} responded by enhancing customer service, offering loyalty rewards, and reinforcing its trusted brand reputation. "
            "Why is this strategy more sustainable than engaging in a reckless price war?"
        ),
        correct="Price wars erode profit margins and endanger solvency, whereas strong branding and superior service build long-term customer loyalty that new entrants cannot easily copy.",
        distractors=[
            "Engaging in a price war is illegal under the South African criminal penal code.",
            "New competitors are legally entitled to receive 50% of the company's daily cash revenue.",
            "Customer loyalty rewards automatically double the prime lending interest rate.",
        ],
        solution_steps=[
            "Contrast strategies: Reckless price cutting shrinks profit margins and can cause financial ruin.",
            "Evaluate non-price competition: Superior customer service, loyalty rewards, and quality branding.",
            "Branding creates emotional attachment and switching barriers that protect business profitability.",
        ],
        hints=[
            "Why is lowering prices to below cost dangerous for a business?",
            "Price wars destroy profits and can lead to bankruptcy.",
            "Building strong branding and customer loyalty is far more sustainable.",
        ],
        seed=seed,
        diagram_type="porters",
        porters_vals=(co, "Loyal brand advocates", "Quality ingredient vendors", "Low substitute attractiveness", "Cut-price local newcomer"),
        misconception_tags=["countering_new_entrants_branding"],
    )


def build_40_consumer_buying_power_in_high_vs_low_income_target_markets(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="40_consumer_buying_power_in_high_vs_low_income_target_markets",
        title="Target Market Analysis: Consumer Buying Power and Income Segments",
        prompt=(
            f"{co} is designing a product pricing tier for both affluent urban shoppers and budget-constrained township consumers. "
            "How does consumer BUYING POWER in different market segments affect business marketing strategy?"
        ),
        correct="Businesses must adjust product sizing, packaging, and price points to match the disposable income and price sensitivity of the specific target segment.",
        distractors=[
            "Businesses are required by law to charge high-income buyers exactly zero Rands for all goods.",
            "Consumer income levels have zero relationship to product demand or purchasing capability.",
            "Businesses should refuse to sell goods to anyone earning less than one million Rands annually.",
        ],
        solution_steps=[
            "Define buying power: The capacity of consumers to purchase goods based on disposable income.",
            "Analyze market segmentation: High-income segments value premium features; low-income segments prioritize affordability and smaller pack sizes.",
            "Businesses adjust pricing strategies (e.g. bulk luxury packs vs single-serve budget packs) to match buyer affordability.",
        ],
        hints=[
            "Do wealthy shoppers and budget-conscious families have the same spending power?",
            "Businesses must tailor prices and pack sizes to fit customer income levels.",
            "Affordability and price sensitivity dictate marketing strategy.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Dual-income & budget shoppers", "Flexible ingredient suppliers", "Spaza shops & boutique retailers", "Budget and luxury competitors"),
        misconception_tags=["consumer_buying_power_income_tiers"],
    )


def build_41_ethical_intermediary_practices_and_fair_mark_up_percentages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="41_ethical_intermediary_practices_and_fair_mark_up_percentages",
        title="Ethical Intermediary Practices: Fair Mark-ups and Consumer Protection",
        prompt=(
            f"During a regional food shortage, certain wholesale intermediaries inflated food prices by 300%, exploiting desperate rural communities. "
            "Why is this practice considered unethical and harmful in the market environment?"
        ),
        correct="It exploits vulnerable consumers through unfair price gouging, damages reputation, and risks severe fines from regulatory bodies like the Competition Commission.",
        distractors=[
            "It is celebrated by consumer protection agencies as exemplary corporate citizenship.",
            "It automatically exempts the wholesalers from paying municipal electricity tariffs.",
            "It forces all rural consumers to migrate permanently to foreign countries.",
        ],
        solution_steps=[
            "Analyze the practice: Extreme price gouging during emergency shortages.",
            "Evaluate business ethics: Businesses have a moral responsibility not to exploit customer distress.",
            "Identify legal consequences: Regulatory bodies (Competition Commission, National Consumer Commission) prosecute and fine price gougers.",
        ],
        hints=[
            "Is charging 300% mark-ups on food during a crisis ethical?",
            "Price gouging exploits desperate consumers and invites prosecution by regulators.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Local Grain Farmers", "Price-Gouging Wholesalers", "Vulnerable Rural Consumers"),
        misconception_tags=["ethical_intermediary_price_gouging"],
    )


def build_42_supplier_diversification_mitigating_supply_chain_disruptions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="42_supplier_diversification_mitigating_supply_chain_disruptions",
        title="Supply Chain Risk Management: Supplier Diversification",
        prompt=(
            f"Instead of relying on a single factory for its fabric supplies, {co} established supply contracts with three independent textile mills across KwaZulu-Natal and the Western Cape. "
            "What risk management strategy is demonstrated here, and why is it vital in the market environment?"
        ),
        correct="Supplier diversification, ensuring that if one supplier experiences strikes, machine failure, or shortages, alternative suppliers maintain production flow.",
        distractors=[
            "Hostile market takeover, forcing all three textile mills into compulsory liquidation.",
            "Macroeconomic price capping, setting statutory textile prices across the continent.",
            "Internal micro-environment organogram downscaling.",
        ],
        solution_steps=[
            "Identify the strategy: Contracting multiple independent suppliers instead of relying on one.",
            "Analyze the risk: Single-source dependence exposes the firm to severe disruption if that one supplier fails.",
            "Conclude that supplier diversification protects against shortages, strikes, and supplier opportunism.",
        ],
        hints=[
            "What happens if you have only one supplier and their factory burns down?",
            "Having multiple backup suppliers is called supplier diversification.",
            "It prevents production stoppages if one vendor fails.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "3 Diversified Textile Mills", "Regional Apparel Wholesalers", "Retail Clothing Consumers"),
        misconception_tags=["supplier_diversification_risk"],
    )


def build_43_collaborating_with_cbos_and_ngos_for_community_goodwill(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="43_collaborating_with_cbos_and_ngos_for_community_goodwill",
        title="Community Engagement: Collaborating with CBOs and NGOs",
        prompt=(
            f"{co} donates surplus fresh produce weekly to a local Community-Based Organisation (CBO) running a youth shelter and sponsors an NGO literacy campaign. "
            "How does this collaboration with civil society benefit the business within its market environment?"
        ),
        correct="It fosters immense community goodwill, enhances brand loyalty, and builds a supportive local operating environment.",
        distractors=[
            "It gives the business statutory police powers to arrest shoplifters without warrants.",
            "It legally forces all local competitors to surrender their retail premises to the company.",
            "It permanently exempts the company from paying wages to its factory workforce.",
        ],
        solution_steps=[
            "Evaluate the action: Supporting local CBO feeding schemes and NGO literacy drives.",
            "Analyze market impact: Community members view the business as a caring corporate citizen.",
            "Building goodwill strengthens customer loyalty and shields the enterprise during community unrest.",
        ],
        hints=[
            "How do local residents feel about a business that helps community feeding schemes?",
            "It creates positive community goodwill and brand loyalty.",
            "Civil society partnerships enhance corporate reputation.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Loyal community customers", "Local agricultural suppliers", "Shelter feeding schemes (CBO)", "Commercial retail competitors"),
        misconception_tags=["civil_society_collaboration_goodwill"],
    )


def build_44_complying_with_regulator_quality_benchmarks_and_safety_rules(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="44_complying_with_regulator_quality_benchmarks_and_safety_rules",
        title="Regulatory Compliance: Upholding Quality Benchmarks and Safety Rules",
        prompt=(
            f"{co} strictly complies with health department food safety hygiene regulations and passes all municipal environmental inspections. "
            "What consequence does a business face if it deliberately ignores statutory REGULATORS?"
        ),
        correct="Heavy financial fines, immediate business closure, product recalls, and severe brand reputation damage.",
        distractors=[
            "An automatic 100% subsidy grant awarded by the Department of Trade and Industry.",
            "Immediate promotion of the company founder to the national presidential cabinet.",
            "Guaranteed monopoly status in all South African commercial shopping malls.",
        ],
        solution_steps=[
            "Identify the role of statutory regulators: Enforcing health, safety, and trade standards.",
            "Examine penalties for non-compliance: Fines, shutdowns, licence revocation, and criminal prosecution.",
            "Conclude that regulatory compliance is non-negotiable for lawful market operations.",
        ],
        hints=[
            "What happens to a food factory that ignores health and hygiene inspectors?",
            "Health inspectors will shut down the factory and issue heavy fines.",
            "Ignoring regulators leads to closure, fines, and ruined reputation.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Health-conscious consumers", "Certified food ingredient suppliers", "Licensed retail stockists", "Non-compliant underground rivals"),
        misconception_tags=["regulatory_compliance_penalties"],
    )


def build_45_constructive_collective_bargaining_with_trade_unions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="45_constructive_collective_bargaining_with_trade_unions",
        title="Labor Relations: Constructive Collective Bargaining with Trade Unions",
        prompt=(
            f"Management at {co} meets quarterly with trade union shop stewards to discuss productivity incentives, health and safety improvements, and inflation adjustments. "
            "Why is proactive, constructive engagement with trade unions essential for market stability?"
        ),
        correct="It resolves workplace grievances peacefully, reduces the likelihood of disruptive strikes, and maintains continuous production flow.",
        distractors=[
            "It allows the trade union to dissolve the business and sell factory land to foreign tourists.",
            "It forces the company to eliminate all selling prices and distribute merchandise for free.",
            "It guarantees that company products will never suffer physical wear and tear.",
        ],
        solution_steps=[
            "Evaluate proactive labor relations: Regular consultation and fair wage bargaining.",
            "Identify the outcome: Resolving tensions before they escalate into damaging strikes or go-slows.",
            "Labor peace ensures stable production and reliable delivery to market consumers.",
        ],
        hints=[
            "Why is talking openly with worker unions better than waiting for a strike?",
            "Constructive dialogue prevents disruptive strikes and maintains steady production.",
            "Peaceful labor relations protect business stability and customer supply.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Reliably served customers", "Continuous component suppliers", "Full-capacity dispatch logistics", "Disrupted competitor factories"),
        misconception_tags=["collective_bargaining_stability"],
    )


# ---------------------------------------------------------------------------
# Subskills 46–50: Substitutes, Cartels, Research, Resilience, Master Case
# ---------------------------------------------------------------------------

def build_46_evaluating_market_substitutes_and_customer_switching_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="46_evaluating_market_substitutes_and_customer_switching_costs",
        title="Evaluating Substitute Products and Customer Switching Costs",
        prompt=(
            f"Commuters in a major metropolitan area can travel via minibus taxi, commuter rail, municipal bus, or e-hailing app (e.g. Uber/Bolt). "
            "In Porter's Five Forces analysis, what effect do low switching costs between these SUBSTITUTE transport modes have on taxi operators?"
        ),
        correct="Commuters can easily switch modes if taxi fares rise, forcing operators to keep fares competitive and service reliable.",
        distractors=[
            "Commuters are prohibited by national law from ever walking or taking a municipal bus.",
            "Minibus taxi operators can charge one million Rands per trip without losing any passengers.",
            "All rail and bus services must surrender their vehicles to taxi rank committees.",
        ],
        solution_steps=[
            "Analyze the market choices: Trains, buses, taxis, and e-hailing serve the same commuter travel need.",
            "Assess switching costs: Minimal switching cost for passengers between transport modes.",
            "Conclude that readily available substitutes limit pricing power and enforce market discipline.",
        ],
        hints=[
            "If taxi fares double tomorrow, what will passengers do?",
            "They will switch to trains, buses, or e-hailing rides.",
            "Low switching costs to substitutes limit price increases.",
        ],
        seed=seed,
        diagram_type="porters",
        porters_vals=(co, "High commuter mobility", "Vehicle & fuel suppliers", "High (trains, buses, e-hailing)", "Moderate (regulated taxi permits)"),
        misconception_tags=["substitute_products_switching_costs"],
    )


def build_47_strategic_alliances_competing_against_dominant_industry_cartels(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="47_strategic_alliances_competing_against_dominant_industry_cartels",
        title="Strategic Alliances: Competing Against Dominant Market Rivals",
        prompt=(
            f"Five independent artisanal furniture makers formed an alliance called 'Craftsmen Guild' to share a central showroom and negotiate bulk timber discounts. "
            "How does this strategic alliance help them survive against dominant mass-production furniture retailers?"
        ),
        correct="By pooling purchasing power for lower input costs and sharing prime showroom expenses, allowing small producers to compete with large chains.",
        distractors=[
            "By lobbying Parliament to outlaw all mechanized furniture production in South Africa.",
            "By taking out personal bank loans to purchase the entire national forestry sector.",
            "By forcing all retail shoppers to purchase only handcrafted wooden chairs under legal penalty.",
        ],
        solution_steps=[
            "Identify the small business dilemma: Competing against giant retail chains with massive purchasing power.",
            "Analyze the alliance response: Pooling purchasing power for bulk discounts and sharing expensive retail rent.",
            "Alliances allow independent firms to achieve economies of scale and maintain competitiveness.",
        ],
        hints=[
            "How do small craftsmen compete against giant furniture warehouses?",
            "They pool their resources to buy wood cheaper and share a showroom.",
            "Strategic alliances create economies of scale for small businesses.",
        ],
        seed=seed,
        diagram_type="chain",
        chain_vals=(co, "Bulk Timber Mills", "Shared Guild Showroom Depots", "Discerning Furniture Buyers"),
        misconception_tags=["strategic_alliances_economies_of_scale"],
    )


def build_48_market_research_techniques_identifying_untapped_consumer_needs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="48_market_research_techniques_identifying_untapped_consumer_needs",
        title="Market Research Techniques: Discovering Unmet Consumer Needs",
        prompt=(
            f"{co} conducted online customer surveys and focus groups, discovering that parents were frustrated by the lack of healthy lunchbox snacks for children. "
            "How does MARKET RESEARCH in the market environment contribute to business success?"
        ),
        correct="It identifies unmet consumer needs and emerging market trends, allowing the business to innovate and launch products with guaranteed demand.",
        distractors=[
            "It guarantees that company machines will never require oil lubrication or electrical power.",
            "It forces the municipal government to eliminate all property property rates on commercial buildings.",
            "It grants the business automatic legal ownership of all competitor patents.",
        ],
        solution_steps=[
            "Examine the activity: Surveys and focus groups revealing customer frustration.",
            "Identify the business benefit: Discovering genuine unmet consumer needs.",
            "Market research guides product development, ensuring new goods satisfy real market demand.",
        ],
        hints=[
            "Why do businesses ask customers questions through surveys?",
            "To find out what customers actually need and are willing to buy.",
            "Market research reveals profitable unmet consumer needs.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Health-seeking parents & children", "Organic fruit & nut suppliers", "School tuckshops & supermarkets", "Traditional sugary snack brands"),
        misconception_tags=["market_research_consumer_needs"],
    )


def build_49_resilience_planning_adapting_to_sudden_market_fluctuations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="49_resilience_planning_adapting_to_sudden_market_fluctuations",
        title="Resilience Planning: Adapting to Sudden Market Fluctuations",
        prompt=(
            f"When a sudden supply chain bottleneck delayed imported components, {co} immediately activated local backup suppliers and offered discounted pre-orders to retain impatient customers. "
            "What core business capability does this agility demonstrate in the market environment?"
        ),
        correct="Market adaptability and resilience, recognizing that external market forces cannot be controlled and requiring flexible strategic responses.",
        distractors=[
            "Absolute monopolistic control, forcing international shipping vessels to move at double speed.",
            "Statutory exemption from contractual obligations granted by the local magistrates court.",
            "Internal micro-environmental organogram dissolution.",
        ],
        solution_steps=[
            "Analyze the market shock: Supply bottleneck causing delivery delays.",
            "Evaluate management action: Switching to local backup vendors and managing customer expectations with pre-orders.",
            "Conclude that market environment resilience requires flexibility, contingency planning, and proactive communication.",
        ],
        hints=[
            "Since a business cannot control external disruptions, what must it do?",
            "It must adapt flexibly and activate contingency plans.",
            "Market resilience and adaptability keep the business afloat during crises.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Patient pre-ordering consumers", "Local emergency backup suppliers", "Expedited courier delivery channels", "Frozen single-source competitors"),
        misconception_tags=["market_resilience_adaptability"],
    )


def build_50_master_comprehensive_market_environment_audit_and_strategic_response(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = COMPANIES[seed % len(COMPANIES)]
    return make_market_env_question(
        subskill="50_master_comprehensive_market_environment_audit_and_strategic_response",
        title="Comprehensive Market Environment Strategic Audit and Synthesis",
        prompt=(
            f"In an executive strategy review, {co} assessed its consumers, suppliers, intermediaries, competitors, civil society (CBOs/NGOs/Unions/Regulators), and external opportunities/threats. "
            "Which synthesis accurately captures the fundamental CAPS principle governing the MARKET ENVIRONMENT?"
        ),
        correct="The market environment is the immediate external operating sphere over which a business has limited control but significant influence, requiring continuous adaptation to consumer trends, supplier relations, and competitive rivalry.",
        distractors=[
            "The market environment is the internal operating system over which the business exercises 100% full, unchallengeable control.",
            "The market environment consists exclusively of macroeconomic inflation and tax legislation with zero connection to customers.",
            "The market environment exists only when businesses engage in illegal price fixing cartels.",
        ],
        solution_steps=[
            "Review the complete market environment framework in Grade 10 CAPS:",
            "1. Immediate external environment directly affecting business operating capability.",
            "2. Characterized by limited control / power of influence.",
            "3. Core components: Consumers/Customers, Suppliers, Intermediaries, Competitors.",
            "4. Extended civil society: CBOs, NGOs, Regulators, Trade Unions, Strategic Allies.",
            "5. Competitive forces: Porter's Five Forces (buyers, suppliers, substitutes, entrants, rivalry).",
            "6. Strategic response: SWOT Opportunities and Threats analysis.",
            "Confirm that strategic influence and continuous adaptation define success in the market environment.",
        ],
        hints=[
            "This master question synthesizes the entire market environment topic.",
            "Remember: immediate external sphere + limited control/influence + customers, suppliers, intermediaries, competitors, and civil society.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        seed=seed,
        diagram_type="matrix",
        matrix_vals=(co, "Active commercial consumers", "Contracted quality suppliers", "Efficient distribution intermediaries", "Direct market competitors"),
        misconception_tags=["master_market_environment_synthesis"],
    )


# ---------------------------------------------------------------------------
# Master Builders Map for Subskills 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_trade_unions_industrial_action_strikes_and_go_slows": build_26_trade_unions_industrial_action_strikes_and_go_slows,
    "27_strategic_allies_resource_sharing_and_joint_ventures": build_27_strategic_allies_resource_sharing_and_joint_ventures,
    "28_strategic_alliances_exploring_new_markets_and_competitive_advantage": build_28_strategic_alliances_exploring_new_markets_and_competitive_advantage,
    "29_identifying_market_environment_components_from_scenarios": build_29_identifying_market_environment_components_from_scenarios,
    "30_external_opportunities_definition_and_business_growth_catalysts": build_30_external_opportunities_definition_and_business_growth_catalysts,
    "31_external_threats_definition_and_business_risk_factors": build_31_external_threats_definition_and_business_risk_factors,
    "32_differentiating_opportunities_vs_threats_from_scenarios": build_32_differentiating_opportunities_vs_threats_from_scenarios,
    "33_swot_analysis_framework_internal_vs_external_quadrants": build_33_swot_analysis_framework_internal_vs_external_quadrants,
    "34_mapping_market_factors_into_swot_opportunities_and_threats": build_34_mapping_market_factors_into_swot_opportunities_and_threats,
    "35_turning_market_threats_into_strategic_opportunities": build_35_turning_market_threats_into_strategic_opportunities,
    "36_managing_customer_complaints_and_preventing_loss_to_competitors": build_36_managing_customer_complaints_and_preventing_loss_to_competitors,
    "37_securing_long_term_supplier_contracts_at_fixed_prices": build_37_securing_long_term_supplier_contracts_at_fixed_prices,
    "38_selecting_effective_intermediaries_for_optimal_market_reach": build_38_selecting_effective_intermediaries_for_optimal_market_reach,
    "39_countering_new_market_entrants_through_quality_and_branding": build_39_countering_new_market_entrants_through_quality_and_branding,
    "40_consumer_buying_power_in_high_vs_low_income_target_markets": build_40_consumer_buying_power_in_high_vs_low_income_target_markets,
    "41_ethical_intermediary_practices_and_fair_mark_up_percentages": build_41_ethical_intermediary_practices_and_fair_mark_up_percentages,
    "42_supplier_diversification_mitigating_supply_chain_disruptions": build_42_supplier_diversification_mitigating_supply_chain_disruptions,
    "43_collaborating_with_cbos_and_ngos_for_community_goodwill": build_43_collaborating_with_cbos_and_ngos_for_community_goodwill,
    "44_complying_with_regulator_quality_benchmarks_and_safety_rules": build_44_complying_with_regulator_quality_benchmarks_and_safety_rules,
    "45_constructive_collective_bargaining_with_trade_unions": build_45_constructive_collective_bargaining_with_trade_unions,
    "46_evaluating_market_substitutes_and_customer_switching_costs": build_46_evaluating_market_substitutes_and_customer_switching_costs,
    "47_strategic_alliances_competing_against_dominant_industry_cartels": build_47_strategic_alliances_competing_against_dominant_industry_cartels,
    "48_market_research_techniques_identifying_untapped_consumer_needs": build_48_market_research_techniques_identifying_untapped_consumer_needs,
    "49_resilience_planning_adapting_to_sudden_market_fluctuations": build_49_resilience_planning_adapting_to_sudden_market_fluctuations,
    "50_master_comprehensive_market_environment_audit_and_strategic_response": build_50_master_comprehensive_market_environment_audit_and_strategic_response,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

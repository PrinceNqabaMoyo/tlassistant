"""Grade 11 Business Studies - Term 1 - Topic 3: Adapting to challenges in the business environment.
Archetypes 01 to 25: Information Management, Strategic Responses, Mergers/Takeovers/Acquisitions/Alliances,
and Organisational Design & Flexibility.

Strictly compliant with:
- 6-Pillar Generator Contract
- 25 distinct semantic snake_case subskills (zero _subskill_N shims)
- Dynamic seed variation (random.Random(seed))
- VECTOR_2D_OR_GRAPH diagram specs
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .adapting_to_challenges_common import (
    SA_ADAPTATION_SCENARIOS,
    build_alliances_mergers_takeovers_continuum_svg,
    build_environmental_adaptation_tree_svg,
    build_lobbying_and_power_relations_model_svg,
    make_adaptation_question,
)

# ---------------------------------------------------------------------------
# Archetype Builders 01 to 25
# ---------------------------------------------------------------------------

def q01_info_mgmt_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="info")
    
    prompt = (
        f"At {sc['company']} in {sc['city']}, management emphasizes systematic handling of operational records. "
        "Which statement best defines information management as a mechanism to adapt to business environment challenges?"
    )
    options = [
        "The collection, storage, and distribution of information so that it can be easily retrieved and effectively used by staff.",
        "The exclusive reliance on informal oral communication between executive directors and shareholders.",
        "The legal liquidation of underperforming business units to reduce administrative overhead.",
        "The outsourcing of all employee performance appraisals to external trade union representatives.",
    ]
    correct_idx = 0
    expl = "Information management refers to the collection, storage, and distribution of data so that it can be easily retrieved and used to satisfy customer needs and streamline operations."
    points = [
        "Information management involves collection, storage, and distribution of data.",
        "Enables staff to quickly retrieve and use information to respond to environmental challenges.",
    ]
    return make_adaptation_question(
        "01_information_management_definition_and_role",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_info_management_with_general_administration",
        diagram_spec=diag,
    )


def q02_info_recording_storage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="info")
    
    prompt = (
        f"{sc['company']} needs to ensure its critical commercial data is protected yet readily accessible. "
        "What are the four essential procedural stages of an effective information management system under standard South African principles?"
    )
    options = [
        "Finding, recording, storing, and easily retrieving data for decision-making.",
        "Purchasing, manufacturing, advertising, and auditing physical inventory.",
        "Recruiting, shortlisting, interviewing, and remunerating staff members.",
        "Issuing shares, calculating dividends, paying corporate tax, and liquidating assets.",
    ]
    correct_idx = 0
    expl = "An effective information management system ensures that business data is properly found, recorded, stored, and easily retrieved when strategic decisions must be made."
    points = [
        "Four stages: Finding, recording, storing, and retrieving data.",
        "Ensures information is available to staff to make timely operational adjustments.",
    ]
    return make_adaptation_question(
        "02_information_recording_storage_retrieval",
        seed, prompt, options, correct_idx, expl, points,
        "omits_key_stages_of_information_lifecycle",
        diagram_spec=diag,
    )


def q03_it_systems_investment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="info")
    
    prompt = (
        f"The board of {sc['company']} is allocating capital expenditure to upgrade outdated enterprise software. "
        "Why is investing large capital into Information Technology (IT) systems a vital adaptation strategy?"
    )
    options = [
        "Modern IT systems update business operations, enabling real-time data analysis and rapid response to market turbulence.",
        "IT investments legally exempt the enterprise from paying Value Added Tax (VAT) to SARS.",
        "Automated software completely removes the need for managers to engage in strategic planning.",
        "IT infrastructure guarantees that competitor businesses will be prevented from launching rival products.",
    ]
    correct_idx = 0
    expl = "Investing in modern IT systems automates and updates business operations, allowing the enterprise to process large volumes of data and respond rapidly to external market changes."
    points = [
        "IT updates operations and automates complex business processes.",
        "Provides real-time business intelligence to respond to environmental turbulence.",
    ]
    return make_adaptation_question(
        "03_it_systems_investment_and_operations",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_it_replaces_all_human_strategic_planning",
        diagram_spec=diag,
    )


def q04_customer_need_satisfaction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="info")
    
    prompt = (
        f"By using digital analytics, {sc['company']} tracks client purchasing trends in {sc['city']}. "
        "How does a modern information management solution directly assist a business in satisfying customer needs?"
    )
    options = [
        "It provides precise consumer feedback and purchasing patterns, enabling faster and tailored delivery of goods and services.",
        "It eliminates all consumer returns and warranties through automated contractual waivers.",
        "It mandates that customers pay cash upfront before any order inquiry is processed.",
        "It prevents competing firms from advertising in the same geographical territory.",
    ]
    correct_idx = 0
    expl = "Modern IT solutions capture customer preferences and complaints, allowing the business to adjust product offerings and satisfy customer needs more efficiently."
    points = [
        "Enables accurate tracking of client demand and purchasing patterns.",
        "Allows rapid adjustments to customer service, boosting client satisfaction.",
    ]
    return make_adaptation_question(
        "04_customer_need_satisfaction_via_it",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_customer_analytics_with_restrictive_trade_practices",
        diagram_spec=diag,
    )


def q05_info_market_share(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="info")
    
    prompt = (
        f"Following an IT infrastructure overhaul, {sc['company']} achieved a 14% increase in sales. "
        "What is the ultimate commercial benefit of effective information management in a volatile market environment?"
    )
    options = [
        "Enhanced customer satisfaction leading to increased market share, brand loyalty, and long-term profitability.",
        "Immediate conversion of the enterprise into a state-owned enterprise with guaranteed subsidies.",
        "A complete cessation of all external micro-environmental audits by company directors.",
        "Permanent elimination of all supplier delivery and shipping costs.",
    ]
    correct_idx = 0
    expl = "When information is effectively harnessed to meet customer needs and optimize workflows, the business gains market share, customer loyalty, and sustainable profitability."
    points = [
        "Drives customer retention and attracts new clients through superior service.",
        "Increases market share and overall enterprise profitability.",
    ]
    return make_adaptation_question(
        "05_information_driven_market_share_growth",
        seed, prompt, options, correct_idx, expl, points,
        "believes_it_growth_leads_to_state_nationalization",
        diagram_spec=diag,
    )


def q06_strat_response_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="strat")
    
    prompt = (
        f"Faced with {sc['challenge']}, executive management at {sc['company']} initiated a formal strategic review. "
        "What is the definition of a 'strategic response' in the context of business environmental adaptation?"
    )
    options = [
        "How a business responds to internal and external challenges by designing, developing, and executing purposeful long-term plans.",
        "A reactive emotional statement published on social media during a public relations crisis.",
        "The short-term discounting of damaged inventory at a factory clearance sale.",
        "An informal discussion among shop-floor workers without executive management approval.",
    ]
    correct_idx = 0
    expl = "A strategic response refers to how a business responds to environmental challenges by analysing information, identifying stakeholders, and formulating actionable plans to remain viable."
    points = [
        "Refers to purposeful responses to challenges from both internal and external environments.",
        "Involves putting structured, long-term plans in place to ensure organizational survival.",
    ]
    return make_adaptation_question(
        "06_strategic_response_definition_and_planning",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_strategic_response_with_spontaneous_tactics",
        diagram_spec=diag,
    )


def q07_stakeholder_viewpoints(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="strat")
    
    prompt = (
        f"When designing strategic responses, {sc['company']} consults employees, suppliers, shareholders, and local communities. "
        "Why is understanding the viewpoints and requirements of diverse stakeholders critical to strategic success?"
    )
    options = [
        "It prevents conflicts, aligns strategic goals with market expectations, and secures stakeholder buy-in.",
        "It guarantees that all stakeholders receive identical financial dividend payouts annually.",
        "It allows the enterprise to transfer all operating liabilities directly to local municipal authorities.",
        "It eliminates the legal obligation to comply with the South African Companies Act.",
    ]
    correct_idx = 0
    expl = "Understanding stakeholder viewpoints ensures that strategic solutions address legitimate concerns, minimize opposition, and create shared value for sustainable operations."
    points = [
        "Identifies each stakeholder group's expectations and potential risks.",
        "Secures cooperation and minimizes resistance to organizational changes.",
    ]
    return make_adaptation_question(
        "07_stakeholder_viewpoints_and_requirements",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_all_stakeholders_have_identical_financial_entitlements",
        diagram_spec=diag,
    )


def q08_competitor_analysis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="strat")
    
    prompt = (
        f"A new multinational competitor entered the {sc['industry']} sector offering cut-price services. "
        "How should {sc['company']} strategically respond to new competitors entering the market?"
    )
    options = [
        "Analyse competitor strengths and weaknesses, differentiate products, and refine marketing and pricing strategies.",
        "Physically blockade competitor delivery vehicles from accessing public highways.",
        "File false criminal complaints against competitor executives with the Competition Commission.",
        "Immediately lower product quality below national safety standards to cut costs.",
    ]
    correct_idx = 0
    expl = "A legitimate strategic response involves analyzing competitor moves, identifying market gaps, enhancing unique value propositions, and adjusting pricing or distribution channels."
    points = [
        "Analyze competitor offerings and operational strategies.",
        "Differentiate value proposition and adjust pricing/marketing strategically.",
    ]
    return make_adaptation_question(
        "08_competitor_analysis_and_countermeasures",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_competitive_strategy_with_unlawful_sabotage",
        diagram_spec=diag,
    )


def q09_sustainable_strategic_plans(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="strat")
    
    prompt = (
        f"Managing director {sc['leader']} is drafting a 5-year sustainability plan for {sc['company']}. "
        "What is the main objective of developing comprehensive strategic plans in a competitive market?"
    )
    options = [
        "To ensure long-term business survival, adaptability, and sustainable competitive advantage.",
        "To fix commodity prices permanently regardless of global supply and demand dynamics.",
        "To restrict employees from joining registered South African trade unions.",
        "To ensure that company revenue doubles every calendar quarter without additional marketing.",
    ]
    correct_idx = 0
    expl = "Strategic plans provide a clear roadmap that aligns business resources with environmental opportunities, ensuring long-term sustainability and market competitiveness."
    points = [
        "Enables the business to remain sustainable in an unpredictable, competitive market.",
        "Provides direction and benchmarks to monitor progress and adapt to changes.",
    ]
    return make_adaptation_question(
        "09_developing_sustainable_strategic_plans",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_plans_can_override_macro_economic_pricing_laws",
        diagram_spec=diag,
    )


def q10_eliminating_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="strat")
    
    prompt = (
        f"Through proactive environmental scanning, {sc['company']} identified rising input costs early. "
        "How do effective strategic responses assist a business in managing environmental challenges?"
    )
    options = [
        "They assist management to identify, minimise, and eliminate challenges before they threaten survival.",
        "They ensure that the business never experiences changes in consumer taste or inflation.",
        "They automatically convert fixed overhead costs into risk-free government grants.",
        "They eliminate the requirement to maintain audited financial balance sheets.",
    ]
    correct_idx = 0
    expl = "Effective strategic planning allows a business to foresee hurdles, mitigate risks, and eliminate obstacles through proactive countermeasures rather than reacting after crisis hits."
    points = [
        "Proactively identifies environmental threats.",
        "Minimises negative operational impacts and eliminates solvable challenges.",
    ]
    return make_adaptation_question(
        "10_eliminating_business_challenges_strategically",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_strategy_eliminates_all_macro_environmental_factors",
        diagram_spec=diag,
    )


def q11_merger_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed, highlight="merger")
    
    prompt = (
        "Two independent commercial businesses mutually agree to combine all their assets and liabilities into a single new enterprise. "
        "Which restructuring mechanism does this describe?"
    )
    options = [
        "A merger, where two companies join together by agreement to form one new business entity.",
        "A hostile takeover, where shares are bought without the consent of the target board.",
        "A franchise agreement, where an operator buys the right to use a brand name.",
        "An informal network, where managers meet socially to exchange trade tips.",
    ]
    correct_idx = 0
    expl = "A merger occurs when two or more companies agree to pool their resources and combine into a single new legal business entity, sharing risks, assets, and market reach."
    points = [
        "Merger involves two or more companies joining together by mutual agreement.",
        "Creates a single new business entity with combined resources.",
    ]
    return make_adaptation_question(
        "11_merger_definition_and_resource_sharing",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_merger_with_franchising_or_hostile_takeover",
        diagram_spec=diag,
    )


def q12_merger_share_swapping(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed, highlight="merger")
    
    prompt = (
        "When two public JSE-listed companies merge by mutual agreement, what typically happens to the existing shareholders' stock?"
    )
    options = [
        "Shareholders swap their shares in the individual companies for an equivalent value of shares in the newly formed merged entity.",
        "All existing shares are surrendered to the National Treasury without financial compensation.",
        "Shareholders are forced to accept cash payouts at 50% below current market valuation.",
        "Shareholders lose all voting rights and become unsecured company creditors.",
    ]
    correct_idx = 0
    expl = "In a public company merger, shareholders swap their existing shares for an equivalent value of shares in the newly formed entity, preserving their ownership equity in the combined firm."
    points = [
        "Shareholders swap stock for equivalent shares in the newly merged company.",
        "Protects the relative value and equity ownership of existing investors.",
    ]
    return make_adaptation_question(
        "12_merger_share_swapping_mechanisms",
        seed, prompt, options, correct_idx, expl, points,
        "believes_merger_confiscates_shareholder_equity",
        diagram_spec=diag,
    )


def q13_merger_vodafone_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed, highlight="merger")
    
    prompt = (
        "In the South African National Curriculum Standards, which historic corporate transaction in 2000—valued at over $180 billion—is cited as the largest merger in corporate history?"
    )
    options = [
        "The merger between Vodafone and Mannesmann.",
        "The buyout of Neotel by Vodacom.",
        "The acquisition of Afrihost by MTN.",
        "The joint venture between Pick n Pay and Boxer.",
    ]
    correct_idx = 0
    expl = "The merger between British telecommunications group Vodafone and German conglomerate Mannesmann in 2000 was valued at over $180 billion and is cited in CAPS as the largest corporate merger in history."
    points = [
        "Vodafone and Mannesmann merger in 2000.",
        "Valued at over $180 billion, representing the largest historical merger deal.",
    ]
    return make_adaptation_question(
        "13_merger_case_vodafone_mannesmann",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_vodafone_mannesmann_with_vodacom_neotel",
        diagram_spec=diag,
    )


def q14_takeover_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed, highlight="takeover")
    
    prompt = (
        "A large investment corporation purchases 58% of the voting shares of a competitor to secure controlling board interests. "
        "Which restructuring strategy has occurred?"
    )
    options = [
        "A takeover, where one company gains control or ownership of another by purchasing the majority of its shares.",
        "A voluntary liquidation, where assets are auctioned to repay outstanding debts.",
        "A non-binding strategic alliance, where both firms retain complete structural autonomy.",
        "A corporate donation program under Corporate Social Investment (CSI).",
    ]
    correct_idx = 0
    expl = "A takeover occurs when one business acquires control of another through majority ownership of its voting shares (over 50%), allowing it to dictate governance and strategic decisions."
    points = [
        "Takes place through majority ownership of shares (controlling interest).",
        "The acquiring firm assumes authority over the target company's board and operations.",
    ]
    return make_adaptation_question(
        "14_takeover_definition_and_majority_shareholding",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_takeover_with_non_binding_alliance",
        diagram_spec=diag,
    )


def q15_hostile_takeover_dynamics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed, highlight="takeover")
    
    prompt = (
        "Unlike an agreed merger, how does a takeover process sometimes unfold when the target company's board resists the deal?"
    )
    options = [
        "The acquiring business buys shares directly from public shareholders on the open market against the will of target management (hostile takeover).",
        "The target management is legally required to hand over factory keys without financial consideration.",
        "The Department of Trade, Industry and Competition automatically seizes both businesses.",
        "The acquiring company ceases all manufacturing and dissolves its own corporate charter.",
    ]
    correct_idx = 0
    expl = "A takeover can occur against the will of the target company's board (a hostile takeover) by directly acquiring shares from shareholders until a controlling majority is reached."
    points = [
        "Can occur against the will or consent of the target firm's board of directors.",
        "Acquiring company accumulates shares until controlling interest is established.",
    ]
    return make_adaptation_question(
        "15_hostile_vs_friendly_takeover_dynamics",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_all_takeovers_require_unanimous_target_board_approval",
        diagram_spec=diag,
    )


def q16_takeover_vodacom_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed, highlight="takeover")
    
    prompt = (
        "In 2014–2015, which South African corporate transaction involved a cash consideration of R7 billion to take over the fixed-line operator Neotel?"
    )
    options = [
        "Vodacom acquiring issued share capital and loans to take over Neotel.",
        "MTN acquiring 100% of Telkom's domestic fixed lines.",
        "Cell C purchasing Vodacom's cellular mast towers.",
        "Sasol acquiring 50% equity in Eskom transmission lines.",
    ]
    correct_idx = 0
    expl = "Vodacom confirmed its planned R7 billion acquisition of fixed-line network operator Neotel to expand its high-speed broadband and fibre infrastructure capacity."
    points = [
        "Vodacom and Neotel takeover transaction.",
        "Involved a R7 billion consideration to secure majority control of fixed-line assets.",
    ]
    return make_adaptation_question(
        "16_takeover_case_vodacom_neotel",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_vodacom_neotel_with_sasol_eskom",
        diagram_spec=diag,
    )


def q17_acquisition_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed, highlight="acquisition")
    
    prompt = (
        "A large enterprise buys another established company at an agreed purchase price, allowing the purchased firm to continue operating as a subsidiary. "
        "Which restructuring mechanism does this exemplify?"
    )
    options = [
        "An acquisition, where the target company is bought out at an agreed price and operates under parent ownership.",
        "A corporate insolvency filing resulting in permanent closure.",
        "An informal bargaining forum between shop stewards and shift supervisors.",
        "A consumer boycott organized under the Consumer Protection Act.",
    ]
    correct_idx = 0
    expl = "In an acquisition, one business purchases another at an agreed price; the acquired enterprise often maintains its operational brand and continues as a subsidiary of the buyer."
    points = [
        "One business buys another at an agreed valuation/price.",
        "The acquired business frequently continues operating as a subsidiary.",
    ]
    return make_adaptation_question(
        "17_acquisition_definition_and_subsidiary_operations",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_acquisition_with_insolvency_liquidation",
        diagram_spec=diag,
    )


def q18_acquisition_unlisted(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed, highlight="acquisition")
    
    prompt = (
        "In standard South African practice, acquisitions in South Africa most commonly involve which category of business entities?"
    )
    options = [
        "Private companies that are not listed on the Johannesburg Stock Exchange (JSE).",
        "Parastatal state enterprises that cannot be sold under constitutional law.",
        "Public municipalities operating water and electrical distribution boards.",
        "Informal spaza shops that operate without registered banking accounts.",
    ]
    correct_idx = 0
    expl = "Acquisitions frequently occur among private, unlisted companies where purchase prices and terms are negotiated directly between founders, shareholders, and buyers."
    points = [
        "Often involves unlisted companies (not publicly traded on the JSE).",
        "Terms and purchase valuations are negotiated directly between private parties.",
    ]
    return make_adaptation_question(
        "18_acquisition_unlisted_companies_focus",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_acquisitions_only_occur_between_state_parastatals",
        diagram_spec=diag,
    )


def q19_acquisition_mtn_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed, highlight="acquisition")
    
    prompt = (
        "Which high-profile South African acquisition involved telecommunications giant MTN acquiring a 50% stake in internet service provider Afrihost?"
    )
    options = [
        "The MTN and Afrihost acquisition tie-up.",
        "The Vodacom and Mannesmann retail merger.",
        "The Shoprite and Anglo American industrial partnership.",
        "The Standard Bank and Eskom transmission takeover.",
    ]
    correct_idx = 0
    expl = "MTN acquired a 50% stake in unlisted internet service provider Afrihost, leaving the remaining 50% with existing shareholders in a landmark telecommunications acquisition."
    points = [
        "MTN and Afrihost acquisition deal.",
        "MTN purchased 50% of Afrihost shares while allowing Afrihost to retain operational identity.",
    ]
    return make_adaptation_question(
        "19_acquisition_case_mtn_afrihost",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_mtn_afrihost_with_standard_bank_deal",
        diagram_spec=diag,
    )


def q20_strategic_alliance_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed, highlight="alliance")
    
    prompt = (
        "Two independent commercial transport firms agree to share maintenance depots and booking systems while remaining separate corporate entities. "
        "What form of cooperation does this represent?"
    )
    options = [
        "A strategic alliance, where organisations with common visions cooperate for mutual benefit while remaining independent.",
        "A compulsory statutory merger dictated by the Competition Tribunal.",
        "A hostile takeover resulting in the total dissolution of one firm's management.",
        "An exclusive employment contract binding drivers to minimum wage rates.",
    ]
    correct_idx = 0
    expl = "A strategic alliance is an agreement between two or more independent businesses with common goals to collaborate for mutual benefit while remaining distinct legal entities."
    points = [
        "Agreement between businesses with common goals to cooperate.",
        "Firms remain completely separate and independent legal entities.",
    ]
    return make_adaptation_question(
        "20_strategic_alliance_definition_and_cooperation",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_alliance_with_statutory_merger",
        diagram_spec=diag,
    )


def q21_alliance_independence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed, highlight="alliance")
    
    prompt = (
        "What is the key structural distinction between a strategic alliance and a corporate merger?"
    )
    options = [
        "In an alliance the businesses remain separate legal entities and merely cooperate, whereas a merger combines them into a single new firm.",
        "An alliance requires the immediate liquidation of all tangible assets, whereas a merger preserves all cash balances.",
        "An alliance is only legal for state-owned monopolies, whereas mergers are restricted to sole traders.",
        "In an alliance shareholders lose 100% of their equity, whereas a merger doubles share values automatically.",
    ]
    correct_idx = 0
    expl = "The defining difference is legal independence: alliance partners remain separate corporate entities that collaborate on specific projects, whereas merging firms cease independent existence to form one new business."
    points = [
        "Alliance partners preserve separate ownership, management, and legal status.",
        "Mergers dissolve separate corporate entities into one newly created enterprise.",
    ]
    return make_adaptation_question(
        "21_alliances_independence_vs_merger_integration",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_alliances_involve_loss_of_corporate_identity",
        diagram_spec=diag,
    )


def q22_comparative_restructuring(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_alliances_mergers_takeovers_continuum_svg(seed)
    
    prompt = (
        f"{sc['company']} wants to access regional distribution networks without spending large capital or losing corporate autonomy. "
        "Which restructuring strategy is most suitable for this objective?"
    )
    options = [
        "Forming a strategic alliance with regional logistics providers.",
        "Executing a hostile takeover of a JSE-listed conglomerate.",
        "Entering into complete voluntary bankruptcy and asset auctioning.",
        "Selling 100% of company equity to international foreign investors.",
    ]
    correct_idx = 0
    expl = "A strategic alliance provides access to partner infrastructure, skills, and markets without the massive capital expenditure, debt, or loss of independence associated with takeovers or full mergers."
    points = [
        "Alliances provide access to scarce infrastructure and distribution channels.",
        "Preserves corporate autonomy and avoids heavy financial acquisition debt.",
    ]
    return make_adaptation_question(
        "22_comparative_restructuring_matrix_selection",
        seed, prompt, options, correct_idx, expl, points,
        "recommends_costly_takeover_when_cooperation_suffices",
        diagram_spec=diag,
    )


def q23_org_design_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="design")
    
    prompt = (
        f"As part of restructuring at {sc['company']}, {sc['leader']} reviews reporting lines and communication flows. "
        "What does 'organisational design' refer to in Business Studies?"
    )
    options = [
        "How a business is structured, coordinated, and communicates its culture to align with its strategic objectives.",
        "The architectural blueprint and interior colour scheme of the corporate head office.",
        "The artistic design of promotional flyers distributed at trade exhibitions.",
        "The legal paperwork submitted to register a trademark with CIPC.",
    ]
    correct_idx = 0
    expl = "Organisational design describes how an enterprise is structured, how communication and authority flow, and how culture is integrated to achieve strategic goals efficiently."
    points = [
        "Describes organizational hierarchy, reporting structures, and culture.",
        "Ensures internal business structure aligns with environmental conditions.",
    ]
    return make_adaptation_question(
        "23_organisational_design_definition_and_culture",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_org_design_with_physical_building_architecture",
        diagram_spec=diag,
    )


def q24_integrating_people_tech(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="design")
    
    prompt = (
        f"{sc['company']} is reorganising its operational divisions. "
        "Which three core elements must be seamlessly integrated in modern organisational design to improve enterprise efficiency?"
    )
    options = [
        "People, information, and technology within the organisation.",
        "Dividends, debentures, and trade unions.",
        "Auditors, magistrates, and police officers.",
        "Suppliers, competitors, and retail consumers.",
    ]
    correct_idx = 0
    expl = "Organisational design involves integrating people, information, and technology to optimize workflows, improve communication, and adapt swiftly to market changes."
    points = [
        "Integrates human resources (people), data systems (information), and tools (technology).",
        "Streamlines internal workflows and maximizes organizational efficiency.",
    ]
    return make_adaptation_question(
        "24_integrating_people_information_technology",
        seed, prompt, options, correct_idx, expl, points,
        "omits_technology_and_information_from_org_design",
        diagram_spec=diag,
    )


def q25_flexible_management_structures(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="design")
    
    prompt = (
        f"Operating in the dynamic {sc['industry']} sector, {sc['company']} replaced rigid hierarchies with agile, decentralized project teams. "
        "Why must a business maintain flexibility in its organisational design?"
    )
    options = [
        "To adapt easily and swiftly to volatile environmental conditions and customer demands.",
        "To allow employees to choose whether or not to adhere to workplace safety regulations.",
        "To eliminate all financial reporting obligations to SARS and company auditors.",
        "To avoid signing employment contracts with newly recruited staff.",
    ]
    correct_idx = 0
    expl = "A flexible organisational design enables the business to respond promptly to external volatility, shifting customer tastes, and emerging competitor actions without bureaucratic delays."
    points = [
        "Enables quick adaptation to macro- and market-environment turbulence.",
        "Decentralized structures empower faster decision-making and operational agility.",
    ]
    return make_adaptation_question(
        "25_flexible_management_structures_for_volatility",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_management_flexibility_with_regulatory_non_compliance",
        diagram_spec=diag,
    )


# ---------------------------------------------------------------------------
# Registry Export for Archetypes 01-25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_information_management_definition_and_role": q01_info_mgmt_definition,
    "02_information_recording_storage_retrieval": q02_info_recording_storage,
    "03_it_systems_investment_and_operations": q03_it_systems_investment,
    "04_customer_need_satisfaction_via_it": q04_customer_need_satisfaction,
    "05_information_driven_market_share_growth": q05_info_market_share,
    "06_strategic_response_definition_and_planning": q06_strat_response_definition,
    "07_stakeholder_viewpoints_and_requirements": q07_stakeholder_viewpoints,
    "08_competitor_analysis_and_countermeasures": q08_competitor_analysis,
    "09_developing_sustainable_strategic_plans": q09_sustainable_strategic_plans,
    "10_eliminating_business_challenges_strategically": q10_eliminating_challenges,
    "11_merger_definition_and_resource_sharing": q11_merger_definition,
    "12_merger_share_swapping_mechanisms": q12_merger_share_swapping,
    "13_merger_case_vodafone_mannesmann": q13_merger_vodafone_case,
    "14_takeover_definition_and_majority_shareholding": q14_takeover_definition,
    "15_hostile_vs_friendly_takeover_dynamics": q15_hostile_takeover_dynamics,
    "16_takeover_case_vodacom_neotel": q16_takeover_vodacom_case,
    "17_acquisition_definition_and_subsidiary_operations": q17_acquisition_definition,
    "18_acquisition_unlisted_companies_focus": q18_acquisition_unlisted,
    "19_acquisition_case_mtn_afrihost": q19_acquisition_mtn_case,
    "20_strategic_alliance_definition_and_cooperation": q20_strategic_alliance_definition,
    "21_alliances_independence_vs_merger_integration": q21_alliance_independence,
    "22_comparative_restructuring_matrix_selection": q22_comparative_restructuring,
    "23_organisational_design_definition_and_culture": q23_org_design_definition,
    "24_integrating_people_information_technology": q24_integrating_people_tech,
    "25_flexible_management_structures_for_volatility": q25_flexible_management_structures,
}

SUBSKILLS_01_25 = list(BUILDERS_01_25.keys())

"""Grade 11 Business Studies - Term 1 - Topic 3: Adapting to challenges in the business environment.
Archetypes 26 to 50: Direct Influence & Social Responsibility (CSI & Triple Bottom Line),
Lobbying (Hedging, Collective Bargaining, Supervisory Bodies), Networking, and Power Relations.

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
# Archetype Builders 26 to 50
# ---------------------------------------------------------------------------

def q26_direct_influence_concept(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="influence")
    
    prompt = (
        f"Rather than merely accepting macro-environmental constraints, {sc['company']} takes proactive steps to shape its external environment. "
        "What does it mean for a business to exert 'direct influence' on its environment?"
    )
    options = [
        "Actively intervening to shape relationships with suppliers, consumers, regulators, and communities to protect business viability.",
        "Passively absorbing all regulatory fines and market cost increases without strategic response.",
        "Relying exclusively on court litigation to halt technological changes in the market.",
        "Ignoring all external economic factors and operating solely on historical intuition.",
    ]
    correct_idx = 0
    expl = "Direct influence means taking purposeful, proactive actions—such as negotiating supply contracts, shaping consumer demand, and lobbying regulators—to influence external forces rather than simply reacting to them."
    points = [
        "Proactively shaping external environmental forces.",
        "Influencing suppliers, customers, regulators, and society to enhance sustainability.",
    ]
    return make_adaptation_question(
        "26_direct_influence_concept_and_mechanisms",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_direct_influence_with_passive_acceptance",
        diagram_spec=diag,
    )


def q27_flexible_rd_conditions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="influence")
    
    prompt = (
        f"{sc['company']} invests 6% of annual revenue into continuous product testing and research in {sc['city']}. "
        "How does active engagement in research and development (R&D) enable a business to have a direct influence on its market environment?"
    )
    options = [
        "It pioneers innovative, cost-effective products that establish new industry standards and shape consumer demand.",
        "It legally forbids rival businesses from manufacturing any competing product line.",
        "It replaces the need to pay wages to production line employees.",
        "It eliminates all consumer complaints through automated disclaimer notices.",
    ]
    correct_idx = 0
    expl = "By investing in continuous R&D, a business discovers innovative solutions and creates superior products, allowing it to lead market trends and actively influence consumer purchasing patterns."
    points = [
        "R&D leads to product innovation and improved production techniques.",
        "Enables the firm to set industry standards and influence market demand.",
    ]
    return make_adaptation_question(
        "27_flexible_rd_for_changing_market_conditions",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_rd_grants_monopoly_market_prohibitions",
        diagram_spec=diag,
    )


def q28_influencing_suppliers_contracts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="hedging")
    
    prompt = (
        f"To manage severe raw material price fluctuations, {sc['company']} approaches its primary agricultural suppliers. "
        "How can a business directly influence its suppliers to secure operational stability?"
    )
    options = [
        "By signing long-term supply contracts for raw materials at fixed or predictable price tiers.",
        "By refusing to settle valid delivery invoices until suppliers declare bankruptcy.",
        "By demanding that suppliers hand over controlling ownership shares for free.",
        "By secretly vandalizing competitor warehouses to force suppliers into exclusivity.",
    ]
    correct_idx = 0
    expl = "Businesses exert direct influence on suppliers by entering into long-term procurement agreements at fixed prices, guaranteeing consistent raw material supply and insulating against cost shocks."
    points = [
        "Negotiate and sign long-term fixed-price contracts for critical raw materials.",
        "Guarantees reliable supply chain delivery and hedges against rapid price spikes.",
    ]
    return make_adaptation_question(
        "28_influencing_suppliers_via_long_term_fixed_contracts",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_supplier_negotiation_with_unlawful_coercion",
        diagram_spec=diag,
    )


def q29_influencing_customers_demand(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="influence")
    
    prompt = (
        f"{sc['company']} launches an extensive promotional educational campaign in {sc['city']}. "
        "Which strategy demonstrates a business having a direct influence on its customer base?"
    )
    options = [
        "Creating new uses for existing products, identifying untapped customer segments, and persuading buyers of product utility.",
        "Forcing consumers through court summons to purchase unwanted factory inventory.",
        "Artificially withholding food items to create panic buying in local communities.",
        "Passing municipal bylaws that penalize citizens who buy from competitor stores.",
    ]
    correct_idx = 0
    expl = "Businesses influence customers directly by demonstrating innovative applications for their goods, winning clients from competitors through superior branding, and cultivating brand loyalty."
    points = [
        "Educate consumers on new product uses and applications.",
        "Persuade target markets and attract competitor customers through persuasive marketing.",
    ]
    return make_adaptation_question(
        "29_influencing_customers_creating_demand_and_switching",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_persuasive_marketing_with_illegal_coercion",
        diagram_spec=diag,
    )


def q30_influencing_regulators_advocacy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="supervisory")
    
    prompt = (
        f"When national authorities proposed new transport safety guidelines, {sc['company']} joined industry panels. "
        "How can businesses legitimately exercise direct influence over government regulators and supervisory bodies?"
    )
    options = [
        "Through active membership in industry associations, formal policy submissions, and consultative bargaining sessions.",
        "By bribing supervisory inspectors to overlook serious safety infractions.",
        "By instructing company drivers to ignore all national traffic and licensing legislation.",
        "By staging violent disruptions at parliamentary committee hearings.",
    ]
    correct_idx = 0
    expl = "Legitimate direct influence on regulators is exercised through professional associations, researched policy submissions, and participating in public notice-and-comment legislative processes."
    points = [
        "Active participation in professional industry bodies and chambers.",
        "Drafting researched submissions and engaging in constructive policy debate.",
    ]
    return make_adaptation_question(
        "30_influencing_regulators_advocacy_and_submissions",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_regulatory_lobbying_with_criminal_corruption",
        diagram_spec=diag,
    )


def q31_influencing_owners_reports(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="power")
    
    prompt = (
        f"At the Annual General Meeting of {sc['company']}, executive directors presented the Integrated Annual Report. "
        "How does a business use information contained in its annual financial reports to influence company owners and investors?"
    )
    options = [
        "By transparently presenting financial performance, strategic progress, and governance compliance to sustain investor confidence.",
        "By hiding all operating losses in unauthorized off-balance-sheet shell entities.",
        "By legally forbidding shareholders from questioning executive compensation decisions.",
        "By altering audited cash flow numbers to guarantee artificial share price increases.",
    ]
    correct_idx = 0
    expl = "Annual reports influence owners and potential investors by providing verified financial results, strategic outlooks, and corporate governance compliance, thereby reinforcing capital backing."
    points = [
        "Presents transparent financial statements and strategic performance.",
        "Builds investor trust and secures shareholder approval for future expansion.",
    ]
    return make_adaptation_question(
        "31_influencing_owners_and_investors_annual_reports",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_annual_reporting_with_fraudulent_misrepresentation",
        diagram_spec=diag,
    )


def q32_triple_bottom_line(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="influence")
    
    prompt = (
        f"{sc['company']} incorporates sustainability into its mission statement. "
        "Which three core dimensions constitute the 'Triple Bottom Line' accounting and reporting framework in CAPS Business Studies?"
    )
    options = [
        "People, Planet, and Profit.",
        "Production, Purchasing, and Promotion.",
        "Planning, Politeness, and Parastatals.",
        "Patents, Piracy, and Prosecutions.",
    ]
    correct_idx = 0
    expl = "The Triple Bottom Line framework measures business performance across three vital pillars: social responsibility (People), environmental sustainability (Planet), and financial viability (Profit)."
    points = [
        "Three pillars: People (social equity), Planet (environmental care), Profit (economic return).",
        "Measures full enterprise impact beyond narrow short-term financial accounting.",
    ]
    return make_adaptation_question(
        "32_triple_bottom_line_people_planet_profit",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_triple_bottom_line_with_marketing_ps_or_polc",
        diagram_spec=diag,
    )


def q33_eco_friendly_production(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="influence")
    
    prompt = (
        f"{sc['company']} modified its plant in {sc['city']} to recycle 85% of industrial water and reduce carbon emissions. "
        "How does implementing environmentally friendly production techniques benefit a modern enterprise?"
    )
    options = [
        "It conserves scarce natural resources, reduces regulatory compliance penalties, and creates positive green brand appeal.",
        "It exempts the factory from adhering to the Basic Conditions of Employment Act.",
        "It eliminates all utility water tariffs charged by local municipalities.",
        "It guarantees that competitor firms will be closed down by environmental health inspectors.",
    ]
    correct_idx = 0
    expl = "Green production processes preserve natural resources, lower waste disposal costs, ensure environmental compliance, and attract environmentally conscious consumers and investors."
    points = [
        "Conserves scarce natural resources and reduces factory waste.",
        "Enhances public reputation and mitigates legal/environmental regulatory risk.",
    ]
    return make_adaptation_question(
        "33_environmentally_friendly_production_techniques",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_green_production_exempts_business_from_labour_laws",
        diagram_spec=diag,
    )


def q34_joint_conservation_ventures(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="influence")
    
    prompt = (
        f"{sc['company']} entered into a joint partnership with the Department of Forestry, Fisheries and the Environment to restore wetland ecosystems. "
        "Why do commercial businesses form joint conservation ventures with government bodies?"
    )
    options = [
        "To pool technical expertise and resources for large-scale environmental preservation that neither party could achieve alone.",
        "To privatize public national parks and convert them into private golf estates.",
        "To allow the business to dispose of toxic industrial waste in public waterways without inspection.",
        "To transfer all company employee pension liabilities directly to government treasuries.",
    ]
    correct_idx = 0
    expl = "Joint conservation ventures allow private firms and public agencies to combine resources, technology, and funding to preserve ecosystems, fulfilling corporate social responsibility effectively."
    points = [
        "Combines corporate funding with government regulatory jurisdiction.",
        "Achieves sustainable conservation outcomes and strengthens public-private trust.",
    ]
    return make_adaptation_question(
        "34_joint_conservation_ventures_with_government",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_conservation_partnerships_with_public_park_commercialisation",
        diagram_spec=diag,
    )


def q35_csi_community_projects(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="influence")
    
    prompt = (
        f"In {sc['city']}, {sc['company']} funds local youth coding bootcamps and runs weekly food gardens. "
        "Which statement describes sustainable projects undertaken under Corporate Social Investment (CSI)?"
    )
    options = [
        "Community upliftment initiatives, education bursaries, and healthcare programmes that address local societal needs.",
        "Direct financial donations made to individual political candidates during municipal elections.",
        "Purchasing luxury holiday homes for executive directors under the company expense account.",
        "Printing misleading promotional brochures that exaggerate enterprise turnover figures.",
    ]
    correct_idx = 0
    expl = "Sustainable CSI projects focus on long-term community upliftment, including education, healthcare awareness, poverty alleviation, and youth skills development that empower local residents."
    points = [
        "Invests in education, healthcare, and community infrastructure.",
        "Empowers local communities and improves standard of living sustainably.",
    ]
    return make_adaptation_question(
        "35_csi_programmes_community_upliftment_projects",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_csi_with_partisan_political_donations",
        diagram_spec=diag,
    )


def q36_csi_employee_morale(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="influence")
    
    prompt = (
        f"Staff members at {sc['company']} are given paid leave to volunteer at community shelter clinics. "
        "How do active Corporate Social Investment (CSI) programmes benefit internal human resources?"
    )
    options = [
        "They enhance employee morale, job satisfaction, and pride in working for an ethical organization.",
        "They eliminate the need to provide formal safety equipment on the factory floor.",
        "They automatically replace annual performance evaluations with volunteer attendance.",
        "They permit the enterprise to pay staff below the national statutory minimum wage.",
    ]
    correct_idx = 0
    expl = "Engaging employees in community upliftment projects boosts morale, fosters teamwork, increases organizational loyalty, and attracts skilled talent who value corporate ethics."
    points = [
        "Increases workforce morale and emotional commitment to the company.",
        "Assists in attracting and retaining socially conscious, skilled professionals.",
    ]
    return make_adaptation_question(
        "36_csi_benefits_employee_morale_and_skills_retention",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_csi_replaces_labour_wage_and_safety_obligations",
        diagram_spec=diag,
    )


def q37_csi_reputation_investors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_environmental_adaptation_tree_svg(seed, highlight="influence")
    
    prompt = (
        f"Because of its renowned community upliftment track record, {sc['company']} secured capital from institutional investment funds. "
        "What commercial advantage does a strong CSI reputation offer a business in competitive capital markets?"
    )
    options = [
        "It builds community goodwill, strengthens customer brand loyalty, and attracts ethical institutional investors.",
        "It permits the company to issue shares without registering a formal prospectus with CIPC.",
        "It guarantees that product prices can be tripled without losing any retail customers.",
        "It provides permanent immunity against future South African Revenue Service tax audits.",
    ]
    correct_idx = 0
    expl = "A verified commitment to social responsibility improves corporate image, secures community goodwill, increases customer loyalty, and makes the firm highly attractive to ESG-focused investors."
    points = [
        "Builds customer brand loyalty and positive public goodwill.",
        "Attracts responsible institutional investors seeking ethical investments.",
    ]
    return make_adaptation_question(
        "37_csi_benefits_reputation_investor_attraction_goodwill",
        seed, prompt, options, correct_idx, expl, points,
        "believes_csi_exempts_companies_from_statutory_tax_audits",
        diagram_spec=diag,
    )


def q38_lobbying_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="supervisory")
    
    prompt = (
        "Organisations and business leaders join forces to interact with legislators and government officials to influence public policy. "
        "Which term defines this organised advocacy process?"
    )
    options = [
        "Lobbying, an organised process where businesses attempt to influence government policy, legislation, and regulations.",
        "Whistleblowing, where an employee reports corrupt colleagues to law enforcement.",
        "Counterfeiting, where unauthorized replicas of luxury goods are manufactured.",
        "Industrial picketing, where striking workers demonstrate outside factory gates.",
    ]
    correct_idx = 0
    expl = "Lobbying is an organised process where individuals, businesses, or associations use their influence, data, and advocacy to shape legislation, municipal bylaws, or government policy."
    points = [
        "Organised advocacy process to influence government decisions, legislation, and regulations.",
        "Conducted by groups with shared commercial, social, or economic objectives.",
    ]
    return make_adaptation_question(
        "38_lobbying_definition_and_policy_advocacy",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_lobbying_with_whistleblowing_or_picketing",
        diagram_spec=diag,
    )


def q39_reasons_businesses_lobby(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="supervisory")
    
    prompt = (
        "Why do commercial enterprises and industry trade federations actively lobby supervisory bodies and government departments?"
    )
    options = [
        "To provide practical industry data, influence price ceilings, shape business regulations, and build public trust.",
        "To bypass the South African judicial court system when convicted of criminal offences.",
        "To compel all municipal citizens to purchase products from association members.",
        "To seize physical ownership of public railway tracks and maritime ports.",
    ]
    correct_idx = 0
    expl = "Businesses lobby to ensure regulations (e.g. municipal bylaws, trade tariffs, environmental laws) are commercially workable, protect enterprise sustainability, and advance public-interest solutions."
    points = [
        "Influence policies, prices, and regulations made by supervisory bodies.",
        "Provide industry solutions to emerging challenges and build public trust.",
    ]
    return make_adaptation_question(
        "39_reasons_businesses_lobby_law_and_price_influence",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_lobbying_overrides_constitutional_court_powers",
        diagram_spec=diag,
    )


def q40_hedging_inflation_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="hedging")
    
    prompt = (
        "When inflation threatens to erode the purchasing power of corporate retained earnings, a firm uses financial hedging. "
        "What is the meaning and purpose of 'hedging against inflation' in Business Studies?"
    )
    options = [
        "Investing surplus enterprise funds into assets whose market value grows at a faster rate than inflation to spread risk.",
        "Hiding physical cash inside private corporate executive safes to evade bank fees.",
        "Purchasing speculative lotto tickets using company operational reserves.",
        "Stopping all marketing expenditures to keep bank account balances completely static.",
    ]
    correct_idx = 0
    expl = "Hedging against inflation is a risk-reduction strategy where surplus funds are invested in appreciating assets (e.g. gold, property, bonds) so that capital growth outpaces currency depreciation."
    points = [
        "Financial method to reduce risk when facing rising price inflation.",
        "Invests surplus capital into assets that grow faster than the inflation rate.",
    ]
    return make_adaptation_question(
        "40_hedging_against_inflation_definition_and_risk_spreading",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_hedging_with_cash_hoarding_or_speculation",
        diagram_spec=diag,
    )


def q41_hedging_vehicles_gold_property(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="hedging")
    
    prompt = (
        "In standard South African practice, which tangible assets or financial instruments are commonly used by businesses to hedge against inflation?"
    )
    options = [
        "Gold, oil, commercial property, and government-backed bonds.",
        "Perishable farm produce, fashion garments, and short-dated milk products.",
        "Unregistered lottery tickets and casual sports betting vouchers.",
        "Consumer personal identity cards and expired driver's licences.",
    ]
    correct_idx = 0
    expl = "CAPS highlights precious metals (gold), scarce commodities (oil), prime real estate (property), and interest-bearing bonds as premier hedging assets with intrinsic value that withstand inflation."
    points = [
        "Investment in assets with intrinsic value: gold, oil, property, and bonds.",
        "Preserves capital value from currency devaluation over the long term.",
    ]
    return make_adaptation_question(
        "41_hedging_vehicles_gold_oil_property_bonds",
        seed, prompt, options, correct_idx, expl, points,
        "suggests_perishable_inventory_as_inflation_hedging_vehicles",
        diagram_spec=diag,
    )


def q42_bargaining_sessions_unions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="bargaining")
    
    prompt = (
        "Management and recognised trade union representatives convene for structured collective bargaining sessions. "
        "What is the primary objective of these management-union bargaining sessions?"
    )
    options = [
        "To negotiate wages and working conditions transparently and reach a win-win agreement that prevents strikes.",
        "To intimidate shop stewards and eliminate all employee workplace rights.",
        "To draft secret agreements that deceive company shareholders regarding actual production costs.",
        "To force employees to accept unconditional pay cuts without discussion.",
    ]
    correct_idx = 0
    expl = "Bargaining sessions aim to achieve a mutually beneficial 'win-win' compromise between employer expectations and worker demands, safeguarding productivity and preventing damaging industrial action."
    points = [
        "Structured negotiation between employers and trade union representatives.",
        "Aims for a win-win compromise to protect worker rights and avert strike action.",
    ]
    return make_adaptation_question(
        "42_bargaining_sessions_management_unions_win_win",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_bargaining_sessions_are_one_sided_intimidation",
        diagram_spec=diag,
    )


def q43_negotiation_training_prevention(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="bargaining")
    
    prompt = (
        "Why must businesses ensure their management representatives are thoroughly trained and skilled in collective negotiation?"
    )
    options = [
        "Skilled negotiators articulate proposals calmly, establish trust, and defuse impasses before they trigger costly labour strikes.",
        "Trained negotiators can use legal loopholes to cancel employee annual leave entitlements.",
        "Negotiators are trained to fabricate false company financial losses to defeat wage demands.",
        "It eliminates the legal requirement to recognize registered trade unions under the LRA.",
    ]
    correct_idx = 0
    expl = "Professional negotiation skills enable representatives to communicate with transparency and respect, finding common ground and preventing costly workplace disruptions and lost productivity."
    points = [
        "Ensures representatives communicate effectively and manage high-pressure talks.",
        "Prevents misunderstanding and avoids disruptive, costly strike actions.",
    ]
    return make_adaptation_question(
        "43_negotiation_training_to_prevent_strike_disruptions",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_professional_negotiation_with_bad_faith_bargaining",
        diagram_spec=diag,
    )


def q44_supervisory_bodies_compliance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="supervisory")
    
    prompt = (
        "In South Africa, various statutory councils and supervisory bodies regulate industries. "
        "Why is it in the best interest of businesses to actively adhere to the guidelines and codes of supervisory bodies?"
    )
    options = [
        "Non-compliance risks heavy statutory fines, loss of operating licences, and severe reputational damage.",
        "Adhering to codes guarantees that the enterprise is exempt from paying corporate income tax.",
        "Supervisory bodies pay monthly subsidies directly to compliant private companies.",
        "Supervisory compliance prevents employees from resigning to join competitor firms.",
    ]
    correct_idx = 0
    expl = "Supervisory bodies ensure fair trade, safety, and ethical conduct. Non-compliance jeopardizes the business's operating licences, incurs substantial legal sanctions, and destroys customer trust."
    points = [
        "Ensures the business maintains valid legal operating licences.",
        "Prevents punitive fines, legal sanctions, and consumer boycotts.",
    ]
    return make_adaptation_question(
        "44_influencing_supervisory_bodies_and_regulators",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_regulatory_compliance_grants_tax_immunity",
        diagram_spec=diag,
    )


def q45_networking_definition_goals(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="power")
    
    prompt = (
        "Entrepreneurs and business leaders regularly attend industry breakfasts and trade symposiums. "
        "Which statement defines 'networking' and its primary operational goal in Business Studies?"
    )
    options = [
        "A coordinated activity where people with similar objectives meet to exchange ideas, discover best practices, and develop valuable commercial leads.",
        "A software protocol used exclusively to connect office printers via ethernet cables.",
        "An agreement between retail stores to fix identical shelf prices to eliminate competition.",
        "A statutory requirement where companies must disclose trade secrets to rival executives.",
    ]
    correct_idx = 0
    expl = "Networking is a coordinated activity where professionals meet to share information, identify new market trends, acquire business leads, and benchmark operational best practices."
    points = [
        "Coordinated activity where people with common objectives share information.",
        "Goals: acquire new leads, identify best practices, and establish strategic contacts.",
    ]
    return make_adaptation_question(
        "45_networking_definition_and_core_goals",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_business_networking_with_hardware_cabling_or_collusion",
        diagram_spec=diag,
    )


def q46_formal_networking_chambers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="power")
    
    prompt = (
        "A manufacturing business registers as an active corporate member of the South African Chamber of Commerce and Industry (SACCI). "
        "What form of networking does this represent, and what is its primary benefit?"
    )
    options = [
        "Formal networking, providing access to organized business delegations, policy advocacy, and verified commercial trade leads.",
        "Informal networking, where colleagues socialize casually at weekend sporting events.",
        "Digital social networking, consisting entirely of anonymous consumer product review forums.",
        "Illegal collusion, where competing manufacturers manipulate tender bidding prices.",
    ]
    correct_idx = 0
    expl = "Chambers of business, commerce, and industry represent formal networking structures that provide members with trade advocacy, official overseas trade missions, and high-level commercial partnerships."
    points = [
        "Formal networking via established chambers of commerce and industry.",
        "Provides official representation, collective bargaining power, and credible business leads.",
    ]
    return make_adaptation_question(
        "46_formal_networking_chambers_of_commerce",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_formal_chamber_networking_with_informal_socializing",
        diagram_spec=diag,
    )


def q47_informal_digital_networking(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="power")
    
    prompt = (
        "Business owners often build professional rapport while playing golf, attending charity functions, or participating in professional LinkedIn groups. "
        "How do informal and digital networking channels assist modern entrepreneurs?"
    )
    options = [
        "They offer flexible, cost-effective ways to establish trusted personal relationships and discover emerging market trends quickly.",
        "They legally replace the requirement to sign formal commercial sales contracts.",
        "They permit company directors to conduct business without maintaining tax records.",
        "They guarantee immediate funding from commercial venture capital institutions.",
    ]
    correct_idx = 0
    expl = "Informal (e.g. social, sports events) and digital platforms allow entrepreneurs to build rapport in relaxed settings and rapidly exchange industry insights at very low operational cost."
    points = [
        "Builds interpersonal trust in less rigid, accessible settings.",
        "Enables rapid discovery of new business ideas and industry opportunities.",
    ]
    return make_adaptation_question(
        "47_informal_and_digital_networking_platforms",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_informal_networking_overrides_legal_contract_formalities",
        diagram_spec=diag,
    )


def q48_power_relationships_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="power")
    
    prompt = (
        "During commercial negotiations, a well-established company with vast cash reserves commands better credit terms than a fledgling start-up. "
        "What does the concept of 'power relations' describe in Business Studies?"
    )
    options = [
        "A measure of a business's ability to influence and control its environment and the behaviour of other market players.",
        "The electrical wattage consumed by heavy industrial manufacturing equipment.",
        "The dictatorial authority of a factory foreman over junior apprentice staff.",
        "The legal authority of the Competition Tribunal to dissolve public companies.",
    ]
    correct_idx = 0
    expl = "Power relations measure the relative leverage and authority a business possesses to influence partners, dictate favorable trade terms, and shape market dynamics within its industry."
    points = [
        "Measures a business's capability to control its environment and influence others.",
        "Determines transaction leverage, credit accessibility, and industry status.",
    ]
    return make_adaptation_question(
        "48_power_relationships_definition_and_market_leverage",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_power_relations_with_electrical_power_or_dictatorship",
        diagram_spec=diag,
    )


def q49_forming_power_relations_investors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="power")
    
    prompt = (
        f"{sc['company']} invited a highly respected industrial financier to join its board of directors. "
        "How does the persuasion and involvement of large investors build powerful relationships for a business?"
    )
    options = [
        "It enhances the company's reputation, facilitates easier credit access from banks, and secures favorable terms from suppliers.",
        "It guarantees that the enterprise is permanently shielded from all municipal rates and taxes.",
        "It allows executive directors to convert corporate funds into private personal assets.",
        "It eliminates all competition by making it illegal for rivals to operate in the same city.",
    ]
    correct_idx = 0
    expl = "Influential investors bring prestige, strategic counsel, and credibility. Their presence on the board reassures lenders and suppliers, granting the firm superior bargaining power and financial leverage."
    points = [
        "Attracting powerful investors boosts market reputation and prestige.",
        "Unlocks easier credit terms, supplier discounts, and high-level strategic advice.",
    ]
    return make_adaptation_question(
        "49_forming_power_relations_large_investors_board_seats",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_investors_grant_immunity_from_municipal_taxes",
        diagram_spec=diag,
    )


def q50_company_representatives_persuasion(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_ADAPTATION_SCENARIOS)
    diag = build_lobbying_and_power_relations_model_svg(seed, highlight="power")
    
    prompt = (
        f"{sc['company']} recruits a persuasive, charismatic senior executive to represent the firm at international investor roadshows. "
        "Why is the role of company representatives vital in establishing influential power relationships?"
    )
    options = [
        "Investors make capital allocation decisions based heavily on the representative's credibility, communication style, and persuasive power.",
        "Company representatives have the legal right to sign municipal zoning approvals unilaterally.",
        "The representative's signature replaces the need to submit audited financial statements to SARS.",
        "Having a representative exempts the enterprise from complying with the Broad-Based Black Economic Empowerment (B-BBEE) Act.",
    ]
    correct_idx = 0
    expl = "Company representatives act as the public face and voice of the firm. Their personality, professional reputation, and persuasive communication directly influence investor confidence and strategic partnership commitments."
    points = [
        "Investors and partners judge enterprise credibility through representative's professionalism.",
        "Strong persuasion skills and charisma secure vital capital backing and strategic alliances.",
    ]
    return make_adaptation_question(
        "50_company_representatives_persuasion_and_image",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_representatives_hold_statutory_municipal_powers",
        diagram_spec=diag,
    )


# ---------------------------------------------------------------------------
# Registry Export for Archetypes 26-50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_direct_influence_concept_and_mechanisms": q26_direct_influence_concept,
    "27_flexible_rd_for_changing_market_conditions": q27_flexible_rd_conditions,
    "28_influencing_suppliers_via_long_term_fixed_contracts": q28_influencing_suppliers_contracts,
    "29_influencing_customers_creating_demand_and_switching": q29_influencing_customers_demand,
    "30_influencing_regulators_advocacy_and_submissions": q30_influencing_regulators_advocacy,
    "31_influencing_owners_and_investors_annual_reports": q31_influencing_owners_reports,
    "32_triple_bottom_line_people_planet_profit": q32_triple_bottom_line,
    "33_environmentally_friendly_production_techniques": q33_eco_friendly_production,
    "34_joint_conservation_ventures_with_government": q34_joint_conservation_ventures,
    "35_csi_programmes_community_upliftment_projects": q35_csi_community_projects,
    "36_csi_benefits_employee_morale_and_skills_retention": q36_csi_employee_morale,
    "37_csi_benefits_reputation_investor_attraction_goodwill": q37_csi_reputation_investors,
    "38_lobbying_definition_and_policy_advocacy": q38_lobbying_definition,
    "39_reasons_businesses_lobby_law_and_price_influence": q39_reasons_businesses_lobby,
    "40_hedging_against_inflation_definition_and_risk_spreading": q40_hedging_inflation_definition,
    "41_hedging_vehicles_gold_oil_property_bonds": q41_hedging_vehicles_gold_property,
    "42_bargaining_sessions_management_unions_win_win": q42_bargaining_sessions_unions,
    "43_negotiation_training_to_prevent_strike_disruptions": q43_negotiation_training_prevention,
    "44_influencing_supervisory_bodies_and_regulators": q44_supervisory_bodies_compliance,
    "45_networking_definition_and_core_goals": q45_networking_definition_goals,
    "46_formal_networking_chambers_of_commerce": q46_formal_networking_chambers,
    "47_informal_and_digital_networking_platforms": q47_informal_digital_networking,
    "48_power_relationships_definition_and_market_leverage": q48_power_relationships_definition,
    "49_forming_power_relations_large_investors_board_seats": q49_forming_power_relations_investors,
    "50_company_representatives_persuasion_and_image": q50_company_representatives_persuasion,
}

SUBSKILLS_26_50 = list(BUILDERS_26_50.keys())

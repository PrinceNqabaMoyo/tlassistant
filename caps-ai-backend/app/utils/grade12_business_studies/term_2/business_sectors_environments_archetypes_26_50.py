"""Grade 12 Business Studies Term 2 Topic 5: Business sectors & their environments.
Archetypes 26–50: Market/Macro Challenges, Sector-Specific Environmental Dynamics, and Master Synthesis.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict

from .business_sectors_environments_common import (
    ENTERPRISE_SECTORS_BANK,
    build_extent_of_control_concentric_rings_svg,
    build_intersectoral_supply_chain_flow_svg,
    build_three_sectors_three_environments_matrix_svg,
    make_6pillar_question,
)


def gen_26_market_challenge_trade_union_collective_action(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"A registered trade union representing workers at {ent['company']} declares a wage deadlock and threatens protected strike action.\n\n"
        f"Why is trade union collective bargaining classified as a market environment challenge, and how should management respond?"
    )

    correct = (
        "Trade unions operate outside the firm as autonomous employee representative bodies (market environment); "
        "management exercises limited control/influence by negotiating in good faith at Bargaining Councils and resolving grievances via CCMA conciliation."
    )
    distractors = [
        "Trade unions are internal divisions belonging to the micro environment; management has full control to disband them by memo.",
        "Trade unions are macro-environmental forces with zero control; management should wait passively without communicating.",
        "Management should dismiss all union members immediately without procedural hearings under the Labour Relations Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Trade unions are external market stakeholders. While management cannot command the union unilaterally (no full control), "
        "it exercises influence through structured collective bargaining, proactive engagement, and mutual dispute resolution."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s2_e2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Market Challenge: Trade Union Bargaining & Strike Risk",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="26_market_challenge_trade_union_collective_action",
        misconception_tag="misclassifying_trade_unions_as_internal_micro_divisions",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_27_market_challenge_civil_society_and_regulators(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"An environmental non-governmental organization (NGO) launches a public campaign accusing {ent['company']} "
        f"of excessive industrial packaging waste and organizing a consumer boycott.\n\n"
        f"What strategic market-environment countermeasure should the enterprise execute to address civil society scrutiny?"
    )

    correct = (
        "Engage in transparent bilateral dialogue with the NGO, accelerate eco-friendly packaging redesigns, "
        "publish independent sustainability audit reports, and partner with community recycling cooperatives."
    )
    distractors = [
        "Infiltrate the NGO with private military contractors to destroy their offices and silence public criticism.",
        "Petition the Minister of Finance to declare all non-profit environmental charities completely illegal.",
        "Ignore the campaign completely and increase industrial packaging thickness by 50%.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Civil society organizations and consumer watchdogs operate in the market environment. Businesses maintain credibility and influence "
        "through proactive stakeholder engagement, authentic policy reforms, and transparent corporate social responsibility."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s3_e2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Market Challenge: Civil Society & Watchdog Scrutiny",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="27_market_challenge_civil_society_and_regulators",
        misconception_tag="underestimating_civil_society_market_influence",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_28_macro_challenge_political_instability_and_policy(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"National policy uncertainty regarding mining land rights and industrial export tariffs dampens investor sentiment for {ent['company']}.\n\n"
        f"Why is political uncertainty classified as a macro-environment challenge, and how must businesses navigate it?"
    )

    correct = (
        "Political decisions and state policies are national macro forces over which businesses have zero control; "
        "firms must engage in policy advocacy through organized business chambers (e.g. Business Unity South Africa), diversify export markets, and conduct risk scenario planning."
    )
    distractors = [
        "Political policies are internal micro decisions; management has full control to rewrite parliamentary statutes.",
        "Political instability is a market force; management can influence political outcomes by refusing to sell goods to voters.",
        "Businesses can overturn national legislation by issuing internal company disciplinary warnings to politicians.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Political and policy forces belong to the macro environment (the 'P' in PESTLE). Individual enterprises cannot dictate government policy, "
        "so they must participate in collective business chambers, diversify geographical operations, and prepare contingency strategies."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="macro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Macro Challenge: Political Uncertainty & Policy Shifts",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="28_macro_challenge_political_instability_and_policy",
        misconception_tag="misjudging_business_authority_over_political_macro_forces",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_29_macro_challenge_economic_inflation_and_interest(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Surging national consumer price inflation (CPI at 7.2%) prompts the Reserve Bank to hike commercial interest rates, "
        f"raising borrowing costs and reducing consumer disposable income for {ent['company']}.\n\n"
        f"What adaptive financial strategy can {ent['company']} adopt to survive these uncontrollable economic macro forces?"
    )

    correct = (
        "Reduce high-interest debt leverage, hedge foreign currency transactions, optimize operational cost efficiencies, "
        "and introduce affordable value-tier product options for cash-strapped consumers."
    )
    distractors = [
        "Issue an internal company decree demanding that the Governor of the Reserve Bank cut interest rates to 0%.",
        "Refuse to pay interest to commercial lenders and seize bank branch properties.",
        "Increase employee wages by 100% to offset inflation without adjusting product prices.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Inflation and interest rates are macro-economic factors (the 'E' in PESTLE) with zero enterprise control. "
        "Businesses survive by de-leveraging debt, controlling operating expenses, hedging volatile inputs, and offering value-tier offerings."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="macro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Macro Challenge: Inflation, Interest Rates & Currency Volatility",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="29_macro_challenge_economic_inflation_and_interest",
        misconception_tag="assuming_companies_can_dictate_macro_monetary_policy",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_30_macro_challenge_socio_economic_unemployment_poverty(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Pervasive poverty, youth unemployment, and petty crime in surrounding peri-urban communities depress retail demand for {ent['company']}.\n\n"
        f"How does this socio-economic macro environment reality shape strategic business planning?"
    )

    correct = (
        "It forces businesses to develop pack sizes suited to daily cash budgets (spaza pack sizes), invest in targeted CSI skills training "
        "to expand employability, and absorb higher overheads for commercial security protection."
    )
    distractors = [
        "It allows businesses to reduce selling prices to zero and operate without earning any revenue.",
        "It grants the enterprise complete exemption from the Occupational Health and Safety Act.",
        "It requires businesses to relocate all physical assets out of the African continent permanently.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Socio-economic factors (the 'S' in PESTLE) define market purchasing power and operational stability. "
        "Businesses adapt by innovating affordable micro-portion offerings, investing in community development, and managing security risks."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="macro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Macro Challenge: Socio-Economic Inequality & Poverty",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="30_macro_challenge_socio_economic_unemployment_poverty",
        misconception_tag="failing_to_adapt_product_portfolios_to_socio_economic_realities",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_31_macro_challenge_technological_disruption_and_4ir(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Rapid advancements in artificial intelligence, cloud automation, and 4IR technologies threaten {ent['company']}'s legacy business model.\n\n"
        f"Why is 4IR technological advancement considered a macro-environment force, and how should {ent['company']} respond?"
    )

    correct = (
        "Technological disruption occurs globally at a pace beyond any single company's control; businesses must proactively embrace digital transformation, "
        "automate repetitive operations, and reskill employees for modern digital workflows."
    )
    distractors = [
        "Technology is a micro environment factor; management can permanently ban cloud computing across the Southern African development community.",
        "Technology is an uncontrollable force that businesses should ignore completely until competitor firms fail.",
        "Companies should petition parliament to declare all internet fiber cables illegal in commercial centers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Technological innovation (the 'T' in PESTLE) is a macro driver that transforms entire industries. Companies cannot halt innovation; "
        "they must adapt by investing in R&D, adopting digital platforms, and retraining staff."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="macro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Macro Challenge: Technological Disruption & 4IR Automation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="31_macro_challenge_technological_disruption_and_4ir",
        misconception_tag="ignoring_global_technological_disruption_pressures",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_32_macro_challenge_legal_statutory_compliance(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Parliament enacts new amendments to the Consumer Protection Act (CPA) and National Credit Act (NCA) increasing administrative disclosure requirements.\n\n"
        f"How should {ent['company']} manage this legal macro-environment force, given that it exercises zero control over parliamentary enactments?"
    )

    correct = (
        "Establish an internal legal compliance audit division, redraft consumer contracts into plain language, "
        "train sales and credit staff on the new amendments, and update computerized POS disclosures."
    )
    distractors = [
        "Refuse to comply with the legislation and instruct security to bar statutory inspectors from commercial premises.",
        "Dissolve the corporate board of directors and operate without a formal business registration.",
        "Sue the National Consumer Tribunal in international commercial courts for loss of corporate revenue.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Legal forces (the 'L' in PESTLE) are non-negotiable statutory mandates. Since businesses cannot alter Acts of Parliament, "
        "they must adapt their internal micro policies, redraft contracts, and train staff to ensure seamless legal compliance."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="macro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Macro Challenge: Legal Mandates & Statutory Compliance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="32_macro_challenge_legal_statutory_compliance",
        misconception_tag="assuming_companies_can_opt_out_of_statutory_legislation",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_33_macro_challenge_environmental_loadshedding_climate(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Persistent national electricity grid loadshedding and municipal water supply cuts disrupt {ent['company']}'s manufacturing operations.\n\n"
        f"Which strategic adaptation enables the business to withstand these environmental and infrastructural macro-environment challenges?"
    )

    correct = (
        "Invest in on-site commercial rooftop solar PV installations with battery energy storage systems, "
        "install rainwater harvesting tanks and boreholes, and reschedule high-energy factory processes during off-peak windows."
    )
    distractors = [
        "Instruct factory machine operators to operate heavy assembly lines by hand without electricity.",
        "Refuse to pay all corporate taxes until the national power utility guarantees uninterrupted 24-hour supply.",
        "Close all domestic production facilities and import 100% of finished commodities from overseas competitors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Infrastructural and climate challenges (the 'E' in PESTLE) require defensive adaptation. Since firms cannot repair the national grid, "
        "they build resilience through renewable solar energy, battery storage, water harvesting, and operational schedule optimization."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="macro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Macro Challenge: Loadshedding, Climate & Infrastructure Deficits",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="33_macro_challenge_environmental_loadshedding_climate",
        misconception_tag="treating_infrastructure_disruptions_as_hopeless_and_unmanageable",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_34_primary_sector_micro_challenges(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']}'s primary division ({ent['primary_division']}) experiences an underground rockfall due to neglected safety maintenance.\n\n"
        f"Which micro-environmental intervention must management immediately execute to address this primary-sector operational hazard?"
    )

    correct = (
        "Enforce strict Mine Health and Safety Act protocols, overhaul shaft support structures, and retrain underground teams "
        "in emergency hazard identification."
    )
    distractors = [
        "Petition the Minister of Mineral Resources to abolish all mining safety regulations.",
        "Increase export bullion sales prices by 50% on international commodities markets.",
        "Blame international commodity buyers for the physical underground rockfall.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Operational safety in primary extraction is an internal micro responsibility. Management exercises full control to enforce OHS standards, "
        "maintain geological support structures, and train personnel."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s1_e1", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Primary Sector: Internal Micro Safety Challenges",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="34_primary_sector_micro_challenges",
        misconception_tag="externalizing_internal_mine_safety_failures",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_35_primary_sector_market_challenges(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"In the primary agricultural/mining market, global commodity trading desks suddenly slash buying prices for {ent['company']}'s raw output.\n\n"
        f"How can a primary sector enterprise use its limited market influence to mitigate volatile commodity buyer pricing?"
    )

    correct = (
        "Enter into forward price hedging contracts on futures exchanges to lock in guaranteed selling prices, "
        "or form marketing cooperatives with fellow producers to negotiate collective volume supply terms."
    )
    distractors = [
        "Pass an internal company resolution ordering the London Metal Exchange to double global market prices.",
        "Cease all commercial transactions and store perishable crops indefinitely in open-air fields without refrigeration.",
        "Sue all foreign commodity buyers for common law breach of commercial ethics.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Primary commodity producers are typically price-takers in market environments. They exercise market influence through forward contracts, "
        "commodity hedging, and agricultural producer cooperatives that enhance collective bargaining power."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s1_e2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Primary Sector: Market Volatility & Commodity Hedging",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="35_primary_sector_market_challenges",
        misconception_tag="assuming_primary_producers_can_unilaterally_fix_global_commodity_prices",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_36_primary_sector_macro_challenges(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"The Department of Forestry, Fisheries and the Environment (DFFE) revises commercial catch and water-use quotas by 30% across the primary sector.\n\n"
        f"Why is statutory quota revision a macro-environment challenge, and how should {ent['company']}'s primary division adapt?"
    )

    correct = (
        "Statutory environmental regulations are sovereign legal mandates (zero control); the firm must adapt through sustainable yield harvesting, "
        "optimizing value-add processing per unit, and participating in statutory public notice consultation periods."
    )
    distractors = [
        "Environmental quotas are internal micro rules; the company's chief executive can legally ignore them without penalty.",
        "Quota revisions are competitor marketing actions; the company should run promotional discounts in retail malls.",
        "The company should deploy fishing trawlers into military combat zones to avoid domestic quota inspections.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Government quotas and environmental laws are macro mandates. Primary enterprises must comply, improve resource efficiency, "
        "and maximize the commercial value extracted from each permitted unit of raw material."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s1_e3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Primary Sector: Macro Regulatory Quotas & Resource Adaptation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="36_primary_sector_macro_challenges",
        misconception_tag="treating_statutory_resource_quotas_as_optional_guidelines",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_37_secondary_sector_micro_challenges(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"In {ent['company']}'s secondary manufacturing division ({ent['secondary_division']}), quality audits reveal a 12% product defect rate.\n\n"
        f"What micro-environmental management intervention will rectify this manufacturing quality failure?"
    )

    correct = (
        "Implement Total Quality Management (TQM) principles, calibrate manufacturing machinery, retrain quality inspectors, "
        "and enforce automated in-line defect detection sensors."
    )
    distractors = [
        "Petition parliament to lower consumer safety standards under the Consumer Protection Act.",
        "Sell the defective products to schools at double the normal retail price without disclosure.",
        "Order factory workers to hide defective goods in storage basements to conceal them from auditors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Manufacturing defect rates and production engineering belong to the micro environment. Leadership exercises full control to institute "
        "Total Quality Management (TQM), calibrate assembly systems, and enforce rigorous quality assurance."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s2_e1", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Secondary Sector: Internal Micro Quality & TQM Interventions",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="37_secondary_sector_micro_challenges",
        misconception_tag="seeking_external_scapegoats_for_internal_manufacturing_defects",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_38_secondary_sector_market_challenges(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"In the secondary manufacturing sector, {ent['company']} faces competition from subsidized, low-cost foreign manufactured imports.\n\n"
        f"What strategic market-environment countermeasure should the secondary enterprise deploy?"
    )

    correct = (
        "Emphasize the 'Proudly South African' certified local quality, offer rapid customized after-sales technical support, "
        "and build collaborative supply agreements with domestic industrial buyers."
    )
    distractors = [
        "Physically blockade South African commercial harbors with private security trucks.",
        "Order company accountants to declare bankruptcy on a weekly basis to confuse foreign competitors.",
        "Demand that South African consumers be legally arrested if they purchase foreign-branded items.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "To compete against cheap foreign manufactured imports, domestic manufacturers leverage market influence: emphasizing local provenance, "
        "faster delivery lead times, superior after-sales support, and customized product batches."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s2_e2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Secondary Sector: Market Competition from Imported Goods",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="38_secondary_sector_market_challenges",
        misconception_tag="overlooking_local_differentiation_advantages_in_manufacturing",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_39_secondary_sector_macro_challenges(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"South Africa implements strict carbon tax legislation penalizing high-emissions industrial factories in the secondary sector.\n\n"
        f"Given that {ent['company']} has zero control over national tax statutes, what is the required macro adaptation strategy?"
    )

    correct = (
        "Transition factory boilers from coal to biomass/solar thermal, implement energy-efficient variable-speed drives, "
        "and claim statutory energy-efficiency tax rebates under Section 12L of the Income Tax Act."
    )
    distractors = [
        "Falsify annual factory smoke emissions data and bribe municipal environmental inspectors.",
        "Shut down all factory operations permanently and burn all corporate records.",
        "Instruct factory machine operators to hold their breath to reduce factory carbon emissions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Carbon taxes represent macro environmental/legal mandates. Manufacturing enterprises adapt by modernizing production technology, "
        "transitioning to clean energy, reducing carbon emissions, and claiming statutory energy-efficiency incentives."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s2_e3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Secondary Sector: Macro Carbon Taxation & Clean Energy Transition",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="39_secondary_sector_macro_challenges",
        misconception_tag="attempting_illegal_tax_evasion_instead_of_clean_technology_adaptation",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_40_tertiary_sector_micro_challenges(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Customer satisfaction audits in {ent['company']}'s tertiary retail/service division ({ent['tertiary_division']}) reveal frequent staff burnout and rude client interactions.\n\n"
        f"Which micro-environmental management action directly addresses this service delivery breakdown?"
    )

    correct = (
        "Implement front-line customer service excellence training, institute realistic shift rotation schedules to prevent burnout, "
        "and establish a performance-linked customer satisfaction bonus scheme."
    )
    distractors = [
        "Lobby the Competition Commission to ban customers from shopping at competitor retail stores.",
        "Prohibit customers from returning defective merchandise under the Consumer Protection Act.",
        "Reduce staff salaries by 50% whenever a negative online customer review is posted.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Service quality in the tertiary sector depends entirely on internal human capital (micro environment). Management exercises full control "
        "over staff recruitment, service training, workload management, and customer care incentives."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s3_e1", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Tertiary Sector: Internal Micro Service Quality & Staff Burnout",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="40_tertiary_sector_micro_challenges",
        misconception_tag="blaming_customers_for_internal_service_burnout",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_41_tertiary_sector_market_challenges(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Online e-commerce platforms and digital aggregators disrupt {ent['company']}'s physical tertiary retail showrooms.\n\n"
        f"How should the tertiary enterprise leverage its market influence to counter digital retail disruption?"
    )

    correct = (
        "Develop an omnichannel retail model integrating seamless online shopping with experiential brick-and-mortar showrooms, "
        "offering click-and-collect convenience and personalized customer consultations."
    )
    distractors = [
        "Petition parliament to switch off the national public internet to protect physical shopping malls.",
        "Sandalize competitor e-commerce servers using unauthorized digital malware attacks.",
        "Close all retail operations and convert retail staff into underground gold miners.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "In the tertiary market environment, traditional retailers compete against digital platforms by creating omnichannel experiences: "
        "combining e-commerce convenience with experiential in-store customer advisory, click-and-collect, and superior after-sales service."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s3_e2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Tertiary Sector: Market Disruption & Omnichannel Strategies",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="41_tertiary_sector_market_challenges",
        misconception_tag="failing_to_integrate_physical_and_digital_retail_channels",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_42_tertiary_sector_macro_challenges(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"The Protection of Personal Information Act (POPIA) introduces stringent statutory data privacy obligations "
        f"for tertiary service and retail enterprises collecting customer data.\n\n"
        f"What is the required macro compliance strategy for {ent['company']}'s tertiary division?"
    )

    correct = (
        "Appoint a registered Information Officer, update customer consent forms, encrypt customer databases, "
        "and establish strict data breach reporting protocols complying with the Information Regulator."
    )
    distractors = [
        "Sell customer credit card records to overseas marketing firms before POPIA takes statutory effect.",
        "Refuse to collect customer payment receipts to avoid generating any electronic data.",
        "Petition the CCMA to declare privacy regulations an unfair labor practice.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "POPIA is a legal macro mandate governing data privacy in the tertiary sector. Service firms must adapt by appointing Information Officers, "
        "securing customer data architectures, and ensuring transparent consumer consent."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s3_e3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Tertiary Sector: Macro Data Privacy & POPIA Compliance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="42_tertiary_sector_macro_challenges",
        misconception_tag="treating_popia_data_privacy_as_optional_for_retailers",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_43_strategic_environmental_scanning_process(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} institutes a continuous environmental scanning protocol across its business operations.\n\n"
        f"What is the strategic objective of environmental scanning, and what methodology should management follow?"
    )

    correct = (
        "To systematically identify internal strengths/weaknesses and detect emerging external market opportunities/threats (PESTLE & Porter's), "
        "allowing the business to formulate proactive strategies before environmental changes cause operational crises."
    )
    distractors = [
        "To spy on competitor executives' personal private telephone conversations using unauthorized wiretaps.",
        "To generate artificial revenue figures to deceive institutional commercial lenders and credit rating agencies.",
        "To predict the precise daily winning numbers in national gaming lotteries.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Environmental scanning is the systematic collection and analysis of information about the micro, market, and macro environments. "
        "It enables leadership to forecast changes, identify trends, mitigate threats, and seize commercial opportunities."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Strategic Environmental Scanning Process",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="43_strategic_environmental_scanning_process",
        misconception_tag="viewing_environmental_scanning_as_mere_industrial_espionage",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_44_formulating_micro_mitigation_strategies(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} identifies internal operational weaknesses: high defect rates, low staff morale, and poor debtor collection.\n\n"
        f"Which comprehensive management action plan properly leverages the enterprise's full control over the micro environment?"
    )

    correct = (
        "Implement Total Quality Management (TQM) across production, introduce performance-based employee incentives with democratic leadership, "
        "and overhaul credit control policies to enforce 30-day payment cycles."
    )
    distractors = [
        "Wait for national economic inflation to decline to 2% and hope competitor companies experience equal defect rates.",
        "Lobby the Minister of Mineral Resources to bail out the company with unconditional state treasury subsidies.",
        "Terminate all employees and replace human operations with non-functional cardboard mockups.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Because management has full control over the micro environment, addressing internal weaknesses requires proactive leadership: "
        "instituting TQM, improving employee engagement, aligning workflows, and overhauling financial credit policies."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="micro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Formulating Micro-Environment Action Plans",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="44_formulating_micro_mitigation_strategies",
        misconception_tag="adopting_passive_stances_toward_internal_micro_weaknesses",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_45_formulating_market_mitigation_strategies(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} faces aggressive competitor advertising, intermediary demands for higher rebates, and single-source supplier price hikes.\n\n"
        f"Which strategic package effectively mobilizes the firm's limited control/influence within the market environment?"
    )

    correct = (
        "Differentiate brand identity through exceptional customer experience, establish direct-to-consumer digital sales channels, "
        "and onboard alternative certified suppliers through dual sourcing to dilute vendor leverage."
    )
    distractors = [
        "Issue an executive ultimatum to competitor companies demanding that they surrender their customer databases.",
        "Refuse to sell products to retail customers who do not sign 10-year exclusive loyalty contracts.",
        "Demand that the South African Police Service arrest retail supermarket buyers who ask for volume discounts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "In the market environment, firms exert influence by differentiating products, establishing direct sales channels to bypass intermediaries, "
        "and securing alternative suppliers to eliminate single-source dependency."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s2_e2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Formulating Market-Environment Tactical Strategies",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="45_formulating_market_mitigation_strategies",
        misconception_tag="resorting_to_unrealistic_coercion_in_market_negotiations",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_46_formulating_macro_adaptation_strategies(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} confronts severe macroeconomic headwinds: currency volatility, loadshedding blackouts, and tightening credit laws.\n\n"
        f"Which adaptation framework correctly reflects strategic management in a zero-control macro environment?"
    )

    correct = (
        "Install renewable solar PV generation with battery storage, hedge foreign exchange exposure through forward currency contracts, "
        "and adapt retail credit models to comply with the National Credit Act."
    )
    distractors = [
        "Command the South African Reserve Bank to fix the rand exchange rate at 1:1 against the US dollar.",
        "Refuse to comply with all environmental and credit legislation until the national economy improves.",
        "Shut down all commercial trading and wait for the macro environment to eliminate all business risks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "In the macro environment, zero control dictates adaptation rather than resistance. Successful firms install private renewable power, "
        "hedge exchange rates, and align operational practices with statutory mandates."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="macro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Formulating Macro Adaptation & Resilience Strategies",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="46_formulating_macro_adaptation_strategies",
        misconception_tag="attempting_to_control_the_uncontrollable_macro_forces",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_47_evaluating_cross_sectoral_conglomerate_case(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Case Study: {ent['company']} successfully integrates all three sectors: raw extraction ({ent['primary_division']}), "
        f"factory processing ({ent['secondary_division']}), and wholesale distribution ({ent['tertiary_division']}).\n\n"
        f"What is the primary strategic and financial advantage of vertical integration across all three business sectors?"
    )

    correct = (
        "Secures guaranteed raw material supply, captures profit margins at every transformation stage, controls product quality end-to-end, "
        "and hedges against price volatility between intermediate suppliers."
    )
    distractors = [
        "Eliminates the legal requirement to register employees with the Unemployment Insurance Fund (UIF).",
        "Grants the conglomerate complete immunity from paying corporate income tax to SARS.",
        "Allows the company to compel municipal authorities to provide free electricity and water in perpetuity.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Cross-sectoral vertical integration captures margins along the entire value chain, ensures uninterrupted raw material inputs for manufacturing, "
        "and establishes direct access to end-consumers, dampening intermediary and supplier risks."
    )

    svg = build_intersectoral_supply_chain_flow_svg(active_stage="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Evaluating Cross-Sectoral Vertical Integration",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="47_evaluating_cross_sectoral_conglomerate_case",
        misconception_tag="overlooking_strategic_margin_capture_in_vertical_integration",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_48_evaluating_control_boundaries_and_governance(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"A newly appointed executive at {ent['company']} spends 60% of his department's budget attempting to lobby against national interest rate hikes, "
        f"while neglecting severe internal factory maintenance breakdowns.\n\n"
        f"What fundamental governance error in evaluating environmental control boundaries does this executive commit?"
    )

    correct = (
        "Misallocating scarce corporate resources toward uncontrollable macro forces (zero control) while failing to exercise effective leadership "
        "over internal micro operational functions where management has full control and direct responsibility."
    )
    distractors = [
        "Failing to register the business as an authorized financial credit provider under the National Credit Act.",
        "Violating the 45-hour maximum weekly ordinary working threshold under the BCEA.",
        "Omitting B-BBEE verification affidavits from the annual financial statement report.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Effective managerial governance respects environmental control boundaries: focusing operational leadership where management has full control (micro), "
        "influencing key relationships where possible (market), and adapting to external shocks (macro) without wasting resources trying to dictate macro policy."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Evaluating Control Boundaries & Managerial Misallocation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="48_evaluating_control_boundaries_and_governance",
        misconception_tag="confusing_areas_of_concern_with_areas_of_actual_managerial_control",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_49_strategic_alignment_of_sectors_and_environments(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} is aligning its three operating divisions with their respective environmental dynamics.\n\n"
        f"Which strategic configuration correctly matches sectoral operations to environmental mitigation techniques?"
    )

    correct = (
        "Primary: Implement OHS safety protocols (micro) and commodity futures hedging (market); "
        "Secondary: Deploy TQM quality controls (micro) and dual supplier sourcing (market); "
        "Tertiary: Train service staff (micro) and develop omnichannel customer portals (market); "
        "Enterprise-wide: Adapt to PESTLE shocks via solar power and currency hedging (macro)."
    )
    distractors = [
        "Primary: Command global commodity exchanges to double prices; Secondary: Ignore equipment maintenance; Tertiary: Ban customer complaints.",
        "Primary: Eliminate all worker safety rules; Secondary: Rely entirely on a single monopolistic supplier; Tertiary: Close all retail sales portals.",
        "Enterprise-wide: Sue the South African Reserve Bank to abolish national interest rates.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Comprehensive strategic alignment matches operational levers to specific sector-environment intersections: maintaining internal micro discipline "
        "in all sectors, using market influence to stabilize suppliers and retain customers, and adapting defensively to macro shocks."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Strategic Alignment: Sectors & Environmental Levers",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="49_strategic_alignment_of_sectors_and_environments",
        misconception_tag="failing_to_align_sector_capabilities_with_environmental_levers",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_50_master_sectors_and_environments_synthesis(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} ({ent['director']}, Managing Director) conducts an enterprise-wide strategic diagnostic across all sectors and environments.\n\n"
        f"Which comprehensive governance blueprint correctly synthesizes sector classification, environmental challenges, and extent of control?"
    )

    correct = (
        "Identify operations by sector (Primary extraction, Secondary processing, Tertiary distribution); "
        "audit challenges by environment: resolve internal skills and equipment bottlenecks under Full Control (Micro), "
        "counteract competitor price wars and supplier delays via negotiation and differentiation under Limited Control (Market), "
        "and insulate against inflation, loadshedding, and statutory shifts through solar investments and hedging under Zero Control (Macro)."
    )
    distractors = [
        "Treat all three business sectors as identical tertiary service organizations, assume full unilateral control over global commodity prices, and ignore national labour and tax legislation completely.",
        "Relinquish all internal micro operational management to competitor firms under limited control while demanding that local municipal mayors directly manage internal factory production lines.",
        "Focus exclusively on secondary manufacturing processes while completely severing all commercial ties with primary agricultural raw-material suppliers and tertiary retail distribution channels.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The master framework synthesizes the complete CAPS doctrine: classifying operations across Primary, Secondary, and Tertiary sectors; "
        "distinguishing Micro (Full Control), Market (Limited Control/Influence), and Macro (Zero Control); and formulating actionable, "
        "resilient management strategies for sustainable commercial competitiveness."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Master Sectors & Environments Strategic Synthesis",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="50_master_sectors_and_environments_synthesis",
        misconception_tag="fragmented_or_disjointed_environmental_and_sectoral_strategy",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


SUBSKILLS_26_50 = [
    ("26_market_challenge_trade_union_collective_action", gen_26_market_challenge_trade_union_collective_action),
    ("27_market_challenge_civil_society_and_regulators", gen_27_market_challenge_civil_society_and_regulators),
    ("28_macro_challenge_political_instability_and_policy", gen_28_macro_challenge_political_instability_and_policy),
    ("29_macro_challenge_economic_inflation_and_interest", gen_29_macro_challenge_economic_inflation_and_interest),
    ("30_macro_challenge_socio_economic_unemployment_poverty", gen_30_macro_challenge_socio_economic_unemployment_poverty),
    ("31_macro_challenge_technological_disruption_and_4ir", gen_31_macro_challenge_technological_disruption_and_4ir),
    ("32_macro_challenge_legal_statutory_compliance", gen_32_macro_challenge_legal_statutory_compliance),
    ("33_macro_challenge_environmental_loadshedding_climate", gen_33_macro_challenge_environmental_loadshedding_climate),
    ("34_primary_sector_micro_challenges", gen_34_primary_sector_micro_challenges),
    ("35_primary_sector_market_challenges", gen_35_primary_sector_market_challenges),
    ("36_primary_sector_macro_challenges", gen_36_primary_sector_macro_challenges),
    ("37_secondary_sector_micro_challenges", gen_37_secondary_sector_micro_challenges),
    ("38_secondary_sector_market_challenges", gen_38_secondary_sector_market_challenges),
    ("39_secondary_sector_macro_challenges", gen_39_secondary_sector_macro_challenges),
    ("40_tertiary_sector_micro_challenges", gen_40_tertiary_sector_micro_challenges),
    ("41_tertiary_sector_market_challenges", gen_41_tertiary_sector_market_challenges),
    ("42_tertiary_sector_macro_challenges", gen_42_tertiary_sector_macro_challenges),
    ("43_strategic_environmental_scanning_process", gen_43_strategic_environmental_scanning_process),
    ("44_formulating_micro_mitigation_strategies", gen_44_formulating_micro_mitigation_strategies),
    ("45_formulating_market_mitigation_strategies", gen_45_formulating_market_mitigation_strategies),
    ("46_formulating_macro_adaptation_strategies", gen_46_formulating_macro_adaptation_strategies),
    ("47_evaluating_cross_sectoral_conglomerate_case", gen_47_evaluating_cross_sectoral_conglomerate_case),
    ("48_evaluating_control_boundaries_and_governance", gen_48_evaluating_control_boundaries_and_governance),
    ("49_strategic_alignment_of_sectors_and_environments", gen_49_strategic_alignment_of_sectors_and_environments),
    ("50_master_sectors_and_environments_synthesis", gen_50_master_sectors_and_environments_synthesis),
]

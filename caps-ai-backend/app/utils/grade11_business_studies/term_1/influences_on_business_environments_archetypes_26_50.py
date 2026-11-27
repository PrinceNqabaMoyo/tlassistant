"""Grade 11 Business Studies Term 1 Topic 1: Influences on business environments.
Archetypes 26 to 50 (Macro Environment, PESTLE, Environmental Interactions, and Macro Involvement).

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

from app.utils.grade11_business_studies.term_1.influences_on_business_environments_common import (
    ENTERPRISE_ENVIRONMENTS_BANK,
    build_concentric_environments_svg,
    build_pestle_macro_radar_svg,
    make_6pillar_question,
)


def build_26_meaning_and_scope_of_macro_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"In strategic risk planning for {enterprise['name']}, leadership analyzes the macro environment. "
        f"Which statement most accurately defines the macro environment and its operational reality for business?"
    )
    correct = (
        "The broad external environment consisting of societal, economic, legal, and international forces over which "
        "an individual enterprise has zero direct control and must adapt to survive."
    )
    d1 = "The internal network of company departments and managerial committees directly controlled by the CEO."
    d2 = "The immediate commercial space containing only local suppliers and direct neighborhood retail competitors."
    d3 = "The collective bargaining forum established between internal factory workers and shop stewards."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="26_meaning_and_scope_of_macro_environment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The macro environment is the broad external operating environment. It encompasses mega-forces (PESTLE) "
            "that affect all businesses across the country. Individual businesses have no direct control and must adapt."
        ),
        hints=[
            "Is the macro environment narrow or broad? Internal or external?",
            "Can an individual business manager control national inflation or government legislation?",
            "The macro environment comprises broad external forces that enterprises must adapt to.",
        ],
        misconception_tags=["confusing_macro_with_micro", "misunderstanding_macro_scope"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_27_pestle_political_factors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"When {enterprise['name']} assesses the political climate in South Africa, which situation represents a "
        f"POLITICAL macro-environmental factor influencing business operations?"
    )
    correct = (
        "A change in ruling government policy regarding national energy procurement and bilateral trade agreements "
        "with neighbouring SADC countries."
    )
    d1 = "An internal dispute between two junior accounting clerks regarding office leave allocation schedules."
    d2 = "A machine breakdown in the packaging division caused by neglected preventative maintenance."
    d3 = "A temporary stock shortage experienced by an independent local timber supplier."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="27_pestle_political_factors",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Political factors relate to government policy, state leadership stability, international treaties, trade policy, "
            "and political ideology that shape the national regulatory and operating climate."
        ),
        hints=[
            "Look for government-level decisions, national treaties, or public policy shifts.",
            "Internal clerk disputes and machine maintenance are internal micro-environmental matters.",
            "Political factors stem from state governance and international diplomatic trade policy.",
        ],
        misconception_tags=["misclassifying_internal_disputes_as_political", "macro_political_definition_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_pestle_macro_radar_svg(seed), "diagram_role": "context"},
    )


def build_28_pestle_economic_factors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"The chief financial officer at {enterprise['name']} tracks macroeconomic indices. Which of the following "
        f"is an ECONOMIC factor that directly constrains consumer purchasing power and corporate borrowing costs?"
    )
    correct = (
        "The South African Reserve Bank raising the repo interest rate to curb headline inflation and currency volatility."
    )
    d1 = "The enterprise human resources manager updating the company dress code policy."
    d2 = "A rival retail business opening a branch three kilometers away from the factory."
    d3 = "The installation of new automated conveyor belts inside the manufacturing assembly plant."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="28_pestle_economic_factors",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Economic factors in PESTLE include interest rates, inflation, exchange rates, GDP growth, and unemployment. "
            "Higher interest rates elevate debt repayment costs for businesses and diminish disposable household income."
        ),
        hints=[
            "Identify macroeconomic variables: repo rate, inflation, exchange rates, borrowing costs.",
            "Dress code is micro; rival retail stores are market environment.",
            "Repo rates and inflation are core economic macro forces impacting money supply.",
        ],
        misconception_tags=["confusing_micro_finances_with_macro_economics", "monetary_policy_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_pestle_macro_radar_svg(seed), "diagram_role": "context"},
    )


def build_29_pestle_social_factors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"In analyzing community challenges surrounding {enterprise['city']}, {enterprise['name']} evaluates SOCIAL "
        f"macro factors. Which scenario exemplifies a social force affecting business operations?"
    )
    correct = (
        "High youth unemployment, poverty levels, and regional crime rates eroding consumer spending and increasing security expenses."
    )
    d1 = "A software bug causing the internal office email server to crash for two hours."
    d2 = "The purchase of five new commercial delivery vans using surplus company cash reserves."
    d3 = "Negotiating a ten percent price reduction with an exclusive wholesale packaging supplier."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="29_pestle_social_factors",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Social factors include demographics, cultural shifts, income inequality, poverty, literacy, health (e.g. HIV/AIDS), "
            "and crime. High unemployment reduces consumer demand while crime increases insurance and security overheads."
        ),
        hints=[
            "Focus on societal conditions, demographics, community welfare, and crime.",
            "Server bugs and fleet purchases are internal micro decisions.",
            "Poverty, unemployment, and crime are macro socio-economic conditions.",
        ],
        misconception_tags=["misidentifying_social_factors", "macro_demographics_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_pestle_macro_radar_svg(seed), "diagram_role": "context"},
    )


def build_30_pestle_technological_factors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"Rapid technological transformation presents both opportunities and threats to {enterprise['name']}. "
        f"Which development represents a TECHNOLOGICAL macro-environmental factor?"
    )
    correct = (
        "The national rollout of high-speed 5G broadband infrastructure and AI-driven automated supply chain logistics."
    )
    d1 = "An internal dispute over cafeteria lunchtime shifts between office receptionists."
    d2 = "A change in the internal graphic layout of the enterprise's monthly customer invoice template."
    d3 = "A customer returning a defective garment to the retail counter for a cash refund."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="30_pestle_technological_factors",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Technological macro factors include nationwide digital connectivity (5G, fiber optic grids), e-commerce adoption, "
            "cloud computing, and AI automation. Businesses must adopt modern technologies to stay competitive."
        ),
        hints=[
            "Look for industry-wide or nationwide digital, telecom, or automation advancements.",
            "Invoice templates and office cafeteria shifts are trivial micro-environmental matters.",
            "Nationwide 5G and automated logistics represent technological macro-environmental forces.",
        ],
        misconception_tags=["confusing_routine_office_it_with_macro_tech", "technological_advancement_scale"],
        diagram_spec={"kind": "inline_svg", "svg": build_pestle_macro_radar_svg(seed), "diagram_role": "context"},
    )


def build_31_pestle_legal_factors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"{enterprise['name']} must maintain strict statutory compliance. Which of the following is a LEGAL macro-environmental "
        f"factor governing employment and operational conduct in South Africa?"
    )
    correct = (
        "Mandatory adherence to statutory acts such as the Basic Conditions of Employment Act (BCEA) and the "
        "Occupational Health and Safety Act (OHSA)."
    )
    d1 = "The internal decision to promote an experienced workshop mechanic to team shift supervisor."
    d2 = "The voluntary corporate sponsorship of a local junior high school soccer tournament."
    d3 = "The routine bi-weekly cleaning of factory administration windows and exterior gutters."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="31_pestle_legal_factors",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Legal factors include national legislation enacted by Parliament, such as the BCEA, Labour Relations Act (LRA), "
            "Employment Equity Act (EEA), Consumer Protection Act (CPA), and OHSA. Non-compliance leads to fines and prosecution."
        ),
        hints=[
            "Identify national statutes and acts of parliament that apply to businesses.",
            "Internal promotions and sports sponsorships are voluntary micro decisions.",
            "BCEA and OHSA are binding national labour statutes forming part of the legal environment.",
        ],
        misconception_tags=["voluntary_policy_vs_statutory_law", "legal_compliance_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_pestle_macro_radar_svg(seed), "diagram_role": "context"},
    )


def build_32_pestle_environmental_physical_factors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"In assessing environmental sustainability, which challenge represents an ENVIRONMENTAL / PHYSICAL macro factor "
        f"influencing {enterprise['name']}'s operations?"
    )
    correct = (
        "Prolonged regional droughts causing water scarcity, strict municipal water restrictions, and climate-induced extreme weather."
    )
    d1 = "An internal disagreement between marketing executives over billboard color schemes."
    d2 = "An administrative clerk misplacing paper copies of employee medical certificates."
    d3 = "A commercial bank granting an extended credit line for seasonal warehouse inventory purchases."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="32_pestle_environmental_physical_factors",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Environmental (physical) factors relate to natural resources, weather patterns, climate change, water availability, "
            "pollution, and ecological sustainability. Droughts directly constrain production in water-dependent sectors."
        ),
        hints=[
            "Think about nature, ecology, weather patterns, and natural resource scarcity.",
            "Disagreements over billboard colors and misplaced papers are internal micro matters.",
            "Water scarcity and climate change are physical environmental macro forces.",
        ],
        misconception_tags=["misunderstanding_physical_environment", "ecological_vs_internal_factors"],
        diagram_spec={"kind": "inline_svg", "svg": build_pestle_macro_radar_svg(seed), "diagram_role": "context"},
    )


def build_33_global_international_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"When {enterprise['name']} considers expanding beyond South Africa, which variable is a GLOBAL / INTERNATIONAL "
        f"macro factor impacting commercial viability?"
    )
    correct = (
        "Fluctuations in international foreign exchange rates, foreign customs tariffs, and cross-border trade pacts under AfCFTA."
    )
    d1 = "The interior floor layout and shelving arrangements inside the local factory store."
    d2 = "The selection of an internal employee of the month for the administration department."
    d3 = "The daily punctuality records of security guards stationed at the warehouse entrance gate."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="33_global_international_environment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The international/global environment includes foreign exchange volatility (e.g. Rand vs US Dollar), global supply chain "
            "shocks, cross-border trade agreements (e.g. AfCFTA), and global commodity prices."
        ),
        hints=[
            "Look for cross-border, foreign exchange, or international trade variables.",
            "Floor shelving and punctuality records are micro-environmental matters.",
            "Exchange rates and international trade tariffs are global macro forces.",
        ],
        misconception_tags=["confusing_domestic_with_global_factors", "international_trade_scope_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_pestle_macro_radar_svg(seed), "diagram_role": "context"},
    )


def build_34_extent_of_control_over_macro_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"Why do commercial enterprises like {enterprise['name']} have ZERO DIRECT CONTROL over the macro environment?"
    )
    correct = (
        "Because macro forces stem from national governance, global economic systems, and ecological conditions that "
        "are far larger than any single business, requiring the enterprise to adapt strategically rather than command."
    )
    d1 = "Because the Companies Act strictly forbids directors from reading national business newspapers."
    d2 = "Because enterprises have complete control over parliament and can veto any fiscal budget passed by government."
    d3 = "Because the macro environment only impacts non-profit charity foundations and exempts private companies."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="34_extent_of_control_over_macro_environment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "No single business can dictate national interest rates, global oil prices, or legislative enactments. "
            "Because businesses have no control over macro forces, strategic environmental scanning and adaptability are critical."
        ),
        hints=[
            "Can a business owner tell the central bank what interest rate to set?",
            "No, macro forces operate at a societal and global level beyond single-firm control.",
            "Businesses have zero direct control over macro forces and must adapt their strategies.",
        ],
        misconception_tags=["overestimating_corporate_omnipotence", "macro_control_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_35_macro_environmental_scanning_techniques(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"To detect external trends early, {enterprise['name']} conducts structured environmental scanning. "
        f"Which tool is specifically designed to scan the external macro environment for broad systemic trends?"
    )
    correct = (
        "PESTLE analysis (evaluating Political, Economic, Social, Technological, Legal, and Environmental forces)."
    )
    d1 = "Internal employee performance appraisals and quarterly time-sheet audits."
    d2 = "Workplace Health and Safety fire extinguisher inspection logs."
    d3 = "Factory machine lubrication maintenance checklists."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="35_macro_environmental_scanning_techniques",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "PESTLE analysis is the definitive strategic scanning tool for the macro environment. It identifies external threats "
            "and opportunities emerging across political, economic, social, technological, legal, and environmental arenas."
        ),
        hints=[
            "Which strategic framework specifically analyzes the 6 external mega-forces?",
            "PESTLE stands for Political, Economic, Social, Technological, Legal, and Environmental.",
            "PESTLE scans external macro trends; internal checklists monitor the micro environment.",
        ],
        misconception_tags=["confusing_internal_audits_with_scanning", "pestle_tool_misidentification"],
        diagram_spec={"kind": "inline_svg", "svg": build_pestle_macro_radar_svg(seed), "diagram_role": "context"},
    )


def build_36_interrelationship_of_the_three_environments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"The three business environments do not operate in isolation; they are dynamic and interrelated. "
        f"Which sequence accurately illustrates a causal ripple effect connecting all three environments?"
    )
    correct = (
        "Macro: Reserve Bank increases interest rates -> Market: Consumers cut spending on non-essential retail goods -> "
        "Micro: Enterprise cuts factory production quotas and freezes internal departmental hiring."
    )
    d1 = "Micro: Employee arrives late for work -> Macro: South African Parliament dissolves -> Market: Currency vanishes."
    d2 = "Market: Supplier changes delivery van color -> Macro: Global sea levels drop by ten meters -> Micro: CEO resigns."
    d3 = "Macro: Solar eclipse occurs -> Micro: Computer mice stop functioning -> Market: Trade unions declare permanent strike."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="36_interrelationship_of_the_three_environments",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Environmental interrelationship means a change in one environment triggers consequences in the others. "
            "Macro rate hikes decrease household disposable income in the market, forcing micro-level production cuts and hiring freezes."
        ),
        hints=[
            "Trace a realistic chain reaction: interest rate hike -> consumer spending drops -> company cuts production.",
            "Macro policy affects market demand, which in turn impacts internal micro operations.",
            "A shift in macro economic forces directly alters market consumer buying and micro business output.",
        ],
        misconception_tags=["isolated_environment_fallacy", "causality_misconception_across_environments"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_37_scenario_classification_micro_market_macro(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"Consider the three challenges faced by {enterprise['name']}:\n"
        f"Challenge 1: {enterprise['micro_challenge']}\n"
        f"Challenge 2: {enterprise['market_challenge']}\n"
        f"Challenge 3: {enterprise['macro_challenge']}\n"
        f"Which classification correctly matches each challenge to its environment and extent of control?"
    )
    correct = (
        "Challenge 1 = Micro (Full control); Challenge 2 = Market (Limited control); Challenge 3 = Macro (No control)."
    )
    d1 = "Challenge 1 = Macro (Full control); Challenge 2 = Micro (No control); Challenge 3 = Market (Limited control)."
    d2 = "Challenge 1 = Market (No control); Challenge 2 = Macro (Limited control); Challenge 3 = Micro (Full control)."
    d3 = "Challenge 1 = Micro (No control); Challenge 2 = Market (Full control); Challenge 3 = Macro (Limited control)."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="37_scenario_classification_micro_market_macro",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Challenge 1 is internal operational/skills (Micro: full control). Challenge 2 involves an external distributor "
            "or supplier (Market: limited control/influence). Challenge 3 involves currency depreciation or national loadshedding "
            "(Macro: no control/must adapt)."
        ),
        hints=[
            "Challenge 1 happens inside the factory/business walls.",
            "Challenge 2 involves customers, distributors, or suppliers in the marketplace.",
            "Challenge 3 involves broad national economic or infrastructure conditions.",
        ],
        misconception_tags=["misclassifying_scenario_environments", "extent_of_control_mapping_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_38_business_involvement_macro_job_creation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"By expanding its operations in {enterprise['city']}, {enterprise['name']} creates 80 permanent new jobs for "
        f"unemployed local youths. How does active job creation constitute positive business involvement in the macro environment?"
    )
    correct = (
        "It directly alleviates national poverty, increases regional household disposable income, expands the consumer tax base, "
        "and stimulates local economic growth."
    )
    d1 = "It guarantees that the business will be permanently exempt from all national labour union inspections."
    d2 = "It legally transfers ownership of municipal civic centers directly into corporate private hands."
    d3 = "It enables the business to bypass statutory minimum wage laws and overtime pay provisions."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="38_business_involvement_macro_job_creation",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Creating jobs addresses systemic macro-economic challenges: poverty, inequality, and unemployment. "
            "Employed individuals earn income, purchase goods, pay taxes, and reduce social welfare dependency."
        ),
        hints=[
            "How does hiring local unemployed workers improve broader socio-economic conditions?",
            "Job creation reduces poverty, raises living standards, and boosts economic activity.",
            "Employment stimulates consumer spending and improves community socio-economic stability.",
        ],
        misconception_tags=["narrow_commercial_view_of_employment", "macro_economic_upliftment_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_39_business_involvement_macro_csi_programmes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"{enterprise['name']} allocates 2% of annual net profit to Corporate Social Investment (CSI) by funding a local "
        f"stem-cell clinic and mobile mathematics lab. Which statement highlights the macro-environmental benefit of this initiative?"
    )
    correct = (
        "It uplifts community educational and health standards, fosters long-term social stability, and builds deep public goodwill."
    )
    d1 = "It allows the enterprise to shut down local public schools and replace them with private company-owned academies."
    d2 = "It legally obliges all community residents to purchase only products manufactured by the sponsoring business."
    d3 = "It cancels the company's liability for factory workplace accidents under the Compensation Fund."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="39_business_involvement_macro_csi_programmes",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Corporate Social Investment addresses socio-economic deficits in healthcare, education, and community infrastructure. "
            "This fosters sustainable development, enhances community wellbeing, and establishes lasting public goodwill."
        ),
        hints=[
            "What is the wider social impact of investing in education and healthcare?",
            "CSI addresses socio-economic imbalances and improves community quality of life.",
            "Uplifting community welfare fosters a healthier, more educated, and stable operating environment.",
        ],
        misconception_tags=["confusing_csi_with_monopoly_coercion", "csi_strategic_value_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_40_business_involvement_macro_export_markets(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"To diversify away from domestic market sluggishness, {enterprise['name']} begins exporting products to SADC "
        f"trade partners under AfCFTA. How does involvement in export markets benefit the macro national economy?"
    )
    correct = (
        "It earns foreign exchange currency, improves the national balance of trade, and promotes South African industrial goods abroad."
    )
    d1 = "It forces foreign partner governments to adopt the South African Rand as their exclusive sovereign currency."
    d2 = "It eliminates all international transport and shipping costs across maritime ocean routes."
    d3 = "It exempts the exporting business from paying harbor wharfage fees or customs declarations."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="40_business_involvement_macro_export_markets",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Exporting brings foreign currency into South Africa, reduces the trade deficit, strengthens the balance of payments, "
            "and showcases local manufacturing capability on regional and global stages."
        ),
        hints=[
            "What happens to the national balance of trade when local companies export goods?",
            "Exports bring foreign currency inflows into the South African economy.",
            "Exporting earns foreign exchange, supports domestic jobs, and improves the trade balance.",
        ],
        misconception_tags=["misunderstanding_export_macro_benefits", "balance_of_payments_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_41_business_involvement_macro_research_development(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"{enterprise['name']} partners with the Council for Scientific and Industrial Research (CSIR) to develop biodegradable "
        f"packaging from agricultural waste. What macro-environmental contribution does this research collaboration represent?"
    )
    correct = (
        "Advancing technological innovation, reducing national plastic pollution, and creating green economy commercial opportunities."
    )
    d1 = "Banning all traditional municipal landfill operations across southern Africa."
    d2 = "Granting the company absolute legislative authority to write national environmental statutes."
    d3 = "Exempting the enterprise from paying commercial municipal electricity tariffs."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="41_business_involvement_macro_research_development",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Investing in scientific research and sustainable technology addresses macro-environmental challenges like waste and pollution. "
            "It drives eco-innovation, enhances the knowledge economy, and positions the nation as a leader in green technology."
        ),
        hints=[
            "How does scientific research into biodegradable materials help the broader country?",
            "It fosters eco-innovation, reduces environmental pollution, and creates sustainable green jobs.",
            "R&D partnerships advance national technological capabilities and environmental conservation.",
        ],
        misconception_tags=["confusing_rd_with_regulatory_decrees", "green_economy_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_pestle_macro_radar_svg(seed), "diagram_role": "context"},
    )


def build_42_business_involvement_macro_collective_lobbying(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"Facing severe rail and port freight bottlenecks, {enterprise['name']} joins a national business coalition to engage "
        f"with Transnet and the Department of Transport. What is the strategic objective of this collective lobbying in the macro environment?"
    )
    correct = (
        "To present empirical industry data and advocate for pragmatic infrastructure reforms and public-private logistics concessions."
    )
    d1 = "To stage illegal highway blockades using commercial transport fleets to halt national traffic."
    d2 = "To demand the immediate abolition of all maritime safety inspections across commercial sea terminals."
    d3 = "To secretly bribe port officials to secure private priority berthing over competing shipping vessels."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="42_business_involvement_macro_collective_lobbying",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Constructive collective lobbying involves business coalitions presenting credible data to government and statutory "
            "bodies to advocate for policy adjustments, infrastructure investment, and regulatory efficiency that benefit the economy."
        ),
        hints=[
            "How do organized business associations legitimately advocate for policy and infrastructure reform?",
            "Through formal dialogue, empirical submissions, and advocating public-private partnerships.",
            "Lobbying presents reasoned evidence to persuade authorities to improve operating conditions.",
        ],
        misconception_tags=["conflating_lobbying_with_corruption", "collective_advocacy_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_43_business_involvement_macro_public_private_partnerships(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"{enterprise['name']} enters into a Public-Private Partnership (PPP) with the local district municipality to upgrade "
        f"industrial road corridors and install solar-powered street lighting. What defines the mutual benefit of a PPP?"
    )
    correct = (
        "The municipality leverages private capital, technical efficiency, and project management expertise, while the business "
        "secures reliable public infrastructure that reduces transport downtime."
    )
    d1 = "The business assumes sovereign police powers and levies private traffic fines on public highway motorists."
    d2 = "The municipality surrenders all democratic governance rights and names the corporate CEO as executive mayor."
    d3 = "The business is guaranteed 100% tax exemption from all future municipal property rates indefinitely."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="43_business_involvement_macro_public_private_partnerships",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A Public-Private Partnership combines state authority and public interest with private sector efficiency, capital, "
            "and innovation. The public gains improved infrastructure, while businesses gain operational efficiency."
        ),
        hints=[
            "What does each partner bring to a Public-Private Partnership?",
            "Government provides statutory authority and public mandate; business brings capital and expertise.",
            "PPPs deliver public infrastructure efficiently while improving business operating conditions.",
        ],
        misconception_tags=["privatization_confusion", "ppp_governance_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_44_business_involvement_macro_skills_development(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"{enterprise['name']} establishes a SETA-accredited technical training academy in {enterprise['city']} offering "
        f"nationally recognized artisanal qualifications. How does this involvement impact the macro human capital environment?"
    )
    correct = (
        "It addresses national technical skills shortages, increases youth employability, and expands the pool of skilled labour."
    )
    d1 = "It binds all graduates into lifetime bonded service with no legal right to ever change employers."
    d2 = "It replaces the national Department of Higher Education and Training with a corporate training council."
    d3 = "It enables the company to claim 100% refund on all wages paid to existing executive directors."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="44_business_involvement_macro_skills_development",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Workplace skills development and accredited apprenticeships bridge the gap between school education and industry demand. "
            "It tackles the critical national shortage of technical artisans, technician skills, and youth employability."
        ),
        hints=[
            "How does funding accredited apprenticeships help the wider country?",
            "It upskills workers, tackles the national skills deficit, and improves youth employment prospects.",
            "Accredited training elevates national workforce productivity and human capital capabilities.",
        ],
        misconception_tags=["bonded_labour_misconception", "skills_development_scope_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_45_macro_involvement_benefit_publicity_and_brand(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"As a result of its extensive community feeding schemes and clinic sponsorships, {enterprise['name']} receives "
        f"widespread positive media coverage. How does this macro-level involvement directly translate into commercial value?"
    )
    correct = (
        "It generates valuable public relations goodwill, strengthens brand equity, and fosters deep customer brand loyalty."
    )
    d1 = "It allows the enterprise to sell counterfeit consumer goods without fear of regulatory prosecution."
    d2 = "It legally compels local newspapers to publish only flattering articles about corporate executives."
    d3 = "It guarantees that no competitor may ever open an alternative store in the same province."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="45_macro_involvement_benefit_publicity_and_brand",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Businesses that actively contribute to community welfare earn organic goodwill and positive media exposure. "
            "Consumers prefer supporting ethical corporate citizens, which boosts customer loyalty and brand reputation."
        ),
        hints=[
            "How do consumers perceive a business known for uplifting its local community?",
            "Good corporate citizenship builds positive public reputation and customer loyalty.",
            "Favourable publicity and ethical brand standing translate into consumer trust and patronage.",
        ],
        misconception_tags=["cynical_view_of_pr_benefits", "brand_equity_mechanism_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_46_macro_involvement_benefit_talent_attraction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"Top engineering and managerial graduates actively seek employment at {enterprise['name']} over competing firms. "
        f"Why does active involvement in the macro environment enhance human resource talent acquisition?"
    )
    correct = (
        "High-caliber professionals prefer working for purpose-driven, socially responsible employers who invest in community development."
    )
    d1 = "The business offers mandatory 80-hour workweeks with zero statutory overtime pay or annual leave."
    d2 = "The business is exempt from the Employment Equity Act and the Labour Relations Act."
    d3 = "Employees receive sovereign diplomatic immunity from all provincial traffic and municipal regulations."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="46_macro_involvement_benefit_talent_attraction",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Top talent, especially younger professionals, gravitates toward businesses with progressive values, ethical leadership, "
            "and active corporate citizenship. An exemplary social reputation makes the firm an employer of choice."
        ),
        hints=[
            "Why do skilled job seekers prefer socially conscious and community-focused businesses?",
            "Purpose-driven and ethical corporate culture attracts high-performing talent.",
            "Active macro involvement makes the firm an employer of choice, improving talent recruitment and retention.",
        ],
        misconception_tags=["salary_only_talent_fallacy", "employer_branding_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_47_macro_involvement_benefit_government_tenders(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"When state departments and state-owned enterprises adjudicate procurement bids, how does {enterprise['name']}'s "
        f"active macro-level involvement give it a competitive advantage?"
    )
    correct = (
        "Compliance with preferential procurement policies (B-BBEE), local content production, and verified community development "
        "scores earn vital tender evaluation preference points."
    )
    d1 = "State officials are legally required to grant contracts exclusively to businesses owned by personal family friends."
    d2 = "Active businesses are exempted from submitting pricing quotes and can charge arbitrary cost-plus margins."
    d3 = "Winning government tenders grants the winning business full ownership of provincial government buildings."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="47_macro_involvement_benefit_government_tenders",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Under the Preferential Procurement Policy Framework Act (PPPFA) and B-BBEE codes, government tenders award substantial "
            "scoring points for local skills development, socio-economic investment, enterprise development, and employment equity."
        ),
        hints=[
            "What criteria do public sector procurement scorecards evaluate besides price?",
            "Preferential procurement points are awarded for B-BBEE, local manufacturing, and CSI contributions.",
            "Businesses demonstrating social and skills contributions score higher on public tender adjudications.",
        ],
        misconception_tags=["tender_cronyism_fallacy", "statutory_procurement_scoring_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_48_macro_involvement_benefit_tax_rebates_and_subsidies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"By installing solar photovoltaic micro-grids and making donations to registered Public Benefit Organisations (PBOs), "
        f"{enterprise['name']} optimizes its finances. Which statutory fiscal benefit rewards this macro involvement?"
    )
    correct = (
        "Qualifying for Section 18A tax-deductible donation receipts and Section 12B/12BA accelerated capital allowances on renewable energy."
    )
    d1 = "Securing complete exemption from paying Value Added Tax (VAT) on all retail sales to consumers."
    d2 = "The automatic cancellation of all outstanding commercial bank mortgage loans by the national treasury."
    d3 = "The right to print custom company currency to settle supplier invoices without banking fees."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="48_macro_involvement_benefit_tax_rebates_and_subsidies",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The South African Income Tax Act offers legitimate fiscal incentives: Section 18A allows deductions for donations to PBOs, "
            "and Section 12B/12BA provides accelerated tax depreciation on renewable energy investments."
        ),
        hints=[
            "Which section of the Income Tax Act grants tax deductions for verified charitable donations?",
            "Section 18A for PBO donations and renewable energy capital write-offs (Section 12B/12BA).",
            "Statutory tax rebates and deductions lower taxable income as a reward for socio-economic contributions.",
        ],
        misconception_tags=["confusing_tax_deductions_with_tax_evasion", "fiscal_incentives_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


def build_49_macro_involvement_benefit_investor_confidence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"International institutional funds and private equity investors review {enterprise['name']}'s funding pitch. "
        f"Why does a strong Environmental, Social, and Governance (ESG) profile in the macro environment attract investor capital?"
    )
    correct = (
        "Modern institutional investors require high ESG ratings to mitigate operational risks, ensure regulatory compliance, "
        "and achieve sustainable long-term returns."
    )
    d1 = "Investors are legally banned from earning dividends unless the company produces zero physical goods."
    d2 = "ESG compliance guarantees that the enterprise will never face commercial competition from rival firms."
    d3 = "Investors use ESG to confiscate private shareholder equity and transfer it to the United Nations."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="49_macro_involvement_benefit_investor_confidence",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Institutional investors prioritize ESG (Environmental, Social, Governance) criteria. Companies with robust ESG practices "
            "face lower regulatory risks, experience less labour disruption, and deliver more resilient long-term profitability."
        ),
        hints=[
            "What do institutional investors look for regarding sustainability and risk management?",
            "ESG: Environmental, Social, and Governance compliance.",
            "Strong ESG profiles lower investment risk and attract global responsible investment capital.",
        ],
        misconception_tags=["esg_as_mere_publicity", "sustainable_investing_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_pestle_macro_radar_svg(seed), "diagram_role": "context"},
    )


def build_50_master_environmental_analysis_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_ENVIRONMENTS_BANK)
    prompt = (
        f"In an executive board evaluation at {enterprise['name']}, directors synthesize internal and external forces:\n"
        f"• The factory faces an internal skills gap among machine operators.\n"
        f"• Regional retail competitors are cutting prices by 15%.\n"
        f"• The national currency depreciates, driving up imported fuel costs.\n"
        f"What is the most integrated strategic response across all three environments?"
    )
    correct = (
        "Micro: Implement internal workplace upskilling; Market: Differentiate on superior product quality and after-sales service; "
        "Macro: Hedge foreign currency and optimize logistics routes to mitigate fuel price inflation."
    )
    d1 = "Micro: Close all production lines; Market: Merge with the competitor illegally; Macro: Refuse to pay national fuel taxes."
    d2 = "Micro: Double employee wages immediately; Market: Stop advertising entirely; Macro: Sue the Reserve Bank for currency shifts."
    d3 = "Micro: Disband the human resources function; Market: Demand suppliers supply goods for free; Macro: Ignore all price shifts."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="50_master_environmental_analysis_synthesis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A master environmental strategy aligns micro strengths to overcome weaknesses (upskilling), deploys marketing differentiation "
            "to counter market rivalry, and implements hedging and route optimization to adapt to macro currency and fuel pressures."
        ),
        hints=[
            "How should management address each specific challenge across its respective environment?",
            "Address internal skills internally, counter competitors with quality differentiation, and adapt to macro fuel costs.",
            "Integrated strategy tackles micro weaknesses, responds to market rivalry, and hedges macro economic shocks.",
        ],
        misconception_tags=["fragmented_strategy_fallacy", "panicked_response_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_concentric_environments_svg(seed), "diagram_role": "context"},
    )


# ---------------------------------------------------------------------------
# Master Registry for Subskills 26 to 50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_meaning_and_scope_of_macro_environment": build_26_meaning_and_scope_of_macro_environment,
    "27_pestle_political_factors": build_27_pestle_political_factors,
    "28_pestle_economic_factors": build_28_pestle_economic_factors,
    "29_pestle_social_factors": build_29_pestle_social_factors,
    "30_pestle_technological_factors": build_30_pestle_technological_factors,
    "31_pestle_legal_factors": build_31_pestle_legal_factors,
    "32_pestle_environmental_physical_factors": build_32_pestle_environmental_physical_factors,
    "33_global_international_environment": build_33_global_international_environment,
    "34_extent_of_control_over_macro_environment": build_34_extent_of_control_over_macro_environment,
    "35_macro_environmental_scanning_techniques": build_35_macro_environmental_scanning_techniques,
    "36_interrelationship_of_the_three_environments": build_36_interrelationship_of_the_three_environments,
    "37_scenario_classification_micro_market_macro": build_37_scenario_classification_micro_market_macro,
    "38_business_involvement_macro_job_creation": build_38_business_involvement_macro_job_creation,
    "39_business_involvement_macro_csi_programmes": build_39_business_involvement_macro_csi_programmes,
    "40_business_involvement_macro_export_markets": build_40_business_involvement_macro_export_markets,
    "41_business_involvement_macro_research_development": build_41_business_involvement_macro_research_development,
    "42_business_involvement_macro_collective_lobbying": build_42_business_involvement_macro_collective_lobbying,
    "43_business_involvement_macro_public_private_partnerships": build_43_business_involvement_macro_public_private_partnerships,
    "44_business_involvement_macro_skills_development": build_44_business_involvement_macro_skills_development,
    "45_macro_involvement_benefit_publicity_and_brand": build_45_macro_involvement_benefit_publicity_and_brand,
    "46_macro_involvement_benefit_talent_attraction": build_46_macro_involvement_benefit_talent_attraction,
    "47_macro_involvement_benefit_government_tenders": build_47_macro_involvement_benefit_government_tenders,
    "48_macro_involvement_benefit_tax_rebates_and_subsidies": build_48_macro_involvement_benefit_tax_rebates_and_subsidies,
    "49_macro_involvement_benefit_investor_confidence": build_49_macro_involvement_benefit_investor_confidence,
    "50_master_environmental_analysis_synthesis": build_50_master_environmental_analysis_synthesis,
}

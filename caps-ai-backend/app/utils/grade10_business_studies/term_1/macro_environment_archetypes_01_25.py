"""Grade 10 Business Studies - Term 1 - Topic 3: The macro environment.
Archetypes 01 through 25.

Strictly adhering to:
- 6-Pillar Generator Contract
- Subskills 01–25: Definitions, PESTLE scope, Political, Economic, and Social environments
- Dynamic seed-varied vector 2D SVGs
- Zero diagram description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict

from app.utils.grade10_business_studies.term_1.macro_environment_common import (
    build_economic_indicators_trend_svg,
    build_macro_factors_wheel_svg,
    build_pestle_radar_matrix_svg,
    make_macro_question,
    pick_business,
)


# ---------------------------------------------------------------------------
# Archetypes 01–25
# ---------------------------------------------------------------------------

def build_subskill_01(seed: int) -> Dict[str, Any]:
    """01_macro_environment_definition_meaning: Core definition of macro (external) environment."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "01_macro_environment_definition_meaning"

    prompt = (
        f"In the context of South African enterprise management at {biz['name']} ({biz['sector']}), "
        "refer to the accompanying strategic scanning framework and identify the statement that most "
        "accurately defines the macro environment."
    )

    options = [
        "The broad external environment operating outside the business, presenting opportunities and threats over which the business has no control.",
        "The internal departmental framework including purchasing, production, and public relations over which management exercises direct operational control.",
        "The industry-specific arena consisting exclusively of immediate competitors, suppliers, and retail intermediaries.",
        "The internal financial budget allocating working capital and reserves across company divisions.",
    ]
    correct_index = 0

    explanation = (
        "In standard South African practice, the macro environment refers to all forces and conditions outside the business. "
        "It is external, constantly evolving, presents opportunities and threats, and individual enterprises have no control over it."
    )
    marking_points = [
        "Defines macro environment as external forces outside the enterprise (1 mark).",
        "Identifies absence of control by individual businesses and presence of opportunities and threats (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="POLITICAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="macro_vs_micro_confusion",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_02(seed: int) -> Dict[str, Any]:
    """02_macro_lack_of_control_rationale: Rationale why businesses have 0% control over macro forces."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "02_macro_lack_of_control_rationale"

    prompt = (
        f"{biz['owner']}, managing director of {biz['name']}, notes that despite excellent internal quality controls, "
        "external national economic and legislative changes impact revenue. Referring to the macro factors wheel, "
        "why does an individual enterprise have no control over the macro environment?"
    )

    options = [
        "Macro variables operate at a national and global systemic level, governed by sovereign states, natural forces, and macroeconomic shifts.",
        "Enterprises lack sufficient financial capital to negotiate lower wholesale prices with their direct raw material suppliers.",
        "Trade unions restrict individual managers from restructuring internal production workflow schedules.",
        "Consumer protection groups prohibit businesses from advertising products across provincial borders.",
    ]
    correct_index = 0

    explanation = (
        "Businesses have zero control over macro forces because they exist at a societal, macroeconomic, or statutory level. "
        "A business can only scan, adapt, and formulate strategic responses to external opportunities and threats."
    )
    marking_points = [
        "Explains that macro forces operate at macroeconomic, legal, or societal levels outside enterprise control (1 mark).",
        "Contrasts external non-controllability with internal managerial discretion (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Economic")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="uncontrollable_vs_influenceable",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_03(seed: int) -> Dict[str, Any]:
    """03_macro_dynamic_changing_nature: Dynamic and interrelated ripple effects across macro sectors."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "03_macro_dynamic_changing_nature"

    prompt = (
        f"A sudden geopolitical conflict overseas triggers international crude oil price spikes, causing domestic fuel "
        f"price hikes in South Africa. For {biz['name']}, refer to the framework and identify how this scenario demonstrates "
        "the dynamic nature of the macro environment."
    )

    options = [
        "A shift in the international environment triggers a ripple effect across the economic and physical environments, impacting business distribution costs.",
        "Changes in consumer brand loyalty automatically alter national municipal zoning ordinances.",
        "Internal human resources conflicts within a factory cause international currency fluctuations.",
        "The macro environment remains completely static until competitors launch new substitute products.",
    ]
    correct_index = 0

    explanation = (
        "The macro environment is dynamic and interconnected. A change in one component (e.g. international geopolitical crisis) "
        "rapidly impacts other components (economic fuel prices, transport logistics), creating external challenges for business."
    )
    marking_points = [
        "Identifies the dynamic interconnectedness of macro environmental variables (1 mark).",
        "Recognises cross-environmental ripple effects from global/economic shifts to enterprise operational costs (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="ENVIRONMENTAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="static_macro_fallacy",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_04(seed: int) -> Dict[str, Any]:
    """04_pestle_framework_acronym_breakdown: Composition and meaning of the PESTLE acronym."""
    rng = random.Random(seed)
    subskill_id = "04_pestle_framework_acronym_breakdown"

    prompt = (
        "Referring to the external scanning framework, which combination correctly expands the PESTLE acronym used "
        "by South African business strategists to analyse the macro environment?"
    )

    options = [
        "Political, Economic, Social, Technological, Legal, and Environmental.",
        "Production, Enterprise, Strategy, Taxation, Leadership, and Ethics.",
        "Personnel, Equity, Sales, Turnover, Liquidity, and Expenditure.",
        "Purchasing, Efficiency, Supply, Transport, Logistics, and Exports.",
    ]
    correct_index = 0

    explanation = (
        "PESTLE stands for Political, Economic, Social, Technological, Legal, and Environmental. "
        "It groups the external components that directly or indirectly influence business survival."
    )
    marking_points = [
        "Correctly identifies all six PESTLE environmental dimensions (2 marks).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="POLITICAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="acronym_definition_error",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_05(seed: int) -> Dict[str, Any]:
    """05_pestle_environmental_scanning_role: Purpose of PESTLE analysis in environmental scanning."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "05_pestle_environmental_scanning_role"

    prompt = (
        f"The executive management team at {biz['name']} conducts an annual PESTLE analysis. "
        "Refer to the macro scanning framework and select the primary strategic objective of performing this scan."
    )

    options = [
        "To systematically identify external threats and opportunities in order to align business strategies and mitigate operational risks.",
        "To calculate exact monthly income tax deductions (PAYE) for administrative office personnel.",
        "To measure internal assembly-line labour efficiency and workstation turnaround times.",
        "To audit internal petty cash slips and reconciliations of monthly stationery vouchers.",
    ]
    correct_index = 0

    explanation = (
        "Environmental scanning using PESTLE enables businesses to identify external threats and opportunities, "
        "anticipate industry shifts, and formulate proactive strategies to maintain competitiveness."
    )
    marking_points = [
        "Explains identification of external threats and opportunities as the primary purpose of PESTLE (1 mark).",
        "Links environmental scanning to strategic risk mitigation and competitive positioning (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="ECONOMIC")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="scanning_purpose_misconception",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_06(seed: int) -> Dict[str, Any]:
    """06_macro_vs_market_boundary_distinction: Distinguishing uncontrollable macro from influenceable market forces."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "06_macro_vs_market_boundary_distinction"

    prompt = (
        f"During a strategy session at {biz['name']}, the marketing manager debates external challenges. "
        "Which of the following challenges belongs strictly to the MACRO environment rather than the MARKET environment?"
    )

    options = [
        "A national increase in the statutory Value-Added Tax (VAT) rate and fuel levies imposed by National Treasury.",
        "A key local commercial customer demanding extended 60-day credit terms on bulk produce deliveries.",
        "A primary wholesale competitor launching an aggressive 2-for-1 pricing promotion in the local district.",
        "A regular freight transport intermediary raising delivery handling fees due to vehicle fleet upgrades.",
    ]
    correct_index = 0

    explanation = (
        "Statutory VAT and national fuel levies are determined by government legislation in the macro (political/legal/economic) environment. "
        "Customers, competitors, and intermediaries are market environment role-players over which a business has some influence."
    )
    marking_points = [
        "Distinguishes macro statutory legislation from market environment role-players (1 mark).",
        "Correctly categorises competitors, customers, and intermediaries under the market environment (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Legal")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="macro_vs_market_confusion",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analysing",
    )


def build_subskill_07(seed: int) -> Dict[str, Any]:
    """07_macro_vs_micro_boundary_distinction: Distinguishing uncontrollable external from fully controllable internal functions."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "07_macro_vs_micro_boundary_distinction"

    prompt = (
        f"{biz['owner']} reviews operational performance at {biz['name']}. Which of the following factors "
        "is an internal element of the MICRO environment, distinct from the uncontrollable MACRO environment?"
    )

    options = [
        "The organisational structure, vision, and operational business functions of the enterprise.",
        "The South African Reserve Bank repurchase (repo) rate dictating national commercial bank interest charges.",
        "The national inflation rate impacting consumer purchasing power across all provinces.",
        "The Consumer Protection Act (CPA) governing national advertising and return standards.",
    ]
    correct_index = 0

    explanation = (
        "The micro environment consists of internal components: business functions (purchasing, production, marketing, etc.), "
        "organisational culture, vision/mission, and management structure, over which the business exercises full control."
    )
    marking_points = [
        "Identifies organisational structure and business functions as internal micro elements (1 mark).",
        "Contrasts internal controllability with external macro variables (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Institutional")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="macro_vs_micro_confusion",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_08(seed: int) -> Dict[str, Any]:
    """08_political_environment_meaning_scope: Scope of the political environment."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "08_political_environment_meaning_scope"

    prompt = (
        f"Referring to the macro factors wheel, how does CAPS define the scope of the POLITICAL environment "
        f"affecting South African commercial enterprises like {biz['name']}?"
    )

    options = [
        "The government, state institutions, political stability, and public and private stakeholders influencing business operations.",
        "The demographic age breakdown and ethnic composition of consumers residing within a 10 km retail radius.",
        "The engineering machinery, robotic automation, and software tools deployed within the production workshop.",
        "The competitive pricing strategies adopted by rival firms operating in the same shopping complex.",
    ]
    correct_index = 0

    explanation = (
        "The political environment represents the government, state institutions, political stability, and both public and "
        "private stakeholders (e.g. investors, trade associations, communities) that influence business operations through policy and governance."
    )
    marking_points = [
        "Defines political environment as government, political stability, and stakeholder influences (1 mark).",
        "Explains how government policies shape the external commercial framework (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Political")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="political_scope_misconception",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_09(seed: int) -> Dict[str, Any]:
    """09_institutional_environment_three_tiers_government: Three tiers of SA government regulating business."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "09_institutional_environment_three_tiers_government"

    prompt = (
        f"{biz['name']} operates in {biz['city']}. Under the institutional environment, which statement accurately "
        "describes how the three tiers of South African government regulate commercial enterprises?"
    )

    options = [
        "National government passes statutory Acts, provincial government administers regional trade regulations, and local municipalities enforce zoning bylaws and trading permits.",
        "Only the national Parliament has authority to regulate businesses, while provinces and municipalities have zero regulatory power.",
        "Local municipalities determine the national repo interest rate, while national government handles municipal water utility meters.",
        "Provincial premiers personally set the corporate tax rates for all private companies operating in their provinces.",
    ]
    correct_index = 0

    explanation = (
        "The institutional environment comprises the three levels of government in South Africa: National (national legislation and tax policy), "
        "Provincial (regional development and regulations), and Local/Municipal (zoning, health inspection permits, and trading by-laws)."
    )
    marking_points = [
        "Identifies national, provincial, and local government tiers (1 mark).",
        "Accurately links each tier to its respective regulatory role (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="POLITICAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="institutional_tiers_confusion",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_10(seed: int) -> Dict[str, Any]:
    """10_political_challenges_strikes_instability: Impact of political instability, protests, and civil unrest."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "10_political_challenges_strikes_instability"

    prompt = (
        f"Widespread civil protests and road blockades in an industrial corridor disrupt dispatch trucks for {biz['name']}. "
        "Refer to the macro environment framework and identify the primary operational challenge posed by political instability."
    )

    options = [
        "Delays in productivity and supply deliveries, damage to physical assets, and reduced investor confidence.",
        "An immediate drop in statutory company tax rates enacted by National Treasury.",
        "An automatic appreciation in the exchange value of the South African Rand on foreign currency bourses.",
        "A mandatory reduction in the minimum wage rates payable to general manufacturing labourers.",
    ]
    correct_index = 0

    explanation = (
        "Political instability, service delivery protests, and strikes cause severe delays in productivity, disrupt transport logistics, "
        "threaten property safety, and erode domestic and foreign investor confidence."
    )
    marking_points = [
        "Explains how political instability halts production and logistics (1 mark).",
        "Identifies long-term negative impact on investment confidence (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="POLITICAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="political_instability_impact",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_11(seed: int) -> Dict[str, Any]:
    """11_political_challenges_corruption_governance: Corruption and governance challenges in the macro environment."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "11_political_challenges_corruption_governance"

    prompt = (
        f"Reports of corruption in municipal procurement tenders for infrastructure maintenance affect the local business district. "
        f"Why is corruption considered a major challenge in the macro environment for enterprises like {biz['name']}?"
    )

    options = [
        "It undermines the rule of law, diverts public funds from infrastructure, distorts fair competition, and erodes stakeholder trust.",
        "It leads to excessive competition among local retail suppliers, resulting in lower retail prices for consumers.",
        "It forces commercial banks to immediately eliminate all credit card transaction processing fees.",
        "It creates free public advertising campaigns for established small business enterprises.",
    ]
    correct_index = 0

    explanation = (
        "Corruption undermines fair competitive tender processes, misallocates public resources, compromises essential infrastructure, "
        "and damages the integrity of the economic system, causing investors and shareholders to lose confidence."
    )
    marking_points = [
        "Explains corruption's erosion of fair trade and public infrastructure (1 mark).",
        "Links corruption to loss of business confidence and market distortion (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Political")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="corruption_impact_misconception",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_12(seed: int) -> Dict[str, Any]:
    """12_political_taxation_policy_impact: Corporate tax, customs tariffs, and tax policy changes."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "12_political_taxation_policy_impact"

    prompt = (
        f"When government increases corporate tax rates or imposes higher customs duties on imported capital equipment, "
        f"what direct impact does this political/institutional policy have on {biz['name']}?"
    )

    options = [
        "It increases the cost of doing business, reducing net profit margins and available retained earnings for capital reinvestment.",
        "It increases consumer disposable income, leading to an immediate surge in retail demand for luxury items.",
        "It eliminates the need for businesses to maintain registered financial accounts and tax invoices.",
        "It lowers the overall cost of imported raw materials for domestic manufacturers.",
    ]
    correct_index = 0

    explanation = (
        "Tax policy directly influences business costs. Higher corporate taxes or customs tariffs reduce retained earnings "
        "and net profit margins, effectively acting as an external operational cost increase."
    )
    marking_points = [
        "Identifies increased tax as an operational cost burden (1 mark).",
        "Explains reduction in retained profits and reinvestment capacity (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="POLITICAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="tax_policy_effect",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_13(seed: int) -> Dict[str, Any]:
    """13_consumer_rights_organisations_political_role: Consumer watchdog bodies and consumer activism."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "13_consumer_rights_organisations_political_role"

    prompt = (
        f"A national consumer watchdog organisation issues a public warning regarding false advertising claims in the "
        f"{biz['sector']} sector. How do consumer rights organisations in the political environment challenge commercial enterprises?"
    )

    options = [
        "They can mobilize public consumer boycotts, lodge regulatory complaints, and prevent the sale of non-compliant products.",
        "They can unilaterally alter prime bank lending rates set by the South African Reserve Bank.",
        "They can confiscate enterprise bank balances without obtaining a court order.",
        "They can dissolve registered private companies without municipal consultation.",
    ]
    correct_index = 0

    explanation = (
        "Consumer rights organisations hold businesses accountable. They can advocate for boycotts, publish damaging safety reports, "
        "and lobby regulatory bodies to bar products failing national consumer protection standards."
    )
    marking_points = [
        "Identifies consumer watchdog powers: boycotts, regulatory complaints, product bans (1 mark).",
        "Explains the reputational and financial risk to non-compliant businesses (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Social")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="consumer_activism_role",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_14(seed: int) -> Dict[str, Any]:
    """14_economic_environment_meaning_scope: Scope of the economic environment."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "14_economic_environment_meaning_scope"

    prompt = (
        f"Referring to the macro scanning framework, which statement correctly defines the ECONOMIC environment "
        f"affecting {biz['name']}?"
    )

    options = [
        "All external financial and monetary factors that influence consumer buying power, cost of production, and commercial market behaviour.",
        "The internal physical machinery and office layout designs configured inside factory premises.",
        "The cultural heritage, religious dietary practices, and language preferences of staff members.",
        "The municipal zoning bylaws regulating display billboard dimensions outside retail outlets.",
    ]
    correct_index = 0

    explanation = (
        "The economic environment encompasses all external factors affecting buying habits of consumers and businesses, "
        "including inflation, interest rates, currency exchange rates, fuel prices, and national economic growth cycles."
    )
    marking_points = [
        "Defines economic environment as external factors shaping purchasing power and commercial behaviour (1 mark).",
        "Accurately lists key macroeconomic indicators (inflation, interest rates, exchange rates) (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="ECONOMIC")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="economic_definition_error",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_15(seed: int) -> Dict[str, Any]:
    """15_economic_inflation_eroding_purchasing_power: Inflation mechanics and cost-push impacts."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "15_economic_inflation_eroding_purchasing_power"

    prompt = (
        f"Referring to the economic indicators trend graph, inflation has steadily increased across consecutive quarters. "
        f"How does sustained high inflation pose a critical challenge to {biz['name']} and its customers?"
    )

    options = [
        "It erodes the purchasing power of money, causing input costs to escalate while reducing consumer disposable income.",
        "It automatically reduces raw material purchase prices and increases real employee take-home wages.",
        "It eliminates transport fuel levies and lowers commercial electricity utility tariffs.",
        "It causes commercial bank loan interest rates to automatically drop to 0% per annum.",
    ]
    correct_index = 0

    explanation = (
        "Inflation decreases the purchasing power of money. As the general price level rises, operational input costs "
        "(transport, raw materials) surge, while consumers have less disposable income to spend on goods, hurting business sales."
    )
    marking_points = [
        "Defines inflation as a general increase in prices and erosion of purchasing power (1 mark).",
        "Explains dual impact: escalating business input costs and suppressed consumer spending (1 mark).",
    ]

    diag = build_economic_indicators_trend_svg(seed, indicator_type="INFLATION")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="inflation_purchasing_power_confusion",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_16(seed: int) -> Dict[str, Any]:
    """16_economic_interest_rates_cost_of_capital: SARB repo rate, cost of borrowing and debt servicing."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "16_economic_interest_rates_cost_of_capital"

    prompt = (
        f"The South African Reserve Bank increases the repo rate by 75 basis points (0,75%). Refer to the economic "
        f"indicators trend graph and explain why this interest rate hike is a challenge for {biz['name']}."
    )

    options = [
        "It increases the cost of financing commercial loans/overdrafts and reduces consumer spending as household debt repayments rise.",
        "It immediately reduces the price of raw materials and increases business profit margins.",
        "It allows businesses to borrow bank funds at zero financing cost without collateral requirements.",
        "It forces international customers to pay higher customs import tariffs on South African manufactured goods.",
    ]
    correct_index = 0

    explanation = (
        "An increase in interest rates raises the cost of capital on bank overdrafts and loans for businesses, while simultaneously "
        "increasing monthly bond and vehicle repayments for consumers, dampening consumer demand."
    )
    marking_points = [
        "Explains higher interest rates increase commercial borrowing costs (1 mark).",
        "Links rate hikes to reduced consumer disposable income due to higher debt servicing (1 mark).",
    ]

    diag = build_economic_indicators_trend_svg(seed, indicator_type="REPO")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="interest_vs_inflation_confusion",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_17(seed: int) -> Dict[str, Any]:
    """17_economic_exchange_rate_fluctuations: Rand (ZAR) currency volatility on imports and exports."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "17_economic_exchange_rate_fluctuations"

    prompt = (
        f"Referring to the exchange rate volatility trend graph, the South African Rand (ZAR) has depreciated from "
        f"R17,50 to R19,20 against the US Dollar. For an enterprise importing machinery components, what is the consequence?"
    )

    options = [
        "Imported machinery components become substantially more expensive in Rand terms, increasing capital expenditure costs.",
        "Imported components become much cheaper to purchase, resulting in substantial cost savings for the importer.",
        "The enterprise no longer requires foreign exchange clearance through commercial banks.",
        "Domestic consumers automatically double their purchase volume of imported electronics.",
    ]
    correct_index = 0

    explanation = (
        "When the Rand depreciates (weakens against foreign currencies), more Rands are required to purchase the same Dollar-priced "
        "goods. This makes imported capital equipment, raw materials, and fuel more expensive, squeezing profit margins."
    )
    marking_points = [
        "Explains that currency depreciation makes foreign imports more expensive in domestic currency (1 mark).",
        "Identifies negative cost impact on capital equipment and imported inputs (1 mark).",
    ]

    diag = build_economic_indicators_trend_svg(seed, indicator_type="EXCHANGE")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="exchange_rate_direction_confusion",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_18(seed: int) -> Dict[str, Any]:
    """18_economic_credit_conditions_banking_liquidity: Bank risk assessments and credit constraints on SMMEs."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "18_economic_credit_conditions_banking_liquidity"

    prompt = (
        f"During economic downturns, commercial banks tighten credit lending criteria. For a growing business like "
        f"{biz['name']}, why do strict credit conditions pose a macro environment challenge?"
    )

    options = [
        "It limits access to essential working capital and expansion finance, stalling operational growth and cash flow management.",
        "It forces businesses to sell goods exclusively on 12-month interest-free credit terms to all walk-in retail shoppers.",
        "It automatically dissolves all registered commercial mortgage bonds held against business properties.",
        "It compels municipal authorities to cancel commercial water and electricity connection fees.",
    ]
    correct_index = 0

    explanation = (
        "Commercial banks balance risk and return. Stringent credit conditions restrict the availability of bank overdrafts "
        "and expansion loans, making it difficult for enterprises to bridge working capital shortfalls or invest in new equipment."
    )
    marking_points = [
        "Explains that tightened bank credit restricts access to debt financing and working capital (1 mark).",
        "Connects liquidity constraints to suppressed business expansion and cash flow bottlenecks (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="ECONOMIC")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="credit_conditions_challenge",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_19(seed: int) -> Dict[str, Any]:
    """19_economic_business_cycles_recession_impact: Economic boom vs recessionary contractions."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "19_economic_business_cycles_recession_impact"

    prompt = (
        f"Statistics South Africa announces two consecutive quarters of negative GDP growth, confirming a technical recession. "
        f"Refer to the macro scanning framework and identify the primary risk faced by {biz['name']} during a recession."
    )

    options = [
        "Aggregate consumer demand contracts sharply, leading to declining sales revenue and potential enterprise insolvency.",
        "Consumer demand for non-essential luxury items surges as household disposable income increases.",
        "The national government introduces a 0% corporate tax rate for all manufacturing businesses.",
        "Commercial banks eliminate all outstanding interest charges on enterprise loans.",
    ]
    correct_index = 0

    explanation = (
        "An economic recession is a downswing in the business cycle marked by falling GDP, company closures, rising unemployment, "
        "and severely reduced consumer spending, threatening enterprise liquidity and survival."
    )
    marking_points = [
        "Defines recession as negative GDP growth / downswing in the business cycle (1 mark).",
        "Identifies drop in consumer spending and revenue contraction as primary risks (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="ECONOMIC")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="business_cycle_effects",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_20(seed: int) -> Dict[str, Any]:
    """20_economic_unemployment_disposable_income: High national unemployment limiting disposable income."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "20_economic_unemployment_disposable_income"

    prompt = (
        f"South Africa's official unemployment rate exceeds 30%. How does high structural unemployment in the macro "
        f"environment affect commercial enterprises like {biz['name']}?"
    )

    options = [
        "It suppresses aggregate consumer disposable income, limiting the size of the addressable consumer market.",
        "It guarantees an abundance of highly experienced technical robotics engineers at zero recruitment cost.",
        "It causes commercial bank mortgage interest rates to drop automatically below zero.",
        "It eliminates municipal rates and taxes for all commercial shopping malls.",
    ]
    correct_index = 0

    explanation = (
        "High unemployment means millions of citizens lack earned income, which severely suppresses aggregate disposable "
        "income. As a result, consumer demand remains constrained, limiting business sales volume and growth potential."
    )
    marking_points = [
        "Links high unemployment to depressed disposable income and consumer demand (1 mark).",
        "Explains the constraint on enterprise revenue growth and market size (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Economic")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="unemployment_demand_link",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_21(seed: int) -> Dict[str, Any]:
    """21_social_environment_meaning_scope: Scope of the social environment."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "21_social_environment_meaning_scope"

    prompt = (
        f"Referring to the macro factors wheel, which statement accurately defines the SOCIAL environment "
        f"affecting South African commercial businesses like {biz['name']}?"
    )

    options = [
        "The immediate physical and social setting in which people live and the societal community standards in which businesses operate.",
        "The statutory parliamentary acts and court judgements governing employer-employee wage contracts.",
        "The electronic circuitry, automated servers, and fibre-optic cable infrastructure of the enterprise.",
        "The direct bilateral price agreements negotiated between a factory and its wholesale suppliers.",
    ]
    correct_index = 0

    explanation = (
        "The social environment refers to the immediate physical and social setting in which people live and the society "
        "in which businesses operate, encompassing demographics, cultural customs, lifestyle patterns, and socio-economic realities."
    )
    marking_points = [
        "Defines social environment as the societal setting, communities, and lifestyles surrounding business (1 mark).",
        "Distinguishes social factors from statutory laws and internal technologies (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Social")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="social_scope_definition",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_22(seed: int) -> Dict[str, Any]:
    """22_social_challenges_poverty_inequality: Poverty and wealth inequality constraints on business."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "22_social_challenges_poverty_inequality"

    prompt = (
        f"High levels of poverty and income inequality characterize many communities surrounding {biz['city']}. "
        f"What is the primary commercial challenge this social factor creates for {biz['name']}?"
    )

    options = [
        "Low household incomes limit purchasing power, forcing consumers to spend only on basic survival necessities.",
        "Impoverished communities have unlimited discretionary income to spend on high-end luxury fashion items.",
        "It eliminates all municipal property rates and water utility charges for commercial properties.",
        "It provides businesses with completely free state-subsidized transport for all outbound freight.",
    ]
    correct_index = 0

    explanation = (
        "Poverty and high income inequality restrict the purchasing power of the population. When families struggle to cover "
        "basic survival needs (food, transport, shelter), demand for higher-margin goods drops, limiting retail turnover."
    )
    marking_points = [
        "Identifies poverty and inequality as drivers of restricted purchasing power (1 mark).",
        "Explains how low incomes confine consumer spending strictly to basic necessities (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="SOCIAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="poverty_economic_impact",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_23(seed: int) -> Dict[str, Any]:
    """23_social_challenges_crime_security_costs: Burden of crime, theft, vandalism, and security overheads."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "23_social_challenges_crime_security_costs"

    prompt = (
        f"{biz['name']} operates warehouses in an area experiencing cable theft, burglaries, and hijacking threats. "
        "Refer to the macro environment framework and identify the direct financial impact of crime on the business."
    )

    options = [
        "Increased operating expenditure on armed security, surveillance systems, insurance premiums, and inventory replacement.",
        "An immediate reduction in commercial property insurance premiums due to higher local police patrols.",
        "An automatic state refund of all monthly corporate tax payments to compensate for security risks.",
        "An immediate surge in consumer walk-in traffic during evening retail trading hours.",
    ]
    correct_index = 0

    explanation = (
        "Crime imposes heavy direct and indirect costs on businesses: expensive private security guards, alarm and camera installations, "
        "inflated insurance premiums, losses from stolen stock/equipment, and restricted operating hours."
    )
    marking_points = [
        "Identifies security costs, insurance premiums, and stock loss as direct costs of crime (1 mark).",
        "Explains how crime erodes operating profit margins and disrupts business hours (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="SOCIAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="crime_overhead_burden",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_24(seed: int) -> Dict[str, Any]:
    """24_social_health_epidemics_hiv_aids_productivity: Chronic illnesses and pandemics impacting workforce productivity."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "24_social_health_epidemics_hiv_aids_productivity"

    prompt = (
        f"Public health challenges including HIV/AIDS, tuberculosis, and viral pandemics affect workforce communities. "
        f"Why do these health issues in the social environment pose a severe challenge to {biz['name']}?"
    )

    options = [
        "They cause high employee absenteeism, reduced physical productivity, loss of experienced staff, and increased recruitment and retraining costs.",
        "They result in an immediate decrease in employee sick leave claims and higher factory assembly output.",
        "They eliminate the need for employee wellness programmes and health insurance benefits.",
        "They automatically lower the statutory company income tax rate levied by government.",
    ]
    correct_index = 0

    explanation = (
        "Serious public health issues reduce worker productivity, increase absenteeism and funeral leave, deplete institutional skills, "
        "and force enterprises to spend more on recruiting, training replacements, and providing employee wellness support."
    )
    marking_points = [
        "Explains that health epidemics cause absenteeism, lost productivity, and skills loss (1 mark).",
        "Identifies elevated training, recruitment, and healthcare costs for employers (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Social")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="health_productivity_impact",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_25(seed: int) -> Dict[str, Any]:
    """25_cultural_environment_traditions_customs: Cultural customs, religious traditions, and dietary norms."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "25_cultural_environment_traditions_customs"

    prompt = (
        f"South Africa has rich cultural and religious diversity. For a food and consumer goods business like "
        f"{biz['name']}, why is understanding the CULTURAL environment critical for commercial success?"
    )

    options = [
        "Cultural traditions, religious holidays, and dietary practices (such as Halal and Kosher) dictate consumer product preferences and purchasing patterns.",
        "Cultural customs determine national prime bank lending rates set by commercial banking institutions.",
        "Understanding cultural traditions allows a business to bypass municipal trading licensing requirements.",
        "Cultural beliefs dictate statutory corporate tax submission deadlines with the South African Revenue Service.",
    ]
    correct_index = 0

    explanation = (
        "The cultural environment includes customs, traditions, and religious values. Businesses must adapt their product ranges "
        "(e.g. dietary certifications like Halal/Kosher, festive seasonal ranges) to respect and align with diverse consumer beliefs."
    )
    marking_points = [
        "Defines cultural environment as customs, traditions, and religious values shaping customer demand (1 mark).",
        "Provides examples such as dietary certifications and festive purchasing cycles (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Cultural")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="cultural_factors_relevance",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


# Master registry mapping for Archetypes 01–25
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_macro_environment_definition_meaning": build_subskill_01,
    "02_macro_lack_of_control_rationale": build_subskill_02,
    "03_macro_dynamic_changing_nature": build_subskill_03,
    "04_pestle_framework_acronym_breakdown": build_subskill_04,
    "05_pestle_environmental_scanning_role": build_subskill_05,
    "06_macro_vs_market_boundary_distinction": build_subskill_06,
    "07_macro_vs_micro_boundary_distinction": build_subskill_07,
    "08_political_environment_meaning_scope": build_subskill_08,
    "09_institutional_environment_three_tiers_government": build_subskill_09,
    "10_political_challenges_strikes_instability": build_subskill_10,
    "11_political_challenges_corruption_governance": build_subskill_11,
    "12_political_taxation_policy_impact": build_subskill_12,
    "13_consumer_rights_organisations_political_role": build_subskill_13,
    "14_economic_environment_meaning_scope": build_subskill_14,
    "15_economic_inflation_eroding_purchasing_power": build_subskill_15,
    "16_economic_interest_rates_cost_of_capital": build_subskill_16,
    "17_economic_exchange_rate_fluctuations": build_subskill_17,
    "18_economic_credit_conditions_banking_liquidity": build_subskill_18,
    "19_economic_business_cycles_recession_impact": build_subskill_19,
    "20_economic_unemployment_disposable_income": build_subskill_20,
    "21_social_environment_meaning_scope": build_subskill_21,
    "22_social_challenges_poverty_inequality": build_subskill_22,
    "23_social_challenges_crime_security_costs": build_subskill_23,
    "24_social_health_epidemics_hiv_aids_productivity": build_subskill_24,
    "25_cultural_environment_traditions_customs": build_subskill_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

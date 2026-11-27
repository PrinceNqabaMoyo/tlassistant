"""Grade 10 Business Studies - Term 1 - Topic 4: The interrelationship of the micro market & macro environments.
Archetypes 26 through 50.

Strictly adhering to:
- 6-Pillar Generator Contract
- Subskills 26–50: Intermediaries, Competitors, Macro->Micro->Market Transmission Chains, SWOT mapping, and Multi-Tier Synthesis
- Dynamic seed-varied vector 2D SVGs
- Zero diagram description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict

from app.utils.grade10_business_studies.term_1.interrelationship_common import (
    build_concentric_environments_svg,
    build_radial_micro_functions_svg,
    build_three_environments_ripple_chain_svg,
    make_interrelationship_question,
    pick_enterprise,
)


# ---------------------------------------------------------------------------
# Archetypes 26–50
# ---------------------------------------------------------------------------

def build_subskill_26(seed: int) -> Dict[str, Any]:
    """26_intermediary_reliability_price_quality_impact: Intermediary reliability affecting end price and quality."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "26_intermediary_reliability_price_quality_impact"

    prompt = (
        f"If {ent['intermediary']}, the logistics distributor for {ent['name']}, experiences frequent refrigerated truck breakdowns, "
        "how does this market environment failure impact the manufacturer and its customers?"
    )

    options = [
        "Product perishable quality degrades before reaching retail shelves, leading to customer complaints, return losses, and brand reputation damage.",
        "The manufacturer is automatically exempt from submitting monthly VAT returns to the South African Revenue Service.",
        "Consumers receive instant 100% cash refunds directly from municipal utility councils.",
        "The distributor's breakdowns automatically lower the national repo interest rate.",
    ]
    correct_index = 0

    explanation = (
        "Intermediaries directly influence the final condition and retail price of goods. Unreliable transport or poor storage "
        "damages perishable products, tarnishing the manufacturer's brand image and causing financial losses."
    )
    marking_points = [
        "Explains that intermediary handling directly impacts delivered product quality and customer satisfaction (1 mark).",
        "Identifies manufacturer financial loss and brand reputational damage from intermediary failures (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="intermediary_quality_impact",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_27(seed: int) -> Dict[str, Any]:
    """27_intermediary_agents_commission_distribution: Commission agents expanding geographic access."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "27_intermediary_agents_commission_distribution"

    prompt = (
        f"{ent['name']} contracts independent regional commercial agents to sell its products across outlying rural territories. "
        "Under CAPS Section 5.2, how do commission agents function in the market environment?"
    )

    options = [
        "They represent the enterprise and sell goods on its behalf in exchange for a percentage-based commission, expanding geographical market penetration without fixed salary overheads.",
        "They purchase 100% of the manufacturing factory's shares and become registered majority equity owners.",
        "They set municipal property assessment rates for all industrial manufacturing buildings.",
        "They manage the internal employee disciplinary hearings inside the human resources office.",
    ]
    correct_index = 0

    explanation = (
        "Agents are intermediaries that sell goods on behalf of a business for a commission. They enable manufacturers "
        "to reach remote or specialized customer segments without establishing costly physical branch networks."
    )
    marking_points = [
        "Defines agents as intermediaries selling goods for a commission (1 mark).",
        "Explains geographic market expansion without incurring fixed physical overheads (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="commission_agent_role",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_28(seed: int) -> Dict[str, Any]:
    """28_intermediary_agent_networking_collaboration: Intermediary sub-contracting and logistics networking."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "28_intermediary_agent_networking_collaboration"

    prompt = (
        f"When {ent['intermediary']} faces delivery restrictions in mountainous rural areas, it subcontracts local 4x4 courier agents. "
        "What does this collaboration illustrate regarding intermediary networks in the market environment?"
    )

    options = [
        "Intermediaries network and sub-contract with localized partners to ensure uninterrupted last-mile delivery and overcome geographical accessibility constraints.",
        "Subcontracting delivery agents is strictly prohibited by South African commercial law under all circumstances.",
        "It forces the manufacturing enterprise to permanently cease operations in that province.",
        "It allows local courier drivers to set the national statutory repo interest rate.",
    ]
    correct_index = 0

    explanation = (
        "CAPS Section 5.2 highlights that delivery intermediaries frequently partner with specialized local agents to overcome "
        "geographic barriers, ensuring goods reach consumers efficiently regardless of remote physical terrain."
    )
    marking_points = [
        "Identifies intermediary networking to overcome physical and geographical access hurdles (1 mark).",
        "Explains how localized sub-contracting ensures uninterrupted customer supply chains (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="intermediary_networking_synergy",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_29(seed: int) -> Dict[str, Any]:
    """29_business_competitor_dynamics_pricing_pressure: Rival businesses selling similar goods; price wars and margins."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "29_business_competitor_dynamics_pricing_pressure"

    prompt = (
        f"{ent['competitor']} launches an aggressive 25% price discount campaign in direct competition with {ent['name']}. "
        "Why does intense competition in the market environment pose a significant commercial challenge?"
    )

    options = [
        "Competitors selling substitute products can erode market share and spark price wars, forcing the enterprise to reduce prices and accept lower profit margins.",
        "Competitors have legal authority to enter the enterprise's premises and dismantle its manufacturing machinery.",
        "Intense market competition causes the South African Reserve Bank to immediately abolish company taxation.",
        "Rival businesses are legally obliged to deposit 50% of their gross turnover into the enterprise's bank account.",
    ]
    correct_index = 0

    explanation = (
        "Competitors offer substitute goods to the same target market. Fierce competition creates downward pricing pressure, "
        "erodes market share, and can trigger margin-destroying price wars if businesses cannot differentiate themselves."
    )
    marking_points = [
        "Defines competitors as rival firms selling similar goods to the same customer base (1 mark).",
        "Explains risk: downward price pressure, margin compression, and loss of market share (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="competitor_pricing_pressure",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_30(seed: int) -> Dict[str, Any]:
    """30_competitor_analysis_differentiation_strategy: Competitor analysis and non-price differentiation."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "30_competitor_analysis_differentiation_strategy"

    prompt = (
        f"Rather than engaging in a destructive price war with {ent['competitor']}, {ent['name']} implements non-price differentiation. "
        "Which strategy best allows a business to defend its market share through non-price competition?"
    )

    options = [
        "Enhancing product durability, offering superior customer after-sales support, eco-friendly certifications, and extended warranties.",
        "Engaging in unlawful industrial espionage to sabotage the competitor's factory electrical wiring.",
        "Filing false criminal fraud charges against the competitor's retail cashier staff.",
        "Immediately firing all internal factory quality assurance inspectors.",
    ]
    correct_index = 0

    explanation = (
        "Non-price differentiation builds competitive advantage through product excellence, superior customer service, warranties, "
        "innovative features, and strong brand loyalty, insulating the business against pure price competition."
    )
    marking_points = [
        "Recommends non-price differentiation (superior quality, warranties, service, brand trust) (1 mark).",
        "Explains how differentiation avoids destructive price wars and preserves profit margins (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="differentiation_vs_price_war",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_31(seed: int) -> Dict[str, Any]:
    """31_competitor_strategic_alliances_joint_ventures: Legitimate alliances sharing R&D vs unlawful collusive pricing."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "31_competitor_strategic_alliances_joint_ventures"

    prompt = (
        f"{ent['name']} and several industry rivals consider forming a joint strategic alliance to fund green recycling research. "
        "Under South African Competition law, what distinguishes a lawful strategic alliance from an unlawful collusive cartel?"
    )

    options = [
        "Lawful alliances collaborate on non-commercial R&D or environmental initiatives, whereas unlawful cartels conspire to fix retail prices or divide markets.",
        "Lawful alliances allow competitors to secretly manipulate national interest rates set by the central bank.",
        "All forms of collaboration between competing businesses are automatically treasonous under the South African Constitution.",
        "Unlawful cartels are government-sponsored programmes designed to support small emerging enterprises.",
    ]
    correct_index = 0

    explanation = (
        "Lawful alliances combine resources for mutually beneficial non-collusive projects (e.g. shared recycling facilities, industry training). "
        "Unlawful cartels engage in anti-competitive price-fixing, market division, or collusive tendering, violating the Competition Act."
    )
    marking_points = [
        "Distinguishes legitimate resource-sharing alliances from prohibited price-fixing cartels (1 mark).",
        "Identifies statutory compliance with the Competition Act to protect fair market competition (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="alliance_vs_collusion",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analysing",
    )


def build_subskill_32(seed: int) -> Dict[str, Any]:
    """32_competitor_new_entrants_market_share_erosion: Low barriers to entry allowing disruptive new competitors."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "32_competitor_new_entrants_market_share_erosion"

    prompt = (
        f"A well-funded new multinational competitor enters the domestic market, opening modern retail outlets next to {ent['name']}. "
        "Under CAPS Section 5.2, how do new market entrants pose a distinct challenge to established businesses?"
    )

    options = [
        "They introduce substitute goods and aggressive promotional pricing that further divides consumer demand and shrinks established market share.",
        "They are legally entitled to seize the registered patents and trademarks of established domestic enterprises.",
        "They automatically take over the existing business's municipal utility billing accounts.",
        "They force all existing commercial bank branches in the province to permanently close down.",
    ]
    correct_index = 0

    explanation = (
        "New market entrants increase industry supply and intensify competition. By dividing existing consumer demand, "
        "they shrink established firms' market share and can compel price reductions that threaten profitability."
    )
    marking_points = [
        "Explains that new entrants fragment market demand and reduce established market share (1 mark).",
        "Identifies heightened competitive pressure on pricing and customer retention (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="new_entrants_market_threat",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_33(seed: int) -> Dict[str, Any]:
    """33_market_challenges_uncontrollability_coping: Coping with uncontrollable market factors."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "33_market_challenges_uncontrollability_coping"

    prompt = (
        f"Because {ent['name']} cannot force consumers to buy its products or stop {ent['competitor']} from launching promotions, "
        "how must an enterprise strategically cope with challenges in the market environment?"
    )

    options = [
        "By continuously analyzing market trends, differentiating products, maintaining supplier loyalty, and adapting marketing mixes to retain customer preference.",
        "By issuing mandatory decrees ordering consumers to stop visiting competitor retail stores.",
        "By permanently halting all production and liquidating company assets whenever a rival advertises.",
        "By demanding that the municipal police department arrest all rival store managers.",
    ]
    correct_index = 0

    explanation = (
        "Because market forces cannot be directly controlled, successful businesses adapt strategically: conducting competitor analysis, "
        "fostering customer loyalty programmes, innovating product lines, and securing reliable supplier networks."
    )
    marking_points = [
        "Recognises that market forces cannot be directly controlled by a single business (1 mark).",
        "Recommends strategic adaptation: differentiation, customer loyalty, and market intelligence (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="market_adaptation_vs_control",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_34(seed: int) -> Dict[str, Any]:
    """34_macro_to_micro_to_market_transmission_chain: Three-environment transmission chain."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "34_macro_to_micro_to_market_transmission_chain"

    prompt = (
        f"Referring to the three-environment transmission chain diagram, what core principle describes how external macro events "
        f"cascade into the internal micro operations of {ent['name']} and subsequently affect the market environment?"
    )

    options = [
        "A macro external trigger forces micro operational cost and pricing adjustments, which in turn alter market customer demand and competitive dynamics.",
        "Macro environmental events have zero impact on internal business costs or market retail pricing.",
        "The micro environment controls national macroeconomic variables without being influenced by external forces.",
        "Market customer demand changes always precede and cause international geopolitical conflicts.",
    ]
    correct_index = 0

    explanation = (
        "under standard South African principles Section 5.3, the three environments are linked in a transmission chain: macro changes (inflation, interest rates, laws) "
        "alter micro enterprise costs and production decisions, which then dictate market product pricing and consumer demand."
    )
    marking_points = [
        "Explains the cascading transmission chain: Macro trigger -> Micro reaction -> Market outcome (1 mark).",
        "Demonstrates understanding of environmental interconnectedness across all three tiers (1 mark).",
    ]

    diag = build_three_environments_ripple_chain_svg(seed, scenario_type="INTEREST_RATE")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="three_environments_transmission_chain",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_35(seed: int) -> Dict[str, Any]:
    """35_interest_rate_hike_ripple_cost_demand: Macro repo rate hike raising micro debt costs and dampening market demand."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "35_interest_rate_hike_ripple_cost_demand"

    prompt = (
        f"Referring to the transmission chain diagram, the South African Reserve Bank raises the repo rate by 100 basis points. "
        f"Trace the exact ripple effect through {ent['name']} (micro) into consumer purchasing (market)."
    )

    options = [
        "Macro interest rate hike increases micro overdraft and financing costs, forcing higher product selling prices, which dampens consumer market demand.",
        "Macro interest rate hike lowers micro production costs, allowing the business to double staff salaries while retail demand surges.",
        "Macro interest rate hike causes commercial banks to forgive all enterprise debts, leading to free retail giveaways.",
        "Macro interest rate hike has zero effect on business costs because interest rates only apply to government departments.",
    ]
    correct_index = 0

    explanation = (
        "This is the canonical CAPS Section 5.3 worked example: a Macro interest rate hike raises Micro borrowing and production costs; "
        "the business passes these costs into higher selling prices; higher retail prices and tighter credit reduce Market consumer demand."
    )
    marking_points = [
        "Traces Macro monetary policy to Micro interest expense and production cost escalation (1 mark).",
        "Connects price increases and tightened credit to contracted Market consumer purchasing (1 mark).",
    ]

    diag = build_three_environments_ripple_chain_svg(seed, scenario_type="INTEREST_RATE")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="interest_rate_ripple_effect",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_36(seed: int) -> Dict[str, Any]:
    """36_fuel_price_hike_ripple_logistics_retail: Macro oil price surge raising micro transport costs and retail fees."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "36_fuel_price_hike_ripple_logistics_retail"

    prompt = (
        f"Referring to the transmission chain diagram, international crude oil prices surge, driving domestic petrol up by R2,50/litre. "
        f"How does this macro shock ripple through {ent['name']} and into the market environment?"
    )

    options = [
        "Macro fuel hike raises micro freight and distribution expenses, forcing higher retail delivery surcharges that deter price-sensitive shoppers.",
        "Macro fuel hike automatically lowers all trucking transport rates across domestic provincial highways.",
        "Macro fuel hike enables the enterprise to distribute finished products to consumer homes free of charge.",
        "Macro fuel hike eliminates the need for enterprise delivery vehicles to purchase motor vehicle licenses.",
    ]
    correct_index = 0

    explanation = (
        "Fuel price increases in the macro environment immediately escalate micro operational delivery expenses; "
        "to maintain margins, the enterprise increases retail delivery tariffs, prompting market consumers to reduce order frequencies."
    )
    marking_points = [
        "Identifies Macro fuel price shock increasing Micro transport and freight costs (1 mark).",
        "Explains resultant retail delivery price increases and customer demand resistance (1 mark).",
    ]

    diag = build_three_environments_ripple_chain_svg(seed, scenario_type="FUEL")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="fuel_price_transmission_ripple",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_37(seed: int) -> Dict[str, Any]:
    """37_statutory_vat_increase_ripple_consumer_demand: Macro statutory VAT hike forcing micro pricing adjustments."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "37_statutory_vat_increase_ripple_consumer_demand"

    prompt = (
        f"Referring to the transmission chain diagram, government increases the statutory VAT rate. Trace the ripple effect "
        f"through the internal administration of {ent['name']} into market customer demand."
    )

    options = [
        "Macro tax legislation requires micro IT billing and price recalibration; higher final shelf prices decrease consumer real purchasing power.",
        "Macro tax increases cause consumers to gain extra disposable cash to spend on luxury leisure products.",
        "Macro tax legislation allows the enterprise to retain 100% of all collected VAT for private shareholder dividends.",
        "Macro tax changes automatically freeze all commercial bank lending accounts for six months.",
    ]
    correct_index = 0

    explanation = (
        "A statutory VAT hike is an uncontrollable macro legislative mandate. The enterprise must update its accounting, invoicing, "
        "and pricing systems (micro); the resulting higher final retail price reduces market consumers' disposable purchasing power."
    )
    marking_points = [
        "Traces Macro statutory tax legislation to Micro system re-pricing and compliance costs (1 mark).",
        "Explains Market consumer reaction: reduced real purchasing power and lower sales volumes (1 mark).",
    ]

    diag = build_three_environments_ripple_chain_svg(seed, scenario_type="VAT")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="vat_transmission_ripple",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_38(seed: int) -> Dict[str, Any]:
    """38_minimum_wage_legislation_ripple_labour_cost: Macro labour legislation raising micro wage bills."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "38_minimum_wage_legislation_ripple_labour_cost"

    prompt = (
        f"The Minister of Employment and Labour gazettes an above-inflation increase in the National Minimum Wage. "
        f"How does this macro legal mandate ripple through {ent['name']} and affect the market environment?"
    )

    options = [
        "Micro production payroll costs surge, prompting management to improve labour productivity or adjust product prices, while boosting low-income consumer market spending.",
        "The enterprise is legally permitted to cease paying all employee salaries indefinitely.",
        "National minimum wage laws force all commercial businesses to shut down factory operations within 48 hours.",
        "The wage legislation eliminates all municipal electricity and water utility bills for manufacturers.",
    ]
    correct_index = 0

    explanation = (
        "Statutory minimum wage increases directly raise internal micro labor costs. In response, management seeks productivity gains "
        "or adjusts prices. Concurrently, higher wage earnings among workers expand overall market disposable income for consumer goods."
    )
    marking_points = [
        "Traces Macro wage legislation to Micro payroll cost escalation and productivity responses (1 mark).",
        "Identifies positive Market feedback: increased purchasing power among lower-income households (1 mark).",
    ]

    diag = build_three_environments_ripple_chain_svg(seed, scenario_type="TAX")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="minimum_wage_ripple_impact",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_39(seed: int) -> Dict[str, Any]:
    """39_load_shedding_macro_disruption_production_shortage: Macro power failure halting micro factory output."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "39_load_shedding_macro_disruption_production_shortage"

    prompt = (
        f"Severe national load shedding (macro) cuts electricity to the manufacturing plant of {ent['name']} for six hours daily. "
        "Trace the resultant cross-environmental chain reaction into the market environment."
    )

    options = [
        "Micro assembly lines halt, causing finished inventory shortages that leave retail supermarket shelves empty and frustrate market consumers.",
        "Load shedding immediately doubles daily factory output and lowers commercial diesel generator running costs to zero.",
        "Load shedding legally prohibits consumers from purchasing groceries from rival retail outlets.",
        "Power cuts cause national commercial banks to forgive all enterprise commercial mortgage bonds.",
    ]
    correct_index = 0

    explanation = (
        "Macro infrastructure failure (load shedding) paralyzes internal micro production lines and escalates generator fuel costs. "
        "The resulting supply shortfall leads to market inventory stockouts, delayed customer orders, and lost retail revenue."
    )
    marking_points = [
        "Traces Macro electricity failure to Micro production stoppage and generator cost inflation (1 mark).",
        "Connects Micro inventory deficit to Market retail stockouts and lost consumer sales (1 mark).",
    ]

    diag = build_three_environments_ripple_chain_svg(seed, scenario_type="FUEL")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="power_disruption_transmission",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_40(seed: int) -> Dict[str, Any]:
    """40_market_shifts_triggering_micro_restructuring: Market environment trigger forcing internal micro restructuring."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "40_market_shifts_triggering_micro_restructuring"

    prompt = (
        f"A rival manufacturer in the market environment introduces a breakthrough smart product at half the price of {ent['name']}'s line. "
        "How does this market challenge force an internal reaction within the micro environment?"
    )

    options = [
        "Management must restructure internal operations: re-engineering production for cost efficiency, retraining staff, and revising marketing strategies.",
        "Management can legally petition the High Court to ban the competitor from advertising lower prices.",
        "The business is forced to dissolve all internal departments and terminate its registered corporate charter.",
        "The market event causes the South African Revenue Service to immediately abolish corporate income tax.",
    ]
    correct_index = 0

    explanation = (
        "When market competitors innovate or initiate price wars, the enterprise cannot control the rival. It must respond internally "
        "by re-engineering processes, cutting operational waste, upgrading product features, and repositioning marketing campaigns."
    )
    marking_points = [
        "Identifies Market competitor threat as the external catalyst (1 mark).",
        "Explains internal Micro adaptation: process re-engineering, cost cutting, and product repositioning (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MICRO")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="market_trigger_micro_adaptation",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analysing",
    )


def build_subskill_41(seed: int) -> Dict[str, Any]:
    """41_supplier_failure_triggering_micro_halt_market_backlog: Market supplier failure triggering production halt and backlogs."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "41_supplier_failure_triggering_micro_halt_market_backlog"

    prompt = (
        f"{ent['supplier']} suffers a catastrophic factory fire in the market environment, halting all raw material deliveries to {ent['name']}. "
        "Trace the operational chain reaction from this supplier disaster into customer order fulfillment."
    )

    options = [
        "Micro production stalls due to missing raw materials, creating severe backlogs that leave retail distributors and consumers without stock.",
        "The supplier's fire immediately increases the manufacturer's cash bank balance by R10 million.",
        "The manufacturer can legally compel competitors to surrender their raw material inventory free of charge.",
        "Consumers in the market environment agree to pay double the retail price for non-existent products.",
    ]
    correct_index = 0

    explanation = (
        "A disruption at a market supplier directly starves internal micro production of essential inputs. Assembly lines stop, "
        "inventory buffers deplete, and the business fails to fulfill customer orders, leading to cancelled contracts and market share loss."
    )
    marking_points = [
        "Traces Market supplier failure to Micro production shutdown (1 mark).",
        "Connects manufacturing halt to Market customer delivery backlogs and contract cancellations (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MARKET")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="supplier_failure_backlog_chain",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_42(seed: int) -> Dict[str, Any]:
    """42_consumer_boycott_triggering_micro_pr_overhaul: Market consumer dissatisfaction forcing micro operational adjustments."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "42_consumer_boycott_triggering_micro_pr_overhaul"

    prompt = (
        f"A consumer advocacy group organizes a retail boycott against {ent['name']} over packaging plastic waste in the market environment. "
        "How must the enterprise respond internally within its micro environment to resolve this challenge?"
    )

    options = [
        "Production and Purchasing must redesign packaging to use biodegradable materials, while PR communicates the green reforms to regain consumer trust.",
        "Management should instruct security guards to arrest all consumers who choose to boycott retail stores.",
        "The enterprise should immediately double its plastic packaging thickness to demonstrate managerial defiance.",
        "Management should petition the Reserve Bank to cancel all consumer credit card debt nationwide.",
    ]
    correct_index = 0

    explanation = (
        "Consumer boycotts in the market environment directly threaten revenue. The business must respond internally by addressing the "
        "underlying grievance: Purchasing sources sustainable packaging, Production retools, and PR transparently informs the public."
    )
    marking_points = [
        "Identifies Market consumer boycott threatening enterprise revenue and brand equity (1 mark).",
        "Explains internal Micro operational reform: eco-friendly packaging redesign and transparent PR engagement (1 mark).",
    ]

    diag = build_radial_micro_functions_svg(seed, focus_func="Public Relations")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="consumer_boycott_internal_response",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_43(seed: int) -> Dict[str, Any]:
    """43_swot_mapping_strengths_weaknesses_to_micro: SWOT mapping: Strengths and Weaknesses belong strictly to the Micro environment."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "43_swot_mapping_strengths_weaknesses_to_micro"

    prompt = (
        f"During strategic planning at {ent['name']}, the board conducts a SWOT analysis. "
        "Which environmental tier do STRENGTHS and WEAKNESSES strictly map to in the business environment framework?"
    )

    options = [
        "The MICRO environment, because strengths and weaknesses arise from internal resources, capabilities, staff, and systems under management control.",
        "The MACRO environment, because strengths are determined exclusively by sovereign parliamentary statutes.",
        "The MARKET environment, because weaknesses are caused entirely by competitor marketing campaigns.",
        "Strengths and weaknesses exist outside the enterprise boundary with zero internal connection.",
    ]
    correct_index = 0

    explanation = (
        "In SWOT analysis, Strengths (e.g. skilled staff, patented tech) and Weaknesses (e.g. outdated machinery, high debt) "
        "are internal factors belonging strictly to the Micro environment, over which the business exercises full control."
    )
    marking_points = [
        "Maps Strengths and Weaknesses strictly to internal Micro environment (1 mark).",
        "Explains that internal capabilities, staff, and systems are under direct managerial control (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MICRO")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="swot_micro_internal_mapping",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_44(seed: int) -> Dict[str, Any]:
    """44_swot_mapping_opportunities_threats_to_market_macro: SWOT mapping: Opportunities and Threats belong to Market & Macro."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "44_swot_mapping_opportunities_threats_to_market_macro"

    prompt = (
        f"Continuing the strategic audit for {ent['name']}, which environmental tiers do OPPORTUNITIES and THREATS strictly map to?"
    )

    options = [
        "The MARKET and MACRO environments, because opportunities and threats arise from external forces (competitors, customers, regulations, economy) outside direct enterprise control.",
        "The MICRO environment, because opportunities are created exclusively by the human resources payroll officer.",
        "The general management office, because threats only originate inside executive boardrooms.",
        "Opportunities and threats are purely imaginary concepts with no relation to commercial business planning.",
    ]
    correct_index = 0

    explanation = (
        "In SWOT analysis, Opportunities (e.g. emerging export markets, new tech) and Threats (e.g. inflation, load shedding, competitors) "
        "arise in the external Market and Macro environments. Businesses cannot control them, but must adapt to them."
    )
    marking_points = [
        "Maps Opportunities and Threats to external Market and Macro environments (1 mark).",
        "Explains that external factors cannot be controlled but must be anticipated and responded to strategically (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MACRO")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="swot_external_mapping",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_45(seed: int) -> Dict[str, Any]:
    """45_control_continuum_scale_comparative_analysis: Control continuum: 100% (Micro) vs Influence (Market) vs 0% (Macro)."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "45_control_continuum_scale_comparative_analysis"

    prompt = (
        f"Referring to the concentric environments diagram, which row correctly summarizes the EXTENT OF CONTROL "
        f"exercised by {ent['name']} across all three business environments?"
    )

    options = [
        "Micro: Full Control (100%) | Market: Limited Control / Influence | Macro: No Control (0% \u2014 Uncontrollable).",
        "Micro: No Control (0%) | Market: Full Control (100%) | Macro: Limited Control / Influence.",
        "Micro: Full Control (100%) | Market: Full Control (100%) | Macro: Full Control (100%).",
        "Micro: Limited Influence | Market: No Control (0%) | Macro: Full Control (100%).",
    ]
    correct_index = 0

    explanation = (
        "The foundational control continuum in CAPS Business Studies: Micro = Full Control (100%); "
        "Market = Limited Control / Influence; Macro = No Control (0% / Uncontrollable)."
    )
    marking_points = [
        "Correctly identifies Micro as Full Control (100%) (1 mark).",
        "Correctly identifies Market as Limited Control/Influence and Macro as No Control (0%) (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="ALL")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="control_continuum_triad",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_46(seed: int) -> Dict[str, Any]:
    """46_collective_action_strategic_lobbying_macro: Business chambers and trade associations influencing macro policy."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "46_collective_action_strategic_lobbying_macro"

    prompt = (
        f"While a single business cannot alter national legislation, {ent['name']} joins a national chamber of commerce and manufacturing association. "
        "How can businesses collaborate to exert influence over the macro environment?"
    )

    options = [
        "By forming organized business chambers and industry associations to lobby government, submit policy representations, and negotiate regulatory reforms collectively.",
        "By physically blocking national highway freight routes using private delivery vans.",
        "By collectively refusing to accept South African Rand currency from all domestic customers.",
        "By unilaterally declaring their factory premises an independent sovereign republic.",
    ]
    correct_index = 0

    explanation = (
        "CAPS Section 5 highlights that while an individual enterprise has zero control over macro statutory legislation, "
        "enterprises can form strategic business alliances and employer chambers (e.g. BUSA, SACCI) to lobby government and influence policy."
    )
    marking_points = [
        "Explains collective action through business chambers, employer associations, and industry bodies (1 mark).",
        "Identifies collective lobbying to influence government policy, tax frameworks, and labour legislation (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="MACRO")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="collective_lobbying_influence",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_47(seed: int) -> Dict[str, Any]:
    """47_environmental_feedback_loop_strategic_adaptation: Environmental scanning feedback loops."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "47_environmental_feedback_loop_strategic_adaptation"

    prompt = (
        f"{ent['name']} conducts regular quarterly environmental scanning across all three environments. "
        "How does a continuous FEEDBACK LOOP allow an enterprise to maintain strategic alignment?"
    )

    options = [
        "External market and macro changes provide performance feedback, prompting management to evaluate outcomes, refine internal strategies, and reallocate resources.",
        "Feedback loops ensure that company business plans never require updating or modification over a fifty-year period.",
        "Feedback loops legally prevent competitors from releasing new product advertisements.",
        "Feedback loops eliminate all financial accounting audits required by the Companies Act.",
    ]
    correct_index = 0

    explanation = (
        "Strategic management relies on closed feedback loops: the enterprise acts, the market and macro environments respond, "
        "and scanning feeds operational data back to management to recalibrate budgets, production targets, and marketing tactics."
    )
    marking_points = [
        "Explains continuous environmental feedback: monitoring external responses to guide internal adjustments (1 mark).",
        "Connects strategic feedback loops to agile resource reallocation and risk mitigation (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="ALL")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="strategic_feedback_loop",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_48(seed: int) -> Dict[str, Any]:
    """48_pandemics_cross_environmental_crisis_management: Multi-tier crisis response: global mandate -> micro safety -> market pivot."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "48_pandemics_cross_environmental_crisis_management"

    prompt = (
        f"During a global pandemic, government enforces strict commercial trading restrictions (macro). "
        f"How does {ent['name']} align its micro operations and market strategy to ensure survival?"
    )

    options = [
        "Implements strict workplace sanitization and remote workflows (micro) while pivoting to online ordering and direct contactless home deliveries (market).",
        "Ceases all communication with suppliers, discharges all staff without pay, and deletes company records.",
        "Ignores all national health regulations and invites thousands of shoppers into overcrowded factory rooms.",
        "Petitions international courts to ban foreign pharmaceutical companies from selling vaccines.",
    ]
    correct_index = 0

    explanation = (
        "In a macro crisis (health lockdowns), resilient businesses adapt across tiers: internally retooling for employee safety "
        "and remote work (micro), while pivoting sales channels toward e-commerce, digital payments, and home delivery (market)."
    )
    marking_points = [
        "Identifies internal Micro adaptation: health safety protocols, flexible staffing, cost controls (1 mark).",
        "Identifies external Market adaptation: e-commerce channels, contactless delivery, responsive customer service (1 mark).",
    ]

    diag = build_three_environments_ripple_chain_svg(seed, scenario_type="VAT")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="crisis_adaptation_cross_tier",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_49(seed: int) -> Dict[str, Any]:
    """49_technology_cross_environmental_disruption: Macro 4IR advance -> market consumer smartphone adoption -> micro digital storefront."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "49_technology_cross_environmental_disruption"

    prompt = (
        f"Rapid 4IR technological innovation (macro) drives widespread smartphone adoption among consumers (market). "
        f"How must {ent['name']} adapt its micro environment to capitalize on this interrelationship?"
    )

    options = [
        "Deploy mobile-friendly digital storefronts, integrate instant mobile payment APIs, and automate warehouse order fulfillment systems.",
        "Ban employees from using digital calculators or computers anywhere inside the enterprise premises.",
        "Refuse to accept digital payments and insist on trading exclusively in gold bullion coins.",
        "Lobby municipal councils to cut electrical power to all residential homes in the province.",
    ]
    correct_index = 0

    explanation = (
        "Technological macro advances change market consumer habits (mobile shopping, instant payments). To survive and grow, "
        "the micro environment must adapt by upgrading internal IT infrastructure, adopting mobile commerce, and training staff."
    )
    marking_points = [
        "Connects Macro tech advance to shifting Market consumer shopping behaviors (1 mark).",
        "Explains Micro adaptation: mobile e-commerce, digital payment gateways, and automated logistics (1 mark).",
    ]

    diag = build_concentric_environments_svg(seed, highlight_env="ALL")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="technology_disruption_adaptation",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_50(seed: int) -> Dict[str, Any]:
    """50_interrelationship_comprehensive_three_tier_audit: Comprehensive multi-environment case study."""
    rng = random.Random(seed)
    ent = pick_enterprise(rng)
    subskill_id = "50_interrelationship_comprehensive_three_tier_audit"

    prompt = (
        f"{ent['name']} confronts simultaneous challenges: a SARB repo interest rate hike (macro), aggressive discounting by "
        f"{ent['competitor']} (market), and internal wage disputes between production workers and general management (micro). "
        "Referring to the concentric environments and transmission framework, what is the most effective integrated response?"
    )

    options = [
        "Resolve internal wage disputes through structured CCMA collective bargaining (micro), differentiate products to avoid competitor price wars (market), and streamline debt financing to withstand macro interest rate pressures.",
        "Shut down the factory immediately because no enterprise can survive simultaneous challenges in all three environments.",
        "Petition the President of South Africa to personally arrest all rival competitors and cancel all bank interest obligations.",
        "Ignore the external market and macro environments entirely and focus exclusively on repainting the executive boardroom.",
    ]
    correct_index = 0

    explanation = (
        "Integrated strategic management tackles all three environments simultaneously: harmonizing labor relations internally (micro), "
        "differentiating value propositions to counter rivals (market), and restructuring debt to absorb macroeconomic shocks (macro)."
    )
    marking_points = [
        "Formulates Micro response: collective bargaining, labor dispute resolution, productivity pacts (1 mark).",
        "Formulates Market and Macro responses: value differentiation against rivals and prudent debt management (1 mark).",
    ]

    diag = build_three_environments_ripple_chain_svg(seed, scenario_type="INTEREST_RATE")
    return make_interrelationship_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="integrated_three_tier_strategy",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Evaluating",
    )


# Master registry mapping for Archetypes 26–50
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_intermediary_reliability_price_quality_impact": build_subskill_26,
    "27_intermediary_agents_commission_distribution": build_subskill_27,
    "28_intermediary_agent_networking_collaboration": build_subskill_28,
    "29_business_competitor_dynamics_pricing_pressure": build_subskill_29,
    "30_competitor_analysis_differentiation_strategy": build_subskill_30,
    "31_competitor_strategic_alliances_joint_ventures": build_subskill_31,
    "32_competitor_new_entrants_market_share_erosion": build_subskill_32,
    "33_market_challenges_uncontrollability_coping": build_subskill_33,
    "34_macro_to_micro_to_market_transmission_chain": build_subskill_34,
    "35_interest_rate_hike_ripple_cost_demand": build_subskill_35,
    "36_fuel_price_hike_ripple_logistics_retail": build_subskill_36,
    "37_statutory_vat_increase_ripple_consumer_demand": build_subskill_37,
    "38_minimum_wage_legislation_ripple_labour_cost": build_subskill_38,
    "39_load_shedding_macro_disruption_production_shortage": build_subskill_39,
    "40_market_shifts_triggering_micro_restructuring": build_subskill_40,
    "41_supplier_failure_triggering_micro_halt_market_backlog": build_subskill_41,
    "42_consumer_boycott_triggering_micro_pr_overhaul": build_subskill_42,
    "43_swot_mapping_strengths_weaknesses_to_micro": build_subskill_43,
    "44_swot_mapping_opportunities_threats_to_market_macro": build_subskill_44,
    "45_control_continuum_scale_comparative_analysis": build_subskill_45,
    "46_collective_action_strategic_lobbying_macro": build_subskill_46,
    "47_environmental_feedback_loop_strategic_adaptation": build_subskill_47,
    "48_pandemics_cross_environmental_crisis_management": build_subskill_48,
    "49_technology_cross_environmental_disruption": build_subskill_49,
    "50_interrelationship_comprehensive_three_tier_audit": build_subskill_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

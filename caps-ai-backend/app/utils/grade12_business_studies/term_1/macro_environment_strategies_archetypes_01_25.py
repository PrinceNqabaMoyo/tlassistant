"""Grade 12 Business Studies - Term 1 - Topic 4: Macro environment Business strategies.
Archetypes 01 to 25: Strategic Management Process, SWOT, Porter's Five Forces, PESTLE, and Strategy Families.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- Dynamic seed variance in diagram specs
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Dict

from .macro_environment_strategies_common import (
    STRATEGIC_SCENARIOS,
    build_porters_five_forces_model_svg,
    build_pestle_macro_hexagonal_matrix_svg,
    build_strategic_management_grand_matrix_svg,
    make_6pillar_question,
)


def generate_archetype_01(seed: int) -> Dict[str, Any]:
    """01_strategic_management_process_steps"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"{scen['name']} operates in the {scen['industry']} sector. CEO {scen['ceo']} convenes an executive workshop "
        f"to initiate the strategic management process. What is the fundamental logical sequence of the strategic management process?"
    )
    options = [
        "Review vision/mission → Environmental scanning (SWOT/Porter/PESTLE) → Strategy formulation → Strategy implementation → Strategy evaluation and control",
        "Implement arbitrary sales discounts → Terminate executive directors → Purchase competitor assets → Formulate mission statement",
        "Draft newspaper public relations advertisements → Cancel staff training → Liquidate fixed machinery → Review past invoices",
        "Borrow commercial debt → Distribute unearned dividends to shareholders → Halt all production lines → Conduct environmental scanning",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-01-{seed % 1000:03d}",
        "caption": "Grand Strategic Management Process Cycle",
    }

    return make_6pillar_question(
        subskill_id="01_strategic_management_process_steps",
        title="The Strategic Management Process: Sequential Execution",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "The strategic management process follows a structured sequence: review organizational vision/mission, "
            "conduct environmental scanning using analytical models (SWOT, Porter's, PESTLE), formulate strategies, "
            "implement selected strategies via action plans, and continuously evaluate and take corrective action."
        ),
        hints=[
            "Recall the core phases of the strategic management process.",
            "Can a business implement a strategy before scanning its environment and formulating plans?",
            "The sequence begins with vision review and scanning, moves to formulation and implementation, and finishes with evaluation.",
        ],
        marking_schema=[
            {"point": "State correct sequential phases of the strategic management process", "marks": 1},
            {"point": "Link environmental scanning to strategy formulation and evaluation", "marks": 1},
        ],
        misconception_tags=["cart_before_horse_strategy", "evaluation_omission_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_02(seed: int) -> Dict[str, Any]:
    """02_swot_internal_strengths_analysis"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"In compiling a SWOT analysis for {scen['name']}, which factor represents an internal, controllable STRENGTH "
        f"that grants the business a sustainable competitive advantage?"
    )
    options = [
        "Proprietary patented technology, highly skilled engineering personnel, and state-of-the-art automated manufacturing facilities",
        "A sudden nationwide reduction in central bank prime interest rates",
        "The unexpected insolvency and shutdown of an industry competitor",
        "New municipal tax rebate incentives for enterprises operating in industrial zones",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-02-{seed % 1000:03d}",
        "caption": "SWOT Analysis: Internal Strengths & Core Competencies",
    }

    return make_6pillar_question(
        subskill_id="02_swot_internal_strengths_analysis",
        title="SWOT Analysis: Internal Strengths & Core Competencies",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Strengths are internal, positive attributes and resources within the direct control of the business "
            "(e.g., patents, proprietary tech, skilled workforce, modern plant). External events like interest rate cuts or competitor closures are opportunities."
        ),
        hints=[
            "Differentiate internal organizational factors from external macro developments.",
            "Which factor resides completely inside the business and within management's direct control?",
            "Patented tech, skilled staff, and internal assets are internal strengths.",
        ],
        marking_schema=[
            {"point": "Identify internal, controllable positive factor as a strength", "marks": 1},
            {"point": "Distinguish internal strengths from external environmental opportunities", "marks": 1},
        ],
        misconception_tags=["opportunity_strength_confusion", "internal_external_boundary_error"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_03(seed: int) -> Dict[str, Any]:
    """03_swot_internal_weaknesses_remediation"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Management at {scen['name']} conducts an operational audit. Which condition represents an internal WEAKNESS "
        f"that impedes organizational performance and requires managerial remediation?"
    )
    options = [
        "Outdated legacy IT systems, high employee turnover in assembly lines, and inadequate working capital reserves",
        "Severe road freight blockades along regional import corridors",
        "A nationwide consumer boycott of imported luxury commodities",
        "Stringent new environmental emissions standards enacted by the national legislature",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-03-{seed % 1000:03d}",
        "caption": "SWOT Analysis: Operational Weaknesses & Resource Gaps",
    }

    return make_6pillar_question(
        subskill_id="03_swot_internal_weaknesses_remediation",
        title="SWOT Analysis: Internal Weaknesses & Resource Limitations",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Weaknesses are internal, negative attributes within the control of the business (such as obsolete machinery, "
            "poor staff morale, skills deficits, or cash-flow constraints). External headwinds are threats."
        ),
        hints=[
            "Look for internal operational deficiencies that the business can fix from within.",
            "External legislative changes or road blockades are external threats, not internal weaknesses.",
            "Obsolete IT, high staff turnover, and capital shortages are classic internal weaknesses.",
        ],
        marking_schema=[
            {"point": "Identify internal operational deficiency as an organizational weakness", "marks": 1},
            {"point": "Distinguish internal weaknesses from external macro threats", "marks": 1},
        ],
        misconception_tags=["threat_weakness_conflation", "blaming_external_for_internal_flaws"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_04(seed: int) -> Dict[str, Any]:
    """04_swot_external_opportunities_exploitation"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"During environmental scanning for {scen['name']}, which external development presents a lucrative OPPORTUNITY "
        f"that management should actively exploit?"
    )
    options = [
        "A sudden collapse of a major regional competitor and rising consumer demand for locally manufactured products",
        "The appointment of a new qualified financial accountant to the internal board",
        "The completion of routine maintenance on company delivery vehicles",
        "An internal decision to redesign the company logo and letterhead",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-04-{seed % 1000:03d}",
        "caption": "SWOT Analysis: Exploiting External Market Opportunities",
    }

    return make_6pillar_question(
        subskill_id="04_swot_external_opportunities_exploitation",
        title="SWOT Analysis: Identifying & Capitalizing on External Opportunities",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Opportunities are external, favorable environmental factors outside the firm's direct control (e.g., market growth, "
            "competitor closure, export treaties) that the firm can leverage to increase sales and market share."
        ),
        hints=[
            "Which factor originates from the external market environment rather than inside the company?",
            "Internal staffing or maintenance decisions are micro-level actions, not external opportunities.",
            "Competitor exits and surging consumer demand in the market represent external opportunities.",
        ],
        marking_schema=[
            {"point": "Identify external market trend as a strategic opportunity", "marks": 1},
            {"point": "Distinguish external opportunities from internal administrative actions", "marks": 1},
        ],
        misconception_tags=["internal_action_labeled_as_opportunity", "passive_opportunity_neglect"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_05(seed: int) -> Dict[str, Any]:
    """05_swot_external_threats_mitigation"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Which external circumstance represents a macro-environmental THREAT requiring proactive defensive "
        f"or diversification strategies for {scen['name']}?"
    )
    options = [
        "Unprecedented fuel price spikes, recurring electrical load shedding, and escalating interest rates",
        "A junior clerical employee arriving late for work on Monday mornings",
        "A minor administrative error on an internal monthly petty cash voucher",
        "The routine replacement of factory light bulbs in the employee cafeteria",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-05-{seed % 1000:03d}",
        "caption": "SWOT Analysis: External Macro Threats & Environmental Risks",
    }

    return make_6pillar_question(
        subskill_id="05_swot_external_threats_mitigation",
        title="SWOT Analysis: Mitigating External Macro Threats",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Threats are external, potentially damaging factors from the market or macro environment outside the control of the business "
            "(e.g., power outages, economic stagflation, surging interest rates, aggressive rival dumping)."
        ),
        hints=[
            "Focus on macro forces affecting the entire industry or economy.",
            "Internal petty cash or employee tardiness are internal weaknesses, not external threats.",
            "Fuel hikes, loadshedding, and interest rate spikes are external macro threats.",
        ],
        marking_schema=[
            {"point": "Identify macro-economic and infrastructural factors as external threats", "marks": 1},
            {"point": "Differentiate external threats from minor internal operational issues", "marks": 1},
        ],
        misconception_tags=["trivial_internal_issue_as_macro_threat", "threat_fatalism"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_06(seed: int) -> Dict[str, Any]:
    """06_porter_power_of_suppliers_assessment"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Applying Porter's Five Forces Model at {scen['name']}, under which industry condition do suppliers "
        f"possess immense BARGAINING POWER over the enterprise?"
    )
    options = [
        "When raw material inputs are scarce and unique, there are very few substitute inputs, and switching costs are exceptionally high",
        "When hundreds of competing suppliers produce standardized, commoditized raw materials with zero switching costs",
        "When the enterprise buys raw materials in massive quantities representing 90% of the supplier's total annual turnover",
        "When suppliers face severe inventory gluts and offer 50% discounts to clear excess warehouse stock",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_porters_five_forces_model_svg(seed, highlight_force="suppliers")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-06-{seed % 1000:03d}",
        "caption": "Porter's Model: Bargaining Power of Suppliers",
    }

    return make_6pillar_question(
        subskill_id="06_porter_power_of_suppliers_assessment",
        title="Porter's Five Forces: Assessing the Bargaining Power of Suppliers",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Suppliers have high bargaining power when their products are scarce, specialized, or patented, when few suppliers exist, "
            "when no viable substitutes exist, and when switching costs for buyers are prohibitive."
        ),
        hints=[
            "When can a supplier dictate high prices and take-it-or-leave-it terms to a manufacturer?",
            "Consider supplier concentration, product uniqueness, and high switching costs.",
            "Scarce, unique inputs with few suppliers and high switching costs maximize supplier power.",
        ],
        marking_schema=[
            {"point": "Identify conditions that maximize supplier bargaining power", "marks": 1},
            {"point": "Cite input scarcity, lack of substitutes, and high switching costs", "marks": 1},
        ],
        misconception_tags=["supplier_power_inversion", "commodity_pricing_confusion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_07(seed: int) -> Dict[str, Any]:
    """07_porter_power_of_buyers_bargaining"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"In analyzing market forces for {scen['name']}, when do BUYERS (customers) hold dominant bargaining power "
        f"to force price reductions and demand superior service concessions?"
    )
    options = [
        "When a few large buyers purchase in bulk, products are standardized, and buyers can easily switch to rival brands at negligible cost",
        "When buyers are fragmented millions of unorganized individual retail shoppers with no alternatives",
        "When the product sold by the enterprise is a patented, life-saving medication with zero market substitutes",
        "When buyer switching costs are exceedingly high and require complete retooling of customer equipment",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_porters_five_forces_model_svg(seed, highlight_force="buyers")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-07-{seed % 1000:03d}",
        "caption": "Porter's Model: Bargaining Power of Buyers",
    }

    return make_6pillar_question(
        subskill_id="07_porter_power_of_buyers_bargaining",
        title="Porter's Five Forces: Bargaining Power of Buyers",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Buyer bargaining power is high when buyers purchase large volumes, products are standardized commodities, "
            "switching costs are minimal, and buyers have full transparency over competing supplier prices."
        ),
        hints=[
            "When do customers hold the upper hand in price negotiations?",
            "Think of bulk purchasers facing many competing, undifferentiated sellers.",
            "Bulk buying and negligible switching costs give buyers powerful leverage to drive down prices.",
        ],
        marking_schema=[
            {"point": "Identify factors determining high buyer bargaining power", "marks": 1},
            {"point": "Link bulk purchases and low switching costs to price concession leverage", "marks": 1},
        ],
        misconception_tags=["underestimating_buyer_leverage", "monopsony_vs_monopoly_confusion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_08(seed: int) -> Dict[str, Any]:
    """08_porter_barriers_to_entry_new_entrants"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Which structural feature in the {scen['industry']} sector constitutes an effective BARRIER TO ENTRY "
        f"that protects {scen['name']} from new competitors entering the market?"
    )
    options = [
        "Massive capital investment requirements, proprietary technological patents, and established customer brand loyalty",
        "Complete absence of regulatory licenses or government operating permits",
        "Freely available, open-source production designs and universally cheap raw materials",
        "Zero brand loyalty among existing consumers who switch to the cheapest option weekly",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_porters_five_forces_model_svg(seed, highlight_force="entrants")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-08-{seed % 1000:03d}",
        "caption": "Porter's Model: Barriers to Entry for New Entrants",
    }

    return make_6pillar_question(
        subskill_id="08_porter_barriers_to_entry_new_entrants",
        title="Porter's Five Forces: Threat of New Entrants & Entry Barriers",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "High barriers to entry protect incumbents from new competition. Core barriers include high capital start-up costs, "
            "economies of scale, strict government licensing, patents, and strong customer brand loyalty."
        ),
        hints=[
            "What makes it extremely difficult or expensive for a new start-up to enter this industry?",
            "Consider high capital requirements, patent protections, and distribution monopolies.",
            "High initial capital, patents, and strong brand loyalty form formidable barriers to entry.",
        ],
        marking_schema=[
            {"point": "Identify high capital requirements and patents as barriers to entry", "marks": 1},
            {"point": "Explain how high barriers insulate incumbents from competitive threats", "marks": 1},
        ],
        misconception_tags=["low_barrier_delusion", "confusing_entrants_with_existing_rivals"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_09(seed: int) -> Dict[str, Any]:
    """09_porter_competitive_rivalry_intensity"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"In assessing COMPETITIVE RIVALRY among existing firms in the market, which indicator signifies intense, "
        f"destructive rivalry that threatens the profitability of {scen['name']}?"
    )
    options = [
        "Numerous equally sized competitors, stagnant industry growth, high exit barriers, and recurring price wars",
        "A single dominant monopoly firm supplying an essential public utility service",
        "Rapid market expansion where demand consistently outpaces total industry manufacturing capacity",
        "High product differentiation where customers exhibit intense, unwavering brand allegiance",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_porters_five_forces_model_svg(seed, highlight_force="rivalry")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-09-{seed % 1000:03d}",
        "caption": "Porter's Model: Intensity of Competitive Rivalry",
    }

    return make_6pillar_question(
        subskill_id="09_porter_competitive_rivalry_intensity",
        title="Porter's Five Forces: Competitive Rivalry Among Existing Firms",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Competitive rivalry is fiercest when many equally balanced competitors exist, market growth has stalled, "
            "products are undifferentiated, exit barriers are high, and firms engage in destructive price wars."
        ),
        hints=[
            "What happens when many similar businesses fight for a stagnant or shrinking pool of customers?",
            "Look for price wars, slow industry growth, and high exit barriers.",
            "Numerous similar rivals, slow growth, and price wars signal intense competitive rivalry.",
        ],
        marking_schema=[
            {"point": "Identify conditions generating intense competitive rivalry", "marks": 1},
            {"point": "Explain negative impacts of price wars and slow market growth on profitability", "marks": 1},
        ],
        misconception_tags=["healthy_competition_vs_destructive_rivalry", "monopoly_rivalry_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_10(seed: int) -> Dict[str, Any]:
    """10_porter_threat_of_substitutes_evaluation"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"How does the THREAT OF SUBSTITUTE PRODUCTS pose a serious strategic challenge to {scen['name']}, "
        f"and how should management respond under Porter's framework?"
    )
    options = [
        "Substitutes cap the maximum price the business can charge; management should differentiate quality and add proprietary features",
        "Substitutes allow the business to immediately double prices because customers enjoy having product alternatives",
        "Substitutes are illegal under South African competition law and can be dismantled via police raids",
        "Substitutes force the business to cease all advertising and shut down manufacturing plants permanently",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_porters_five_forces_model_svg(seed, highlight_force="substitutes")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-10-{seed % 1000:03d}",
        "caption": "Porter's Model: Threat of Substitute Products",
    }

    return make_6pillar_question(
        subskill_id="10_porter_threat_of_substitutes_evaluation",
        title="Porter's Five Forces: Threat of Substitute Products & Services",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Substitute products (alternative goods meeting the same need, e.g., butter vs margarine, rail vs road transport) "
            "place an effective ceiling on prices. Businesses counter substitutes by improving quality, differentiation, and customer loyalty."
        ),
        hints=[
            "What is a substitute product in economic terms?",
            "How does the existence of alternative options limit what an enterprise can charge?",
            "Substitutes limit pricing power; businesses must differentiate through superior features and service.",
        ],
        marking_schema=[
            {"point": "Explain how substitute availability places a ceiling on product pricing", "marks": 1},
            {"point": "Recommend product differentiation and brand loyalty to neutralize substitute threats", "marks": 1},
        ],
        misconception_tags=["competitor_vs_substitute_confusion", "price_ceiling_denial"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_11(seed: int) -> Dict[str, Any]:
    """11_pestle_political_challenges_trade_policy"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"A shift in government foreign trade agreements imposes high tariffs on imported intermediate inputs needed by {scen['name']}. "
        f"How should the business deal strategically with this POLITICAL factor challenge?"
    )
    options = [
        "Source inputs from countries with favorable bilateral trade agreements and lobby industry bodies regarding local import quotas",
        "Smuggle industrial components across national borders using unregistered cargo planes",
        "Cease paying corporate taxes until the international trade tariffs are revoked",
        "Close down all production lines and surrender corporate assets to municipal authorities",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_pestle_macro_hexagonal_matrix_svg(seed, highlight_factor="political")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-11-{seed % 1000:03d}",
        "caption": "PESTLE Factor: Political & International Trade Challenges",
    }

    return make_6pillar_question(
        subskill_id="11_pestle_political_challenges_trade_policy",
        title="PESTLE Analysis: Political Challenges & Trade Policy Strategies",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Political factors involve government policy, trade agreements, and political stability. Businesses respond by "
            "trading with countries with favorable trade agreements, staying informed on policies, and lobbying through organized industry associations."
        ),
        hints=[
            "What legal, strategic steps can a firm take when international trade policy shifts?",
            "Consider sourcing from nations with favorable trade treaties and engaging in industry lobbying.",
            "Trading with treaty partners and lobbying industry bodies resolves political tariff challenges.",
        ],
        marking_schema=[
            {"point": "Identify political challenge arising from international trade policy/tariffs", "marks": 1},
            {"point": "Recommend trading with preferential agreement nations and industry lobbying", "marks": 1},
        ],
        misconception_tags=["illegal_circumvention_advice", "political_passivity_myth"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_12(seed: int) -> Dict[str, Any]:
    """12_pestle_economic_inflation_interest_rates"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"The South African Reserve Bank raises the repo rate by 150 basis points, driving up commercial borrowing costs "
        f"while inflation erodes consumer purchasing power. How should {scen['name']} strategically navigate this ECONOMIC challenge?"
    )
    options = [
        "Optimize internal cost structures, reduce profit margins rather than raising prices, and renegotiate supplier credit terms",
        "Double retail selling prices to rapidly recoup financing overheads from distressed consumers",
        "Take out massive high-interest unsecured payday loans to fund executive overseas travel",
        "Dismiss all quality control inspectors to manufacture inferior, unsafe products",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_pestle_macro_hexagonal_matrix_svg(seed, highlight_factor="economic")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-12-{seed % 1000:03d}",
        "caption": "PESTLE Factor: Economic Inflation & Interest Rate Strategies",
    }

    return make_6pillar_question(
        subskill_id="12_pestle_economic_inflation_interest_rates",
        title="PESTLE Analysis: Economic Inflation, Interest Rates & Consumer Spending",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Economic factors like inflation and high interest rates reduce consumer disposable income. Businesses adapt by trimming "
            "profit margins, streamlining operational expenses, delaying non-essential borrowing, and offering competitive pricing."
        ),
        hints=[
            "When interest rates and inflation rise, consumers have less money to spend.",
            "Can a business raise prices drastically during a consumer spending slump?",
            "Trimming internal costs and reducing profit margins protects sales volumes during economic downturns.",
        ],
        marking_schema=[
            {"point": "Identify economic challenge of inflation and interest rate escalation", "marks": 1},
            {"point": "Recommend trimming profit margins and operational cost containment", "marks": 1},
        ],
        misconception_tags=["price_gouging_in_recession", "economic_indifference_error"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_13(seed: int) -> Dict[str, Any]:
    """13_pestle_social_demographics_unemployment"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"In the surrounding community of {scen['location']}, high unemployment and low disposable income levels "
        f"threaten retail sales. What strategic recommendation addresses this SOCIAL factor challenge?"
    )
    options = [
        "Introduce smaller, affordable package sizes, offer economy value product lines, and recruit and upskill local community members",
        "Relocate armed security guards to intimidate local residents who pass the storefront",
        "Triple minimum purchase order volumes to exclude lower-income households",
        "Demand that municipal social welfare grants be paid directly into the business bank account",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_pestle_macro_hexagonal_matrix_svg(seed, highlight_factor="social")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-13-{seed % 1000:03d}",
        "caption": "PESTLE Factor: Social Demographics & Community Inclusion",
    }

    return make_6pillar_question(
        subskill_id="13_pestle_social_demographics_unemployment",
        title="PESTLE Analysis: Social Demographics, Poverty & Unemployment",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Social factors include poverty, unemployment, language, and cultural demographics. Businesses respond by offering "
            "affordable economy product tiers, smaller pack sizes, employing local residents, and supporting community development."
        ),
        hints=[
            "How can a business cater to price-sensitive consumers with lower household income?",
            "Think of economy ranges, smaller pack sizes, and local community employment.",
            "Affordable product tiers and local recruitment align with social demographic realities.",
        ],
        marking_schema=[
            {"point": "Analyze social challenge of unemployment and restricted consumer income", "marks": 1},
            {"point": "Recommend smaller, affordable pack sizes and local hiring initiatives", "marks": 1},
        ],
        misconception_tags=["social_exclusion_fallacy", "premium_pricing_dogma"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_14(seed: int) -> Dict[str, Any]:
    """14_pestle_technological_automation_ecommerce"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Competitors in {scen['industry']} are capturing market share through automated online ordering and real-time "
        f"dispatch tracking. How should {scen['name']} strategically address this TECHNOLOGICAL challenge?"
    )
    options = [
        "Invest in secure e-commerce platforms, automate order processing, and upskill existing employees in digital technologies",
        "Ban all computerized devices from company premises to protect manual pen-and-paper filing traditions",
        "File criminal fraud charges against competitors who use digital mobile commerce applications",
        "Instruct staff to unplug factory computers whenever customers attempt to place electronic orders",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_pestle_macro_hexagonal_matrix_svg(seed, highlight_factor="technological")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-14-{seed % 1000:03d}",
        "caption": "PESTLE Factor: Technological Modernization & E-Commerce",
    }

    return make_6pillar_question(
        subskill_id="14_pestle_technological_automation_ecommerce",
        title="PESTLE Analysis: Technological Modernization & E-Commerce Integration",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Technological factors involve innovations, automation, and e-commerce. Businesses must research new technology, "
            "adopt digital commerce channels, and train employees to maintain competitive pace."
        ),
        hints=[
            "How do successful firms respond when digital technology transforms consumer shopping habits?",
            "Look for digital adoption: online platforms, automation, and staff upskilling.",
            "E-commerce investments and staff training overcome technological obsolescence.",
        ],
        marking_schema=[
            {"point": "Identify technological disruption in e-commerce and automation", "marks": 1},
            {"point": "Recommend adopting online trading platforms and upskilling staff", "marks": 1},
        ],
        misconception_tags=["luddite_resistance_error", "tech_adoption_cost_paralysis"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_15(seed: int) -> Dict[str, Any]:
    """15_pestle_legal_regulatory_compliance"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"New statutory regulations under the Consumer Protection Act (CPA) and National Credit Act (NCA) require "
        f"stricter product warranties and disclosure at {scen['name']}. What is the recommended strategic response to this LEGAL factor?"
    )
    options = [
        "Audit contracts and terms of trade, conduct legal compliance reviews, and train sales staff on consumer statutory rights",
        "Conceal defective product returns and refuse to provide written customer receipts",
        "Bribery of municipal consumer court officials to bypass warranty claims",
        "Abolish all customer service departments to prevent receiving consumer complaints",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_pestle_macro_hexagonal_matrix_svg(seed, highlight_factor="legal")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-15-{seed % 1000:03d}",
        "caption": "PESTLE Factor: Legal Framework & Regulatory Compliance",
    }

    return make_6pillar_question(
        subskill_id="15_pestle_legal_regulatory_compliance",
        title="PESTLE Analysis: Legal Frameworks & Regulatory Compliance Audits",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Legal factors include labor acts, consumer protection (CPA), licensing, and health statutes. Businesses must budget for "
            "legal compliance, audit contracts, and train employees to ensure adherence and avoid penalties."
        ),
        hints=[
            "What must businesses do when consumer protection and credit laws tighten?",
            "Consider contract audits, compliance reviews, and employee legal training.",
            "Auditing contracts and training staff on CPA compliance prevents legal liabilities.",
        ],
        marking_schema=[
            {"point": "Identify legal challenge under Consumer Protection Act/regulations", "marks": 1},
            {"point": "Recommend contract reviews, compliance audits, and staff training", "marks": 1},
        ],
        misconception_tags=["regulatory_evasion_strategy", "legal_cost_ignorance"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_16(seed: int) -> Dict[str, Any]:
    """16_pestle_environmental_sustainability_climate"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Due to intensifying climate variability and stricter environmental waste regulations in {scen['location']}, "
        f"how should {scen['name']} address challenges posed by the ENVIRONMENTAL macro factor?"
    )
    options = [
        "Transition to biodegradable recyclable packaging, adopt solar energy, and implement closed-loop waste recycling programs",
        "Discharge hazardous industrial solvents into public stormwater drains under cover of darkness",
        "Cut down local indigenous greenbelts to expand unpaved outdoor storage yards",
        "Increase single-use non-recyclable plastic packaging to cut packaging unit costs",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_pestle_macro_hexagonal_matrix_svg(seed, highlight_factor="environmental")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-16-{seed % 1000:03d}",
        "caption": "PESTLE Factor: Environmental Protection & Ecological Sustainability",
    }

    return make_6pillar_question(
        subskill_id="16_pestle_environmental_sustainability_climate",
        title="PESTLE Analysis: Environmental Sustainability & Climate Strategies",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Environmental factors include climate change, carbon emissions, and waste legislation (NEMA). Businesses must implement "
            "environmentally friendly practices: renewable energy, recyclable packaging, and waste reduction."
        ),
        hints=[
            "What operational changes reduce environmental footprints and satisfy eco-regulations?",
            "Think of green technology, solar power, and biodegradable packaging.",
            "Recyclable packaging, solar energy, and waste recycling resolve environmental challenges.",
        ],
        marking_schema=[
            {"point": "Identify environmental challenge of waste regulation and climate change", "marks": 1},
            {"point": "Recommend recyclable packaging, green tech, and renewable energy adoption", "marks": 1},
        ],
        misconception_tags=["environmental_negligence_myth", "greenwashing_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_17(seed: int) -> Dict[str, Any]:
    """17_integration_forward_vertical_strategy"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"{scen['name']} manufactures {scen['core_product']}. To eliminate intermediary retailer markups and sell directly "
        f"to end-consumers, CEO {scen['ceo']} decides to acquire an established national chain of retail specialty stores. "
        f"Which type of integration strategy does this acquisition exemplify?"
    )
    options = [
        "Forward vertical integration (combining with distributors down the supply chain)",
        "Backward vertical integration (taking over raw material suppliers up the supply chain)",
        "Horizontal integration (merging with direct competitors at the same production stage)",
        "Conglomerate diversification (entering an entirely unrelated consumer market)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="integration")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-17-{seed % 1000:03d}",
        "caption": "Integration Strategies: Forward Vertical Expansion",
    }

    return make_6pillar_question(
        subskill_id="17_integration_forward_vertical_strategy",
        title="Integration Strategies: Forward Vertical Supply Chain Integration",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Forward vertical integration occurs when a business merges with or takes over its distributors or retailers "
            "down the supply chain to gain direct control over product distribution and end-consumer pricing."
        ),
        hints=[
            "Is the business moving downstream towards the end-consumer or upstream towards raw materials?",
            "Distinguish vertical supply-chain expansion from horizontal competitor mergers or unrelated diversification.",
            "Eliminate options that move upstream toward suppliers, merge with direct rivals, or enter unrelated markets.",
        ],
        marking_schema=[
            {"point": "Identify strategy as forward vertical integration", "marks": 1},
            {"point": "Explain takeover of distributors down the supply chain to control sales", "marks": 1},
        ],
        misconception_tags=["forward_backward_inversion", "horizontal_vertical_confusion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_18(seed: int) -> Dict[str, Any]:
    """18_integration_backward_vertical_strategy"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"To resolve persistent raw material shortages and eliminate price gouging by suppliers, {scen['name']} "
        f"buys out its primary raw material extraction plant. Which strategy has the enterprise executed?"
    )
    options = [
        "Backward vertical integration (merging with or taking over suppliers up the supply chain)",
        "Forward vertical integration (taking over retail distribution outlets down the supply chain)",
        "Market penetration (increasing promotions for existing products in existing markets)",
        "Liquidation (selling all assets to repay commercial creditors upon insolvency)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="integration")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-18-{seed % 1000:03d}",
        "caption": "Integration Strategies: Backward Vertical Integration",
    }

    return make_6pillar_question(
        subskill_id="18_integration_backward_vertical_strategy",
        title="Integration Strategies: Backward Vertical Supply Chain Integration",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Backward vertical integration occurs when a business combines with or takes over its suppliers up the supply chain. "
            "This secures access to raw materials, stabilizes input costs, and eliminates dependency on independent suppliers."
        ),
        hints=[
            "Moving up the supply chain towards raw materials and input suppliers.",
            "What strategy involves taking over the firm's own suppliers?",
            "Acquiring suppliers up the supply chain is backward vertical integration.",
        ],
        marking_schema=[
            {"point": "Identify strategy as backward vertical integration", "marks": 1},
            {"point": "Explain takeover of suppliers up the supply chain to secure input supply", "marks": 1},
        ],
        misconception_tags=["backward_forward_confusion", "supplier_merger_misclassification"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_19(seed: int) -> Dict[str, Any]:
    """19_integration_horizontal_strategy"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"{scen['name']} merges with another manufacturer in {scen['location']} that produces the identical "
        f"category of {scen['core_product']}. What type of integration has taken place, and what is the strategic objective?"
    )
    options = [
        "Horizontal integration; aimed at reducing competition, capturing market share, and achieving economies of scale",
        "Forward integration; aimed at eliminating retail franchise agreements",
        "Backward integration; aimed at mining raw minerals from natural reserves",
        "Divestiture; aimed at selling off unprofitable production departments",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="integration")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-19-{seed % 1000:03d}",
        "caption": "Integration Strategies: Horizontal Competitor Takeover",
    }

    return make_6pillar_question(
        subskill_id="19_integration_horizontal_strategy",
        title="Integration Strategies: Horizontal Integration & Competitor Consolidation",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Horizontal integration occurs when a business merges with or acquires competitors in the same industry at the "
            "same level of the supply chain. The goal is to reduce competitive rivalry, expand market share, and achieve economies of scale."
        ),
        hints=[
            "Two firms operating at the same stage of production selling similar products merge together.",
            "What is a horizontal merger across direct competitors?",
            "Merging with direct competitors at the same supply chain level is horizontal integration.",
        ],
        marking_schema=[
            {"point": "Identify strategy as horizontal integration", "marks": 1},
            {"point": "State strategic goal of expanding market share and reducing competitor rivalry", "marks": 1},
        ],
        misconception_tags=["vertical_vs_horizontal_confusion", "conglomerate_conflation"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_20(seed: int) -> Dict[str, Any]:
    """20_intensive_market_penetration_strategy"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"{scen['name']} launches an aggressive nationwide advertising blitz and introduces temporary price discounts "
        f"to increase sales of its existing {scen['core_product']} within its current South African customer base. "
        f"Which intensive strategy is the enterprise implementing?"
    )
    options = [
        "Market penetration (focusing on selling existing products into existing markets)",
        "Market development (selling existing products into new geographical areas)",
        "Product development (launching entirely new products into existing markets)",
        "Conglomerate diversification (entering unrelated industries with new products)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="intensive")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-20-{seed % 1000:03d}",
        "caption": "Intensive Strategies: Market Penetration Dynamics",
    }

    return make_6pillar_question(
        subskill_id="20_intensive_market_penetration_strategy",
        title="Intensive Strategies: Market Penetration in Existing Markets",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Market penetration is an intensive growth strategy where the business focuses on selling existing products into its "
            "existing market to boost market share through aggressive promotion, competitive pricing, and enhanced marketing mix."
        ),
        hints=[
            "Check both variables: Product = existing, Market = existing.",
            "What strategy uses promotions and price cuts to capture more share of the current market?",
            "Selling existing products into existing markets represents market penetration.",
        ],
        marking_schema=[
            {"point": "Identify intensive strategy as market penetration", "marks": 1},
            {"point": "Explain focus on existing products in existing markets via promotions/pricing", "marks": 1},
        ],
        misconception_tags=["market_penetration_vs_development", "new_product_misassumption"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_21(seed: int) -> Dict[str, Any]:
    """21_intensive_market_development_strategy"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"{scen['name']} decides to take its established {scen['core_product']} and open new distribution branches "
        f"in neighboring SADC countries (Botswana, Namibia, and Zambia) where it has never operated before. "
        f"Which intensive strategy does this geographical expansion represent?"
    )
    options = [
        "Market development (selling existing products into new geographical markets or customer segments)",
        "Product development (introducing brand-new products into current markets)",
        "Market penetration (offering discounts on existing products in existing retail stores)",
        "Horizontal diversification (selling unrelated goods to existing loyal customers)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="intensive")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-21-{seed % 1000:03d}",
        "caption": "Intensive Strategies: Market Development & Geographical Expansion",
    }

    return make_6pillar_question(
        subskill_id="21_intensive_market_development_strategy",
        title="Intensive Strategies: Market Development into New Territories",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Market development involves selling existing products into new geographical areas or untapped customer segments. "
            "The product remains identical, but the location or target audience is brand new."
        ),
        hints=[
            "Check the variables: Product = existing, Market/Territory = new.",
            "What strategy takes current goods to new geographical areas?",
            "Expanding current products into new regions is market development.",
        ],
        marking_schema=[
            {"point": "Identify intensive strategy as market development", "marks": 1},
            {"point": "Highlight expansion of existing products into new geographical territories", "marks": 1},
        ],
        misconception_tags=["product_vs_market_development_confusion", "place_vs_product_focus"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_22(seed: int) -> Dict[str, Any]:
    """22_intensive_product_development_strategy"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Based on extensive market research with its current client base, {scen['name']} designs, tests, and launches "
        f"a brand-new premium organic variant of its products specifically for its existing customers. "
        f"Which intensive growth strategy has the enterprise deployed?"
    )
    options = [
        "Product development (introducing new or modified products into existing markets)",
        "Market development (selling unchanged goods in distant foreign countries)",
        "Market penetration (running buy-one-get-one-free deals on old unsold stock)",
        "Liquidation (closing production lines and selling factory machinery)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="intensive")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-22-{seed % 1000:03d}",
        "caption": "Intensive Strategies: Product Innovation & Development",
    }

    return make_6pillar_question(
        subskill_id="22_intensive_product_development_strategy",
        title="Intensive Strategies: Product Development for Existing Markets",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Product development involves introducing new, modified, or improved products into existing markets. "
            "The business leverages its existing customer relationships to sell novel or higher-quality product offerings."
        ),
        hints=[
            "Check the variables: Product = new/modified, Market = existing.",
            "What strategy creates new product lines for loyal existing customers?",
            "Creating new products for existing markets is product development.",
        ],
        marking_schema=[
            {"point": "Identify intensive strategy as product development", "marks": 1},
            {"point": "Explain introduction of new/modified products into current markets", "marks": 1},
        ],
        misconception_tags=["market_penetration_confusion", "conglomerate_mislabel"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_23(seed: int) -> Dict[str, Any]:
    """23_intensive_strategies_commercial_advantages"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"CEO {scen['ceo']} evaluates the commercial impact of applying intensive strategies at {scen['name']}. "
        f"Which statement accurately captures the core business advantages of intensive strategies?"
    )
    options = [
        "Increased market share, higher sales revenue from advertising, enhanced customer brand loyalty, and improved economies of scale",
        "Complete immunity from all corporate taxation and mandatory labor legislation",
        "The automatic closure of all competing businesses by government decree",
        "Elimination of all operational expenses and zero raw material costs",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="intensive")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-23-{seed % 1000:03d}",
        "caption": "Commercial Advantages of Intensive Business Strategies",
    }

    return make_6pillar_question(
        subskill_id="23_intensive_strategies_commercial_advantages",
        title="Advantages of Intensive Strategies for Enterprise Growth",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Intensive strategies boost profitability and competitiveness through increased market share, higher sales revenue, "
            "greater pricing control, improved brand awareness, economies of scale, and elevated customer loyalty."
        ),
        hints=[
            "What commercial benefits emerge from aggressive promotions, new territories, and product upgrades?",
            "Look for higher sales volume, bigger market share, and stronger brand loyalty.",
            "Intensive strategies expand market share, drive sales revenue, and strengthen customer loyalty.",
        ],
        marking_schema=[
            {"point": "Enumerate advantages: expanded market share, higher sales turnover, brand loyalty", "marks": 1},
            {"point": "Explain economies of scale and enhanced competitive positioning", "marks": 1},
        ],
        misconception_tags=["unrealistic_immunity_claims", "intensive_as_pure_cost"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_24(seed: int) -> Dict[str, Any]:
    """24_diversification_concentric_related_strategy"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"{scen['name']} currently produces {scen['core_product']}. Management leverages its existing manufacturing "
        f"technology and engineering expertise to introduce a new RELATED product line aimed at a completely NEW group of commercial clients. "
        f"Which diversification strategy has been implemented?"
    )
    options = [
        "Concentric diversification (adding new related products that appeal to new customers)",
        "Horizontal diversification (adding unrelated products for existing customers)",
        "Conglomerate diversification (adding unrelated products for new customers)",
        "Backward vertical integration (acquiring raw material suppliers)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="diversification")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-24-{seed % 1000:03d}",
        "caption": "Diversification Strategies: Concentric Related Innovation",
    }

    return make_6pillar_question(
        subskill_id="24_diversification_concentric_related_strategy",
        title="Diversification Strategies: Concentric (Related) Diversification",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Concentric diversification occurs when a business adds new products that are technologically or commercially RELATED "
            "to existing products, but which are marketed to NEW groups of customers."
        ),
        hints=[
            "Check the definition: Related product, but aimed at NEW customers.",
            "It utilizes existing tech or infrastructure to produce related offerings.",
            "Adding related products for new customer segments is concentric diversification.",
        ],
        marking_schema=[
            {"point": "Identify strategy as concentric diversification", "marks": 1},
            {"point": "Explain addition of technologically related products targeting new customer segments", "marks": 1},
        ],
        misconception_tags=["concentric_vs_horizontal_confusion", "unrelated_misclassification"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_25(seed: int) -> Dict[str, Any]:
    """25_diversification_horizontal_unrelated_strategy"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"{scen['name']} decides to add a completely UNRELATED new service that does not share any production technology "
        f"with its core operations, but which appeals directly to its loyal EXISTING customer base. "
        f"Which diversification strategy is being utilized?"
    )
    options = [
        "Horizontal diversification (adding unrelated products/services that appeal to existing customers)",
        "Horizontal integration (merging with direct competitors at the same supply chain stage)",
        "Concentric diversification (adding related products for new customers)",
        "Conglomerate diversification (adding unrelated products for entirely new customer groups)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="diversification")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-25-{seed % 1000:03d}",
        "caption": "Diversification Strategies: Horizontal Unrelated Expansion",
    }

    return make_6pillar_question(
        subskill_id="25_diversification_horizontal_unrelated_strategy",
        title="Diversification Strategies: Horizontal (Unrelated to Existing Clients) Diversification",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Horizontal diversification occurs when a business adds new products or services that are UNRELATED to existing products, "
            "but which appeal to its EXISTING customer base (e.g., an airline offering car rentals or hotels to its flight passengers)."
        ),
        hints=[
            "Notice the distinction: UNRELATED product, but targeting EXISTING loyal customers.",
            "Do not confuse horizontal diversification with horizontal integration (merging with competitors).",
            "Adding unrelated products to satisfy existing customers is horizontal diversification.",
        ],
        marking_schema=[
            {"point": "Identify strategy as horizontal diversification", "marks": 1},
            {"point": "Distinguish horizontal diversification from horizontal competitor integration", "marks": 1},
        ],
        misconception_tags=["horizontal_integration_vs_diversification_trap", "conglomerate_confusion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


# ---------------------------------------------------------------------------
# Registry Map for 01-25
# ---------------------------------------------------------------------------

BUILDERS_01_25 = {
    "01_strategic_management_process_steps": generate_archetype_01,
    "02_swot_internal_strengths_analysis": generate_archetype_02,
    "03_swot_internal_weaknesses_remediation": generate_archetype_03,
    "04_swot_external_opportunities_exploitation": generate_archetype_04,
    "05_swot_external_threats_mitigation": generate_archetype_05,
    "06_porter_power_of_suppliers_assessment": generate_archetype_06,
    "07_porter_power_of_buyers_bargaining": generate_archetype_07,
    "08_porter_barriers_to_entry_new_entrants": generate_archetype_08,
    "09_porter_competitive_rivalry_intensity": generate_archetype_09,
    "10_porter_threat_of_substitutes_evaluation": generate_archetype_10,
    "11_pestle_political_challenges_trade_policy": generate_archetype_11,
    "12_pestle_economic_inflation_interest_rates": generate_archetype_12,
    "13_pestle_social_demographics_unemployment": generate_archetype_13,
    "14_pestle_technological_automation_ecommerce": generate_archetype_14,
    "15_pestle_legal_regulatory_compliance": generate_archetype_15,
    "16_pestle_environmental_sustainability_climate": generate_archetype_16,
    "17_integration_forward_vertical_strategy": generate_archetype_17,
    "18_integration_backward_vertical_strategy": generate_archetype_18,
    "19_integration_horizontal_strategy": generate_archetype_19,
    "20_intensive_market_penetration_strategy": generate_archetype_20,
    "21_intensive_market_development_strategy": generate_archetype_21,
    "22_intensive_product_development_strategy": generate_archetype_22,
    "23_intensive_strategies_commercial_advantages": generate_archetype_23,
    "24_diversification_concentric_related_strategy": generate_archetype_24,
    "25_diversification_horizontal_unrelated_strategy": generate_archetype_25,
}

SUBSKILLS_01_25 = list(BUILDERS_01_25.keys())

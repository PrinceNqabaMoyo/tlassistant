"""Grade 10 Business Studies Term 2/3 Topic 9: Business Opportunities & Related Factors.
Archetype Builders 26 to 50.

Focus areas:
- Feasibility Studies (Technical, Operational, Logistics)
- Viability Studies (Commercial Profitability, Cash Flow, ROI)
- Feasibility vs Viability Distinction
- SWOT Matrix Framework (Internal Strengths/Weaknesses vs External Opportunities/Threats)
- Formulating SO, WO, ST, WT Strategic Alignments
- Converting SWOT Analysis into Opportunity Selection
- Total Addressable Market (TAM) Estimation & Demand Forecasting
- Pricing Strategies & Fixed vs Variable Cost Structures
- Break-Even Analysis as an Opportunity Screening Gate
- Cash Flow Forecasting & Working Capital Requirements
- Supply Chain & Raw Material Procurement Reliability
- Regulatory Compliance, Licensing, and Zoning Barriers
- Intellectual Property Defensibility (Patents, Trademarks)
- Value Propositions, Unique Selling Points (USP), and Business Model Canvas Fit
- Master Comprehensive Opportunity Screening Case Study

Compliant with:
- 6-pillar contract
- Zero diagram leaks
- Dynamic seed entropy
- File size < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_business_studies.term_3.business_opportunities_common import (
    OPPORTUNITY_VENTURES,
    build_feasibility_viability_balance_svg,
    build_market_research_funnel_svg,
    build_swot_opportunity_matrix_svg,
    make_6pillar_question,
)


def _b26_feasibility_study_definition_scope(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    definitions = [
        ("An investigation assessing whether a business idea is technically, operationally, and practically possible to execute with available resources", True),
        ("A guarantee that the South African Reserve Bank will approve an unlimited credit facility", False),
        ("A legal document granting lifetime employment protection to all founding entrepreneurs", False),
        ("An automated forecast predicting stock exchange movements over the next ten years", False),
    ]
    correct = [d[0] for d in definitions if d[1]][0]
    opts = rng.sample([d[0] for d in definitions], 4)

    prompt = (
        f"Entrepreneur {v['entrepreneur']} in {v['location']} conducts a feasibility assessment for {v['product']}. "
        "Which statement most accurately defines the purpose and scope of a feasibility study?"
    )
    explanation = (
        "A feasibility study assesses whether an idea can practically and technically be transformed into reality: "
        "examining engineering capability, production equipment, required technical skills, raw material access, and regulatory compliance."
    )
    svg = build_feasibility_viability_balance_svg(85, 60, v['name'], seed=seed)
    hints = [
        "Focus on practical and technical capability: 'Can we actually build and deliver it?'",
        "Consider skills, technology, equipment, and operational processes.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="26_feasibility_study_definition_scope",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["feasibility_study_scope", "technical_practical_capability"],
    )


def _b27_viability_study_definition_profitability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    definitions = [
        ("An investigation assessing whether the business venture has sufficient paying demand to generate sustained net profit and healthy cash flow", True),
        ("A test verifying whether factory electrical cables can carry high voltage currents safely", False),
        ("A calculation of personal income tax owed by an individual employee at the end of the tax year", False),
        ("A municipal inspection checking fire extinguisher pressure levels on commercial premises", False),
    ]
    correct = [d[0] for d in definitions if d[1]][0]
    opts = rng.sample([d[0] for d in definitions], 4)

    prompt = (
        f"While testing commercial potential for {v['name']}, {v['entrepreneur']} prepares a viability study. "
        "What does a commercial viability study evaluate regarding a proposed business opportunity?"
    )
    explanation = (
        "A viability study investigates whether a business will be commercially successful and financially sustainable, "
        "ensuring that customer demand at the chosen price point will comfortably exceed all costs to produce sustained net profit."
    )
    svg = build_feasibility_viability_balance_svg(70, 85, v['name'], seed=seed)
    hints = [
        "Focus on commercial profitability, financial sustainability, and positive cash flow.",
        "Remember: 'Will this venture make money and sustain itself over time?'",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="27_viability_study_definition_profitability",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["viability_study_profitability", "commercial_sustainability_focus"],
    )


def _b28_feasibility_vs_viability_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    distinctions = [
        ("Feasibility asks 'Can it be made practically?', whereas viability asks 'Will it generate sustained profit and positive cash flow?'", True),
        ("Feasibility is conducted after five years of trading, whereas viability is conducted before starting secondary school", False),
        ("Feasibility only applies to non-profit charities, whereas viability only applies to state-owned enterprises", False),
        ("There is zero difference; feasibility and viability are legally and commercially interchangeable synonyms", False),
    ]
    correct = [d[0] for d in distinctions if d[1]][0]
    opts = rng.sample([d[0] for d in distinctions], 4)

    prompt = (
        f"Advisors reviewing {v['product']} for {v['name']} explain that an idea can be feasible without being viable. "
        "What is the crucial commercial difference between feasibility and viability?"
    )
    explanation = (
        "An idea may be fully feasible (technically possible to manufacture or deliver), but completely non-viable (production costs "
        "exceed what consumers are willing to pay, resulting in financial losses); true venture success requires BOTH."
    )
    svg = build_feasibility_viability_balance_svg(80, 75, v['name'], seed=seed)
    hints = [
        "Feasibility = technical and operational possibility (Can we make it?).",
        "Viability = financial profitability and commercial survival (Will it make money?).",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="28_feasibility_vs_viability_distinction",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["feasibility_vs_viability", "can_make_vs_makes_money"],
    )


def _b29_swot_framework_internal_vs_external(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    frameworks = [
        ("Strengths and Weaknesses originate internally within the business, while Opportunities and Threats originate externally in the macro/market environment", True),
        ("Strengths and Opportunities originate internally, while Weaknesses and Threats originate externally in the market", False),
        ("All four SWOT quadrants originate inside the factory and can be 100% controlled by factory supervisors", False),
        ("All four SWOT quadrants originate from international global foreign exchange fluctuations", False),
    ]
    correct = [f[0] for f in frameworks if f[1]][0]
    opts = rng.sample([f[0] for f in frameworks], 4)

    prompt = (
        f"In compiling a SWOT matrix for {v['name']} in {v['location']}, the startup team classifies strategic factors. "
        "Which rule governs the locus of control between internal and external factors in a SWOT analysis?"
    )
    explanation = (
        "In a SWOT analysis, Strengths (S) and Weaknesses (W) are internal factors within the enterprise's direct control, "
        "whereas Opportunities (O) and Threats (T) arise externally in the market and macro environment beyond direct firm control."
    )
    svg = build_swot_opportunity_matrix_svg("Locus of Control", v['name'], seed=seed)
    hints = [
        "Internal = Strengths & Weaknesses (firm has direct control).",
        "External = Opportunities & Threats (market and macro environment trends).",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="29_swot_framework_internal_vs_external",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["swot_locus_of_control", "internal_vs_external_quadrants"],
    )


def _b30_swot_identifying_internal_strengths(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    examples = [
        ("Possessing an experienced engineering team, patented technology, and an established distribution warehouse", True),
        ("A sudden drop in national interest rates announced by the South African Reserve Bank", False),
        ("A competitor opening a massive discount store across the street from the enterprise", False),
        ("Frequent municipal water pipe bursts halting local industrial operations", False),
    ]
    correct = [e[0] for e in examples if e[1]][0]
    opts = rng.sample([e[0] for e in examples], 4)

    prompt = (
        f"During strategic planning for {v['name']}, management assesses internal competencies. "
        "Which factor represents an authentic internal STRENGTH of the business?"
    )
    explanation = (
        "Internal strengths are positive internal resources, assets, skills, or competitive advantages owned and controlled "
        "by the enterprise, such as proprietary patents, skilled human talent, modern machinery, or a debt-free balance sheet."
    )
    svg = build_swot_opportunity_matrix_svg("Strengths", v['name'], seed=seed)
    hints = [
        "Look for positive internal assets and capabilities that the company itself controls.",
        "Contrast internal talent/assets with external economic or competitive trends.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="30_swot_identifying_internal_strengths",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["swot_internal_strengths", "core_competency_identification"],
    )


def _b31_swot_identifying_internal_weaknesses(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    examples = [
        ("Severely limited startup cash flow, lack of marketing expertise, and reliance on a single delivery van", True),
        ("A new national highway being constructed that connects the city to harbour docks", False),
        ("Rising consumer disposable income across the surrounding municipality", False),
        ("A new government incentive offering free export trade permits to local manufacturers", False),
    ]
    correct = [e[0] for e in examples if e[1]][0]
    opts = rng.sample([e[0] for e in examples], 4)

    prompt = (
        f"{v['entrepreneur']} conducts an honest self-audit of operational limitations at {v['name']}. "
        "Which factor represents an authentic internal WEAKNESS that management must address?"
    )
    explanation = (
        "Internal weaknesses are internal operational deficiencies, resource shortages, or lack of expertise within the firm "
        "that place it at a competitive disadvantage, such as capital constraints, obsolete machinery, or poor marketing skills."
    )
    svg = build_swot_opportunity_matrix_svg("Weaknesses", v['name'], seed=seed)
    hints = [
        "Look for internal shortcomings and resource limitations within the firm's direct control.",
        "Notice internal capital shortages and lack of specific skills.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="31_swot_identifying_internal_weaknesses",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["swot_internal_weaknesses", "operational_deficiency_audit"],
    )


def _b32_swot_identifying_external_opportunities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    examples = [
        ("A major competitor closing down, coupled with growing consumer preference for {v['product']}", True),
        ("The business owning five registered trademark certificates issued by CIPC", False),
        ("An internal disagreement between the company founder and the chief financial officer", False),
        ("A broken conveyor belt in the company's own assembly workshop", False),
    ]
    correct = [e[0] for e in examples if e[1]][0]
    opts = rng.sample([e[0] for e in examples], 4)

    prompt = (
        f"Scanning the external market in {v['location']}, {v['entrepreneur']} identifies potential strategic openings for {v['name']}. "
        "Which scenario represents an authentic external OPPORTUNITY?"
    )
    explanation = (
        "External opportunities are favourable conditions, trends, or openings in the external macro or market environment "
        "that an enterprise can exploit for commercial expansion, such as competitor exits, demographic shifts, or supportive regulations."
    )
    svg = build_swot_opportunity_matrix_svg("Opportunities", v['name'], seed=seed)
    hints = [
        "Look for positive market trends or external gaps outside direct company control.",
        "Notice competitor closures and emerging consumer market demand.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="32_swot_identifying_external_opportunities",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["swot_external_opportunities", "market_tailwinds_identification"],
    )


def _b33_swot_identifying_external_threats(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    examples = [
        ("Frequent municipal power outages (load-shedding), rising diesel prices, and aggressive price-undercutting by imports", True),
        ("The enterprise's own sales team receiving certified customer service training", False),
        ("The installation of new energy-efficient solar panels on the company factory roof", False),
        ("A high retention rate of experienced senior technicians within the manufacturing department", False),
    ]
    correct = [e[0] for e in examples if e[1]][0]
    opts = rng.sample([e[0] for e in examples], 4)

    prompt = (
        f"In assessing macroeconomic risks confronting {v['name']} in {v['location']}, management maps environmental hazards. "
        "Which factor represents an authentic external THREAT?"
    )
    explanation = (
        "External threats are adverse external developments in the macro or market environment that could cause financial losses, "
        "operational disruption, or business failure, such as load-shedding, escalating input inflation, new tariffs, or aggressive foreign imports."
    )
    svg = build_swot_opportunity_matrix_svg("Threats", v['name'], seed=seed)
    hints = [
        "Look for harmful external factors originating outside direct managerial control.",
        "Think of load-shedding, fuel inflation, and cheap foreign imports.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="33_swot_identifying_external_threats",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["swot_external_threats", "macro_risk_identification"],
    )


def _b34_swot_matrix_matching_so_strategies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    strategies = [
        ("Deploying internal strengths (e.g., proprietary technology and skilled staff) to capture emerging external market opportunities", True),
        ("Closing down the business entirely whenever an external market opportunity appears", False),
        ("Using internal weaknesses to deliberately provoke government regulatory investigations", False),
        ("Ignoring all internal advantages and relying entirely on competitor donations", False),
    ]
    correct = [s[0] for s in strategies if s[1]][0]
    opts = rng.sample([s[0] for s in strategies], 4)

    prompt = (
        f"Strategic planners at {v['name']} align internal assets with external trends using the TOWS/SWOT matrix. "
        "What is the objective of an SO (Strengths-Opportunities) strategy?"
    )
    explanation = (
        "An SO (Strengths-Opportunities) strategy leverages the firm's internal strengths and core competencies to aggressively "
        "pursue and capitalize on attractive external market opportunities, maximizing competitive advantage."
    )
    svg = build_swot_opportunity_matrix_svg("Strengths & Opportunities", v['name'], seed=seed)
    hints = [
        "S = Strengths, O = Opportunities.",
        "SO means using internal strengths to seize external opportunities.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="34_swot_matrix_matching_so_strategies",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["swot_so_strategies", "strengths_opportunities_alignment"],
    )


def _b35_swot_matrix_wo_remediation_strategies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    strategies = [
        ("Overcoming internal weaknesses (e.g., partnering with a logistics firm) in order to pursue a lucrative external opportunity", True),
        ("Accepting internal weaknesses as permanent flaws and firing all marketing personnel", False),
        ("Using external opportunities to hide illegal accounting fraud from corporate auditors", False),
        ("Eliminating all commercial customer relationships to focus exclusively on internal factory repairs", False),
    ]
    correct = [s[0] for s in strategies if s[1]][0]
    opts = rng.sample([s[0] for s in strategies], 4)

    prompt = (
        f"{v['name']} lacks in-house distribution trucks but spots massive customer demand for {v['product']}. "
        "How does a WO (Weaknesses-Opportunities) strategy resolve internal resource gaps to capture market potential?"
    )
    explanation = (
        "A WO strategy aims to overcome or remediate internal weaknesses (e.g., through strategic partnerships, training, or hiring) "
        "so the firm is equipped to capture external opportunities that would otherwise be missed."
    )
    svg = build_swot_opportunity_matrix_svg("Weaknesses & Opportunities", v['name'], seed=seed)
    hints = [
        "W = Weaknesses, O = Opportunities.",
        "WO means fixing or bypassing internal weaknesses to take advantage of external opportunities.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="35_swot_matrix_wo_remediation_strategies",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["swot_wo_strategies", "weakness_remediation_opportunities"],
    )


def _b36_swot_matrix_st_defensive_strategies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    strategies = [
        ("Utilizing the firm's strong financial reserves and brand loyalty to buffer against aggressive competitor price-slashing", True),
        ("Allowing external threats to destroy the company without mounting any defensive measures", False),
        ("Shutting down customer service departments whenever competitor prices drop", False),
        ("Surrendering the company's registered patents freely to rival manufacturers", False),
    ]
    correct = [s[0] for s in strategies if s[1]][0]
    opts = rng.sample([s[0] for s in strategies], 4)

    prompt = (
        f"A deep-pocketed rival enters the {v['location']} market offering discounted goods. "
        "How can {v['name']} formulate an ST (Strengths-Threats) strategy to neutralize this external competitive threat?"
    )
    explanation = (
        "An ST strategy uses internal organizational strengths (e.g., superior brand reputation, strong cash reserves, customer loyalty) "
        "to defend against or minimize the negative impact of external threats in the macro environment."
    )
    svg = build_swot_opportunity_matrix_svg("Strengths & Threats", v['name'], seed=seed)
    hints = [
        "S = Strengths, T = Threats.",
        "ST means using internal strengths as a shield against external threats.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="36_swot_matrix_st_defensive_strategies",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["swot_st_strategies", "defensive_strengths_deployment"],
    )


def _b37_swot_matrix_wt_survival_strategies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    strategies = [
        ("Retrenching loss-making product lines and downsizing high-cost operations to survive acute industry recession and capital shortages", True),
        ("Taking out high-interest speculative loans to build redundant luxury executive boardrooms", False),
        ("Quadrupling production output of unsellable defective inventory during a severe economic slump", False),
        ("Banning all financial auditors from inspecting the company's bank accounts", False),
    ]
    correct = [s[0] for s in strategies if s[1]][0]
    opts = rng.sample([s[0] for s in strategies], 4)

    prompt = (
        f"Confronted by both acute internal cash shortages and severe macro load-shedding, management at {v['name']} formulates a WT plan. "
        "What is the objective of a WT (Weaknesses-Threats) defensive survival strategy?"
    )
    explanation = (
        "A WT strategy is a defensive survival mechanism aimed at minimizing internal weaknesses and avoiding external threats, "
        "often involving cost-cutting, retrenching unviable lines, downsizing, or forming joint ventures to avoid liquidation."
    )
    svg = build_swot_opportunity_matrix_svg("Weaknesses & Threats", v['name'], seed=seed)
    hints = [
        "W = Weaknesses, T = Threats.",
        "WT is defensive survival: minimizing flaws to prevent external threats from destroying the business.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="37_swot_matrix_wt_survival_strategies",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["swot_wt_strategies", "defensive_survival_planning"],
    )


def _b38_converting_swot_into_opportunity_selection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    decisions = [
        ("Selecting venture ideas where the firm has clear internal strengths matching significant external market demand, while managing known risks", True),
        ("Choosing venture ideas where the business has zero relevant skills and the external market is shrinking rapidly", False),
        ("Relying on a coin toss to select which multi-million Rand project to finance", False),
        ("Selecting only ideas that produce the highest number of consumer complaints", False),
    ]
    correct = [d[0] for d in decisions if d[1]][0]
    opts = rng.sample([d[0] for d in decisions], 4)

    prompt = (
        f"Having completed the SWOT matrix for several product concepts, {v['entrepreneur']} must choose which opportunity to fund. "
        "How should an entrepreneur convert comprehensive SWOT analysis findings into an actionable venture selection decision?"
    )
    explanation = (
        "An entrepreneur converts SWOT findings into action by prioritizing opportunities where internal strengths align with "
        "high market demand, while ensuring that internal weaknesses can be remedied and external threats can be effectively mitigated."
    )
    svg = build_swot_opportunity_matrix_svg("Opportunity Selection", v['name'], seed=seed)
    hints = [
        "Look for strategic alignment: matching company strengths to large market opportunities.",
        "Avoid options proposing random chance or picking ideas with no relevant skills.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="38_converting_swot_into_opportunity_selection",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["swot_decision_translation", "venture_selection_criteria"],
    )


def _b39_market_demand_estimation_size_growth(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    methods = [
        ("Calculating the Total Addressable Market (TAM) by estimating the number of potential buyers multiplied by expected annual purchase frequency", True),
        ("Assuming that every citizen in the country will buy 10 units every day without exception", False),
        ("Counting the number of chairs in the local municipal library building", False),
        ("Dividing the total national government debt by the price of a loaf of bread", False),
    ]
    correct = [m[0] for m in methods if m[1]][0]
    opts = rng.sample([m[0] for m in methods], 4)

    prompt = (
        f"In estimating market demand for {v['product']} in {v['location']}, {v['entrepreneur']} forecasts annual sales volume. "
        "Which methodology provides an accurate and realistic estimation of market demand size and potential growth?"
    )
    explanation = (
        "Market demand estimation calculates the Total Addressable Market (TAM) by assessing the realistic target population, "
        "the percentage likely to buy (penetration rate), average purchase volume, and historical market growth trends."
    )
    svg = build_market_research_funnel_svg("SWOT & Market", "TAM Demand Estimation", seed=seed)
    hints = [
        "TAM = Total Addressable Market.",
        "Look for calculating realistic buyers multiplied by expected purchase frequency.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="39_market_demand_estimation_size_growth",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["market_demand_estimation", "tam_calculation_method"],
    )


def _b40_pricing_strategy_evaluation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    evaluations = [
        ("Setting a price that covers all fixed and variable costs plus an adequate profit markup, while staying competitive against alternative solutions", True),
        ("Pricing goods at R1 per unit regardless of manufacturing costs to ensure high sales volume at huge losses", False),
        ("Setting the price 500% higher than all luxury alternatives with zero marketing support", False),
        ("Allowing customers to take merchandise from store shelves for free without paying", False),
    ]
    correct = [e[0] for e in evaluations if e[1]][0]
    opts = rng.sample([e[0] for e in evaluations], 4)

    prompt = (
        f"{v['name']} prepares to launch {v['product']}. Which principle should guide their pricing strategy evaluation "
        "to ensure commercial sustainability and customer acceptance?"
    )
    explanation = (
        "A sound pricing strategy covers all direct variable costs and overhead contributions while delivering an acceptable profit margin, "
        "calibrated against target customers' willingness to pay and competitive market alternatives."
    )
    svg = build_market_research_funnel_svg("SWOT & Market", "Pricing Strategy Evaluation", seed=seed)
    hints = [
        "Price must exceed per-unit costs to generate net profit.",
        "It must also be acceptable to consumers relative to competitor alternatives.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="40_pricing_strategy_evaluation",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["pricing_strategy_evaluation", "cost_plus_competitor_calibration"],
    )


def _b41_cost_structure_fixed_vs_variable(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    distinctions = [
        ("Fixed costs (e.g., workshop rent, machine lease) remain constant regardless of production output, while variable costs (e.g., raw materials, direct wages) rise as output increases", True),
        ("Fixed costs change every minute based on atmospheric weather, while variable costs never change for 100 years", False),
        ("Fixed costs only apply to employee holiday travel, while variable costs only apply to tax payments", False),
        ("Variable costs are always zero in manufacturing businesses", False),
    ]
    correct = [d[0] for d in distinctions if d[1]][0]
    opts = rng.sample([d[0] for d in distinctions], 4)

    prompt = (
        f"In analyzing the cost model for {v['name']}, {v['entrepreneur']} breaks down expenditure into fixed and variable components. "
        "What is the foundational difference between fixed costs and variable costs in production economics?"
    )
    explanation = (
        "Fixed costs (rent, insurance, loan repayments, supervisory salaries) do not fluctuate with production volume in the short term, "
        "whereas variable costs (raw materials, packaging, direct hourly labor) increase proportionally with every unit produced."
    )
    svg = build_market_research_funnel_svg("SWOT & Market", "Fixed vs Variable Costs", seed=seed)
    hints = [
        "Fixed costs = stay constant regardless of units made (e.g., factory rent).",
        "Variable costs = increase with every additional unit produced (e.g., raw material).",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="41_cost_structure_fixed_vs_variable",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["fixed_vs_variable_costs", "cost_behaviour_output"],
    )


def _b42_break_even_analysis_opportunity_test(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    analyses = [
        ("Calculating the exact sales volume at which total revenue equals total costs, showing the minimum units needed to avoid losses", True),
        ("Determining the date on which all factory machinery will physically break down from mechanical wear", False),
        ("Calculating how much money the entrepreneur should spend on personal luxury clothing each month", False),
        ("Measuring the maximum number of employees that can fit inside the company staff canteen", False),
    ]
    correct = [a[0] for a in analyses if a[1]][0]
    opts = rng.sample([a[0] for a in analyses], 4)

    prompt = (
        f"Before securing financing for {v['name']}, investors demand a break-even analysis for {v['product']}. "
        "What does break-even analysis determine in the evaluation of a business opportunity?"
    )
    explanation = (
        "Break-even analysis calculates the exact point where total revenue equals total costs (Fixed Costs / [Price - Variable Cost per Unit]), "
        "identifying the minimum sales volume required before the enterprise begins generating a profit."
    )
    svg = build_market_research_funnel_svg("SWOT & Market", "Break-Even Sales Analysis", seed=seed)
    hints = [
        "Break-even is where Total Revenue = Total Costs (Zero profit, zero loss).",
        "It tells entrepreneurs the minimum sales threshold to survive.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="42_break_even_analysis_opportunity_test",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["break_even_calculation_purpose", "zero_profit_threshold"],
    )


def _b43_cash_flow_forecasting_working_capital(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    reasons = [
        ("To ensure the business maintains adequate liquid cash to pay suppliers, wages, and rent before customer revenues are received", True),
        ("To eliminate the need for maintaining accurate financial records for corporate tax filings", False),
        ("To guarantee that all customer credit purchases are paid in advance with gold bullion", False),
        ("To enable the entrepreneur to withdraw 100% of gross company revenue for personal leisure", False),
    ]
    correct = [r[0] for r in reasons if r[1]][0]
    opts = rng.sample([r[0] for r in reasons], 4)

    prompt = (
        f"The financial advisor for {v['name']} prepares a 12-month projected cash flow statement. "
        "Why is working capital management and cash flow forecasting critical to the survival of a newly launched opportunity?"
    )
    explanation = (
        "Many profitable startups collapse due to insolvency (cash starvation): cash flow forecasting ensures the firm has sufficient "
        "liquid funds to pay suppliers, wages, and operating overheads while waiting for customer credit payments to clear."
    )
    svg = build_market_research_funnel_svg("Greenlight", "Cash Flow & Working Capital", seed=seed)
    hints = [
        "Profit on paper does not equal cash in the bank.",
        "Consider paying monthly bills (wages, rent, raw materials) on time.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="43_cash_flow_forecasting_working_capital",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["cash_flow_vs_profit", "working_capital_survival"],
    )


def _b44_supply_chain_availability_inputs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    assessments = [
        ("Verifying the reliability, delivery lead times, price stability, and quality consistency of essential raw material suppliers", True),
        ("Assuming that raw materials will automatically appear at factory gates at zero cost whenever needed", False),
        ("Contracting exclusively with suppliers that have no verified physical business premises or phone numbers", False),
        ("Refusing to sign written purchase orders with suppliers to avoid paper waste", False),
    ]
    correct = [a[0] for a in assessments if a[1]][0]
    opts = rng.sample([a[0] for a in assessments], 4)

    prompt = (
        f"In assessing production feasibility for {v['product']}, {v['entrepreneur']} investigates raw material availability. "
        "What critical supply chain factors must an entrepreneur evaluate before committing to a production opportunity?"
    )
    explanation = (
        "Entrepreneurs must evaluate supplier reliability, quality consistency, delivery turnaround times, bulk pricing terms, "
        "and alternative backup suppliers to avoid production shutdowns caused by raw material stockouts."
    )
    svg = build_market_research_funnel_svg("Greenlight", "Supply Chain Input Feasibility", seed=seed)
    hints = [
        "Think about what could halt a factory: running out of essential raw materials.",
        "Consider delivery lead times, pricing stability, and backup suppliers.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="44_supply_chain_availability_inputs",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["supply_chain_reliability", "input_availability_risk"],
    )


def _b45_regulatory_statutory_compliance_barriers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    requirements = [
        ("Securing municipal zoning permits, occupational health/safety compliance, CIPC registration, and industry-specific licenses", True),
        ("Operating completely off the grid without registering for tax or following building safety standards", False),
        ("Paying cash bribes to municipal officials to bypass fire and electrical safety regulations", False),
        ("Assuming that small businesses are exempt from all South African statutory laws", False),
    ]
    correct = [r[0] for r in requirements if r[1]][0]
    opts = rng.sample([r[0] for r in requirements], 4)

    prompt = (
        f"Before opening trading premises for {v['name']} in {v['location']}, {v['entrepreneur']} investigates statutory requirements. "
        "Which regulatory compliance hurdles must a legitimate South African entrepreneur clear before commercial launch?"
    )
    explanation = (
        "Legitimate businesses must comply with CIPC registration, South African Revenue Service (SARS) tax laws, municipal zoning bylaws, "
        "environmental impact regulations, and Department of Employment and Labour occupational health standards."
    )
    svg = build_market_research_funnel_svg("Greenlight", "Statutory Compliance Gate", seed=seed)
    hints = [
        "Look for legal permits, municipal bylaws, CIPC registration, and health/safety rules.",
        "Avoid options advocating non-compliance or bribery.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="45_regulatory_statutory_compliance_barriers",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["regulatory_compliance_barriers", "statutory_licensing_requirements"],
    )


def _b46_intellectual_property_defensibility(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    protections = [
        ("Registering patents for technical inventions, trademarks for brand names/logos, and keeping secret proprietary production recipes", True),
        ("Publishing full technical blueprints on open internet discussion forums before filing for patents", False),
        ("Relying entirely on verbal promises made by competitors that they will not copy the product", False),
        ("Never using any distinctive brand name or logo on commercial product packaging", False),
    ]
    correct = [p[0] for p in protections if p[1]][0]
    opts = rng.sample([p[0] for p in protections], 4)

    prompt = (
        f"{v['name']} has developed a novel proprietary feature for {v['product']}. "
        "How can the entrepreneur defend this intellectual property and prevent immediate imitation by established competitors?"
    )
    explanation = (
        "Entrepreneurs defend intellectual property by registering patents with CIPC for novel technical mechanisms, registering distinctive "
        "trademarks for brand assets, using non-disclosure agreements (NDAs), and maintaining trade secrecy for proprietary formulas."
    )
    svg = build_market_research_funnel_svg("Greenlight", "IP Defensibility Shield", seed=seed)
    hints = [
        "Think of legal protections: patents, trademarks, and trade secrecy.",
        "Recall that verbal promises or publishing blueprints online do not protect intellectual property.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="46_intellectual_property_defensibility",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["ip_defensibility_strategy", "patent_trademark_protection"],
    )


def _b47_risk_assessment_contingency_planning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    plannings = [
        ("Identifying operational, financial, and market risks, assessing their probability/impact, and preparing concrete backup plans (Plan B)", True),
        ("Assuming that zero risks exist and refusing to purchase commercial property insurance", False),
        ("Cancelling all backup power generators to save capital during frequent municipal load-shedding", False),
        ("Waiting for a crisis to occur before thinking about any operational response", False),
    ]
    correct = [p[0] for p in plannings if p[1]][0]
    opts = rng.sample([p[0] for p in plannings], 4)

    prompt = (
        f"In assessing risks for {v['name']}, {v['entrepreneur']} compiles a risk matrix and contingency protocol. "
        "What constitutes effective risk assessment and contingency planning for a new commercial venture?"
    )
    explanation = (
        "Effective risk planning proactively identifies potential failures (load-shedding, supplier collapse, key staff loss), "
        "evaluates their likelihood and financial impact, and puts mitigating safeguards (insurance, backup suppliers, alternative power) in place."
    )
    svg = build_market_research_funnel_svg("Greenlight", "Risk Matrix & Contingency", seed=seed)
    hints = [
        "Proactive planning for potential problems before they happen.",
        "Think of backup suppliers, insurance, and Plan B contingencies.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="47_risk_assessment_contingency_planning",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["risk_matrix_contingency", "proactive_safeguard_design"],
    )


def _b48_value_proposition_unique_selling_point(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    definitions = [
        ("The distinctive feature or compelling benefit that sets a product apart from competitors and convinces consumers to choose it", True),
        ("The total physical square meters of floor space inside the company's administrative headquarters", False),
        ("The bank account number used to pay quarterly commercial value added tax", False),
        ("A generic advertising slogan that is identical to every other competitor in the market", False),
    ]
    correct = [d[0] for d in definitions if d[1]][0]
    opts = rng.sample([d[0] for d in definitions], 4)

    prompt = (
        f"Marketing consultants help {v['name']} articulate why consumers should buy {v['product']}. "
        "Which statement most accurately defines a product's Unique Selling Point (USP) and value proposition?"
    )
    explanation = (
        "A Unique Selling Point (USP) is the specific advantage, unique feature, or superior customer benefit (e.g., speed, durability, "
        "cost-effectiveness, eco-friendliness) that clearly differentiates a business from rivals and drives customer purchasing decisions."
    )
    svg = build_market_research_funnel_svg("Greenlight", "Value Proposition & USP", seed=seed)
    hints = [
        "USP = Unique Selling Point.",
        "What makes the product stand out and makes customers choose it over alternatives.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="48_value_proposition_unique_selling_point",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["usp_definition", "value_proposition_differentiation"],
    )


def _b49_business_model_canvas_opportunity_fit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    canvases = [
        ("A strategic tool mapping key partners, activities, resources, value propositions, customer relationships, channels, and revenue streams", True),
        ("A piece of artistic painting canvas displayed in an upscale shopping gallery", False),
        ("A legal document transferring motor vehicle ownership between private citizens", False),
        ("A municipal land survey map showing underground electrical cable lines", False),
    ]
    correct = [c[0] for c in canvases if c[1]][0]
    opts = rng.sample([c[0] for c in canvases], 4)

    prompt = (
        f"To structure the commercial architecture of {v['name']}, {v['entrepreneur']} utilizes the Business Model Canvas. "
        "What is the function of the Business Model Canvas in evaluating business opportunity fit?"
    )
    explanation = (
        "The Business Model Canvas is a visual management template that integrates all core business pillars on one page: "
        "Value Propositions, Customer Segments, Channels, Customer Relationships, Revenue Streams, Key Resources, Key Activities, Key Partners, and Cost Structure."
    )
    svg = build_market_research_funnel_svg("Greenlight", "Business Model Canvas", seed=seed)
    hints = [
        "A 9-block visual strategic tool integrating all key aspects of how a business creates and captures value.",
        "Includes value propositions, channels, customer relationships, resources, and revenue.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="49_business_model_canvas_opportunity_fit",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["business_model_canvas_structure", "venture_architecture_mapping"],
    )


def _b50_master_opportunity_screening_decision(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    decisions = [
        ("Greenlight the venture: research confirms unmet customer demand, feasibility is proven, unit economics are profitable, and SWOT risks are mitigated", True),
        ("Greenlight immediately even though market research proves zero customers are interested and production costs exceed selling price", False),
        ("Abandon the venture solely because one competitor published an advertisement in a local weekly newspaper", False),
        ("Ignore all financial, technical, and market data and proceed based on an astrology horoscope prediction", False),
    ]
    correct = [d[0] for d in decisions if d[1]][0]
    opts = rng.sample([d[0] for d in decisions], 4)

    prompt = (
        f"Executive summary for {v['name']}: {v['product']}. Field surveys indicate 78% customer enthusiasm, prototype testing confirms technical capability, "
        "projected break-even is achieved in month 6, and SWOT risks are buffered. What is the evidence-based decision for this business opportunity?"
    )
    explanation = (
        "An opportunity is ready for greenlight and investment when empirical research verifies strong customer demand, "
        "technical feasibility is validated, financial viability and cash flow projections are robust, and external risks have concrete mitigation plans."
    )
    svg = build_feasibility_viability_balance_svg(90, 85, v['name'], seed=seed)
    hints = [
        "Review the evidence: 78% demand, technical capability proven, break-even in month 6, risks buffered.",
        "Evidence supports greenlighting the commercial venture.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="50_master_opportunity_screening_decision",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["master_opportunity_screening", "evidence_based_greenlight"],
    )


# ---------------------------------------------------------------------------
# Registry of Builders 26 to 50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_feasibility_study_definition_scope": _b26_feasibility_study_definition_scope,
    "27_viability_study_definition_profitability": _b27_viability_study_definition_profitability,
    "28_feasibility_vs_viability_distinction": _b28_feasibility_vs_viability_distinction,
    "29_swot_framework_internal_vs_external": _b29_swot_framework_internal_vs_external,
    "30_swot_identifying_internal_strengths": _b30_swot_identifying_internal_strengths,
    "31_swot_identifying_internal_weaknesses": _b31_swot_identifying_internal_weaknesses,
    "32_swot_identifying_external_opportunities": _b32_swot_identifying_external_opportunities,
    "33_swot_identifying_external_threats": _b33_swot_identifying_external_threats,
    "34_swot_matrix_matching_so_strategies": _b34_swot_matrix_matching_so_strategies,
    "35_swot_matrix_wo_remediation_strategies": _b35_swot_matrix_wo_remediation_strategies,
    "36_swot_matrix_st_defensive_strategies": _b36_swot_matrix_st_defensive_strategies,
    "37_swot_matrix_wt_survival_strategies": _b37_swot_matrix_wt_survival_strategies,
    "38_converting_swot_into_opportunity_selection": _b38_converting_swot_into_opportunity_selection,
    "39_market_demand_estimation_size_growth": _b39_market_demand_estimation_size_growth,
    "40_pricing_strategy_evaluation": _b40_pricing_strategy_evaluation,
    "41_cost_structure_fixed_vs_variable": _b41_cost_structure_fixed_vs_variable,
    "42_break_even_analysis_opportunity_test": _b42_break_even_analysis_opportunity_test,
    "43_cash_flow_forecasting_working_capital": _b43_cash_flow_forecasting_working_capital,
    "44_supply_chain_availability_inputs": _b44_supply_chain_availability_inputs,
    "45_regulatory_statutory_compliance_barriers": _b45_regulatory_statutory_compliance_barriers,
    "46_intellectual_property_defensibility": _b46_intellectual_property_defensibility,
    "47_risk_assessment_contingency_planning": _b47_risk_assessment_contingency_planning,
    "48_value_proposition_unique_selling_point": _b48_value_proposition_unique_selling_point,
    "49_business_model_canvas_opportunity_fit": _b49_business_model_canvas_opportunity_fit,
    "50_master_opportunity_screening_decision": _b50_master_opportunity_screening_decision,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

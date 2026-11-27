"""Grade 12 Business Studies - Term 1 - Topic 4: Macro environment Business strategies.
Archetypes 26 to 50: Conglomerate Diversification, Defensive Strategies, Evaluation Steps, and Master Synthesis.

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


def generate_archetype_26(seed: int) -> Dict[str, Any]:
    """26_diversification_conglomerate_unrelated_strategy"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"{scen['name']} operates in {scen['industry']}. Management decides to establish a completely UNRELATED "
        f"commercial enterprise in an entirely unfamiliar industry, targeted at brand-new customer segments. "
        f"Which diversification strategy has the enterprise pursued?"
    )
    options = [
        "Conglomerate diversification (adding unrelated products/services that appeal to new groups of customers)",
        "Concentric diversification (adding related products appealing to new customer segments)",
        "Horizontal diversification (adding unrelated products for existing loyal customers)",
        "Backward vertical integration (taking over direct raw material input suppliers)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="diversification")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-26-{seed % 1000:03d}",
        "caption": "Diversification Strategies: Conglomerate Multi-Industry Growth",
    }

    return make_6pillar_question(
        subskill_id="26_diversification_conglomerate_unrelated_strategy",
        title="Diversification Strategies: Conglomerate (Unrelated to New Markets) Diversification",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Conglomerate diversification occurs when a business adds new products or enters business lines that are completely "
            "unrelated to existing products, aiming them at entirely new groups of customers in different industries."
        ),
        hints=[
            "Both dimensions are new: UNRELATED product AND NEW customer group.",
            "Think of a corporate conglomerate running mining, food retail, and financial services under one group.",
            "Unrelated products for new customers represents conglomerate diversification.",
        ],
        marking_schema=[
            {"point": "Identify strategy as conglomerate diversification", "marks": 1},
            {"point": "State addition of unrelated products targeted at new customer groups", "marks": 1},
        ],
        misconception_tags=["concentric_conglomerate_confusion", "conglomerate_merger_error"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_27(seed: int) -> Dict[str, Any]:
    """27_diversification_strategies_commercial_advantages"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"What is the primary strategic and financial advantage for {scen['name']} when implementing "
        f"a diversification strategy across varied product lines?"
    )
    options = [
        "Spreading commercial risk across multiple industries, securing counter-cyclical revenues, and reducing reliance on a single product",
        "Guaranteed immunity from all national statutory labor regulations and minimum wage standards",
        "The ability to operate without paying commercial suppliers or servicing bank debts",
        "An immediate government grant subsidizing 100% of executive management bonuses",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="diversification")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-27-{seed % 1000:03d}",
        "caption": "Strategic Advantages of Enterprise Diversification",
    }

    return make_6pillar_question(
        subskill_id="27_diversification_strategies_commercial_advantages",
        title="Commercial Advantages of Enterprise Diversification Strategies",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Diversification protects the business by spreading risk, dampening cyclical downturns (if one market declines, "
            "another can thrive), opening new profit streams, and maximizing utilization of enterprise capital."
        ),
        hints=[
            "What happens if a company sells only one product and demand collapses?",
            "Think about 'not putting all eggs in one basket'.",
            "Diversification spreads market risk and stabilizes revenue across economic cycles.",
        ],
        marking_schema=[
            {"point": "Explain risk spreading and revenue stabilization across multiple product lines", "marks": 1},
            {"point": "Highlight resilience during specific industry or market downturns", "marks": 1},
        ],
        misconception_tags=["diversification_without_risk_control", "single_product_vulnerability_denial"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_28(seed: int) -> Dict[str, Any]:
    """28_defensive_divestiture_asset_disposal"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Facing cash-flow pressures during an economic slowdown, {scen['name']} sells off an unprofitable "
        f"secondary manufacturing plant and two vacant distribution warehouses to raise capital and pay down debt. "
        f"Which defensive strategy has been executed?"
    )
    options = [
        "Divestiture (selling off unprofitable divisions, product lines, or surplus assets while remaining operational)",
        "Liquidation (terminating all business operations and selling every asset to satisfy creditors)",
        "Retrenchment (terminating the employment contracts of staff for operational reasons)",
        "Forward vertical integration (buying retail distribution stores down the supply chain)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="defensive")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-28-{seed % 1000:03d}",
        "caption": "Defensive Strategies: Divestiture & Asset Realization",
    }

    return make_6pillar_question(
        subskill_id="28_defensive_divestiture_asset_disposal",
        title="Defensive Strategies: Divestiture & Selective Asset Disposal",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Divestiture (divestment) is a defensive strategy where a business sells some unprofitable divisions, business units, "
            "or non-core assets to raise liquidity, reduce debt, and focus on core profitable operations while continuing in business."
        ),
        hints=[
            "Does the business close down completely, or does it sell SOME assets to survive?",
            "Selling off parts of the business while remaining operational is divestiture.",
            "Selling unprofitable divisions or surplus assets to stay afloat is divestiture.",
        ],
        marking_schema=[
            {"point": "Identify defensive strategy as divestiture/divestment", "marks": 1},
            {"point": "Explain disposal of unprofitable assets while maintaining core business operations", "marks": 1},
        ],
        misconception_tags=["divestiture_liquidation_confusion", "defensive_growth_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_29(seed: int) -> Dict[str, Any]:
    """29_defensive_retrenchment_operational_restructuring"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Due to prolonged industry downturn and technological automation, {scen['name']} restructures its workforce "
        f"and terminates the employment contracts of 40 factory workers for operational reasons under Section 189 of the LRA. "
        f"Which defensive strategy has management instituted?"
    )
    options = [
        "Retrenchment (terminating employee contracts for operational reasons to cut overhead costs)",
        "Divestiture (selling off corporate office buildings to property developers)",
        "Liquidation (submitting an application for voluntary insolvency closure to the Master of the High Court)",
        "Market penetration (running discount promotions on existing product lines)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="defensive")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-29-{seed % 1000:03d}",
        "caption": "Defensive Strategies: Retrenchment & Workforce Restructuring",
    }

    return make_6pillar_question(
        subskill_id="29_defensive_retrenchment_operational_restructuring",
        title="Defensive Strategies: Retrenchment for Operational Requirements",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Retrenchment is an aggressive defensive strategy where a company terminates employee contracts for operational "
            "requirements (financial difficulties, restructuring, or automation) to reduce payroll expenses and ensure corporate survival."
        ),
        hints=[
            "What defensive strategy involves downsizing staff for operational reasons?",
            "Terminating staff contracts to survive financial difficulty is retrenchment.",
            "Workforce downsizing for operational reasons constitutes retrenchment.",
        ],
        marking_schema=[
            {"point": "Identify defensive strategy as retrenchment", "marks": 1},
            {"point": "Cite operational cost reduction to safeguard enterprise survival", "marks": 1},
        ],
        misconception_tags=["retrenchment_as_disciplinary_dismissal", "voluntary_resignation_confusion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_30(seed: int) -> Dict[str, Any]:
    """30_defensive_liquidation_insolvency_closure"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"After exhausting all turnaround options, {scen['name']} cannot service its commercial debts. "
        f"Management sells ALL business assets, closes operations permanently, and uses the proceeds to pay off creditors. "
        f"Which final defensive strategy has been executed?"
    )
    options = [
        "Liquidation (selling all assets and terminating operations to settle creditor claims upon bankruptcy)",
        "Divestiture (disposing of one branch while continuing normal trade)",
        "Retrenchment (reducing staff while expanding production output)",
        "Horizontal integration (merging with an industry competitor)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="defensive")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-30-{seed % 1000:03d}",
        "caption": "Defensive Strategies: Insolvency & Liquidation Closure",
    }

    return make_6pillar_question(
        subskill_id="30_defensive_liquidation_insolvency_closure",
        title="Defensive Strategies: Liquidation as Insolvency Last Resort",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Liquidation is the ultimate defensive strategy of last resort where an insolvent business ceases operations completely "
            "and sells all assets to settle outstanding claims with commercial creditors."
        ),
        hints=[
            "With divestiture, SOME assets are sold. What strategy sells ALL assets and shuts down the business?",
            "The final step when a company goes bankrupt is liquidation.",
            "Selling all assets to pay creditors upon total business closure is liquidation.",
        ],
        marking_schema=[
            {"point": "Identify defensive strategy as liquidation", "marks": 1},
            {"point": "Explain selling of all assets and complete closure of the business to settle debt", "marks": 1},
        ],
        misconception_tags=["liquidation_divestiture_conflation", "temporary_shutdown_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_31(seed: int) -> Dict[str, Any]:
    """31_strategy_evaluation_step1_underlying_bases"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"In conducting strategy evaluation at {scen['name']}, why must management first EXAMINE THE UNDERLYING BASES "
        f"of the business strategy?"
    )
    options = [
        "To assess whether initial internal strengths/weaknesses and external macro-environmental assumptions are still valid",
        "To immediately terminate all junior assembly workers without reason",
        "To alter the legal registered name of the enterprise every six months",
        "To guarantee that financial statements will never require auditing",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-31-{seed % 1000:03d}",
        "caption": "Strategy Evaluation: Step 1 - Examining Underlying Strategic Bases",
    }

    return make_6pillar_question(
        subskill_id="31_strategy_evaluation_step1_underlying_bases",
        title="Strategy Evaluation: Step 1 - Examining Underlying Strategic Bases",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "The first step in strategy evaluation is examining the underlying bases of the strategy. Management checks if "
            "internal SWOT factors, competitor profiles, and macro assumptions (interest rates, demand) have shifted since strategy inception."
        ),
        hints=[
            "What assumptions was the strategy originally built upon?",
            "Management reviews whether internal competencies and external conditions have changed.",
            "Examining underlying bases tests if original strategic assumptions remain valid.",
        ],
        marking_schema=[
            {"point": "State purpose of examining underlying bases of business strategy", "marks": 1},
            {"point": "Verify validity of internal strengths/weaknesses and external assumptions", "marks": 1},
        ],
        misconception_tags=["static_assumption_error", "ignoring_macro_environmental_shifts"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_32(seed: int) -> Dict[str, Any]:
    """32_strategy_evaluation_step2_forward_backward_review"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"During strategy evaluation at {scen['name']}, what does LOOKING FORWARD AND BACKWARD into the implementation "
        f"process enable CEO {scen['ceo']} to achieve?"
    )
    options = [
        "Reviewing past milestones achieved (backward) while anticipating future operational bottlenecks and resource needs (forward)",
        "Blaming past retired directors for all current manufacturing defects",
        "Predicting exact stock market movements using astrological horoscopes",
        "Deleting past accounting ledgers to create an artificial appearance of zero expenses",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-32-{seed % 1000:03d}",
        "caption": "Strategy Evaluation: Step 2 - Forward & Backward Implementation Review",
    }

    return make_6pillar_question(
        subskill_id="32_strategy_evaluation_step2_forward_backward_review",
        title="Strategy Evaluation: Step 2 - Forward & Backward Implementation Review",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Looking forward and backward into implementation allows management to audit past task completion and learn from "
            "prior execution difficulties, while proactively forecasting future resource requirements, bottlenecks, and timeline demands."
        ),
        hints=[
            "Backward looks at what has already occurred; forward looks at future requirements.",
            "It integrates historical audit with predictive operational planning.",
            "Reviewing past execution while forecasting upcoming resource needs fulfills step 2.",
        ],
        marking_schema=[
            {"point": "Explain looking backward to assess completed implementation milestones", "marks": 1},
            {"point": "Explain looking forward to anticipate upcoming bottlenecks and resource needs", "marks": 1},
        ],
        misconception_tags=["purely_retrospective_evaluation", "forward_blindness"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_33(seed: int) -> Dict[str, Any]:
    """33_strategy_evaluation_step3_performance_measurement"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"In Step 3 of strategy evaluation, {scen['name']} evaluates quarterly execution. How should management "
        f"COMPARE EXPECTED PERFORMANCE WITH ACTUAL PERFORMANCE?"
    )
    options = [
        "Benchmark actual sales volumes, profit margins, and production metrics against predetermined strategic targets",
        "Disregard actual accounting records and record whatever figures executive directors desire",
        "Alter performance targets downwards every Friday afternoon to ensure 100% compliance",
        "Instruct marketing managers to withhold monthly revenue reports from board members",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-33-{seed % 1000:03d}",
        "caption": "Strategy Evaluation: Step 3 - Performance Measurement & Benchmarking",
    }

    return make_6pillar_question(
        subskill_id="33_strategy_evaluation_step3_performance_measurement",
        title="Strategy Evaluation: Step 3 - Comparing Expected vs Actual Performance",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Step 3 involves comparing expected performance targets with actual business results. Management utilizes KPIs "
            "(sales turnover, market share, gross profit, defect rates) to measure whether targets are being achieved."
        ),
        hints=[
            "How does an executive determine whether a strategy is succeeding or failing?",
            "Compare actual quantitative outcomes against predetermined strategic standards.",
            "Benchmarking actual results against target metrics fulfills performance measurement.",
        ],
        marking_schema=[
            {"point": "State the comparison of expected performance with actual performance", "marks": 1},
            {"point": "Utilize KPIs (sales, profit margins, defect rates) to identify performance gaps", "marks": 1},
        ],
        misconception_tags=["subjective_evaluation_bias", "target_shifting_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_34(seed: int) -> Dict[str, Any]:
    """34_strategy_evaluation_step4_deviation_analysis"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Actual revenue at {scen['name']} falls 18% below the strategic forecast. What is management's objective "
        f"in Step 4: DETERMINING THE REASONS FOR DEVIATIONS?"
    )
    options = [
        "Conduct root-cause analysis to establish whether shortfalls resulted from external shocks, internal bottlenecks, or unrealistic planning",
        "Immediately discipline all sales staff without investigating external market conditions",
        "Fabricate false invoices to artificially inflate recorded turnover figures",
        "Cancel all future strategic reviews to avoid acknowledging the 18% variance",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-34-{seed % 1000:03d}",
        "caption": "Strategy Evaluation: Step 4 - Deviation & Variance Analysis",
    }

    return make_6pillar_question(
        subskill_id="34_strategy_evaluation_step4_deviation_analysis",
        title="Strategy Evaluation: Step 4 - Analyzing Reasons for Performance Deviations",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "In Step 4, management investigates the underlying causes of variances between expected and actual performance, "
            "determining whether deviations stem from external macro shocks, competitor actions, internal flaws, or flawed target setting."
        ),
        hints=[
            "Why did actual results differ from expectations?",
            "Look for root-cause analysis separating internal operational faults from external factors.",
            "Root-cause analysis identifies the true drivers of performance gaps.",
        ],
        marking_schema=[
            {"point": "Identify step 4 as determining and analyzing reasons for deviations", "marks": 1},
            {"point": "Distinguish external market headwinds from internal operational deficiencies", "marks": 1},
        ],
        misconception_tags=["scapegoating_error", "ignoring_root_causes"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_35(seed: int) -> Dict[str, Any]:
    """35_strategy_evaluation_step5_corrective_action"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Upon identifying severe operational delays in the distribution division of {scen['name']}, "
        f"what should CEO {scen['ceo']} do in Step 5: TAKING CORRECTIVE ACTION?"
    )
    options = [
        "Reallocate logistical resources, retrain dispatch personnel, and revise operational workflows to bring performance back on track",
        "Ignore the distribution bottleneck and hope it resolves itself spontaneously",
        "Dissolve the entire company and surrender the corporate charter",
        "Order all factory staff to work unpaid overtime during public holidays",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-35-{seed % 1000:03d}",
        "caption": "Strategy Evaluation: Step 5 - Formulating & Implementing Corrective Action",
    }

    return make_6pillar_question(
        subskill_id="35_strategy_evaluation_step5_corrective_action",
        title="Strategy Evaluation: Step 5 - Executing Corrective Action Interventions",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Taking corrective action involves making practical operational adjustments—such as reallocating budgets, restructuring "
            "workflows, retraining employees, or modifying marketing tactics—so that deviations are rectified and strategic goals are met."
        ),
        hints=[
            "What concrete remedial action fixes a detected deviation?",
            "Think of workflow adjustments, resource reallocation, and targeted retraining.",
            "Corrective action adjusts resources and processes to realign performance with goals.",
        ],
        marking_schema=[
            {"point": "Define taking corrective action to rectify identified deviations", "marks": 1},
            {"point": "Provide concrete interventions (workflow revision, resource reallocation, retraining)", "marks": 1},
        ],
        misconception_tags=["passive_evaluation_trap", "punitive_action_vs_corrective_action"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_36(seed: int) -> Dict[str, Any]:
    """36_strategy_evaluation_step6_control_dates_followup"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Why is it essential for executive management at {scen['name']} to SET SPECIFIC DATES FOR CONTROL AND FOLLOW-UP "
        f"in Step 6 of strategy evaluation?"
    )
    options = [
        "To establish structured accountability milestones ensuring corrective interventions are implemented timely and monitored consistently",
        "To allow executive managers to schedule indefinite holidays on review dates",
        "To permanently prevent operational staff from inquiring about company performance",
        "To satisfy unnecessary administrative bureaucracy with zero practical business impact",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-36-{seed % 1000:03d}",
        "caption": "Strategy Evaluation: Step 6 - Setting Control Dates & Follow-up Milestones",
    }

    return make_6pillar_question(
        subskill_id="36_strategy_evaluation_step6_control_dates_followup",
        title="Strategy Evaluation: Step 6 - Setting Control Dates & Follow-Up Cadence",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Setting specific dates for control and follow-up establishes calendar accountability. It ensures that corrective "
            "actions are monitored systematically and progress is audited before problems compound."
        ),
        hints=[
            "What happens if corrective actions have no assigned completion deadlines or review dates?",
            "Accountability requires firm calendar dates for follow-up and monitoring.",
            "Setting specific control dates ensures accountability and timely follow-up.",
        ],
        marking_schema=[
            {"point": "State importance of setting specific calendar dates for control and follow-up", "marks": 1},
            {"point": "Explain establishment of organizational accountability and timely milestone verification", "marks": 1},
        ],
        misconception_tags=["open_ended_implementation_fallacy", "deadline_futility_bias"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_37(seed: int) -> Dict[str, Any]:
    """37_strategy_evaluation_step7_pros_cons_assessment"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"In Step 7 of strategy evaluation, {scen['name']} systematically compiles a table of ADVANTAGES AND DISADVANTAGES "
        f"of its current strategy. How does this analytical exercise benefit the executive board?"
    )
    options = [
        "It provides a balanced, objective view of trade-offs, financial costs, and unintended operational consequences of the strategy",
        "It proves that the strategy has zero flaws and will succeed without any managerial oversight",
        "It enables the board to conceal all commercial debts from prospective investors",
        "It replaces the need for maintaining statutory financial and accounting statements",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-37-{seed % 1000:03d}",
        "caption": "Strategy Evaluation: Step 7 - Tabulating Strategic Advantages & Disadvantages",
    }

    return make_6pillar_question(
        subskill_id="37_strategy_evaluation_step7_pros_cons_assessment",
        title="Strategy Evaluation: Step 7 - Assessing Advantages & Disadvantages",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Drawing up a table of advantages and disadvantages allows the business to weigh whether the commercial gains of a strategy "
            "outweigh its operational costs, risks, and unintended side effects, guiding informed strategy refinement."
        ),
        hints=[
            "Why do strategists formally list pros and cons during strategy evaluation?",
            "It clarifies trade-offs, unexpected costs, and net commercial benefit.",
            "Listing advantages and disadvantages evaluates net trade-offs and operational risks.",
        ],
        marking_schema=[
            {"point": "State purpose of tabulating advantages and disadvantages of strategy", "marks": 1},
            {"point": "Evaluate commercial trade-offs and unintended operational costs", "marks": 1},
        ],
        misconception_tags=["one_sided_strategic_optimism", "tradeoff_blindness"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_38(seed: int) -> Dict[str, Any]:
    """38_strategy_evaluation_step8_desired_outcome_alignment"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"In Step 8 of strategy evaluation, the board of {scen['name']} must DECIDE ON THE DESIRED OUTCOME. "
        f"What does this critical step require management to clarify?"
    )
    options = [
        "Explicitly defining target benchmarks, expected market share gains, and long-term financial returns aligned with the vision",
        "Deciding which competing enterprise to purchase without verifying funds",
        "Selecting which line manager to reprimand regardless of operational results",
        "Setting arbitrary pricing policies that contradict market demand",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-38-{seed % 1000:03d}",
        "caption": "Strategy Evaluation: Step 8 - Defining Desired Outcomes & Vision Alignment",
    }

    return make_6pillar_question(
        subskill_id="38_strategy_evaluation_step8_desired_outcome_alignment",
        title="Strategy Evaluation: Step 8 - Deciding on the Desired Outcome",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Deciding on the desired outcome requires management to clearly define what successful strategic resolution looks like "
            "(e.g., target profit margin, market share percentage, customer satisfaction score) aligned with the enterprise vision."
        ),
        hints=[
            "What does the business ultimate aim to accomplish through its strategic plan?",
            "Define explicit target metrics aligned with corporate vision.",
            "Setting clear desired outcomes ensures alignment between strategy and enterprise vision.",
        ],
        marking_schema=[
            {"point": "Identify step 8 as deciding on the desired outcome", "marks": 1},
            {"point": "Align clear target metrics with organizational vision and mission", "marks": 1},
        ],
        misconception_tags=["vague_goal_setting_trap", "disconnect_from_vision"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_39(seed: int) -> Dict[str, Any]:
    """39_strategy_evaluation_step9_environmental_impact_audit"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"In Step 9 of strategy evaluation, {scen['name']} considers the IMPACT OF STRATEGY IMPLEMENTATION "
        f"on its internal and external environments. Which factor must be audited under this step?"
    )
    options = [
        "How the new strategy affects employee workload and morale internally, and how competitors and community stakeholders react externally",
        "Whether employees use company ballpoint pens for personal handwriting at home",
        "The personal clothing preferences of rival business executives",
        "The chronological age of municipal traffic officers near the factory gate",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-39-{seed % 1000:03d}",
        "caption": "Strategy Evaluation: Step 9 - Auditing Internal & External Environmental Impacts",
    }

    return make_6pillar_question(
        subskill_id="39_strategy_evaluation_step9_environmental_impact_audit",
        title="Strategy Evaluation: Step 9 - Auditing Internal & External Impacts",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Step 9 evaluates the broader impact of strategic actions: internally on organizational culture, workload, and staff morale, "
            "and externally on customer perceptions, competitor counter-moves, and regulatory relations."
        ),
        hints=[
            "Every strategy creates ripples inside the firm and across the market.",
            "Look for internal impact on employees and external impact on market stakeholders.",
            "Auditing internal workforce impacts and external stakeholder responses completes step 9.",
        ],
        marking_schema=[
            {"point": "Identify step 9 as assessing internal and external environmental impacts", "marks": 1},
            {"point": "Evaluate effects on staff morale internally and market reactions externally", "marks": 1},
        ],
        misconception_tags=["isolationist_strategy_fallacy", "ignoring_feedback_loops"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_40(seed: int) -> Dict[str, Any]:
    """40_strategic_alignment_swot_to_strategy_formulation"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"A SWOT analysis reveals that {scen['name']} possesses strong cash reserves (Strength) while an international "
        f"trade treaty opens duty-free export channels across Africa (Opportunity). Which strategic alignment best exploits these findings?"
    )
    options = [
        "Pursue market development by utilizing liquid cash reserves to establish foreign distribution hubs in new African markets",
        "Declare immediate company liquidation and sell off all physical assets",
        "Retrench senior engineering staff to reduce corporate operational headcounts",
        "Divest all international logistics assets and cease exporting completely",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="intensive")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-40-{seed % 1000:03d}",
        "caption": "Strategic Alignment: Mapping Strengths to Market Opportunities",
    }

    return make_6pillar_question(
        subskill_id="40_strategic_alignment_swot_to_strategy_formulation",
        title="Strategic Alignment: Aligning Internal Strengths with External Opportunities",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Effective strategic management links internal strengths (capital reserves) directly to external opportunities (export treaty) "
            "via offensive growth strategies, such as market development into new geographical territories."
        ),
        hints=[
            "Pair a Strength (high cash) with an Opportunity (export treaty).",
            "What strategy takes existing products into new geographical areas?",
            "Using cash reserves for market development into new export territories aligns strength with opportunity.",
        ],
        marking_schema=[
            {"point": "Match internal strength (cash reserves) with external opportunity (export market)", "marks": 1},
            {"point": "Formulate offensive market development strategy to capture new territory", "marks": 1},
        ],
        misconception_tags=["defensive_strategy_for_growth_position", "misalignment_of_swot_to_strategy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_41(seed: int) -> Dict[str, Any]:
    """41_strategic_alignment_porter_to_competitive_strategy"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Porter's Five Forces analysis reveals that {scen['supplier_issue']}. Which strategic action "
        f"best neutralizes this dangerous supplier power for {scen['name']}?"
    )
    options = [
        "Execute backward vertical integration by acquiring or developing their own input processing facilities",
        "Increase purchase prices paid to suppliers voluntarily to foster informal friendships",
        "Sign exclusive perpetual supply contracts granting suppliers unilateral price-setting power",
        "Reduce retail product selling prices by 50% while paying higher raw material prices",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_porters_five_forces_model_svg(seed, highlight_force="suppliers")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-41-{seed % 1000:03d}",
        "caption": "Strategic Alignment: Countering Supplier Power via Backward Integration",
    }

    return make_6pillar_question(
        subskill_id="41_strategic_alignment_porter_to_competitive_strategy",
        title="Strategic Alignment: Neutralizing Supplier Bargaining Power",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "When suppliers have excessive bargaining power, a business counters by backward vertical integration "
            "(acquiring or merging with suppliers), cultivating alternative input sources, or designing in-house substitute inputs."
        ),
        hints=[
            "How does a manufacturer break free from a supplier monopoly or price gouging?",
            "What integration strategy acquires suppliers up the supply chain?",
            "Backward vertical integration eliminates dependency on powerful suppliers.",
        ],
        marking_schema=[
            {"point": "Identify excessive supplier power as competitive threat", "marks": 1},
            {"point": "Recommend backward vertical integration to secure control over input supply", "marks": 1},
        ],
        misconception_tags=["supplier_capitulation_fallacy", "passive_cost_absorption"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_42(seed: int) -> Dict[str, Any]:
    """42_strategic_alignment_pestle_to_operational_responses"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"A PESTLE audit identifies that national electricity load shedding and diesel price inflation threaten "
        f"continuous operations at {scen['name']}. What combined operational strategy addresses these macro headwinds?"
    )
    options = [
        "Install commercial rooftop solar photovoltaic systems with battery storage and optimize delivery vehicle routing",
        "Suspend all customer orders and dismantle delivery vehicles for scrap metal",
        "Instruct factory workers to manually turn generator turbines by hand during power outages",
        "Relocate the entire enterprise to an unpopulated desert island with zero power infrastructure",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_pestle_macro_hexagonal_matrix_svg(seed, highlight_factor="technological")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-42-{seed % 1000:03d}",
        "caption": "Strategic Alignment: Operational Solutions for Energy Headwinds",
    }

    return make_6pillar_question(
        subskill_id="42_strategic_alignment_pestle_to_operational_responses",
        title="Strategic Alignment: Countering Macro-Energy & Infrastructure Challenges",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses counter macro energy and economic inflation by investing in renewable solar PV systems, battery storage, "
            "and fuel-efficient logistics planning, ensuring uninterrupted operations while trimming recurring costs."
        ),
        hints=[
            "How do South African businesses overcome electrical load shedding and fuel hikes?",
            "Think of green energy investments and logistical optimization.",
            "Solar PV microgrids and optimized transport routing overcome energy macro challenges.",
        ],
        marking_schema=[
            {"point": "Identify energy and fuel cost macro challenges from PESTLE audit", "marks": 1},
            {"point": "Formulate green solar tech and logistics optimization operational strategy", "marks": 1},
        ],
        misconception_tags=["power_outage_fatalism", "fossil_fuel_lockin"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_43(seed: int) -> Dict[str, Any]:
    """43_comparative_analysis_market_dev_vs_product_dev"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Which statement correctly differentiates MARKET DEVELOPMENT from PRODUCT DEVELOPMENT in Grade 12 Business Studies?"
    )
    options = [
        "Market development sells existing products into new geographical areas; product development introduces new products into existing markets",
        "Market development designs brand-new products; product development closes down retail stores in old territories",
        "Market development merges with direct competitors; product development sells off unproductive machinery",
        "Market development terminates employee contracts; product development borrows commercial bank loans",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="intensive")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-43-{seed % 1000:03d}",
        "caption": "Comparative Analysis: Market Development vs Product Development",
    }

    return make_6pillar_question(
        subskill_id="43_comparative_analysis_market_dev_vs_product_dev",
        title="Comparative Analysis: Market Development vs Product Development",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Market development focuses on PLACE: selling existing products into new geographical markets or customer segments. "
            "Product development focuses on PRODUCT: innovating and introducing new products into existing markets."
        ),
        hints=[
            "Remember the core distinction: Market dev = new place, same product. Product dev = new product, same place.",
            "One expands geographically; the other expands the product line for current customers.",
            "Market dev sells existing products in new areas; product dev sells new products in current markets.",
        ],
        marking_schema=[
            {"point": "Distinguish market development as selling existing products into new areas", "marks": 1},
            {"point": "Distinguish product development as introducing new products into existing markets", "marks": 1},
        ],
        misconception_tags=["product_market_dev_inversion", "place_vs_product_blur"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_44(seed: int) -> Dict[str, Any]:
    """44_comparative_analysis_forward_vs_backward_integration"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"How does FORWARD VERTICAL INTEGRATION differ from BACKWARD VERTICAL INTEGRATION in supply chain strategy?"
    )
    options = [
        "Forward integration takes over distributors down the supply chain; backward integration takes over suppliers up the supply chain",
        "Forward integration merges with direct industry rivals; backward integration sells all assets during insolvency",
        "Forward integration acquires raw material farms; backward integration establishes retail consumer shops",
        "Forward integration cuts product quality; backward integration doubles retail advertising expenditure",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="integration")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-44-{seed % 1000:03d}",
        "caption": "Comparative Analysis: Forward vs Backward Vertical Integration",
    }

    return make_6pillar_question(
        subskill_id="44_comparative_analysis_forward_vs_backward_integration",
        title="Comparative Analysis: Forward vs Backward Vertical Integration",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Forward vertical integration moves downstream toward the end consumer (taking over distributors, wholesalers, retailers). "
            "Backward vertical integration moves upstream toward raw materials (taking over input suppliers, farms, mines)."
        ),
        hints=[
            "Trace the supply chain: Raw materials (Upstream) → Manufacturing → Distribution (Downstream) → Customer.",
            "Contrast downstream retail/distribution control with upstream raw-material supply control.",
            "Eliminate options that confuse vertical direction or mislabel competitor mergers and divestitures.",
        ],
        marking_schema=[
            {"point": "Define forward integration as downstream takeover of distributors/retailers", "marks": 1},
            {"point": "Define backward integration as upstream takeover of raw material suppliers", "marks": 1},
        ],
        misconception_tags=["upstream_downstream_reversal", "vertical_horizontal_blur"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_45(seed: int) -> Dict[str, Any]:
    """45_comparative_analysis_concentric_vs_horizontal_diversification"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"In assessing diversification options, what is the precise distinction between CONCENTRIC DIVERSIFICATION "
        f"and HORIZONTAL DIVERSIFICATION?"
    )
    options = [
        "Concentric adds related products appealing to new customers; horizontal adds unrelated products appealing to existing customers",
        "Concentric merges with direct competitors; horizontal liquidates unprofitable manufacturing plants",
        "Concentric sells identical goods in foreign countries; horizontal fires older employees to cut wage bills",
        "Concentric requires total company bankruptcy; horizontal acquires raw material input suppliers",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="diversification")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-45-{seed % 1000:03d}",
        "caption": "Comparative Analysis: Concentric vs Horizontal Diversification",
    }

    return make_6pillar_question(
        subskill_id="45_comparative_analysis_concentric_vs_horizontal_diversification",
        title="Comparative Analysis: Concentric vs Horizontal Diversification",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Concentric diversification involves adding NEW RELATED products that appeal to NEW customers. "
            "Horizontal diversification involves adding NEW UNRELATED products that appeal to CURRENT/EXISTING customers."
        ),
        hints=[
            "Remember the two tests: Is the product related or unrelated? Are the customers new or existing?",
            "Concentric: Related product + New customers. Horizontal diversification: Unrelated product + Existing customers.",
            "Concentric adds related products for new markets; horizontal adds unrelated products for current clients.",
        ],
        marking_schema=[
            {"point": "Define concentric diversification as related products targeting new customer groups", "marks": 1},
            {"point": "Define horizontal diversification as unrelated products targeting existing customer base", "marks": 1},
        ],
        misconception_tags=["concentric_horizontal_conflation", "target_audience_reversal"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_46(seed: int) -> Dict[str, Any]:
    """46_comparative_analysis_divestiture_vs_liquidation"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"What is the fundamental difference between DIVESTITURE and LIQUIDATION as defensive business strategies?"
    )
    options = [
        "Divestiture sells SOME unprofitable assets or divisions while the business continues operating; liquidation sells ALL assets and permanently closes the business",
        "Divestiture requires firing all employees; liquidation acquires direct industry competitors",
        "Divestiture opens new branches in foreign countries; liquidation introduces brand-new products",
        "Divestiture doubles executive salaries; liquidation takes out commercial loans from private lenders",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="defensive")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-46-{seed % 1000:03d}",
        "caption": "Comparative Analysis: Divestiture vs Total Liquidation",
    }

    return make_6pillar_question(
        subskill_id="46_comparative_analysis_divestiture_vs_liquidation",
        title="Comparative Analysis: Divestiture vs Liquidation Defensive Strategies",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "The vital difference is continuation of business: with divestiture, the business sells SOME non-core or loss-making assets "
            "to raise cash and continues operating. With liquidation, ALL assets are sold, the business terminates operations, and it closes permanently."
        ),
        hints=[
            "Does the company survive or close completely?",
            "Divestiture sells SOME assets and survives. Liquidation sells ALL assets and dies.",
            "Divestiture sells selective assets to continue operating; liquidation sells all assets upon total closure.",
        ],
        marking_schema=[
            {"point": "State divestiture sells some assets/units while business continues trading", "marks": 1},
            {"point": "State liquidation sells all assets resulting in total business closure", "marks": 1},
        ],
        misconception_tags=["divestiture_means_bankruptcy_myth", "liquidation_partial_sale_error"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_47(seed: int) -> Dict[str, Any]:
    """47_action_plan_development_resource_allocation"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Following strategy formulation at {scen['name']}, how does developing an ACTION PLAN operationalize "
        f"the strategy for effective implementation?"
    )
    options = [
        "By detailing specific tasks to be completed, assigning responsible personnel, setting deadlines, and allocating necessary resources",
        "By printing glossy advertising brochures with zero operational task breakdowns",
        "By postponing all strategic implementation until the following financial fiscal decade",
        "By locking strategic documents in an executive safe hidden from all operational department managers",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-47-{seed % 1000:03d}",
        "caption": "Action Plan Development: Tasks, Deadlines & Resource Allocation",
    }

    return make_6pillar_question(
        subskill_id="47_action_plan_development_resource_allocation",
        title="Action Plan Development: Operationalizing Strategic Implementation",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "An action plan bridges strategic formulation and implementation. It converts high-level strategy into concrete "
            "operational tasks, assigns accountability to specific leaders, sets strict milestone deadlines, and allocates financial/physical resources."
        ),
        hints=[
            "How do strategic plans turn into real-world daily execution?",
            "Look for operational details: tasks, responsibilities, deadlines, and allocated resources.",
            "Action plans specify tasks, assign owners, set deadlines, and allocate resources.",
        ],
        marking_schema=[
            {"point": "Define action plan as operational tool for strategic implementation", "marks": 1},
            {"point": "Enumerate components: specific tasks, responsible persons, deadlines, resource allocation", "marks": 1},
        ],
        misconception_tags=["strategy_implements_itself_myth", "action_plan_redundancy_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_48(seed: int) -> Dict[str, Any]:
    """48_environmental_scanning_tools_selection"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"Which analytical tool is specifically designed to assess competitive forces, supplier power, "
        f"and industry market attractiveness for {scen['name']}?"
    )
    options = [
        "Porter's Five Forces Model (designed to analyze the market environment and competitive positioning)",
        "PESTLE Analysis (designed exclusively to audit internal company bookkeeping procedures)",
        "SWOT Analysis (designed exclusively to replace statutory tax returns)",
        "The Employment Equity Act (designed to set product retail pricing)",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_porters_five_forces_model_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-48-{seed % 1000:03d}",
        "caption": "Selecting Environmental Scanning Tools: Porter's Five Forces",
    }

    return make_6pillar_question(
        subskill_id="48_environmental_scanning_tools_selection",
        title="Environmental Scanning: Tool Selection & Analytical Focus",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Porter's Five Forces Model analyzes the market environment (suppliers, buyers, competitors, entrants, substitutes). "
            "PESTLE analyzes the macro environment. SWOT analyzes internal micro strengths/weaknesses and external opportunities/threats."
        ),
        hints=[
            "Which model specifically examines 5 market competitive forces?",
            "Michael Porter's model measures competitive intensity and market attractiveness.",
            "Porter's Five Forces Model analyzes the market environment and competitive intensity.",
        ],
        marking_schema=[
            {"point": "Identify Porter's Five Forces Model for market competitive analysis", "marks": 1},
            {"point": "Distinguish from PESTLE (macro environment) and SWOT (micro/macro synthesis)", "marks": 1},
        ],
        misconception_tags=["scanning_tool_misattribution", "confusing_macro_with_market_tool"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_49(seed: int) -> Dict[str, Any]:
    """49_strategic_response_to_industry_downturn"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"During a severe national economic recession, consumer demand in {scen['industry']} collapses by 35%. "
        f"Which prudent sequential defensive response protects the long-term survival of {scen['name']}?"
    )
    options = [
        "First divest non-core assets to raise cash; if pressures persist, retrench operational headcount; use liquidation only as an unavoidable last resort",
        "Immediately liquidate the business on the first day sales decline",
        "Borrow extreme commercial debt to buy luxury executive corporate jets",
        "Double production output and store millions of unsold expiring items in open fields",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed, highlight_family="defensive")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-49-{seed % 1000:03d}",
        "caption": "Defensive Strategy Hierarchy: Prudent Response to Industry Downturn",
    }

    return make_6pillar_question(
        subskill_id="49_strategic_response_to_industry_downturn",
        title="Strategic Response: Managing Industry Downturn via Defensive Strategy Hierarchy",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "In managing severe downturns, businesses follow a graduated defensive hierarchy: first divest non-core unprofitable assets; "
            "if shortfalls continue, restructure through retrenchment; liquidation is the tragic last resort when bankruptcy is inevitable."
        ),
        hints=[
            "What is the logical order of defensive strategies from least extreme to most extreme?",
            "Start with divestiture of non-core assets, then retrenchment, with liquidation as absolute last resort.",
            "Prudent response: Divestiture first, then retrenchment, with liquidation as last resort.",
        ],
        marking_schema=[
            {"point": "Outline graduated defensive response hierarchy to industry downturn", "marks": 1},
            {"point": "Position divestiture first, retrenchment second, and liquidation as ultimate last resort", "marks": 1},
        ],
        misconception_tags=["premature_liquidation_fallacy", "reckless_expansion_in_downturn"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_50(seed: int) -> Dict[str, Any]:
    """50_master_macro_environment_strategic_management_synthesis"""
    rng = random.Random(seed)
    scen = rng.choice(STRATEGIC_SCENARIOS)
    
    question_text = (
        f"An executive strategy referee audits the complete strategic architecture of {scen['name']} in {scen['location']}. "
        f"Which comprehensive governance framework demonstrates full mastery of macro environment business strategies in Grade 12 Business Studies?"
    )
    options = [
        "Deploying SWOT, Porter's Five Forces, and PESTLE for scanning, formulating balanced integration/intensive/diversification/defensive strategies, and executing rigorous 9-step evaluation with corrective action",
        "Relying solely on informal managerial hunches without environmental scanning, strategy formulation, or evaluation controls",
        "Focusing exclusively on short-term price cutting while ignoring supplier power, competitor rivalry, and macro legislation",
        "Operating without an action plan or performance benchmarks while declaring automatic corporate success",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_strategic_management_grand_matrix_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-STRAT-50-{seed % 1000:03d}",
        "caption": "Master Strategic Architecture: Scanning, Formulation & 9-Step Evaluation",
    }

    return make_6pillar_question(
        subskill_id="50_master_macro_environment_strategic_management_synthesis",
        title="Master Synthesis: Integrating Environmental Scanning, Strategy Formulation & Evaluation",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Strategic mastery harmonizes all components: industrial scanning (SWOT, Porter's Five Forces, PESTLE), selecting "
            "suitable strategies (integration, intensive, diversification, defensive), implementing through action plans, and rigorously executing the 9-step evaluation cycle."
        ),
        hints=[
            "Synthesize the entire strategic management process from environmental scanning to strategy evaluation.",
            "Look for the comprehensive framework incorporating all analytical tools, strategy types, and evaluation steps.",
            "Mastery integrates scanning (SWOT/Porter/PESTLE), formulation (4 strategy types), and evaluation (9 steps).",
        ],
        marking_schema=[
            {"point": "Synthesize environmental scanning tools (SWOT, Porter's 5 Forces, PESTLE)", "marks": 1},
            {"point": "Integrate 4 strategy families and 9-step evaluation cycle with corrective action", "marks": 1},
        ],
        misconception_tags=["fragmented_strategy_fallacy", "unmonitored_strategic_execution"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Creating",
    )


# ---------------------------------------------------------------------------
# Registry Map for 26-50
# ---------------------------------------------------------------------------

BUILDERS_26_50 = {
    "26_diversification_conglomerate_unrelated_strategy": generate_archetype_26,
    "27_diversification_strategies_commercial_advantages": generate_archetype_27,
    "28_defensive_divestiture_asset_disposal": generate_archetype_28,
    "29_defensive_retrenchment_operational_restructuring": generate_archetype_29,
    "30_defensive_liquidation_insolvency_closure": generate_archetype_30,
    "31_strategy_evaluation_step1_underlying_bases": generate_archetype_31,
    "32_strategy_evaluation_step2_forward_backward_review": generate_archetype_32,
    "33_strategy_evaluation_step3_performance_measurement": generate_archetype_33,
    "34_strategy_evaluation_step4_deviation_analysis": generate_archetype_34,
    "35_strategy_evaluation_step5_corrective_action": generate_archetype_35,
    "36_strategy_evaluation_step6_control_dates_followup": generate_archetype_36,
    "37_strategy_evaluation_step7_pros_cons_assessment": generate_archetype_37,
    "38_strategy_evaluation_step8_desired_outcome_alignment": generate_archetype_38,
    "39_strategy_evaluation_step9_environmental_impact_audit": generate_archetype_39,
    "40_strategic_alignment_swot_to_strategy_formulation": generate_archetype_40,
    "41_strategic_alignment_porter_to_competitive_strategy": generate_archetype_41,
    "42_strategic_alignment_pestle_to_operational_responses": generate_archetype_42,
    "43_comparative_analysis_market_dev_vs_product_dev": generate_archetype_43,
    "44_comparative_analysis_forward_vs_backward_integration": generate_archetype_44,
    "45_comparative_analysis_concentric_vs_horizontal_diversification": generate_archetype_45,
    "46_comparative_analysis_divestiture_vs_liquidation": generate_archetype_46,
    "47_action_plan_development_resource_allocation": generate_archetype_47,
    "48_environmental_scanning_tools_selection": generate_archetype_48,
    "49_strategic_response_to_industry_downturn": generate_archetype_49,
    "50_master_macro_environment_strategic_management_synthesis": generate_archetype_50,
}

SUBSKILLS_26_50 = list(BUILDERS_26_50.keys())

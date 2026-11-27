"""Grade 11 Business Studies - Term 3 - Topic 19: Assessment of enterpreneural qualities in business.
Archetypes 26 to 50: Governance, Workforce Stability, Improvement Strategies, and Strategic Renewal.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_business_studies.term_3.entrepreneurial_assessment_common import (
    ENTREPRENEUR_SCENARIOS,
    build_business_lifecycle_sustainability_flow_svg,
    build_business_sustainability_pillars_svg,
    build_entrepreneurial_assessment_spider_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 26–50
# ---------------------------------------------------------------------------

def build_26_ethics_internal_controls_and_good_governance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=3)

    correct = "Adhering to moral business norms, enforcing strict internal financial controls, and aligning governance with King IV ethical leadership standards"
    distractors = [
        "Paying off-the-record cash bribes to municipal inspectors to bypass mandatory workplace safety audits",
        "Concealing defective product return data from executive board members to boost quarterly bonus payouts",
        "Encouraging sales personnel to mislead consumers regarding product ingredients and false health claims",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="26_ethics_internal_controls_and_good_governance",
        title="Ethics, Internal Controls, and Good Governance",
        question_text=(
            f"Refer to the sustainability pillars diagram. Pillar 3 emphasizes 'Good Governance & Ethics'. "
            f"Why is institutionalizing ethical business practices and internal controls essential for the sustainability of {scenario['name']}?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "An unethical or corrupt enterprise is not sustainable. Ethical governance (aligned with King IV principles) protects brand reputation, "
            "prevents fraud and asset misappropriation through robust internal controls, and secures the enduring trust of customers, banks, and investors."
        ),
        hints=[
            "Unethical firms face reputational destruction, legal penalties, and investor flight.",
            "King IV guidelines advocate ethical leadership and robust internal controls.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define ethical governance and internal control mechanisms", "marks": 2},
            {"step": "Explain how moral conduct prevents fraud and preserves brand trust", "marks": 2},
        ],
        misconception_tags=["viewing_ethics_as_optional_luxury", "confusing_governance_with_bureaucratic_red_tape"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_27_stable_and_skilled_workforce_retention_advantage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=4)

    correct = "A stable, skilled, and motivated workforce lowers costly recruitment turnover, preserves institutional knowledge, and delivers consistent quality"
    distractors = [
        "A stable workforce prevents the company from ever hiring any new employees or expanding into new cities",
        "A skilled workforce automatically eliminates the need for any workplace safety equipment or protective clothing",
        "Retaining experienced staff forces the company into immediate bankruptcy due to uncontrollable wage inflation",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="27_stable_and_skilled_workforce_retention_advantage",
        title="Stable and Skilled Workforce as a Retention Advantage",
        question_text=(
            f"Refer to the sustainability pillars diagram. Pillar 4 highlights a 'Stable Workforce'. "
            f"How does maintaining low staff turnover and an experienced team create a powerful competitive edge for {scenario['name']}?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Constantly recruiting and retraining replacement staff is enormously expensive and causes productivity losses. "
            "A stable, well-treated workforce retains valuable technical expertise, maintains high morale, and delivers superior craftsmanship and service."
        ),
        hints=[
            "High staff turnover wastes time and money on constant retraining.",
            "Experienced, satisfied staff protect quality and institutional memory.",
            f"The retention advantage confirms: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Identify financial and operational costs of high employee turnover", "marks": 2},
            {"step": "Explain benefits of retained expertise, productivity, and quality", "marks": 2},
        ],
        misconception_tags=["treating_workers_as_disposable_commodities", "underestimating_onboarding_costs"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_28_offering_a_unique_value_proposition_and_product(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Differentiating the product through unique design, exceptional service, or superior quality that makes customers notice and talk about the brand"
    distractors = [
        "Selling generic, unbranded commodities at identical prices and identical quality to every rival on the street",
        "Concealing all product features so that customers cannot understand what the product actually does",
        "Promising impossible scientific miracles that lead directly to consumer fraud investigations",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="28_offering_a_unique_value_proposition_and_product",
        title="Offering a Unique Value Proposition and Product",
        question_text=(
            f"In producing {scenario['product']}, {scenario['name']} relies on a 'unique product or service'. "
            f"Why is a distinctive value proposition crucial for business success where competitors fail?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "A successful enterprise offers something special or different—whether exceptional craftsmanship, innovative ingredients, "
            "or memorable customer service. This uniqueness gives customers a reason to choose the brand over rivals and stimulates organic word-of-mouth marketing."
        ),
        hints=[
            "A unique value proposition distinguishes the firm from copycats.",
            "It gives customers a compelling reason to buy and spread word-of-mouth praise.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define unique value proposition and product differentiation", "marks": 2},
            {"step": "Explain how uniqueness drives brand visibility and organic word-of-mouth", "marks": 2},
        ],
        misconception_tags=["assuming_products_must_be_100_percent_novel_inventions", "ignoring_service_differentiation"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_29_assessing_existing_business_against_success_factors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed)

    correct = "Conducting a structured audit across the 5 pillars to pinpoint operational strengths and reveal vulnerable areas requiring strategic remediation"
    distractors = [
        "Comparing the enterprise only to ancient historical craft guilds from the fourteenth century",
        "Evaluating the business strictly by the personal luxury cars driven by corporate executives",
        "Assuming that if the business has a functioning website, all other success factors are automatically met",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="29_assessing_existing_business_against_success_factors",
        title="Assessing an Existing Business Against Success Factors",
        question_text=(
            f"Refer to the sustainability pillars diagram. When assessing {scenario['name']} against Key Success Factors, "
            f"what is the strategic methodology and purpose of this evaluation?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Assessing an established business against Key Success Factors (strategic focus, profitability, customer loyalty, "
            "governance, and resource stewardship) provides an objective diagnosis. It highlights operational strengths and exposes vulnerabilities before they trigger insolvency."
        ),
        hints=[
            "Assessment audits strengths and reveals areas of operational vulnerability.",
            "It guides management in formulating evidence-based improvement strategies.",
            f"The strategic purpose confirms: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Explain diagnostic purpose of business assessment", "marks": 2},
            {"step": "Identify systematic audit across core success factors", "marks": 2},
        ],
        misconception_tags=["relying_only_on_vanity_metrics", "ignoring_hidden_structural_weaknesses"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Evaluating",
    )


def build_30_identifying_organizational_weaknesses_and_areas_for_improvement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = f"Weakness: {scenario['weakness']} | Remediation: Implement rigorous inventory tracking and proactive debtor collection cycles"
    distractors = [
        "Weakness: Paying excessive wages to executive directors | Remediation: Triple executive salaries immediately",
        "Weakness: High customer demand exceeding factory capacity | Remediation: Permanently close the factory gates",
        "Weakness: Receiving too many awards from the SABS | Remediation: Discard all quality testing procedures",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="30_identifying_organizational_weaknesses_and_areas_for_improvement",
        title="Identifying Organizational Weaknesses and Areas for Improvement",
        question_text=(
            f"A business consultant audits {scenario['name']} in {scenario['location']} and identifies the following challenge:\n"
            f"'{scenario['name']} possesses a {scenario['strength']}, but currently suffers from {scenario['weakness']}.'\n"
            f"Which evaluation accurately identifies this organizational vulnerability and recommends a viable operational remedy?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            f"The business's explicit vulnerability is {scenario['weakness']}. An effective remedial strategy requires implementing "
            "formal credit control policies, shortening debtor collection periods, optimizing inventory re-order points, and stabilizing working capital."
        ),
        hints=[
            f"Match the weakness explicitly stated in the scenario: {scenario['weakness']}.",
            "The remedy must address the operational cause directly.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify specific organizational weakness from scenario cues", "marks": 2},
            {"step": "Formulate targeted operational remedy", "marks": 2},
        ],
        misconception_tags=["ignoring_stated_weaknesses", "proposing_counterproductive_remedies"],
        diagram_spec=None,
        blooms_taxonomy="Applying",
    )


def build_31_evaluating_product_pricing_and_margin_health(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Regularly evaluating cost price changes, competitor pricing, and contribution margins to ensure selling prices remain profitable yet competitive"
    distractors = [
        "Setting prices once at startup and refusing to adjust them for fifteen years despite high inflation",
        "Tripling retail prices every month to see if customers notice the difference on their till receipts",
        "Selling all products below production cost permanently to eliminate accounting bookkeeping work",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="31_evaluating_product_pricing_and_margin_health",
        title="Evaluating Product Pricing and Margin Health",
        question_text=(
            f"In reviewing areas for improvement at {scenario['name']}, the financial manager analyzes product pricing. "
            f"Why must an enterprise regularly review and evaluate the pricing and margin health of every product line?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Raw material prices, electricity tariffs, and labor costs fluctuate. Regularly reviewing product prices and margins "
            "ensures that cost increases are appropriately incorporated into selling prices, preserving contribution margins without pricing products out of the market."
        ),
        hints=[
            "Costs rise over time; pricing must adapt to preserve profit margins.",
            "Pricing audits balance profitability against customer willingness to pay.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Explain need to adjust prices for inflationary input cost increases", "marks": 2},
            {"step": "Link margin evaluation to commercial competitiveness and solvency", "marks": 2},
        ],
        misconception_tags=["treating_pricing_as_a_one_time_exercise", "ignoring_cost_of_production_shifts"],
        diagram_spec=None,
        blooms_taxonomy="Analyzing",
    )


def build_32_evaluating_revenue_inflow_and_cash_flow_velocity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Enforcing strict credit terms, incentivizing prompt debtor settlements, and ensuring cash inflows arrive faster than supplier outflow obligations"
    distractors = [
        "Allowing corporate debtors to delay payments indefinitely for over two years without charging interest",
        "Refusing to accept electronic EFT or bank card payments and accepting only postal money orders",
        "Borrowing payday micro-loans at 50% monthly interest to cover everyday routine grocery expenses",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="32_evaluating_revenue_inflow_and_cash_flow_velocity",
        title="Evaluating Revenue Inflow and Cash Flow Velocity",
        question_text=(
            f"A key improvement strategy taught in Grade 11 Business Studies is 'making sure money comes in quickly'. "
            f"How can {scenario['name']} optimize its cash flow velocity to maintain operational liquidity?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Cash flow is the lifeblood of a business. To accelerate cash inflows, a business should offer early settlement discounts, "
            "conduct rigorous credit checks, issue invoices promptly, follow up overdue accounts, and ensure cash inflows match or lead cash outflow obligations."
        ),
        hints=[
            "Shorten the debtor collection period so cash enters the bank quickly.",
            "Offer early settlement discounts and enforce strict credit terms.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify cash flow velocity optimization methods (prompt billing, debtor control)", "marks": 2},
            {"step": "Explain protection of working capital liquidity against cash crunches", "marks": 2},
        ],
        misconception_tags=["confusing_paper_profits_with_cash_liquidity", "neglecting_debtor_collection_delays"],
        diagram_spec=None,
        blooms_taxonomy="Applying",
    )


def build_33_controlling_operating_expenses_and_overhead_minimization(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Scrutinizing factory overheads, eliminating wasteful utility usage, negotiating supplier bulk rates, and keeping fixed costs lean"
    distractors = [
        "Cutting statutory employee pensions and refusing to provide required factory fire extinguishers",
        "Canceling factory building insurance to save short-term cash right before the rainy flood season",
        "Ordering double the necessary office stationery every week to make the storeroom look full",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="33_controlling_operating_expenses_and_overhead_minimization",
        title="Controlling Operating Expenses and Overhead Minimization",
        question_text=(
            f"In addressing improvement areas at {scenario['name']}, management focuses on 'keeping expenses to a minimum'. "
            f"What is the legitimate, ethical way for a business to control operating costs without endangering safety?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Controlling expenses involves eliminating operational waste, negotiating favorable terms with suppliers, "
            "optimizing energy/utility consumption, and maintaining lean administrative structures—never compromising employee safety, statutory insurance, or product quality."
        ),
        hints=[
            "Expense minimization targets waste and unnecessary overheads.",
            "Never cut safety equipment, insurance, or legal worker rights.",
            f"The legitimate approach emphasizes: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Identify valid cost-cutting measures (waste reduction, energy efficiency)", "marks": 2},
            {"step": "Distinguish prudent expense control from dangerous safety compromises", "marks": 2},
        ],
        misconception_tags=["cutting_essential_safety_gear_to_save_cash", "confusing_frugality_with_unlawful_exploitation"],
        diagram_spec=None,
        blooms_taxonomy="Analyzing",
    )


def build_34_setting_achievable_milestones_and_strategic_timelines(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_lifecycle_sustainability_flow_svg(seed, highlight_stage="growth")

    correct = "Breaking ambitious long-term goals into measurable quarterly milestones with designated deadlines and accountable task owners"
    distractors = [
        "Setting unrealistic targets to triple company revenue within 48 hours without any additional machines or staff",
        "Refusing to set any operational targets because deadlines create unnecessary psychological pressure",
        "Delegating the creation of corporate strategic timelines to external social media algorithms",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="34_setting_achievable_milestones_and_strategic_timelines",
        title="Setting Achievable Milestones and Strategic Timelines",
        question_text=(
            f"Refer to the lifecycle trajectory diagram. During the growth phase of {scenario['name']}, "
            f"{scenario['founder']} focuses on setting goals with reasonable milestones and timelines. Why is this practice critical?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Setting realistic milestones breaks overarching strategic objectives into manageable operational increments. "
            "It gives teams clear priorities, allows progress tracking against timelines, enables early detection of bottlenecks, and keeps morale high through achieved targets."
        ),
        hints=[
            "Milestones break big goals into manageable steps.",
            "Timelines ensure accountability, progress tracking, and team motivation.",
            f"The strategic benefit states: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Define milestone setting and timeline structuring", "marks": 2},
            {"step": "Explain operational tracking, accountability, and team morale benefits", "marks": 2},
        ],
        misconception_tags=["setting_vague_unmeasurable_goals", "ignoring_progress_tracking_mechanisms"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_35_marketing_cost_versus_sales_benefit_evaluation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Measuring whether incremental revenue and gross margin generated by advertising campaigns exceed the promotional expenditure incurred"
    distractors = [
        "Spending 100% of annual company turnover on television commercials regardless of whether any products are sold",
        "Assuming marketing costs are zero if advertisements are printed on recycled packaging paper",
        "Judging promotional campaigns solely by how many celebrity likes they receive on personal social accounts",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="35_marketing_cost_versus_sales_benefit_evaluation",
        title="Marketing Cost versus Sales Benefit Evaluation",
        question_text=(
            f"When {scenario['name']} considers expanding marketing campaigns for {scenario['product']}, "
            f"management evaluates 'the benefit of increased sales against the cost of marketing'. What does this cost-benefit analysis entail?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Marketing cost-benefit analysis measures Return on Investment (ROI) from promotional spend. "
            "Management must verify that the additional gross profit resulting from increased sales volume comfortably exceeds the cost of advertising and campaigns."
        ),
        hints=[
            "Ensure the profit from new sales is higher than the marketing money spent.",
            "Measure Return on Investment (ROI) for every promotional campaign.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define marketing cost-benefit evaluation (ROI on advertising)", "marks": 2},
            {"step": "Explain comparison of incremental sales profit against campaign cost", "marks": 2},
        ],
        misconception_tags=["treating_marketing_spend_as_pure_unmeasured_overhead", "confusing_vanity_likes_with_real_sales"],
        diagram_spec=None,
        blooms_taxonomy="Analyzing",
    )


def build_36_technological_integration_to_support_operational_growth(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Implementing digital inventory systems, automated machinery, and customer relationship software that scale operations and eliminate bottlenecks"
    distractors = [
        "Buying expensive luxury gaming consoles for executive staff to play during working hours",
        "Replacing all production machinery with obsolete manual foot-pump tools to resist technological progress",
        "Installing hidden surveillance microphones inside employee washrooms to monitor union conversations",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="36_technological_integration_to_support_operational_growth",
        title="Technological Integration to Support Operational Growth",
        question_text=(
            f"To enhance capacity at {scenario['name']}, {scenario['founder']} identifies and implements modern technology. "
            f"How does appropriate technological integration directly empower business scalability?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Modern technology (such as ERP software, automated packaging machinery, and CRM platforms) streamlines workflows, "
            "reduces human clerical errors, accelerates production turnaround, and allows the business to process higher order volumes without exponential overhead growth."
        ),
        hints=[
            "Technology automates repetitive tasks and streamlines inventory/orders.",
            "It enables higher production volumes with fewer errors and lower unit costs.",
            f"The primary advantage confirms: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Identify operational technologies (ERP, automated lines, CRM)", "marks": 2},
            {"step": "Explain scalability, error reduction, and unit cost benefits", "marks": 2},
        ],
        misconception_tags=["adopting_technology_for_vanity_rather_than_utility", "assuming_tech_always_causes_mass_retrenchment"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_37_customer_segmentation_and_target_alignment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Identifying specific customer segments, understanding what value the business provides them, and tailoring marketing messages directly to their needs"
    distractors = [
        "Promoting identical products to the entire universe without considering age, income, or geographic location",
        "Refusing to sell products to anyone who does not reside in the founder's immediate family neighborhood",
        "Deleting customer delivery address databases every week to prevent customer records from accumulating",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="37_customer_segmentation_and_target_alignment",
        title="Customer Segmentation and Target Alignment",
        question_text=(
            f"In addressing growth areas, {scenario['name']} clarifies 'who its target customer is and what it does for them'. "
            f"What is the strategic objective of customer segmentation and target alignment?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Customer segmentation divides the market into distinct groups based on demographics, geography, or behaviors. "
            "Target alignment ensures the enterprise focuses its promotional resources, pricing, and product features directly on the specific group it can serve most profitably."
        ),
        hints=[
            "Segmentation identifies who the best customers are.",
            "Target alignment focuses resources on the customer group that values the product most.",
            f"The strategic objective focuses on: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Define customer segmentation and target market identification", "marks": 2},
            {"step": "Explain alignment of value proposition with target customer needs", "marks": 2},
        ],
        misconception_tags=["assuming_one_size_fits_all_marketing_works", "ignoring_customer_demographic_differences"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_38_competitor_analysis_and_differentiation_strategy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Researching competitors' pricing, strengths, and flaws to clearly position and communicate the business's unique advantages in sales campaigns"
    distractors = [
        "Breaking into competitor offices at night to vandalize their production equipment and steal tooling",
        "Spreading malicious false slander about rival company directors on anonymous online message boards",
        "Assuming that competitors will voluntarily close their factories if asked politely in a letter",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="38_competitor_analysis_and_differentiation_strategy",
        title="Competitor Analysis and Differentiation Strategy",
        question_text=(
            f"To reinforce market share for {scenario['product']}, {scenario['name']} conducts competitor analysis. "
            f"How should an ethical enterprise utilize competitive research to drive its differentiation strategy?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Legitimate competitor analysis studies rivals' product offerings, pricing structures, delivery speeds, and customer complaints. "
            "The business uses this intelligence to exploit competitors' weaknesses, sharpen its own differentiation, and communicate its unique value proposition."
        ),
        hints=[
            "Research competitor strengths and weaknesses legally and ethically.",
            "Use insights to highlight your own distinct advantages in marketing.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify legal methods of competitor intelligence gathering", "marks": 2},
            {"step": "Explain how competitor insights inform differentiation and sales positioning", "marks": 2},
        ],
        misconception_tags=["confusing_competitive_analysis_with_illegal_sabotage", "ignoring_competitor_strengths"],
        diagram_spec=None,
        blooms_taxonomy="Applying",
    )


def build_39_nurturing_and_retaining_vip_core_customers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Providing dedicated account management, loyalty benefits, and proactive customer care to the top 20% of clients who generate 80% of revenue"
    distractors = [
        "Ignoring high-volume regular clients and focusing 100% of marketing budgets exclusively on one-off impulse buyers",
        "Charging double fees to top clients because management knows they are too dependent to switch suppliers",
        "Refusing to communicate with established clients unless they agree to sign unconditional liability waivers",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="39_nurturing_and_retaining_vip_core_customers",
        title="Nurturing and Retaining VIP Core Customers",
        question_text=(
            f"A core guideline in assessing business success factors is 'looking after its best customers'. "
            f"How does {scenario['name']} strategically nurture and protect its high-value customer relationships?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Under the Pareto Principle (80/20 rule), a small percentage of core clients generates the majority of revenue and profit. "
            "Nurturing these VIP customers through priority service, loyalty perks, and executive check-ins secures cash flow and prevents defections to rivals."
        ),
        hints=[
            "Pareto principle: 80% of revenue often comes from 20% of customers.",
            "Provide personalized service and loyalty rewards to retain top clients.",
            f"The strategic action confirms: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Apply Pareto principle to customer base management", "marks": 2},
            {"step": "Formulate VIP customer retention strategies (priority service, loyalty rewards)", "marks": 2},
        ],
        misconception_tags=["neglecting_high_value_clients_to_chase_transient_leads", "treating_all_customers_as_identical_in_value"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_40_customer_feedback_collection_and_survey_analysis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Gathering direct consumer insights through surveys and reviews, analyzing complaints, and implementing operational changes to address grievances"
    distractors = [
        "Deleting all negative customer reviews from the internet and threatening unhappy clients with legal defamation suits",
        "Ignoring customer feedback under the belief that customers never understand what is good for them",
        "Holding customer survey questionnaires in sealed envelopes without ever opening or reading them",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="40_customer_feedback_collection_and_survey_analysis",
        title="Customer Feedback Collection and Survey Analysis",
        question_text=(
            f"To overcome weaknesses and improve service, {scenario['name']} implements structured customer surveys. "
            f"Why is proactive customer feedback collection and analysis essential to business improvement?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Customer surveys and feedback loops provide unvarnished truth about product performance, delivery speed, and customer service. "
            "Analyzing customer pain points enables the business to fix operational defects before customers defect to competitors."
        ),
        hints=[
            "Surveys reveal hidden service and product flaws.",
            "Acting on customer complaints prevents customer churn and elevates quality.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify feedback gathering methods (surveys, reviews, complaint logs)", "marks": 2},
            {"step": "Explain how customer data guides operational remediation and retention", "marks": 2},
        ],
        misconception_tags=["treating_complaints_as_hostile_attacks_rather_than_data", "conducting_surveys_without_taking_action"],
        diagram_spec=None,
        blooms_taxonomy="Analyzing",
    )


def build_41_regular_strategic_review_sessions_and_structure_audits(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_lifecycle_sustainability_flow_svg(seed, highlight_stage="maturity")

    correct = "Holding periodic executive review sessions (e.g. Lush's annual product audits) to re-evaluate organizational structure, discard failing lines, and renew vision"
    distractors = [
        "Holding endless daily meetings where zero operational decisions are made while factory machines stand idle",
        "Freezing all management meetings permanently to avoid discussing uncomfortable quarterly financial losses",
        "Firing the entire factory workforce once a month to create an atmosphere of constant organizational panic",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="41_regular_strategic_review_sessions_and_structure_audits",
        title="Regular Strategic Review Sessions and Structure Audits",
        question_text=(
            f"Refer to the lifecycle trajectory diagram. Like Lush's famous annual audit sessions, {scenario['name']} "
            f"schedules regular review sessions. What is the operational purpose of periodic strategic reviews?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Strategic review sessions step back from daily firefighting. Management audits organizational structure, "
            "evaluates product line profitability, systematically discontinues failing products that drain resources, and re-calibrates corporate strategy for future growth."
        ),
        hints=[
            "Periodic reviews evaluate structure, vision, and product profitability.",
            "Discontinuing failing products frees capital for innovative new lines.",
            f"The operational purpose is: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Define strategic review sessions and product portfolio audits", "marks": 2},
            {"step": "Explain how retiring weak products reallocates scarce capital to growth", "marks": 2},
        ],
        misconception_tags=["clinging_to_unprofitable_legacy_products", "confusing_strategic_reviews_with_routine_chitchat"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Evaluating",
    )


def build_42_thorough_planning_for_operational_efficiency(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Proactively mapping resource allocation, production schedules, and contingency measures to eliminate operational waste and optimize turnaround time"
    distractors = [
        "Operating entirely on random spontaneous impulses each morning without any written production rosters",
        "Writing a 500-page business plan once and storing it in a locked filing cabinet for twenty years without review",
        "Assuming that thorough planning makes it illegal to adjust operations when raw material prices change",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="42_thorough_planning_for_operational_efficiency",
        title="Thorough Planning for Operational Efficiency",
        question_text=(
            f"To remain sustainable, {scenario['name']} implements 'thorough planning'. "
            f"Why is systematic planning the bedrock strategy for ensuring operational efficiency?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Thorough planning organizes inputs in advance. Time is money: detailed production, financial, and marketing plans "
            "prevent chaotic downtime, optimize staff and machine utilization, minimize material scrap, and ensure seamless delivery to customers."
        ),
        hints=[
            "Time is money: planning organizes resources in advance.",
            "Detailed plans prevent chaos, bottlenecks, and wasted expenditure.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define thorough planning as proactive resource and schedule management", "marks": 2},
            {"step": "Explain operational efficiency, waste minimization, and timely execution", "marks": 2},
        ],
        misconception_tags=["treating_planning_as_wasted_time", "confusing_planning_with_bureaucratic_inertia"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_43_sound_financial_management_and_accounting_integrity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Maintaining accurate accounting ledgers, monitoring cash flows, managing working capital, and adhering to GAAP / IFRS standards"
    distractors = [
        "Mixing personal household grocery expenses with corporate manufacturing bank accounts",
        "Destroying invoices and till receipts to avoid submitting VAT returns to the South African Revenue Service",
        "Relying on memory rather than written ledgers to track millions of Rands in commercial bank loans",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="43_sound_financial_management_and_accounting_integrity",
        title="Sound Financial Management and Accounting Integrity",
        question_text=(
            f"In the South African National Curriculum Standards, 'sound financial management' is highlighted as a core survival strategy for businesses. "
            f"How does {scenario['name']} maintain financial integrity to safeguard its commercial viability?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Sound financial management involves accurate bookkeeping, separation of personal and business accounts, "
            "rigorous cash flow forecasting, tight credit management, and strict compliance with tax laws and accounting standards (GAAP/IFRS), ensuring enterprise solvency."
        ),
        hints=[
            "Keep personal and business finances strictly separated.",
            "Maintain accurate ledgers, cash flow budgets, and tax compliance.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify components of sound financial management (ledgers, cash forecasting)", "marks": 2},
            {"step": "Explain how financial discipline secures solvency and investor trust", "marks": 2},
        ],
        misconception_tags=["commingling_personal_and_business_funds", "ignoring_routine_bookkeeping_duties"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_44_effective_management_of_scarce_physical_and_capital_resources(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=5)

    correct = "Allocating capital, raw materials, and machinery prudently to avoid either over-investing in idle assets or under-resourcing operations"
    distractors = [
        "Purchasing five times more specialized machinery than factory floor space can physically accommodate",
        "Refusing to maintain industrial machinery until the engine catches fire on the factory floor",
        "Borrowing expensive short-term bank debt to purchase luxury non-productive executive sports cars",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="44_effective_management_of_scarce_physical_and_capital_resources",
        title="Effective Management of Scarce Physical and Capital Resources",
        question_text=(
            f"Refer to the sustainability pillars diagram. Pillar 5 focuses on 'Resource Stewardship'. "
            f"Why is the balanced management of scarce capital and physical equipment critical to {scenario['name']}'s survival?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Many businesses fail because they mismanage scarce resources: either over-investing capital in idle equipment "
            "that drains liquidity, or under-investing so that capacity bottlenecks choke customer deliveries. Balanced stewardship ensures maximum asset productivity."
        ),
        hints=[
            "Balance resource investment: avoid over-investing in idle assets or under-resourcing.",
            "Scarce capital must be allocated where it generates highest operational yield.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify risks of over-capitalization and under-resourcing", "marks": 2},
            {"step": "Explain optimum resource allocation for maximum asset productivity", "marks": 2},
        ],
        misconception_tags=["assuming_more_machinery_is_always_better", "neglecting_asset_idle_carrying_costs"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_45_strategic_human_capital_management_and_employee_morale(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=4)

    correct = "Investing in skills development, providing competitive remuneration, and fostering an inclusive workplace culture that maximizes employee retention"
    distractors = [
        "Threatening factory workers with immediate dismissal whenever they request protective safety gloves",
        "Replacing experienced full-time artisans with untrained casual laborers every thirty days",
        "Refusing to pay workers their agreed monthly wages whenever the company encounters rainy weather",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="45_strategic_human_capital_management_and_employee_morale",
        title="Strategic Human Capital Management and Employee Morale",
        question_text=(
            f"Refer to the sustainability pillars diagram. Under Pillar 4, {scenario['name']} focuses on "
            f"'effective management of employees'. What strategic human resource practices ensure high employee productivity and morale?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Human capital is an enterprise's greatest asset. Fair remuneration, continuous skills development, respectful communication, "
            "and ergonomic working conditions build employee commitment, elevate labor productivity, and eliminate costly turnover."
        ),
        hints=[
            "Motivated, well-trained workers produce superior quality goods.",
            "Fair pay, training, and positive culture build employee loyalty.",
            f"The strategic practice emphasizes: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Identify human capital investment strategies (training, fair pay, culture)", "marks": 2},
            {"step": "Link high employee morale to productivity and retention", "marks": 2},
        ],
        misconception_tags=["treating_labor_costs_as_purely_adversarial", "ignoring_training_benefits"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_46_customer_retention_engineering_and_relationship_building(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=2)

    correct = "Building long-term customer relationships through personalized communication, after-sales support, and loyalty incentives that prevent defection to rivals"
    distractors = [
        "Sending spam marketing text messages at two o'clock in the morning to all past store visitors",
        "Refusing to allow customers to cancel orders or exchange damaged merchandise under any circumstance",
        "Treating returning customers with indifference while offering massive price discounts only to strangers",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="46_customer_retention_engineering_and_relationship_building",
        title="Customer Retention Engineering and Relationship Building",
        question_text=(
            f"Refer to the sustainability pillars diagram. In maintaining a solid customer base, {scenario['name']} "
            f"applies 'customer retention strategies'. How does relationship building protect an enterprise from competitive disruption?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Customer retention strategies (CRM databases, loyalty rewards, prompt complaint resolution, and personalized service) "
            "transform casual buyers into committed advocates. Strong customer relationships create high switching costs, shielding the business against aggressive competitors."
        ),
        hints=[
            "Retaining customers creates predictable repeat sales.",
            "Loyalty rewards, after-sales support, and relationship management prevent customer defection.",
            f"The core mechanism confirms: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Define customer retention engineering (CRM, loyalty perks, support)", "marks": 2},
            {"step": "Explain how customer loyalty insulates the firm from competitor price wars", "marks": 2},
        ],
        misconception_tags=["assuming_satisfied_customers_never_leave_without_active_engagement", "ignoring_switching_costs"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_47_ethical_business_conduct_and_moral_corporate_culture(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=3)

    correct = "Doing what is right, fair, and transparent across all business dealings, even when not strictly mandated by statutory legislation"
    distractors = [
        "Obeying only the laws where government inspectors are actively standing in the room with cameras",
        "Exploiting legal loopholes to sell harmful counterfeit cosmetics to unsuspecting rural consumers",
        "Requiring suppliers to pay secret personal kickbacks into the founder's overseas offshore bank account",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="47_ethical_business_conduct_and_moral_corporate_culture",
        title="Ethical Business Conduct and Moral Corporate Culture",
        question_text=(
            f"Refer to the sustainability pillars diagram. In evaluating business strategies, CAPS notes that "
            f"'an ethical business behaves in a socially responsible way and does what is right even if not required by law'. "
            f"What does genuine ethical business conduct mean for {scenario['name']}?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Ethical business conduct goes beyond mere legal compliance. It embodies moral integrity, honest advertising, "
            "fair treatment of suppliers and workers, and transparent financial reporting, doing what is morally right even when no law explicitly forces it."
        ),
        hints=[
            "Ethics means doing what is right even when nobody is watching or forcing it by law.",
            "It builds enduring reputational capital and stakeholder trust.",
            f"The true meaning confirms: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Distinguish ethical conduct from minimum legal compliance", "marks": 2},
            {"step": "Explain role of moral integrity in customer trust and brand sustainability", "marks": 2},
        ],
        misconception_tags=["equating_ethics_strictly_with_legal_minimums", "viewing_fairness_as_a_commercial_weakness"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_48_corporate_social_responsibility_and_community_advocacy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=5)

    correct = "Consumers and communities actively reward businesses that invest in social development, community healthcare, and local economic empowerment"
    distractors = [
        "Community members boycott businesses that support local youth educational development programs",
        "Supporting community social projects automatically causes commercial banks to call in all business overdrafts",
        "Corporate social investment is classified as illegal money laundering under South African company legislation",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="48_corporate_social_responsibility_and_community_advocacy",
        title="Corporate Social Responsibility and Community Advocacy",
        question_text=(
            f"Refer to the sustainability pillars diagram. As part of its sustainability strategy, {scenario['name']} "
            f"supports local community programs in {scenario['location']}. How does Corporate Social Responsibility (CSR) strengthen business sustainability?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Modern consumers and local communities prefer to support socially conscious enterprises. Investing in local education, "
            "fair-trade sourcing, or community upliftment builds immense goodwill, earns a social license to operate, and attracts loyal consumers."
        ),
        hints=[
            "Consumers love supporting businesses that give back to their communities.",
            "CSR builds goodwill, customer loyalty, and community protection.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Explain consumer preference for socially responsible enterprises", "marks": 2},
            {"step": "Link community goodwill to commercial sustainability and brand loyalty", "marks": 2},
        ],
        misconception_tags=["viewing_csr_as_purely_wasteful_philanthropy", "ignoring_social_license_to_operate"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_49_benchmarking_business_viability_using_radar_metrics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_entrepreneurial_assessment_spider_svg(seed, scenario["radar_scores"])

    correct = "A holistic capability spider chart enables management to visualize multi-dimensional operational strengths and target lagging axes for executive remediation"
    distractors = [
        "A radar chart is a decorative computer graphic designed solely to entertain factory visitors in the cafeteria",
        "Benchmarking metrics prove that a business never needs to conduct financial accounting audits or file tax returns",
        "Radar charts are used exclusively to navigate military radar installations and have zero business application",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="49_benchmarking_business_viability_using_radar_metrics",
        title="Benchmarking Business Viability Using Radar Metrics",
        question_text=(
            f"Refer to the capability benchmarking diagram. In auditing {scenario['name']}, consultants map scores "
            f"across 6 entrepreneurial dimensions. What is the analytical value of benchmarking business capabilities using a radar chart?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "A multi-axis radar chart provides an instant visual diagnostic of overall enterprise capabilities. "
            "It reveals whether high innovation is being undermined by weak operational discipline or poor financial controls, allowing targeted strategic remediation."
        ),
        hints=[
            "Radar charts map multi-dimensional capabilities on a single visual plane.",
            "It identifies balanced strengths and pinpoints lagging axes that need remediation.",
            f"The analytical value confirms: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Explain visual diagnostic utility of multi-axis radar benchmarking", "marks": 2},
            {"step": "Demonstrate how radar metrics guide targeted operational upgrades", "marks": 2},
        ],
        misconception_tags=["treating_radar_audits_as_pure_decoration", "evaluating_only_one_dimension_of_business"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_50_master_entrepreneurial_assessment_and_strategic_renewal_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_lifecycle_sustainability_flow_svg(seed, highlight_stage="renewal")

    correct = "Combining entrepreneurial innovation with robust key success factors, regular structural audits, and proactive strategic renewal to avoid terminal decline"
    distractors = [
        "Relying solely on past reputation while allowing products, machinery, and governance to become obsolete",
        "Liquidating the enterprise at the maturity phase and transferring all corporate assets to offshore shell accounts",
        "Prohibiting employees from suggesting innovative improvements to preserve static historical routines",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="50_master_entrepreneurial_assessment_and_strategic_renewal_synthesis",
        title="Master Entrepreneurial Assessment and Strategic Renewal Synthesis",
        question_text=(
            f"Refer to the lifecycle trajectory diagram. At the mature decision fork, how does an enterprise like {scenario['name']} "
            f"achieve 'Strategic Renewal' and long-term sustainability rather than succumbing to complacency and terminal decline?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Long-term business viability requires synthesizing founder entrepreneurial drive (innovation, customer focus, calculated risk) "
            "with institutional excellence (sound financial controls, good governance, stable workforce). At maturity, proactive R&D, product portfolio renewal, "
            "and structural audits propel the business into a renewed growth trajectory rather than stagnation."
        ),
        hints=[
            "At the maturity fork: innovate and renew to avoid decline.",
            "Combine entrepreneurial passion with institutional governance and sustainability.",
            f"The master strategic synthesis emphasizes: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Synthesize entrepreneurial qualities with institutional Key Success Factors", "marks": 2},
            {"step": "Explain strategic renewal mechanics (portfolio audits, R&D) to prevent decline", "marks": 2},
        ],
        misconception_tags=["assuming_mature_businesses_are_immune_to_decline", "neglecting_ongoing_innovation"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Evaluating",
    )


# ---------------------------------------------------------------------------
# Registry Map for 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_ethics_internal_controls_and_good_governance": build_26_ethics_internal_controls_and_good_governance,
    "27_stable_and_skilled_workforce_retention_advantage": build_27_stable_and_skilled_workforce_retention_advantage,
    "28_offering_a_unique_value_proposition_and_product": build_28_offering_a_unique_value_proposition_and_product,
    "29_assessing_existing_business_against_success_factors": build_29_assessing_existing_business_against_success_factors,
    "30_identifying_organizational_weaknesses_and_areas_for_improvement": build_30_identifying_organizational_weaknesses_and_areas_for_improvement,
    "31_evaluating_product_pricing_and_margin_health": build_31_evaluating_product_pricing_and_margin_health,
    "32_evaluating_revenue_inflow_and_cash_flow_velocity": build_32_evaluating_revenue_inflow_and_cash_flow_velocity,
    "33_controlling_operating_expenses_and_overhead_minimization": build_33_controlling_operating_expenses_and_overhead_minimization,
    "34_setting_achievable_milestones_and_strategic_timelines": build_34_setting_achievable_milestones_and_strategic_timelines,
    "35_marketing_cost_versus_sales_benefit_evaluation": build_35_marketing_cost_versus_sales_benefit_evaluation,
    "36_technological_integration_to_support_operational_growth": build_36_technological_integration_to_support_operational_growth,
    "37_customer_segmentation_and_target_alignment": build_37_customer_segmentation_and_target_alignment,
    "38_competitor_analysis_and_differentiation_strategy": build_38_competitor_analysis_and_differentiation_strategy,
    "39_nurturing_and_retaining_vip_core_customers": build_39_nurturing_and_retaining_vip_core_customers,
    "40_customer_feedback_collection_and_survey_analysis": build_40_customer_feedback_collection_and_survey_analysis,
    "41_regular_strategic_review_sessions_and_structure_audits": build_41_regular_strategic_review_sessions_and_structure_audits,
    "42_thorough_planning_for_operational_efficiency": build_42_thorough_planning_for_operational_efficiency,
    "43_sound_financial_management_and_accounting_integrity": build_43_sound_financial_management_and_accounting_integrity,
    "44_effective_management_of_scarce_physical_and_capital_resources": build_44_effective_management_of_scarce_physical_and_capital_resources,
    "45_strategic_human_capital_management_and_employee_morale": build_45_strategic_human_capital_management_and_employee_morale,
    "46_customer_retention_engineering_and_relationship_building": build_46_customer_retention_engineering_and_relationship_building,
    "47_ethical_business_conduct_and_moral_corporate_culture": build_47_ethical_business_conduct_and_moral_corporate_culture,
    "48_corporate_social_responsibility_and_community_advocacy": build_48_corporate_social_responsibility_and_community_advocacy,
    "49_benchmarking_business_viability_using_radar_metrics": build_49_benchmarking_business_viability_using_radar_metrics,
    "50_master_entrepreneurial_assessment_and_strategic_renewal_synthesis": build_50_master_entrepreneurial_assessment_and_strategic_renewal_synthesis,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

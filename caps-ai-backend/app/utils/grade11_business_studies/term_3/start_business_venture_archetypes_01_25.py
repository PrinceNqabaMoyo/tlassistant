"""Grade 11 Business Studies - Term 3 - Topic 12: A business venture based on a business plan.
Archetypes 01–25: Factors before start-up (Culture, Environment, Customer Service, Growth, Cost-Saving)
and aspects when initiating a business (Strategy, Operations, Productivity, Size).

Strictly compliant with:
- 6-Pillar Generator Contract
- 25 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
- 100% Deterministic execution via random.Random(seed)
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_business_studies.term_3.start_business_venture_common import (
    SA_VENTURE_SCENARIOS,
    build_funding_sources_matrix_svg,
    build_startup_operational_readiness_radar_svg,
    build_working_capital_cash_flow_cycle_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 01–25
# ---------------------------------------------------------------------------

def build_01_startup_considerations_overview(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"{founder}, founder of {company}, is preparing to launch operations based on an approved action plan. "
        "Which group of factors must an entrepreneur evaluate before starting up a new commercial venture?"
    )
    correct = "Organisational culture, environmental changes, customer service excellence, business growth planning, and cost-saving strategies."
    distractors = [
        "Personal political affiliations, social media gossip, executive luxury car leases, and overseas holiday schedules.",
        "Daily cryptocurrency trading tips, personal lottery ticket purchases, and informal gambling stakes.",
        "Competitor company secrets obtained via unauthorized computer hacking and commercial espionage.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Startup Considerations: Core Overview",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "In standard South African practice, the five vital factors to consider before start-up are: "
            "(1) culture of the organisation, (2) environmental changes, (3) customer service, (4) business growth, and (5) cost-saving."
        ),
        subskill_id="01_startup_considerations_overview",
        hints=[
            "Recall the 5 core start-up factors outlined in the curriculum overview.",
            "Consider culture, the business environment, customers, growth scale, and expense reduction.",
            "Avoid options containing personal preferences, illegal actions, or speculative distractions.",
        ],
        misconception_tags=["confuses_startup_factors_with_personal_preferences", "omits_core_curriculum_dimensions"],
        svg_diagram=svg,
    )


def build_02_organisational_culture_definition_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"When establishing {company}, the management team emphasizes defining the 'organisational culture'. "
        "Which statement BEST describes what organisational culture represents and why it is vital before start-up?"
    )
    correct = "The unique personality of the enterprise, combining its vision, core values, work environment, and internal behavioral standards."
    distractors = [
        "The statutory tax calculation formula mandated by SARS to assess corporate capital gains taxes.",
        "The physical architecture blueprint submitted to municipal authorities for warehouse water drainage approvals.",
        "A collection of traditional folk songs sung exclusively during national public holidays by factory workers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Organisational Culture: Definition & Role",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Organisational culture is the personality and ethos of an enterprise. It reflects shared vision, ethical values, "
            "workplace norms, and expectations of conduct. Defining it early ensures cohesive internal collaboration and a positive external brand reputation."
        ),
        subskill_id="02_organisational_culture_definition_role",
        hints=[
            "Think of organizational culture as the 'personality' and shared moral fabric of the company.",
            "It combines vision, core values, work ethics, and expected staff behavioral standards.",
            "It is not a statutory tax return or an architectural engineering diagram.",
        ],
        misconception_tags=["confuses_culture_with_statutory_tax_formulas", "underestimates_cultural_impact_on_performance"],
        svg_diagram=svg,
    )


def build_03_organisational_culture_staff_alignment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"{founder} conducts mandatory onboarding workshops for new employees at {company} covering professional dress codes and customer engagement standards. "
        "Why is training staff to embody the company's culture critical before start-up?"
    )
    correct = "To ensure employee behavior aligns with brand values, protects company reputation, and delivers consistent customer experiences."
    distractors = [
        "To legally force all employees to surrender their South African constitutional rights and labour union protections.",
        "To allow senior managers to fine workers directly in cash without recording deductions on formal payslips.",
        "To eliminate the need for the business to carry public liability insurance against client slip-and-fall injuries.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Organisational Culture: Staff Training & Brand Alignment",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Staff represent the public face of the business. Training them on customer service standards, dress codes, and communication protocols "
            "prevents unprofessional conduct that could tarnish the brand image, foster customer distrust, or damage brand loyalty."
        ),
        subskill_id="03_organisational_culture_staff_alignment",
        hints=[
            "Consider how an employee's conduct and appearance affect customer perceptions of a brand.",
            "Training aligns staff behavior with the values of the enterprise from day one.",
            "Staff alignment protects corporate reputation and customer trust.",
        ],
        misconception_tags=["believes_culture_training_violates_labour_rights", "ignores_staff_impact_on_brand_image"],
        svg_diagram=svg,
    )


def build_04_environmental_changes_dynamic_nature(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In analyzing pre-launch risks for {company}, why must entrepreneurs recognize that the business environment is 'dynamic and unpredictable'?"
    )
    correct = "Because macroeconomic conditions, consumer preferences, competitor moves, and regulations constantly shift, requiring ongoing plan adjustments."
    distractors = [
        "Because business environments are completely static and never change once a business plan is printed on paper.",
        "Because South African weather patterns guarantee that retail consumer purchasing power increases by 20% every Tuesday.",
        "Because commercial banks are prohibited by law from altering benchmark borrowing interest rates.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Environmental Changes: Dynamic & Unpredictable Nature",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The external business environment is dynamic and turbulent. Unforeseen inflation spikes, new competitors, tech disruptions, "
            "and legislative changes can quickly invalidate original assumptions, necessitating continuous environmental scanning and flexible adaptation."
        ),
        subskill_id="04_environmental_changes_dynamic_nature",
        hints=[
            "Consider what 'dynamic' means in business: constantly changing, evolving, and uncertain.",
            "External factors like interest rates, load shedding, and competitor pricing shift unpredictably.",
            "Entrepreneurs must be agile and ready to review and modify their original action plans.",
        ],
        misconception_tags=["assumes_business_plans_are_static_forever", "fails_to_recognize_macro_turbulence"],
        svg_diagram=svg,
    )


def build_05_environmental_changes_economic_tech_adaptation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Prior to opening, {company} faced a national interest rate hike and the release of new automated digital payment apps. "
        "How should the entrepreneur respond to such technological and economic shifts?"
    )
    correct = "Review and adapt original operational plans, adopt cost-effective digital payment channels, and adjust financial projections for higher interest."
    distractors = [
        "Ignore the interest rate changes and assume borrowing costs will remain zero under all circumstances.",
        "Refuse to adopt digital technology and force all modern consumers to pay exclusively in pre-1994 physical silver coins.",
        "Immediately abandon the enterprise and forfeit all invested capital without consulting accountants or advisors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Environmental Changes: Economic & Tech Adaptation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "When external parameters shift, entrepreneurs must adapt their strategies. Embracing digital payments reduces transaction frictions, "
            "while revising financial models accommodates higher loan interest, protecting venture liquidity and solvency."
        ),
        subskill_id="05_environmental_changes_economic_tech_adaptation",
        hints=[
            "How does a resilient business react to technological progress and interest rate fluctuations?",
            "Adaptation means revising models and embracing modern operational efficiencies.",
            "Look for the balanced response of updating projections and adopting new tech.",
        ],
        misconception_tags=["resists_technological_adaptation", "ignores_interest_rate_impact_on_cash_flow"],
        svg_diagram=svg,
    )


def build_06_environmental_changes_competitor_response(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Just weeks before {company} launched, a well-funded national chain opened a competing outlet nearby. "
        "What is the most constructive strategic response for the entrepreneur?"
    )
    correct = "Differentiate the venture through superior personalized customer service, tailored local product offerings, and flexible client relationships."
    distractors = [
        "Engage in unlawful vandalism against the competitor's delivery trucks and storefront signage.",
        "Slash product prices by 90% below unit manufacturing costs, accepting immediate commercial bankruptcy.",
        "File false criminal complaints with the police claiming competition in a free market is an illegal act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Environmental Changes: Competitor Response & Differentiation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "New competitors require competitive differentiation. Small startups cannot win destructive price wars against conglomerates; "
            "instead, they must leverage agility, personalized customer care, local community loyalty, and unique value-added features."
        ),
        subskill_id="06_environmental_changes_competitor_response",
        hints=[
            "How does a local startup compete against large established brands without entering an unsustainable price war?",
            "Look for differentiation: superior service, niche tailoring, and community relationships.",
            "Avoid illegal retaliation or financially suicidal price cuts below cost.",
        ],
        misconception_tags=["resorts_to_destructive_predatory_pricing", "believes_market_competition_is_illegal"],
        svg_diagram=svg,
    )


def build_07_customer_service_identifying_target_market(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"Before opening {company}, {founder} conducts market surveys to profile consumer income levels, shopping habits, and pain points. "
        "Why is identifying target customers before start-up fundamental to venture success?"
    )
    correct = "It ensures products and service standards are designed specifically around real customer needs, preventing waste on unwanted features."
    distractors = [
        "It guarantees that every surveyed resident will be legally compelled to buy 50 units of the product each month.",
        "It eliminates the need for the enterprise to register for Value Added Tax (VAT) with the South African Revenue Service.",
        "It enables the company to set prices without considering manufacturing costs or supplier invoices.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Customer Service: Target Market Identification",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Market research identifies who the potential buyers are, what benefits they seek, and what prices they are willing to pay. "
            "Targeting defined segments ensures capital is focused on customer-desired products, maximizing sales conversions."
        ),
        subskill_id="07_customer_service_identifying_target_market",
        hints=[
            "Why do entrepreneurs conduct customer surveys before launching a product?",
            "Knowing customer preferences ensures the product offering matches genuine market demand.",
            "Market research informs product design, pricing, and promotional channels.",
        ],
        misconception_tags=["assumes_surveys_force_consumers_to_buy", "ignores_target_market_profiling"],
        svg_diagram=svg,
    )


def build_08_customer_service_relationship_building(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"{company} aims to build enduring client relationships from its very first month of operation. "
        "Which customer service strategy most effectively establishes customer trust and long-term retention?"
    )
    correct = "Active listening to client feedback, transparent communication, prompt resolution of complaints, and reliable after-sales support."
    distractors = [
        "Refusing to accept returns or hear customer complaints under any circumstances once money is paid.",
        "Making extravagant verbal promises about product performance that management knows cannot be delivered.",
        "Spamming customer mobile phones with 40 unsolicited marketing text messages every evening after 22:00.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Customer Service: Relationship Building & Retention",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Customer retention is cheaper and more profitable than acquiring new customers. Trust is built through transparent policies, "
            "honest advertising, prompt resolution of defective items, and attentive after-sales follow-up, turning first-time buyers into repeat brand advocates."
        ),
        subskill_id="08_customer_service_relationship_building",
        hints=[
            "What makes a customer return to a business repeatedly?",
            "Honest communication, quick complaint handling, and excellent after-sales support build retention.",
            "Avoid deceptive promises or aggressive spam marketing.",
        ],
        misconception_tags=["believes_aggressive_marketing_replaces_good_service", "dismisses_complaint_resolution"],
        svg_diagram=svg,
    )


def build_09_customer_service_adapting_marketing_plan(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Early customer feedback at {company} indicates that while the product quality is praised, customers find the packaging inconvenient for travel. "
        "How should the entrepreneur adjust the marketing plan to accommodate these customer insights?"
    )
    correct = "Modify the packaging design into compact travel sizes and update marketing collateral to highlight portability and convenience."
    distractors = [
        "Publicly insult complaining customers on social media for failing to appreciate the original artistic packaging.",
        "Double the price of the inconvenient packaging to punish consumers who provided negative feedback.",
        "Discontinue the entire product line permanently and close the factory immediately.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Customer Service: Adapting Marketing Plan to Feedback",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A customer-centric enterprise listens to market feedback. Adapting product packaging to customer usage patterns removes buying friction, "
            "demonstrates respect for consumer needs, and strengthens product-market fit."
        ),
        subskill_id="09_customer_service_adapting_marketing_plan",
        hints=[
            "When customers report that packaging is inconvenient, how should a proactive manager respond?",
            "Adapt product features (packaging size) to match real consumer habits.",
            "Listening and iterating marketing mixes drives long-term commercial adoption.",
        ],
        misconception_tags=["takes_customer_feedback_personally_and_defensively", "ignores_feedback_in_marketing_plans"],
        svg_diagram=svg,
    )


def build_10_business_growth_planning_scale(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"{founder} plans the startup size and expansion pace of {company}. "
        "Why must an entrepreneur carefully determine initial business scale and planned growth rate before start-up?"
    )
    correct = "Because enterprise scale determines required capital, appropriate form of ownership, facility requirements, and organizational structure."
    distractors = [
        "Because South African labour legislation requires every startup to hire at least 500 workers on its first day of trading.",
        "Because determining business scale allows company directors to avoid registering with CIPC.",
        "Because planning business growth automatically guarantees that competitors will voluntarily cease all trading.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Business Growth: Planning Scale & Ownership",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The intended size and growth trajectory of a business directly impacts fundamental setup decisions: whether a sole proprietorship, "
            "partnership, or private company is needed, how much debt vs equity must be raised, and how management layers should be structured."
        ),
        subskill_id="10_business_growth_planning_scale",
        hints=[
            "Think about how the scale of an enterprise influences its legal form of ownership.",
            "A small boutique venture has very different capital and structural needs compared to a nationwide retail chain.",
            "Planning size aligns funding requirements with infrastructure and management capacity.",
        ],
        misconception_tags=["assumes_startup_scale_has_no_legal_implications", "believes_growth_occurs_without_capital_planning"],
        svg_diagram=svg,
    )


def build_11_business_growth_dangers_of_premature_expansion(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"A business mentor warns the founders of {company} against 'premature over-expansion' in their first six months. "
        "What major operational and financial dangers arise when a startup expands too rapidly?"
    )
    correct = "Severe working capital depletion (overtrading), infrastructure bottlenecks, managerial loss of quality control, and cash flow insolvency."
    distractors = [
        "The risk of having too much cash in commercial bank accounts that generates taxable interest income.",
        "The danger that the Department of Trade, Industry and Competition will award the business an unexpected export grant.",
        "The risk that raw material suppliers will permanently drop prices by 50% across all product categories.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_working_capital_cash_flow_cycle_svg(seed=seed)
    return make_6pillar_question(
        title="Business Growth: Dangers of Premature Over-Expansion",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Overtrading occurs when a business expands faster than its cash flow and infrastructure can sustain. Taking on massive orders "
            "without sufficient working capital drains liquidity to buy inventory and pay wages before customer payments arrive, frequently triggering bankruptcy."
        ),
        subskill_id="11_business_growth_dangers_of_premature_expansion",
        hints=[
            "Recall the concept of 'overtrading': growing sales too quickly without enough working capital.",
            "Consider what happens when you must fulfill huge orders but have no cash to pay workers or suppliers.",
            "Rapid expansion strains management oversight, quality standards, and cash liquidity.",
        ],
        misconception_tags=["assumes_rapid_sales_growth_always_prevents_insolvency", "confuses_overtrading_with_profitability"],
        svg_diagram=svg,
    )


def build_12_business_growth_organisational_structure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"As {company} prepares to scale from 5 to 25 employees, how should the long-term vision of growth be reflected in its organisational structure?"
    )
    correct = "By establishing a clear organogram that delineates functional departments, lines of authority, and manageable spans of control."
    distractors = [
        "By eliminating all job titles and requiring every employee to perform every operational duty simultaneously.",
        "By appointing all 25 employees as joint Chief Executive Officers with equal veto power over daily tasks.",
        "By keeping the management structure informal and refusing to designate any supervisors or reporting lines.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Business Growth: Organogram & Span of Control",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "As an enterprise expands, informal coordination breaks down. An organogram clarifies reporting hierarchies, distributes managerial workload, "
            "defines delegation lines, and maintains an effective span of control so supervisors can monitor quality and productivity."
        ),
        subskill_id="12_business_growth_organisational_structure",
        hints=[
            "What visual tool defines reporting relationships and departmental divisions in an expanding business?",
            "An organogram outlines lines of authority and delegation.",
            "Clear structures prevent organizational chaos as headcount grows.",
        ],
        misconception_tags=["believes_growing_firms_can_maintain_purely_informal_structures", "ignores_span_of_control_limits"],
        svg_diagram=svg,
    )


def build_13_cost_saving_joint_advertising(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"{company} collaborates with a neighboring business that sells complementary goods to execute a joint marketing campaign. "
        "Why is joint advertising an effective cost-saving strategy for a newly established startup?"
    )
    correct = "It halves media and printing expenses while allowing both non-competing businesses to cross-promote to each other's existing customer bases."
    distractors = [
        "It legally forces the South African Broadcasting Corporation (SABC) to broadcast their commercials without charging advertising fees.",
        "It eliminates the need for both companies to pay Value Added Tax on their retail sales.",
        "It permits both companies to merge into a single entity without filing documentation with CIPC.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Cost-Saving Strategies: Joint Advertising",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Joint advertising allows complementary businesses (e.g. a bakery and a coffee roaster) to share billboard, flyer, or digital ad costs. "
            "Both brands expand their reach and customer exposure while slashing individual promotional budgets."
        ),
        subskill_id="13_cost_saving_joint_advertising",
        hints=[
            "Consider two complementary businesses sharing the cost of a full-page local newspaper advertisement.",
            "They share media expenses and benefit from cross-marketing to each other's audiences.",
            "It is a practical cost-sharing tactic that preserves advertising impact.",
        ],
        misconception_tags=["assumes_joint_advertising_forces_corporate_mergers", "confuses_cost_sharing_with_broadcasting_exemptions"],
        svg_diagram=svg,
    )


def build_14_cost_saving_procurement_and_used_equipment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"In outfitting the administrative offices of {company}, {founder} sources refurbished office furniture and uses recycled printer toner cartridges. "
        "What is the business rationale behind this pre-launch cost-saving measure?"
    )
    correct = "Preserves scarce startup cash for revenue-generating operations while obtaining functional equipment at a fraction of brand-new retail prices."
    distractors = [
        "Proves to prospective investors that the company has no intention of ever making commercial profits.",
        "Legally exempts the business from complying with the Basic Conditions of Employment Act (BCEA).",
        "Ensures that all office computer systems will automatically operate without needing electrical grid power.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Cost-Saving Strategies: Refurbished Equipment & Procurement",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Capital conservation is vital during startup. Spending large sums on luxury brand-new office fixtures drains cash. "
            "Acquiring good quality pre-owned furniture and recycled consumables delivers operational utility while preserving liquidity for core revenue tasks."
        ),
        subskill_id="14_cost_saving_procurement_and_used_equipment",
        hints=[
            "Why buy certified pre-owned or refurbished office equipment instead of expensive brand-new furniture?",
            "It conserves precious liquid cash for essential operating expenses.",
            "Frugal administrative procurement protects startup runway.",
        ],
        misconception_tags=["believes_frugal_procurement_signals_business_failure", "confuses_refurbished_goods_with_employment_exemptions"],
        svg_diagram=svg,
    )


def build_15_cost_saving_flexible_staffing_contractors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"During its first 6 months, {company} hires independent contractors for IT support and bookkeeping rather than appointing full-time salaried staff. "
        "How does utilizing independent contractors or temporary staff save operating costs for a startup?"
    )
    correct = "Converts fixed payroll overheads into variable expenses paid only when services are rendered, avoiding long-term pension and benefits liabilities."
    distractors = [
        "Allows the entrepreneur to violate the South African Labour Relations Act with complete immunity from the CCMA.",
        "Eliminates the requirement for the enterprise to pay for raw materials or utility electricity bills.",
        "Guarantees that independent contractors will work 100 hours per week for zero monetary compensation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Cost-Saving Strategies: Independent Contractors",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Salaried permanent staff incur fixed monthly costs (pension, leave pay, UIF, fixed salaries) regardless of sales volume. "
            "Engaging contractors for non-core tasks (e.g. IT, legal, accounting) ensures the startup only pays for hours worked, matching costs directly with revenue."
        ),
        subskill_id="15_cost_saving_flexible_staffing_contractors",
        hints=[
            "Consider the difference between a fixed monthly salary and paying an expert only for tasks performed.",
            "Contractors offer specialized expertise without long-term fixed employment overheads.",
            "It turns fixed labor costs into flexible variable costs.",
        ],
        misconception_tags=["assumes_contracting_is_designed_to_bypass_labour_rights", "believes_contractors_work_for_free"],
        svg_diagram=svg,
    )


def build_16_cost_saving_operational_efficiencies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"{company} optimizes its financial operations by consolidating commercial insurance, automating digital banking, and enforcing strict credit terms. "
        "How do operational efficiencies in insurance and digital banking contribute to startup survival?"
    )
    correct = "Reduces transaction banking fees, secures tailored insurance coverage without duplicate premiums, and accelerates cash inflows."
    distractors = [
        "Prevents the South African Police Service from investigating workplace financial theft or fraud.",
        "Eliminates all commercial competition across the entire municipal district.",
        "Guarantees that no customer will ever negotiate discounts on volume bulk orders.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Cost-Saving Strategies: Operational Efficiencies",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Administrative leakage from high transaction fees, redundant insurance policies, and lax credit collection erodes startup margins. "
            "Streamlining digital banking and tailored insurance risk policies eliminates waste and protects net operating cash flows."
        ),
        subskill_id="16_cost_saving_operational_efficiencies",
        hints=[
            "Think about how small recurring fees (bank charges, redundant insurance) drain profits.",
            "Optimizing banking and insurance tightens operational cost controls.",
            "It eliminates waste and protects thin startup margins.",
        ],
        misconception_tags=["assumes_banking_efficiencies_confer_legal_immunity", "ignores_administrative_cost_leakages"],
        svg_diagram=svg,
    )


def build_17_initiation_aspects_strategy_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"When initiating {company}, the executive leadership team formulates its 'business strategy'. "
        "Which statement provides the accurate definition of strategy in enterprise initiation?"
    )
    correct = "A comprehensive, long-term plan of action that establishes systems and processes to achieve enterprise goals and competitive advantage."
    distractors = [
        "A daily cleaning schedule for factory bathrooms drafted by an external municipal sanitation worker.",
        "An informal argument between two rival retail shop owners over vehicle parking spaces.",
        "A receipt issued by a fuel petrol station after filling a delivery van's diesel tank.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Initiation Aspects: Strategy Definition",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "In standard South African practice, strategy is 'a long-term plan of action to achieve a goal'. "
            "It establishes the coordinated systems, functional processes, and competitive positioning needed to guide the enterprise to success."
        ),
        subskill_id="17_initiation_aspects_strategy_definition",
        hints=[
            "Recall the curriculum definition: a long-term plan of action to achieve a goal.",
            "Strategy provides direction, positioning, and coordinated systems.",
            "It is not a daily cleaning schedule or an informal dispute.",
        ],
        misconception_tags=["confuses_strategy_with_daily_tactics", "confuses_strategy_with_receipts"],
        svg_diagram=svg,
    )


def build_18_initiation_aspects_strategy_review(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Why must the operational and marketing strategies of {company} be continuously reviewed rather than remaining unchanged after launch?"
    )
    correct = "To ensure enterprise activities remain aligned with shifting market demand, technological advances, and competitor actions."
    distractors = [
        "Because company directors are required by law to change their corporate name every three months.",
        "Because reviewing strategy allows management to cancel all employee paid leave entitlements without notice.",
        "Because continuous review prevents suppliers from sending commercial invoices for delivered goods.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Initiation Aspects: Continuous Strategy Review",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Strategy is dynamic, not static. Regular reviews allow management to evaluate whether marketing campaigns and operational workflows "
            "are generating desired outputs, identifying emerging threats, and pivoting tactics before obsolete strategies cause market share loss."
        ),
        subskill_id="18_initiation_aspects_strategy_review",
        hints=[
            "Why can a business not keep the exact same strategy for 20 years without updating it?",
            "Market demands, technology, and competitors are constantly evolving.",
            "Continuous review enables proactive tactical adjustments.",
        ],
        misconception_tags=["believes_strategies_must_remain_permanent_forever", "assumes_strategy_review_violates_employee_rights"],
        svg_diagram=svg,
    )


def build_19_initiation_aspects_operations_implementation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In initiating {company}, management focuses on the 'Operations' aspect. "
        "What does implementing operations involve in practical business initiation?"
    )
    correct = "Executing the activities outlined in the action plan, employing and training staff, and transforming input resources into finished goods and services."
    distractors = [
        "Filing for corporate business rescue before commercial operations have commenced.",
        "Investing company capital in speculative foreign lottery tickets.",
        "Distributing printed glossy flyers while refusing to manufacture or deliver any physical products.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_working_capital_cash_flow_cycle_svg(seed=seed)
    return make_6pillar_question(
        title="Initiation Aspects: Operations Implementation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Operations is the engine of the business: the activities used to achieve goals. "
            "It involves executing the action plan tasks, procuring raw inputs, scheduling labour, operating machinery, and delivering outputs to customers."
        ),
        subskill_id="19_initiation_aspects_operations_implementation",
        hints=[
            "What does the operations function actually do in a business?",
            "It transforms inputs (raw materials, labour) into outputs (goods and services).",
            "It implements the practical tasks detailed in the action plan.",
        ],
        misconception_tags=["confuses_operations_with_insolvency_rescue", "confuses_operations_with_marketing_alone"],
        svg_diagram=svg,
    )


def build_20_initiation_aspects_operations_resource_management(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Why is constant monitoring and evaluation of resources required during the operational initiation of {company}?"
    )
    correct = "To ensure raw materials, machinery, labour, and financial funds are utilized efficiently with minimal waste and downtime."
    distractors = [
        "To allow managers to confiscate employee personal property at the end of every working day.",
        "To legally force commercial banks to write off outstanding loan interest debts.",
        "To prevent municipal safety officers from ever inspecting the factory premises.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_working_capital_cash_flow_cycle_svg(seed=seed)
    return make_6pillar_question(
        title="Initiation Aspects: Resource Monitoring & Efficiency",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Resource waste erodes startup capital rapidly. Continual monitoring and evaluation ensures machinery runs at optimal capacity, "
            "scrap rates are minimized, staff hours are productive, and working capital is preserved."
        ),
        subskill_id="20_initiation_aspects_operations_resource_management",
        hints=[
            "Why must operations managers monitor machine usage and material waste closely?",
            "Efficient resource management prevents waste and keeps production costs low.",
            "Monitoring guarantees that inputs produce the highest possible value.",
        ],
        misconception_tags=["assumes_resource_monitoring_means_confiscating_property", "ignores_waste_minimisation"],
        svg_diagram=svg,
    )


def build_21_initiation_aspects_productivity_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"The factory operations manager at {company} seeks to maximize 'Productivity'. "
        "Which statement provides the curriculum definition of productivity in business management?"
    )
    correct = "The effectiveness of production expressed as the rate of output produced per unit of input utilized."
    distractors = [
        "The total amount of personal debt owed by company directors to private micro-lenders.",
        "The physical weight of factory machinery measured in metric tonnes on a weighbridge.",
        "The number of executive board meetings scheduled during a single financial quarter.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Initiation Aspects: Productivity Definition",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "In standard South African practice, productivity is 'the effectiveness of production in terms of the rate of output per unit of input'. "
            "It measures how efficiently labour, capital, and materials are converted into marketable products."
        ),
        subskill_id="21_initiation_aspects_productivity_definition",
        hints=[
            "Recall the formula for productivity: Output divided by Input.",
            "It measures how much product you generate from a given amount of time, materials, or labour.",
            "It is not director debt or the physical weight of machines.",
        ],
        misconception_tags=["confuses_productivity_with_director_debt", "confuses_productivity_with_meeting_frequency"],
        svg_diagram=svg,
    )


def build_22_initiation_aspects_productivity_optimisation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"How can {company} optimize productivity across its operations to maximize profitability?"
    )
    correct = "By upskilling staff, streamlining workflows, eliminating material wastage, and leveraging modern technology to increase output while lowering unit costs."
    distractors = [
        "By tripling the length of employee lunch breaks while disabling all machinery during peak demand hours.",
        "By discarding all safety gear and forcing employees to work 24 consecutive hours without sleep.",
        "By increasing factory scrap rates and ordering defective raw materials to save on initial purchase prices.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Initiation Aspects: Productivity Optimisation Strategies",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Optimizing productivity means getting more quality output from every unit of input. Well-trained workers, lean manufacturing techniques, "
            "and efficient machinery lower unit production costs, expanding the company's profit margins and competitive pricing power."
        ),
        subskill_id="22_initiation_aspects_productivity_optimisation",
        hints=[
            "How do successful factories increase output without inflating costs?",
            "Worker skills training, workflow optimization, and waste reduction drive productivity.",
            "Higher productivity reduces unit costs and boosts profitability.",
        ],
        misconception_tags=["believes_safety_violations_improve_productivity", "ignores_skills_training_benefits"],
        svg_diagram=svg,
    )


def build_23_initiation_aspects_size_of_business_capacity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"When determining the initial size of {company}, management balances ambition with operational reality. "
        "Why is deciding on the most appropriate initial enterprise size critical before start-up?"
    )
    correct = "Because larger businesses carry higher managerial complexity, greater overheads, and increased communication bottlenecks that can overwhelm new founders."
    distractors = [
        "Because larger businesses are legally exempted from paying corporate tax to SARS for their first decade.",
        "Because small businesses are prohibited by law from selling products outside their residential street.",
        "Because size has no relationship whatsoever with staffing, equipment, or working capital requirements.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Initiation Aspects: Sizing & Managerial Capacity",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The curriculum notes: 'The bigger the business, the more difficult it is to manage.' "
            "Founders must choose an operational scale that matches their managerial skill, capital depth, and market demand, scaling up only as systems stabilize."
        ),
        subskill_id="23_initiation_aspects_size_of_business_capacity",
        hints=[
            "Consider the managerial challenges of running a 100-person firm versus a 5-person team.",
            "Larger scale requires sophisticated coordination, deeper capital, and complex controls.",
            "Founders must choose a size they can effectively manage and fund.",
        ],
        misconception_tags=["assumes_larger_size_is_always_easier_to_manage", "ignores_managerial_complexity_overheads"],
        svg_diagram=svg,
    )


def build_24_initiation_aspects_size_quality_control(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"As {company} considers scaling up production capacity, what common risk regarding employee productivity and quality control must be managed?"
    )
    correct = "Maintaining consistent output quality and employee productivity becomes harder as staff numbers and physical premises multiply."
    distractors = [
        "The risk that quality will automatically improve to 100% perfection without requiring any supervision or inspections.",
        "The certainty that larger size eliminates all consumer warranty claims across the country.",
        "The risk that commercial banks will confiscate company machinery when worker numbers increase.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Initiation Aspects: Quality Control at Scale",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "In small setups, the founder directly oversees every output. As the enterprise grows, direct supervision is diluted, "
            "making standardized operating procedures, quality assurance audits, and supervisory training essential to prevent defects and productivity drops."
        ),
        subskill_id="24_initiation_aspects_size_quality_control",
        hints=[
            "Think about what happens to quality control when an owner can no longer inspect every single product personally.",
            "Growth requires formal standard operating procedures (SOPs) and supervisory structures.",
            "Maintaining consistent quality requires deliberate quality management systems.",
        ],
        misconception_tags=["believes_quality_maintains_itself_automatically_at_scale", "overlooks_supervisory_dilution"],
        svg_diagram=svg,
    )


def build_25_scenario_analysis_startup_factors_evaluation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"Scenario Analysis: {founder} opened {company} with great enthusiasm, but neglected to research competitor pricing "
        "and failed to train retail staff on customer service etiquette. Customer reviews complain of rude staff and overpriced goods. "
        "Which TWO pre-startup factors were critically overlooked, and what immediate corrective action should be taken?"
    )
    correct = "Overlooked Environmental Changes (competitor scanning) and Customer Service; the founder must conduct market pricing research and institute staff customer care training."
    distractors = [
        "Overlooked Joint Advertising and Office Consumables; the founder must buy more recycled paper and advertise in foreign magazines.",
        "Overlooked Corporate Name Reservation and Vehicle Tracking; the founder must re-register the company with CIPC under a new name.",
        "Overlooked Public Share Issuance; the founder must immediately list the business on the Johannesburg Stock Exchange.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Startup Factor Evaluation: Scenario Case Analysis",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The scenario highlights pricing detachment from competitors (failure to assess Environmental Changes) and poor customer handling "
            "(failure to establish Customer Service standards and Culture). Remediation requires competitive benchmarking and staff training in customer care."
        ),
        subskill_id="25_scenario_analysis_startup_factors_evaluation",
        hints=[
            "Identify the two flaws in the scenario: rude staff (customer service/culture) and overpriced goods (competitor/environment).",
            "Match the observed problems to the curriculum start-up factors.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ],
        misconception_tags=["misidentifies_scenario_factors", "proposes_irrelevant_remedial_measures"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Registry Mapping 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_startup_considerations_overview": build_01_startup_considerations_overview,
    "02_organisational_culture_definition_role": build_02_organisational_culture_definition_role,
    "03_organisational_culture_staff_alignment": build_03_organisational_culture_staff_alignment,
    "04_environmental_changes_dynamic_nature": build_04_environmental_changes_dynamic_nature,
    "05_environmental_changes_economic_tech_adaptation": build_05_environmental_changes_economic_tech_adaptation,
    "06_environmental_changes_competitor_response": build_06_environmental_changes_competitor_response,
    "07_customer_service_identifying_target_market": build_07_customer_service_identifying_target_market,
    "08_customer_service_relationship_building": build_08_customer_service_relationship_building,
    "09_customer_service_adapting_marketing_plan": build_09_customer_service_adapting_marketing_plan,
    "10_business_growth_planning_scale": build_10_business_growth_planning_scale,
    "11_business_growth_dangers_of_premature_expansion": build_11_business_growth_dangers_of_premature_expansion,
    "12_business_growth_organisational_structure": build_12_business_growth_organisational_structure,
    "13_cost_saving_joint_advertising": build_13_cost_saving_joint_advertising,
    "14_cost_saving_procurement_and_used_equipment": build_14_cost_saving_procurement_and_used_equipment,
    "15_cost_saving_flexible_staffing_contractors": build_15_cost_saving_flexible_staffing_contractors,
    "16_cost_saving_operational_efficiencies": build_16_cost_saving_operational_efficiencies,
    "17_initiation_aspects_strategy_definition": build_17_initiation_aspects_strategy_definition,
    "18_initiation_aspects_strategy_review": build_18_initiation_aspects_strategy_review,
    "19_initiation_aspects_operations_implementation": build_19_initiation_aspects_operations_implementation,
    "20_initiation_aspects_operations_resource_management": build_20_initiation_aspects_operations_resource_management,
    "21_initiation_aspects_productivity_definition": build_21_initiation_aspects_productivity_definition,
    "22_initiation_aspects_productivity_optimisation": build_22_initiation_aspects_productivity_optimisation,
    "23_initiation_aspects_size_of_business_capacity": build_23_initiation_aspects_size_of_business_capacity,
    "24_initiation_aspects_size_quality_control": build_24_initiation_aspects_size_quality_control,
    "25_scenario_analysis_startup_factors_evaluation": build_25_scenario_analysis_startup_factors_evaluation,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

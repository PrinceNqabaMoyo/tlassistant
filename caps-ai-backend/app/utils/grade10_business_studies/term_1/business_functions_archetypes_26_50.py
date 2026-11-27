"""Grade 10 Business Studies Term 1/3 Topic 13: Business Functions & the Activities of Business.
Archetypes 26 to 50.

Subskills:
26_consumer_protection_act_fundamental_rights
27_consumer_protection_act_impact_on_marketing
28_public_relations_function_corporate_image
29_internal_vs_external_public_relations
30_public_relations_methods_and_media_releases
31_sponsorships_and_corporate_social_investment
32_production_function_transformation_process
33_production_systems_job_batch_and_mass
34_factory_layout_and_operational_efficiency
35_production_unit_costing_and_break_even
36_quality_control_and_sabs_standards
37_workplace_safety_and_ohsa_compliance
38_marketing_function_and_market_research
39_marketing_mix_product_packaging_and_branding
40_marketing_mix_pricing_strategies
41_marketing_mix_place_and_distribution_channels
42_marketing_mix_promotion_and_sales_mix
43_target_market_segmentation_and_positioning
44_human_resources_role_and_workforce_planning
45_recruitment_internal_vs_external_methods
46_selection_procedure_and_interviewing
47_employee_induction_and_onboarding
48_remuneration_systems_time_vs_piece_rate
49_south_african_labour_legislation_compliance
50_cross_functional_interdependence_and_synergy
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .business_functions_common import (
    ENTERPRISE_FUNCTIONS_BANK,
    build_eight_functions_radar_svg,
    build_management_polc_levels_svg,
    build_purchasing_production_marketing_loop_svg,
    make_6pillar_question,
)


def archetype_26_consumer_protection_act_fundamental_rights(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Marketing", seed=seed)

    question_text = (
        f"{enterprise['name']} is aligning retail sales terms with the Consumer Protection Act (CPA) 68 of 2008. "
        f"Which consumer entitlement is recognized as a fundamental right under the CPA?"
    )
    correct = (
        "The right to fair value, good quality, and safe goods, including an implied six-month warranty against defective products."
    )
    distractors = [
        "The right to purchase luxury vehicles on 100-year zero-interest payment terms without proof of income.",
        "The right to seize commercial factory inventory whenever national fuel prices rise.",
        "The right to demand immediate 50% equity ownership in any business operating within their municipality.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="26_consumer_protection_act_fundamental_rights",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The CPA enshrines eight fundamental consumer rights, including the right to fair value, good quality, and safety. "
            "Under Section 56, consumers enjoy an implied statutory warranty allowing return, repair, or refund of defective goods within six months."
        ),
        diagram_svg=svg,
        hints=[
            "The CPA protects consumers from unsafe or substandard merchandise.",
            "Consider statutory return, refund, and warranty rights for defective products.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_cpa_rights_with_financial_subsidies", "disregarding_statutory_implied_warranties"],
        difficulty="medium",
    )


def archetype_27_consumer_protection_act_impact_on_marketing(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Marketing", seed=seed)

    question_text = (
        f"The marketing director at {enterprise['name']} is reviewing advertising copy. How does the Consumer Protection Act (CPA) "
        f"directly impact marketing and sales promotions?"
    )
    correct = (
        "It prohibits misleading, deceptive, or fraudulent advertising and requires transparent pricing and plain, understandable language in contracts."
    )
    distractors = [
        "It mandates that all promotional advertisements must be reviewed and personally signed by the Chief Justice.",
        "It requires businesses to donate 90% of gross sales revenue to municipal sports clubs.",
        "It outlaws all forms of retail packaging, requiring all consumer goods to be sold without labels.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="27_consumer_protection_act_impact_on_marketing",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The CPA strictly prohibits bait marketing, deceptive product claims, and unfair contract terms. Businesses must display clear prices, "
            "use plain language that an ordinary consumer can understand, and refrain from misleading representations."
        ),
        diagram_svg=svg,
        hints=[
            "CPA regulates how businesses market and advertise products.",
            "Look for prohibitions against false claims and requirements for plain language and transparent pricing.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["assuming_marketers_can_make_unsubstantiated_claims", "overlooking_plain_language_contract_mandates"],
        difficulty="medium",
    )


def archetype_28_public_relations_function_corporate_image(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Public Relations", seed=seed)

    question_text = (
        f"The executive team of {enterprise['name']} is evaluating brand reputation. What is the fundamental goal "
        f"of the Public Relations (PR) Function?"
    )
    correct = (
        "Building, maintaining, and protecting positive relationships and goodwill between the business and all its internal and external stakeholders."
    )
    distractors = [
        "Calculating monthly employee PAYE tax withholdings to submit to SARS.",
        "Supervising the mechanical speed of factory conveyor systems and assembly lines.",
        "Designing technical blueprints for high-voltage industrial electrical substations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="28_public_relations_function_corporate_image",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Public Relations (PR) manages mutual understanding, trust, and goodwill between the enterprise and its varied stakeholders "
            "(customers, employees, suppliers, media, government, and local communities) to cultivate an enduring positive corporate image."
        ),
        diagram_svg=svg,
        hints=[
            "PR focuses on goodwill, brand reputation, and stakeholder relations.",
            "Think about communication, corporate image, and trust.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_pr_with_taxation", "conflating_pr_with_factory_machine_operation"],
        difficulty="easy",
    )


def archetype_29_internal_vs_external_public_relations(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Public Relations", seed=seed)

    question_text = (
        f"{enterprise['name']} conducts both internal and external public relations programs. "
        f"Which example correctly differentiates between internal and external PR audiences?"
    )
    correct = (
        "Internal PR engages employees and management via company newsletters and town halls; external PR communicates with media, consumers, and community leaders."
    )
    distractors = [
        "Internal PR communicates exclusively with international foreign embassies; external PR is limited to secret internal memos between directors.",
        "Internal PR focuses on marketing products to competitors; external PR is used exclusively for internal staff appraisals.",
        "There is no distinction, as South African law bans companies from communicating with anyone outside their company walls.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="29_internal_vs_external_public_relations",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Internal PR targets people inside the business (employees, managers, union shop stewards) to build morale, loyalty, and alignment. "
            "External PR engages external stakeholders (customers, news media, investors, suppliers, local community) to foster broad public goodwill."
        ),
        diagram_svg=svg,
        hints=[
            "Internal = people working inside the enterprise.",
            "External = external public, customers, media, community.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["inverted_pr_audiences", "ignoring_internal_staff_as_key_pr_stakeholders"],
        difficulty="medium",
    )


def archetype_30_public_relations_methods_and_media_releases(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Public Relations", seed=seed)

    question_text = (
        f"{enterprise['name']} is launching an innovative eco-friendly product range in {enterprise['location']}. "
        f"Which PR method would be most effective for securing non-paid, credible media coverage?"
    )
    correct = (
        "Drafting and distributing a professional media release to journalists highlighting newsworthy environmental and community benefits."
    )
    distractors = [
        "Sending spam emails containing threatening demands to newspaper editors.",
        "Purchasing commercial billboard space and refusing to pay the advertising agency's invoice.",
        "Hiding all product specifications and refusing to speak with reporters or industry regulators.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="30_public_relations_methods_and_media_releases",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A media release (press release) is an official statement sent to journalists. Unlike paid advertisements, editorial news coverage "
            "is unpaid (publicity) and carries higher credibility because it is published as objective journalism."
        ),
        diagram_svg=svg,
        hints=[
            "Consider how organizations communicate newsworthy events to journalists.",
            "A well-structured press release can generate free, credible editorial coverage.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_paid_advertising_with_unpaid_publicity", "misunderstanding_media_release_mechanisms"],
        difficulty="easy",
    )


def archetype_31_sponsorships_and_corporate_social_investment(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Public Relations", seed=seed)

    question_text = (
        f"{enterprise['name']} sponsors a regional youth sports league and renovates local school science laboratories. "
        f"How do sponsorships and Corporate Social Investment (CSI) benefit the enterprise's PR profile?"
    )
    correct = (
        "They demonstrate corporate citizenship, enhance brand goodwill, foster local community trust, and position the firm as a caring corporate partner."
    )
    distractors = [
        "They permanently exempt the business from paying municipal rates and taxes.",
        "They grant the business the legal right to seize local municipal sports fields for industrial warehousing.",
        "They replace the need for the enterprise to manufacture quality products or comply with health regulations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="31_sponsorships_and_corporate_social_investment",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Sponsorships and CSI allow a business to give back to society while boosting corporate reputation and brand affinity. "
            "Investing in community upliftment generates authentic goodwill and strengthens social license to operate."
        ),
        diagram_svg=svg,
        hints=[
            "CSI projects create positive community relationships and uplift society.",
            "Consider the goodwill and brand reputation benefits of community involvement.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["viewing_csi_as_tax_exemption_loophole", "ignoring_reputational_benefits_of_csi"],
        difficulty="easy",
    )


def archetype_32_production_function_transformation_process(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Production", seed=seed)

    question_text = (
        f"At {enterprise['name']}, raw inputs are processed into finished goods. "
        f"Which model accurately depicts the core transformation process of the Production Function?"
    )
    correct = (
        "Inputs (raw materials, labor, machinery, capital) -> Transformation process (manufacturing, assembly) -> Outputs (finished goods, services, by-products)."
    )
    distractors = [
        "Outputs -> Marketing advertisements -> Inactive inputs -> Discarded raw materials.",
        "Dividends -> Income statement -> Depreciation -> Retained earnings.",
        "Recruitment interview -> Job contract -> CCMA arbitration -> Unfair dismissal settlement.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="32_production_function_transformation_process",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The production transformation model consists of three stages: Inputs (materials, labor, equipment, technology) "
            "undergoing the Transformation/processing stage, resulting in Outputs (finished goods, services, and scrap/by-products)."
        ),
        diagram_svg=svg,
        hints=[
            "Production converts raw resources into finished market-ready products.",
            "Recall the universal production flow: Inputs -> Transformation -> Outputs.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["inverted_production_flow", "confusing_production_process_with_accounting_entries"],
        difficulty="easy",
    )


def archetype_33_production_systems_job_batch_and_mass(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Production", seed=seed)

    question_text = (
        f"Operations engineers at {enterprise['name']} are selecting the optimal manufacturing system. "
        f"Which description correctly pairs a production system with its core operational characteristic?"
    )
    correct = (
        "Jobbing produces one-off custom items to exact customer specifications; batch produces distinct groups of identical items; mass produces standardized goods continuously at high volume."
    )
    distractors = [
        "Mass production produces single unique handmade items; jobbing produces millions of identical standard units continuously.",
        "Batch production operates without any machinery or tools, relying exclusively on imported foreign pre-assembled kits.",
        "Jobbing and mass production are identical systems that require zero planning or inventory control.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="33_production_systems_job_batch_and_mass",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Jobbing (job production) makes custom, tailored products one at a time (e.g. custom ship building). Batch production produces a specific quantity of "
            "identical items before switching tooling (e.g. bakeries, clothing runs). Mass production runs continuous, dedicated lines for standardized goods (e.g. automotive assembly)."
        ),
        diagram_svg=svg,
        hints=[
            "Jobbing = unique/custom.",
            "Batch = groups/batches of identical products.",
            "Mass = high volume, continuous, standardized lines.",
        ],
        misconception_tags=["conflating_jobbing_with_mass_production", "misclassifying_batch_manufacturing_characteristics"],
        difficulty="medium",
    )


def archetype_34_factory_layout_and_operational_efficiency(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Production", seed=seed)

    question_text = (
        f"{enterprise['name']} is redesigning its manufacturing plant floor layout. "
        f"What is the primary operational objective of an effective factory layout?"
    )
    correct = (
        "Minimizing material handling movement, optimizing the smooth flow of goods and workers, and maximizing worker safety and machinery utilization."
    )
    distractors = [
        "Maximizing physical distances between workstations so employees spend hours walking between tasks.",
        "Blocking all fire exits with heavy storage pallets to maximize storage floor space.",
        "Locating hazardous chemical vats directly adjacent to the employee lunch canteen without ventilation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="34_factory_layout_and_operational_efficiency",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Plant and factory layout aims to arrange machinery, storage, and workstations logically to eliminate bottlenecks, "
            "reduce wasted transit time and handling costs, enhance safety, and facilitate high operational productivity."
        ),
        diagram_svg=svg,
        hints=[
            "An efficient plant layout optimizes movement and prevents congestion.",
            "Think about workflow, material transit time, and ergonomics/safety.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["disregarding_ergonomic_and_material_flow_principles", "compromising_safety_for_storage_density"],
        difficulty="easy",
    )


def archetype_35_production_unit_costing_and_break_even(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Production", seed=seed)

    fixed_costs = rng.randint(4, 8) * 10_000
    variable_cost = rng.randint(15, 25)
    selling_price = variable_cost + rng.randint(15, 25)
    margin = selling_price - variable_cost
    be_units = fixed_costs // margin

    question_text = (
        f"{enterprise['name']} calculates its production economics: Fixed costs are R{fixed_costs:,}, variable cost per unit is R{variable_cost}, "
        f"and the selling price is R{selling_price}. How does calculating unit cost and break-even point assist production management?"
    )
    correct = (
        "It establishes the minimum output volume required to cover all operating costs and guides pricing strategies to ensure profitability."
    )
    distractors = [
        "It guarantees that all manufactured units will automatically be sold without any marketing effort.",
        "It allows the enterprise to legally refuse to pay municipal electricity and water accounts.",
        "It dictates that variable costs can be completely eliminated by doubling executive salaries.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="35_production_unit_costing_and_break_even",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            f"Break-even analysis (Fixed Costs / Contribution Margin: R{fixed_costs:,} / R{margin} = {be_units:,} units) identifies the exact volume "
            "where Total Revenue equals Total Costs. It provides crucial benchmarks for setting sales targets, budgeting production, and pricing."
        ),
        diagram_svg=svg,
        hints=[
            "Break-even point is where Total Revenue = Total Costs (zero profit, zero loss).",
            "Unit costing ensures the selling price covers direct and indirect costs.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["assuming_break_even_guarantees_sales", "misunderstanding_fixed_vs_variable_cost_dynamics"],
        difficulty="medium",
    )


def archetype_36_quality_control_and_sabs_standards(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Production", seed=seed)

    question_text = (
        f"{enterprise['name']} subjects its products to regular testing by the South African Bureau of Standards (SABS). "
        f"What is the business value of obtaining SABS quality certification?"
    )
    correct = (
        "It provides an authoritative guarantee that products conform to national safety and quality specifications, building customer confidence."
    )
    distractors = [
        "It eliminates all production costs and guarantees 100% net profit margins on every sale.",
        "It allows the firm to bypass all national consumer protection and occupational safety statutes.",
        "It transfers ownership of the factory premises to the South African Bureau of Standards.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="36_quality_control_and_sabs_standards",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The SABS mark is a recognized mark of quality and safety in South Africa. Compliance certifies that products adhere to stringent "
            "national technical standards, boosting brand credibility, reducing customer returns, and facilitating export access."
        ),
        diagram_svg=svg,
        hints=[
            "SABS sets and verifies industrial quality standards in South Africa.",
            "Look for customer trust, verified quality, and compliance with national safety standards.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["believing_sabs_guarantees_unlimited_profit", "confusing_quality_certification_with_statutory_exemption"],
        difficulty="easy",
    )


def archetype_37_workplace_safety_and_ohsa_compliance(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Production", seed=seed)

    question_text = (
        f"Production supervisors at {enterprise['name']} enforce the Occupational Health and Safety Act (OHSA) 85 of 1993. "
        f"Which operational measure fulfills OHSA compliance on the factory floor?"
    )
    correct = (
        "Providing protective safety gear (PPE), maintaining machinery guards, training staff on hazard procedures, and conducting regular safety audits."
    )
    distractors = [
        "Requiring machine operators to work 24-hour continuous shifts without sleep or meal breaks.",
        "Disconnecting safety trip switches to speed up conveyor belts beyond manufacturer specifications.",
        "Instructing workers to clean chemical spills using bare hands and unventilated paper towels.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="37_workplace_safety_and_ohsa_compliance",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "OHSA requires employers to provide a safe, healthy working environment. Employers must identify hazards, install safeguards, "
            "provide personal protective equipment (PPE), maintain clear emergency exits, and train employees in safe operating practices."
        ),
        diagram_svg=svg,
        hints=[
            "OHSA protects worker health and safety in South African workplaces.",
            "Think about PPE, machine guards, safety training, and inspections.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["compromising_safety_for_production_speed", "disregarding_employer_statutory_safety_duties"],
        difficulty="easy",
    )


def archetype_38_marketing_function_and_market_research(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Marketing", seed=seed)

    question_text = (
        f"The marketing team at {enterprise['name']} is conducting market research across {enterprise['location']}. "
        f"What is the primary role of the Marketing Function in an enterprise?"
    )
    correct = (
        "Identifying consumer needs and wants, developing matching products, setting appropriate prices, and distributing and promoting goods effectively."
    )
    distractors = [
        "Auditing internal double-entry bookkeeping journals and balancing the cash book.",
        "Operating heavy stamping presses and industrial forklifts on the factory warehouse floor.",
        "Arresting shoplifters and conducting criminal prosecutions in the magistrates' court.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="38_marketing_function_and_market_research",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Marketing Function bridges the business and the consumer. It conducts market research to discover customer needs, "
            "then orchestrates the 4 Ps (Product, Price, Place, Promotion) to satisfy those needs profitably."
        ),
        diagram_svg=svg,
        hints=[
            "Marketing is customer-centric: understanding and fulfilling customer needs.",
            "Recall the 4 Ps framework and market research.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["reducing_marketing_strictly_to_physical_selling", "confusing_marketing_with_legal_prosecutions"],
        difficulty="easy",
    )


def archetype_39_marketing_mix_product_packaging_and_branding(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Marketing", seed=seed)

    question_text = (
        f"{enterprise['name']} is revamping the packaging and branding for '{enterprise['product']}'. "
        f"Which statement correctly highlights the strategic functions of product packaging?"
    )
    correct = (
        "Packaging protects the product during transport, displays statutory ingredient/safety details, and acts as a silent visual sales tool on retail shelves."
    )
    distractors = [
        "Packaging serves solely to conceal damaged, expired, or rotten goods from unsuspecting customers.",
        "Packaging is used exclusively to artificially inflate the physical weight of merchandise at checkout scales.",
        "Packaging makes branding illegal under South African commercial trademark legislation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="39_marketing_mix_product_packaging_and_branding",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Packaging fulfills three key roles: (1) physical protection and containment, (2) mandatory regulatory disclosure "
            "(ingredients, expiry, barcode, nutritional info under CPA), and (3) promotional appeal (branding, eye-catching design, differentiation)."
        ),
        diagram_svg=svg,
        hints=[
            "Packaging does far more than just hold the product.",
            "It protects the contents, informs the consumer, and promotes the brand.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["viewing_packaging_merely_as_cosmetic_waste", "ignoring_statutory_information_disclosure_on_packaging"],
        difficulty="medium",
    )


def archetype_40_marketing_mix_pricing_strategies(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Marketing", seed=seed)

    question_text = (
        f"{enterprise['name']} is launching an innovative product and decides to charge a low introductory price "
        f"to attract high sales volume and quickly capture market share before competitors respond. Which pricing strategy is being used?"
    )
    correct = (
        "Penetration pricing."
    )
    distractors = [
        "Price skimming (setting very high initial prices for elite early adopters).",
        "Prestige pricing (permanently setting exorbitant prices to signal exclusive luxury).",
        "Cost-plus pricing without any reference to competitive market conditions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="40_marketing_mix_pricing_strategies",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Penetration pricing sets an initially low price to penetrate the market rapidly, gain substantial market share, "
            "and establish brand loyalty. In contrast, price skimming charges a high price initially to skim maximum revenues from early adopters."
        ),
        diagram_svg=svg,
        hints=[
            "Notice the keywords: 'low introductory price' to 'rapidly capture market share'.",
            "This is the opposite of price skimming.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_penetration_pricing_with_price_skimming", "misidentifying_introductory_pricing_mechanisms"],
        difficulty="easy",
    )


def archetype_41_marketing_mix_place_and_distribution_channels(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Marketing", seed=seed)

    question_text = (
        f"{enterprise['name']} is designing its distribution network ('Place'). Which distribution channel represents "
        f"a direct distribution channel?"
    )
    correct = (
        "Manufacturer -> Direct online e-commerce website -> Final consumer."
    )
    distractors = [
        "Manufacturer -> National wholesaler -> Regional distributor -> Retail supermarket -> Final consumer.",
        "Manufacturer -> Commission sales agent -> Export trading house -> Hypermarket -> Final consumer.",
        "Manufacturer -> Government central buying agency -> Municipal warehouse -> Spaza shop -> Final consumer.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="41_marketing_mix_place_and_distribution_channels",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "A direct distribution channel (zero-level channel) involves selling directly from the producer to the consumer without intermediaries "
            "(e.g. factory shops, manufacturer e-commerce websites). Channels with wholesalers, agents, or retailers are indirect channels."
        ),
        diagram_svg=svg,
        hints=[
            "Direct distribution eliminates middlemen and intermediaries.",
            "Look for the channel where the manufacturer sells straight to the consumer.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_direct_and_indirect_distribution", "misidentifying_retail_intermediaries_as_direct_channels"],
        difficulty="easy",
    )


def archetype_42_marketing_mix_promotion_and_sales_mix(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Marketing", seed=seed)

    question_text = (
        f"The sales director at {enterprise['name']} is compiling the enterprise's promotion mix. "
        f"Which components make up the traditional promotional mix?"
    )
    correct = (
        "Advertising, personal selling, sales promotion, and public relations / publicity."
    )
    distractors = [
        "Issuing shares, calculating debenture yields, balancing cash ledgers, and liquidating assets.",
        "Procuring raw materials, maintaining conveyor motors, testing boiler steam valves, and scrap disposal.",
        "Conducting disciplinary tribunals, calculating overtime wages, checking time cards, and setting union dues.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="42_marketing_mix_promotion_and_sales_mix",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Promotion Mix consists of four core promotional tools: (1) Advertising (mass paid communication), "
            "(2) Personal Selling (direct face-to-face salesmanship), (3) Sales Promotion (short-term incentives like coupons and discounts), "
            "and (4) Public Relations / Publicity (building favorable stakeholder image)."
        ),
        diagram_svg=svg,
        hints=[
            "Promotion communicates product value and persuades buyers.",
            "Remember the four promotional pillars: advertising, sales promotion, personal selling, and publicity.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_promotion_mix_with_accounting_or_hr", "limiting_promotion_strictly_to_billboard_ads"],
        difficulty="medium",
    )


def archetype_43_target_market_segmentation_and_positioning(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_purchasing_production_marketing_loop_svg("Marketing", seed=seed)

    question_text = (
        f"{enterprise['name']} is dividing the overall market into distinct consumer groups based on geographic location, "
        f"age, income level, and lifestyle preferences. What marketing process is being executed?"
    )
    correct = (
        "Market segmentation."
    )
    distractors = [
        "Corporate liquidation.",
        "Forensic auditing.",
        "Collective bargaining arbitration.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="43_target_market_segmentation_and_positioning",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Market segmentation divides a heterogeneous broad market into distinct, homogeneous subgroups of buyers who share similar "
            "characteristics, needs, or purchasing behaviors (demographic, geographic, psychographic, and behavioral)."
        ),
        diagram_svg=svg,
        hints=[
            "Dividing a market into specific consumer groups is called segmentation.",
            "It allows tailored marketing mixes for specific target groups.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_segmentation_with_liquidation", "misinterpreting_target_market_analysis"],
        difficulty="easy",
    )


def archetype_44_human_resources_role_and_workforce_planning(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Human Resources", seed=seed)

    question_text = (
        f"The human resources director at {enterprise['name']} is conducting workforce planning. "
        f"What is the core strategic role of the Human Resources (HR) Function?"
    )
    correct = (
        "Acquiring, developing, motivating, and retaining qualified personnel to fulfill the organization's current and future operational requirements."
    )
    distractors = [
        "Specifying the chemical composition of raw plastics used in factory molding machines.",
        "Managing the company's foreign exchange currency forward contracts with commercial banks.",
        "Negotiating freight container maritime insurance tariffs with international shipping cartels.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="44_human_resources_role_and_workforce_planning",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Human Resources Function manages the people dimension of the enterprise: determining staffing needs, recruitment, "
            "selection, induction, training, performance management, fair remuneration, and labor relations compliance."
        ),
        diagram_svg=svg,
        hints=[
            "HR manages human capital and personnel in an enterprise.",
            "Focus on staffing, employee development, motivation, and retention.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_hr_with_technical_production", "conflating_hr_with_treasury_forex_trading"],
        difficulty="easy",
    )


def archetype_45_recruitment_internal_vs_external_methods(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Human Resources", seed=seed)

    question_text = (
        f"{enterprise['name']} has an open supervisory vacancy and decides to advertise it internally on company noticeboards "
        f"rather than in national newspapers. What is a key benefit of internal recruitment?"
    )
    correct = (
        "It boosts staff morale, reduces advertising costs, shortens onboarding time, and leverages known employee capabilities."
    )
    distractors = [
        "It guarantees that the enterprise never has to pay any salary or wages to the appointed supervisor.",
        "It automatically brings radical new outside industry expertise and competitor secrets into the firm.",
        "It eliminates all need for employment contracts and South African labour legislation compliance.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="45_recruitment_internal_vs_external_methods",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Internal recruitment motivates existing employees by providing clear career pathways, reduces hiring and advertising expenses, "
            "and lowers onboarding risks because the candidate's work ethic and organizational cultural fit are already proven."
        ),
        diagram_svg=svg,
        hints=[
            "Internal recruitment promotes from within the existing staff.",
            "Think about employee motivation, lower recruitment costs, and existing knowledge of the company.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["assuming_internal_recruitment_brings_radical_outside_ideas", "believing_internal_appointments_require_no_remuneration"],
        difficulty="medium",
    )


def archetype_46_selection_procedure_and_interviewing(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Human Resources", seed=seed)

    question_text = (
        f"{enterprise['name']} is processing {rng.randint(8, 15) * 10} job applications. "
        f"Which sequence accurately outlines the professional employee selection procedure?"
    )
    correct = (
        "Screen CVs against job specifications -> Compile shortlist -> Conduct structured interviews -> Perform reference/qualification checks -> Make formal job offer."
    )
    distractors = [
        "Make job offer -> Conduct interviews -> Compile shortlist -> Reject all applicants -> Request CVs.",
        "Perform background checks -> Reject shortlist -> Offer job to unlisted stranger -> Screen CVs six months later.",
        "Conduct structured interviews -> Throw away interview notes -> Appoint candidate via coin toss -> Compile job description.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="46_selection_procedure_and_interviewing",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The selection procedure follows a structured, fair process: (1) screening CVs/application forms against job specifications, "
            "(2) shortlisting top candidates, (3) conducting competency-based interviews/tests, (4) conducting reference and qualification checks, and (5) issuing the formal job offer."
        ),
        diagram_svg=svg,
        hints=[
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
            "Reference checks happen before the final contract offer.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["inverted_selection_procedure", "issuing_job_offers_prior_to_interviewing"],
        difficulty="medium",
    )


def archetype_47_employee_induction_and_onboarding(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Human Resources", seed=seed)

    question_text = (
        f"Newly hired technicians at {enterprise['name']} undergo a structured three-day induction program. "
        f"What is the primary objective of employee induction (onboarding)?"
    )
    correct = (
        "Familiarizing new employees with the business culture, company policies, workplace layout, and job duties to build confidence and reduce anxiety."
    )
    distractors = [
        "Subjecting new employees to humiliating hazing rituals to test their emotional resilience under pressure.",
        "Transferring company financial debts into the personal names of newly hired staff members.",
        "Testing whether employees can operate hazardous factory equipment without receiving any safety training.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="47_employee_induction_and_onboarding",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Induction (onboarding) integrates new employees into the organization: introducing them to colleagues, explaining enterprise policies "
            "and health/safety rules, familiarizing them with facilities, and easing transition anxiety to accelerate productivity."
        ),
        diagram_svg=svg,
        hints=[
            "Induction welcomes and guides newcomers during their first days.",
            "Think about learning company culture, workplace layout, and policies.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_induction_with_disciplinary_testing", "overlooking_psychological_benefits_of_onboarding"],
        difficulty="easy",
    )


def archetype_48_remuneration_systems_time_vs_piece_rate(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Human Resources", seed=seed)

    question_text = (
        f"{enterprise['name']} is evaluating compensation plans. Which statement correctly distinguishes between "
        f"a time-based remuneration system and a piece-rate remuneration system?"
    )
    correct = (
        "Time-based wages pay workers according to hours worked regardless of output; piece-rate wages pay workers according to the number of acceptable units produced."
    )
    distractors = [
        "Time-based wages pay workers in corporate shares; piece-rate wages pay workers exclusively in grocery supermarket vouchers.",
        "Piece-rate remuneration pays workers according to the total years they have lived in South Africa.",
        "Both systems are illegal under the Basic Conditions of Employment Act (BCEA) in South Africa.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="48_remuneration_systems_time_vs_piece_rate",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "Time-based pay calculates wages based on duration worked (e.g. hourly rate, monthly salary). "
            "Piece-rate pay compensates workers directly based on the physical volume of acceptable units produced, directly incentivizing high production speed."
        ),
        diagram_svg=svg,
        hints=[
            "Time-based = hours/days worked.",
            "Piece-rate = output/units produced.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["inverted_wage_definitions", "believing_piece_rate_is_unlawful_in_south_africa"],
        difficulty="easy",
    )


def archetype_49_south_african_labour_legislation_compliance(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("Human Resources", seed=seed)

    question_text = (
        f"The HR manager at {enterprise['name']} ensures that all employment contracts comply with South African labor legislation. "
        f"Which statute establishes minimum standards for working hours, overtime compensation, meal intervals, and annual leave?"
    )
    correct = (
        "The Basic Conditions of Employment Act (BCEA) 75 of 1997."
    )
    distractors = [
        "The National Credit Act (NCA) 34 of 2005.",
        "The South African Police Service Act 68 of 1995.",
        "The Close Corporations Act 69 of 1984.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="49_south_african_labour_legislation_compliance",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Basic Conditions of Employment Act (BCEA) sets minimum statutory terms for employment in South Africa: maximum 45-hour work weeks, "
            "overtime rates (1.5x normal wage), meal breaks, 21 consecutive days of annual leave, sick leave, and maternity leave."
        ),
        diagram_svg=svg,
        hints=[
            "Think of the primary labor law that sets baseline floor rules for working hours and leave.",
            "BCEA = Basic Conditions of Employment Act.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["confusing_bcea_with_nca_credit_legislation", "misattributing_employment_standards_to_corporate_acts"],
        difficulty="easy",
    )


def archetype_50_cross_functional_interdependence_and_synergy(seed: int = 101) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_FUNCTIONS_BANK)
    svg = build_eight_functions_radar_svg("General Management", seed=seed)

    question_text = (
        f"In a quarterly review at {enterprise['name']}, the CEO emphasizes breaking down departmental silos. "
        f"Which scenario illustrates essential cross-functional interdependence between business departments?"
    )
    correct = (
        "Marketing shares market demand forecasts with Purchasing and Production, while Finance allocates budget and HR recruits skilled machine operators to deliver the required output."
    )
    distractors = [
        "Purchasing buys raw materials in complete secrecy without informing Production of delivery dates or material specifications.",
        "Finance conceals the company's bank balances from all departments, forcing Production to halt manufacturing indefinitely.",
        "Marketing launches a nationwide promotional blitz for a product that Production has neither designed nor started manufacturing.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="50_cross_functional_interdependence_and_synergy",
        question_text=question_text,
        options=options,
        correct_answer=correct,
        explanation=(
            "No business function operates in isolation. Marketing's sales projections drive Purchasing's procurement schedules and Production's manufacturing plans, "
            "which in turn rely on Finance for capital liquidity and Human Resources for skilled labor. Cross-functional synergy is essential for organizational success."
        ),
        diagram_svg=svg,
        hints=[
            "Look for mutual coordination and information sharing across multiple departments.",
            "Consider how marketing, purchasing, production, finance, and HR depend on one another.",
            "Identify which of the eight business functions owns the specific operational, financial, HR, or marketing responsibility.",
        ],
        misconception_tags=["isolated_silo_mentality", "underestimating_cross_departmental_coordination"],
        difficulty="medium",
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_consumer_protection_act_fundamental_rights": archetype_26_consumer_protection_act_fundamental_rights,
    "27_consumer_protection_act_impact_on_marketing": archetype_27_consumer_protection_act_impact_on_marketing,
    "28_public_relations_function_corporate_image": archetype_28_public_relations_function_corporate_image,
    "29_internal_vs_external_public_relations": archetype_29_internal_vs_external_public_relations,
    "30_public_relations_methods_and_media_releases": archetype_30_public_relations_methods_and_media_releases,
    "31_sponsorships_and_corporate_social_investment": archetype_31_sponsorships_and_corporate_social_investment,
    "32_production_function_transformation_process": archetype_32_production_function_transformation_process,
    "33_production_systems_job_batch_and_mass": archetype_33_production_systems_job_batch_and_mass,
    "34_factory_layout_and_operational_efficiency": archetype_34_factory_layout_and_operational_efficiency,
    "35_production_unit_costing_and_break_even": archetype_35_production_unit_costing_and_break_even,
    "36_quality_control_and_sabs_standards": archetype_36_quality_control_and_sabs_standards,
    "37_workplace_safety_and_ohsa_compliance": archetype_37_workplace_safety_and_ohsa_compliance,
    "38_marketing_function_and_market_research": archetype_38_marketing_function_and_market_research,
    "39_marketing_mix_product_packaging_and_branding": archetype_39_marketing_mix_product_packaging_and_branding,
    "40_marketing_mix_pricing_strategies": archetype_40_marketing_mix_pricing_strategies,
    "41_marketing_mix_place_and_distribution_channels": archetype_41_marketing_mix_place_and_distribution_channels,
    "42_marketing_mix_promotion_and_sales_mix": archetype_42_marketing_mix_promotion_and_sales_mix,
    "43_target_market_segmentation_and_positioning": archetype_43_target_market_segmentation_and_positioning,
    "44_human_resources_role_and_workforce_planning": archetype_44_human_resources_role_and_workforce_planning,
    "45_recruitment_internal_vs_external_methods": archetype_45_recruitment_internal_vs_external_methods,
    "46_selection_procedure_and_interviewing": archetype_46_selection_procedure_and_interviewing,
    "47_employee_induction_and_onboarding": archetype_47_employee_induction_and_onboarding,
    "48_remuneration_systems_time_vs_piece_rate": archetype_48_remuneration_systems_time_vs_piece_rate,
    "49_south_african_labour_legislation_compliance": archetype_49_south_african_labour_legislation_compliance,
    "50_cross_functional_interdependence_and_synergy": archetype_50_cross_functional_interdependence_and_synergy,
}

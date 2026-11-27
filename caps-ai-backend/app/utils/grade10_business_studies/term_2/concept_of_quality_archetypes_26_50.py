"""Grade 10 Business Studies - Term 2 - Topic 12: The concept of quality.
Archetype builders 26 to 50.

Covers:
- General Management: Resource Allocation
- Production Function: Costing/Pricing, Machine Utilization, Systems (Mass/Batch/Jobbing), SABS Accreditation
- Marketing Function: Product Differentiation, Customer Feedback, Competitive Pricing, Market Share
- Public Relations Function: Reputation Defense, Media/Press Releases, CSI Alignment
- Purchasing Function: Bulk Discounts, Supplier Reliability, Inventory Stock Control, Timely Delivery
- Total Quality Management (TQM) Core Pillars: Customer Focus, Continuous Improvement (Kaizen), Employee Empowerment, Top Management Commitment
- Correlation Between Management Competence and Business Success
- SWOT Quality Diagnostics & Remedial Action Plans
- Master Quality Management Case

Strict adherence to:
- 6-Pillar Generator Contract
- 100% Deterministic Python execution (random.Random(seed))
- VECTOR_2D_OR_GRAPH policy
- Zero diagram description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_business_studies.term_2.concept_of_quality_common import (
    build_deming_pdca_cycle_svg,
    build_qc_vs_qa_continuum_svg,
    build_quality_indicators_matrix_svg,
    make_quality_question,
    pick_quality_enterprise,
)

# ---------------------------------------------------------------------------
# Archetype Builders 26 to 50
# ---------------------------------------------------------------------------

def build_26_quality_indicators_general_management_resource_allocation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the 8 business functions quality matrix. What is a key quality indicator of General Management "
        "regarding the allocation of resources across operational units?"
    )
    options = [
        "Ensuring that human, financial, physical, and technological resources are distributed equitably and effectively based on strategic priorities.",
        "Allocating 100% of the company's operating budget to executive entertainment while denying machinery maintenance funds.",
        "Refusing to provide employees with necessary safety tools and personal protective equipment.",
        "Operating without maintaining any physical asset inventory registers.",
    ]
    correct_idx = 0
    explanation = (
        "Effective resource allocation by general management ensures that every functional department possesses the tools, "
        "trained personnel, technology, and operating capital required to achieve its performance targets without bottlenecks."
    )
    marking_points = [
        "Identifies balanced and strategic resource allocation as an indicator of general management quality.",
        "Explains that providing adequate resources prevents operational bottlenecks across departments.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "GENERAL")

    return make_quality_question(
        subskill_id="26_quality_indicators_general_management_resource_allocation",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="neglecting_resource_allocation_in_management_quality",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_27_quality_indicators_production_costing_and_pricing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the 8 business functions quality matrix. Why is the precise calculation of unit production costs "
        "a critical quality indicator of the Production function?"
    )
    options = [
        "It enables accurate, competitive retail pricing that recovers costs, prevents inadvertent financial trading losses, and maximizes profit margins.",
        "It allows the enterprise to demand interest-free loans from international monetary organizations.",
        "It guarantees that factory workers will never request cost-of-living salary increases.",
        "It exempts the company from purchasing commercial fire insurance policies.",
    ]
    correct_idx = 0
    explanation = (
        "Accurate cost accounting in production (direct material, direct labor, factory overheads) provides the essential basis "
        "for profitable pricing. Flawed costing leads to either underpricing (incurring losses) or overpricing (losing market share)."
    )
    marking_points = [
        "Identifies accurate calculation of production unit costs as a vital production indicator.",
        "Explains that precise costing ensures sustainable pricing and protects profitability.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PRODUCTION")

    return make_quality_question(
        subskill_id="27_quality_indicators_production_costing_and_pricing",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_accurate_costing_in_production",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_28_quality_indicators_production_machine_utilization(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does implementing scheduled preventative maintenance and achieving optimal machine utilization indicate quality "
        "in the Production function?"
    )
    options = [
        "It prevents unexpected mechanical breakdowns, minimizes factory idle time, prolongs equipment lifespan, and keeps unit overhead low.",
        "It allows factory operators to run machines beyond safety thresholds until engines explode.",
        "It legally forces commercial electricity suppliers to cut tariffs by 80%.",
        "It replaces the need to employ qualified technical machine operators.",
    ]
    correct_idx = 0
    explanation = (
        "Optimal machine utilization through preventative maintenance maximizes productive capacity, avoids costly unplanned downtime, "
        "protects worker safety, and dilutes fixed overhead expenses across a higher volume of output."
    )
    marking_points = [
        "Links scheduled preventative maintenance to optimal machine utilization and reduced downtime.",
        "Explains how avoiding breakdowns dilutes fixed overhead and lowers unit production cost.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PRODUCTION")

    return make_quality_question(
        subskill_id="28_quality_indicators_production_machine_utilization",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="ignoring_preventative_maintenance_in_production_quality",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_29_quality_indicators_production_systems_mass_batch_jobbing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "A boutique furniture enterprise designs custom-made, one-of-a-kind hardwood dining tables tailored to individual customer specifications. "
        "Which production system should the production manager select to ensure high-quality execution?"
    )
    options = [
        "Jobbing production.",
        "Continuous mass assembly-line production.",
        "Batch manufacturing of identical standardized units.",
        "Uncontrolled informal fabrication.",
    ]
    correct_idx = 0
    explanation = (
        "Jobbing production involves manufacturing customized, one-off products tailored to unique customer specifications. "
        "In contrast, batch production produces groups of similar items, and mass production manufactures large volumes of identical goods."
    )
    marking_points = [
        "Selects jobbing production for custom-tailored, one-off furniture pieces.",
        "Contrasts jobbing production with batch and mass continuous assembly systems.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PRODUCTION")

    return make_quality_question(
        subskill_id="29_quality_indicators_production_systems_mass_batch_jobbing",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misclassifying_production_systems_for_custom_goods",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Applying",
    )


def build_30_quality_indicators_production_sabs_accreditation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_quality_enterprise(rng)

    prompt = (
        f"Why is obtaining formal SABS accreditation a paramount quality indicator for a South African manufacturer "
        f"such as {ent['name']} producing {ent['product']}?"
    )
    options = [
        "It provides verified third-party proof that manufacturing processes and products comply with national safety, health, and engineering standards.",
        "It exempts the factory from paying municipal water and refuse collection tariffs.",
        "It eliminates all competition by making it illegal for any rival firm to sell similar products.",
        "It allows the enterprise to sell goods without issuing sales receipts to consumers.",
    ]
    correct_idx = 0
    explanation = (
        "SABS certification proves that production adheres to rigorous technical specifications, ensuring reliability and consumer safety, "
        "and is often a mandatory legal requirement for government tenders and institutional supply contracts."
    )
    marking_points = [
        "Identifies SABS accreditation as verified proof of compliance with national standards.",
        "Highlights its significance in building consumer confidence and securing commercial tenders.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PRODUCTION")

    return make_quality_question(
        subskill_id="30_quality_indicators_production_sabs_accreditation",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_sabs_accreditation_in_manufacturing",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_31_quality_indicators_marketing_product_differentiation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the 8 business functions quality matrix. What is a key quality indicator of the Marketing function "
        "regarding product positioning in crowded consumer markets?"
    )
    options = [
        "Successfully differentiating products by highlighting unique, superior features that offer authentic, distinct value to target consumers.",
        "Copying competitor packaging exactly to deceive buyers into purchasing the wrong brand.",
        "Ceasing all product distribution and selling items exclusively through closed employee raffles.",
        "Refusing to disclose the retail price of goods until after customers have made payment.",
    ]
    correct_idx = 0
    explanation = (
        "A quality marketing department creates clear product differentiation (superior quality, distinctive styling, eco-friendly materials, "
        "better service) so customers perceive tangible value compared to rival offerings."
    )
    marking_points = [
        "Identifies product differentiation as a vital marketing quality indicator.",
        "Explains that communicating distinctive value strengthens market positioning.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "MARKETING")

    return make_quality_question(
        subskill_id="31_quality_indicators_marketing_product_differentiation",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_differentiation_with_deceptive_imitation",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_32_quality_indicators_marketing_customer_feedback(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why is establishing responsive customer communication channels and actively gathering consumer feedback "
        "a critical quality indicator of the Marketing function?"
    )
    options = [
        "It provides real-time intelligence on customer satisfaction and product defects, enabling rapid remediation and product enhancements.",
        "It allows the marketing department to identify customers who should be sued for expressing dissatisfaction.",
        "It eliminates the need for the production department to maintain quality control standards.",
        "It automatically doubles the company's annual gross profit without increasing sales volume.",
    ]
    correct_idx = 0
    explanation = (
        "Active feedback loops (surveys, review platforms, customer service hotlines) inform the business about changing consumer needs "
        "and emerging flaws, driving continuous product and service refinement."
    )
    marking_points = [
        "Explains that customer feedback loops provide essential intelligence for continuous improvement.",
        "Highlights the marketing role in capturing customer expectations and resolving dissatisfaction.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "MARKETING")

    return make_quality_question(
        subskill_id="32_quality_indicators_marketing_customer_feedback",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="viewing_customer_feedback_as_unnecessary_administrative_burden",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_33_quality_indicators_marketing_competitive_pricing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does deploying effective pricing techniques demonstrate high quality within the Marketing function?"
    )
    options = [
        "By setting prices that balance customer perceived value and market competitiveness while securing healthy profit margins for the enterprise.",
        "By arbitrarily charging ten times the product's value to exploit low-income township communities.",
        "By selling goods permanently below raw material cost until the enterprise becomes insolvent.",
        "By colluding with industry competitors in unlawful price-fixing cartels banned under the Competition Act.",
    ]
    correct_idx = 0
    explanation = (
        "Quality pricing strategies (penetration, skimming, value-based) reflect deep market analysis, aligning the price with customer "
        "willingness-to-pay and competitor pricing while ensuring the enterprise covers costs and earns a fair return."
    )
    marking_points = [
        "Identifies value-aligned, competitive pricing as an indicator of marketing quality.",
        "Emphasizes balancing profitability with consumer perceived value and market fairness.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "MARKETING")

    return make_quality_question(
        subskill_id="33_quality_indicators_marketing_competitive_pricing",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="advocating_unlawful_collusion_or_destructive_pricing",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_34_quality_indicators_marketing_market_share_growth(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does sustained growth in market share reflect overall excellence in the Marketing function?"
    )
    options = [
        "It demonstrates that marketing campaigns successfully attract new customers, build brand awareness, and retain existing buyers against rivals.",
        "It indicates that the business has bribed government officials to grant it a regional monopoly.",
        "It proves that the company has forced all local retailers to stock only its branded inventory.",
        "It guarantees that the enterprise is permanently protected from economic recessions.",
    ]
    correct_idx = 0
    explanation = (
        "Market share expansion is tangible proof of effective marketing: products meet needs, promotions resonate with consumers, "
        "pricing is competitive, and distribution channels ensure product accessibility across target territories."
    )
    marking_points = [
        "Identifies market share growth as a key indicator of marketing effectiveness.",
        "Explains that growing market share reflects customer acquisition, brand awareness, and retention.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "MARKETING")

    return make_quality_question(
        subskill_id="34_quality_indicators_marketing_market_share_growth",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misinterpreting_market_share_drivers",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_35_quality_indicators_public_relations_reputation_defense(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the 8 business functions quality matrix. When a product defect triggers negative media publicity, "
        "what is a hallmark quality indicator of the Public Relations (PR) function?"
    )
    options = [
        "Responding promptly, transparently, and professionally to acknowledge concerns, provide factual updates, and outline corrective actions.",
        "Denying all responsibility, threatening journalists with physical harm, and deleting customer complaints from social media.",
        "Shutting down all company communication channels and refusing to speak to regulators.",
        "Blaming lower-level factory shift workers publicly to protect senior executive reputations.",
    ]
    correct_idx = 0
    explanation = (
        "Crisis management in PR requires prompt, honest, and empathetic communication. Transparently addressing issues, "
        "taking responsibility, and detailing remedies diffuses anger, preserves brand credibility, and restores public trust."
    )
    marking_points = [
        "Identifies prompt, transparent crisis communication as a core PR quality indicator.",
        "Highlights the importance of acknowledging issues and communicating corrective remediation.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PR")

    return make_quality_question(
        subskill_id="35_quality_indicators_public_relations_reputation_defense",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="advocating_defensive_denial_in_pr_crises",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_36_quality_indicators_public_relations_press_releases(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does issuing regular, factual, and positive press releases demonstrate quality within the Public Relations function?"
    )
    options = [
        "It keeps the public, media, and key stakeholders informed about corporate achievements, new innovations, and community investments.",
        "It eliminates the legal obligation for public companies to hold Annual General Meetings.",
        "It replaces the requirement to publish audited annual financial statements.",
        "It compels news publications to run free corporate advertisements on front pages.",
    ]
    correct_idx = 0
    explanation = (
        "Consistent, credible press releases build positive brand awareness, foster cooperative media relationships, and communicate "
        "company milestones, corporate social responsibility, and strategic achievements to stakeholders."
    )
    marking_points = [
        "Identifies credible, proactive media communication as an indicator of PR quality.",
        "Explains that press releases build public goodwill and keep stakeholders informed.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PR")

    return make_quality_question(
        subskill_id="36_quality_indicators_public_relations_press_releases",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_press_releases_in_stakeholder_engagement",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_37_quality_indicators_public_relations_csi_alignment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why is implementing sustainable Corporate Social Investment (CSI) projects a critical quality indicator "
        "of the Public Relations function?"
    )
    options = [
        "It demonstrates responsible corporate citizenship, uplifts host communities, and earns authentic goodwill and social license to operate.",
        "It allows the business to legally avoid complying with the National Minimum Wage Act.",
        "It guarantees that commercial competitors will surrender their intellectual property rights.",
        "It entitles the company to receive free industrial water from municipal catchment dams.",
    ]
    correct_idx = 0
    explanation = (
        "High-quality PR aligns CSI with genuine community needs (education, healthcare, job skills). This builds authentic social capital, "
        "strengthens community relations, and enhances enterprise reputation as a caring corporate citizen."
    )
    marking_points = [
        "Links sustainable CSI projects to authentic social responsibility and community goodwill.",
        "Explains that community upliftment secures the enterprise's long-term social license to operate.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PR")

    return make_quality_question(
        subskill_id="37_quality_indicators_public_relations_csi_alignment",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="treating_csi_as_purely_cosmetic_marketing",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_38_quality_indicators_purchasing_bulk_discounts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the 8 business functions quality matrix. What is a key quality indicator of the Purchasing function "
        "when procuring raw materials and operational inventory?"
    )
    options = [
        "Negotiating volume bulk discounts and favorable credit terms with suppliers to minimize production input costs without sacrificing quality.",
        "Purchasing supplies exclusively from the most expensive retail convenience outlets.",
        "Ordering arbitrary quantities of materials without checking warehouse stock records.",
        "Refusing to sign supplier contracts or verify delivery notes.",
    ]
    correct_idx = 0
    explanation = (
        "A quality purchasing department leverages purchasing power to negotiate quantity discounts, trade credit, and delivery terms, "
        "lowering the cost of sales while ensuring inputs conform to rigorous technical standards."
    )
    marking_points = [
        "Identifies bulk discount negotiation and favorable credit terms as a purchasing quality indicator.",
        "Understands that reducing input costs directly enhances gross profit margins.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PURCHASING")

    return make_quality_question(
        subskill_id="38_quality_indicators_purchasing_bulk_discounts",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="neglecting_bulk_procurement_cost_advantages",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_39_quality_indicators_purchasing_supplier_reliability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why is selecting reliable, accredited suppliers who consistently provide superior inputs a paramount quality indicator "
        "of the Purchasing function?"
    )
    options = [
        "Because finished product quality depends directly on raw material quality; dependable suppliers prevent manufacturing disruptions and defects.",
        "Because reliable suppliers are legally required to pay the purchasing manager's personal mortgage.",
        "Because selecting accredited suppliers automatically eliminates all municipal tax obligations.",
        "Because suppliers are responsible for paying corporate income tax on behalf of the manufacturer.",
    ]
    correct_idx = 0
    explanation = (
        "Garbage in, garbage out: manufacturing excellence cannot be achieved with substandard inputs. Quality purchasing screens vendors "
        "for reliability, consistency, and compliance, ensuring raw materials meet exacting standards."
    )
    marking_points = [
        "Explains that finished product quality depends directly on raw material integrity.",
        "Highlights the role of supplier vetting in preventing production delays and defects.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PURCHASING")

    return make_quality_question(
        subskill_id="39_quality_indicators_purchasing_supplier_reliability",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="believing_purchasing_can_choose_cheapest_substandard_inputs",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_40_quality_indicators_purchasing_inventory_stock_control(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does maintaining optimal stock control levels (avoiding both overstocking and stockouts) demonstrate quality "
        "in the Purchasing function?"
    )
    options = [
        "It prevents capital tie-up, stock deterioration, and theft (overstocking) while ensuring production never halts due to material shortages (stockouts).",
        "It ensures that warehouses remain 100% empty so the company can sublease the floor space.",
        "It eliminates the need to record stock quantities in the periodic or perpetual inventory system.",
        "It allows the enterprise to sell damaged inventory at double the normal retail price.",
    ]
    correct_idx = 0
    explanation = (
        "Effective stock control maintains safety stock without excess holding costs. Overstocking ties up liquidity and risks obsolescence/spoilage, "
        "while understocking causes stockouts that paralyze production lines and disappoint clients."
    )
    marking_points = [
        "Explains the dual objective of stock control: preventing stockouts and avoiding overstocking.",
        "Highlights capital efficiency, reduced holding costs, and uninterrupted production flow.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PURCHASING")

    return make_quality_question(
        subskill_id="40_quality_indicators_purchasing_inventory_stock_control",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="overlooking_inventory_holding_costs_and_stockout_risks",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_41_quality_indicators_purchasing_timely_delivery(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What quality management procedures should the Purchasing function execute to guarantee that ordered materials "
        "arrive at the right time and right place?"
    )
    options = [
        "Place purchase orders timeously, conduct regular supplier follow-ups, and track logistics corridors to prevent delivery bottlenecks.",
        "Wait until machines run completely out of raw materials before telephoning suppliers.",
        "Instruct freight drivers to dump materials on random public highways.",
        "Order raw materials only once every five years to minimize administrative paperwork.",
    ]
    correct_idx = 0
    explanation = (
        "Timeous ordering, clear delivery schedules, and active logistics tracking ensure that raw materials arrive precisely when needed "
        "(just-in-time principles), preventing factory downtime and ensuring smooth production continuity."
    )
    marking_points = [
        "Identifies timeous order placement and proactive supplier follow-up as core quality practices.",
        "Explains that punctual delivery prevents factory downtime and production stoppages.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PURCHASING")

    return make_quality_question(
        subskill_id="41_quality_indicators_purchasing_timely_delivery",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_logistics_tracking_in_procurement",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_42_total_quality_management_customer_satisfaction_pillar(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the Deming PDCA cycle diagram. How does the 'Customer Satisfaction' pillar of Total Quality Management (TQM) "
        "guide everyday operational decisions?"
    )
    options = [
        "Every organizational process is aligned to exceed customer requirements, measuring success through customer retention, feedback, and loyalty.",
        "Management instructs employees to ignore customer complaints to protect corporate pride.",
        "Customer satisfaction is considered only during the final liquidation of an insolvent business.",
        "The enterprise forces customers to sign confidentiality waivers prohibiting negative product reviews.",
    ]
    correct_idx = 0
    explanation = (
        "Customer focus is the cornerstone of TQM. Quality is ultimately defined by the customer. "
        "All internal processes, product designs, and service touchpoints must be calibrated to meet or exceed customer expectations."
    )
    marking_points = [
        "Defines customer satisfaction as the central defining pillar of TQM.",
        "Explains that internal processes must be calibrated to exceed customer expectations.",
    ]
    diag = build_deming_pdca_cycle_svg(seed, "PLAN")

    return make_quality_question(
        subskill_id="42_total_quality_management_customer_satisfaction_pillar",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="treating_customer_satisfaction_as_secondary_in_tqm",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_43_total_quality_management_continuous_improvement_pillar(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the Deming PDCA cycle diagram. What is the fundamental premise of 'Continuous Improvement' (Kaizen) "
        "as a core pillar of Total Quality Management?"
    )
    options = [
        "Quality is not a one-time static destination, but an ongoing incremental journey of refining processes, reducing waste, and upgrading performance.",
        "Once a factory achieves SABS accreditation, all quality checks must be permanently dismantled.",
        "Continuous improvement requires changing the corporate logo every week without touching manufacturing systems.",
        "Improvement is only necessary when a business faces severe bankruptcy litigation.",
    ]
    correct_idx = 0
    explanation = (
        "Continuous improvement (Kaizen) assumes processes can always be improved. It encourages small, ongoing incremental enhancements "
        "across all departments, eliminating inefficiency, reducing cycle times, and steadily raising standards."
    )
    marking_points = [
        "Defines continuous improvement (Kaizen) as an endless cycle of incremental refinement.",
        "Contrasts continuous improvement with static, one-time quality interventions.",
    ]
    diag = build_deming_pdca_cycle_svg(seed, "ACT")

    return make_quality_question(
        subskill_id="43_total_quality_management_continuous_improvement_pillar",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="viewing_quality_as_a_one_off_static_achievement",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_44_total_quality_management_employee_empowerment_pillar(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does 'Employee Empowerment' (such as establishing voluntary Quality Circles) drive Total Quality Management "
        "on the factory floor?"
    )
    options = [
        "Frontline workers are trained and authorized to identify operational defects, propose remedies, and halt production lines if quality is compromised.",
        "Employees are granted the power to set their own salaries without executive approval.",
        "Workers are permitted to ignore safety protocols and work without personal protective equipment.",
        "Employees are assigned the responsibility of auditing international commercial banks.",
    ]
    correct_idx = 0
    explanation = (
        "TQM empowers frontline workers who work closest to the product. Quality circles allow workers to analyze problems, "
        "propose fixes, and stop production when flaws arise, creating a proactive, collective quality culture."
    )
    marking_points = [
        "Explains that employee empowerment authorizes frontline workers to solve problems and halt flawed lines.",
        "Defines Quality Circles as collaborative employee groups diagnosing and resolving quality issues.",
    ]
    diag = build_deming_pdca_cycle_svg(seed, "DO")

    return make_quality_question(
        subskill_id="44_total_quality_management_employee_empowerment_pillar",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_employee_empowerment_in_tqm",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_45_total_quality_management_top_management_commitment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why is visible 'Top Management Commitment' recognized as the absolute foundation for successful TQM implementation?"
    )
    options = [
        "Without executive leadership championing quality, allocating funding, modeling standards, and rewarding excellence, quality programs fail.",
        "Because executive managers are legally required to personally inspect every retail item sold.",
        "Because top management commitment eliminates all corporate income tax liabilities owed to SARS.",
        "Because senior executives are the only individuals permitted to speak to customers.",
    ]
    correct_idx = 0
    explanation = (
        "TQM cannot succeed as a mere slogan. Top leadership must provide active sponsorship, allocate necessary capital, "
        "integrate quality into strategic KPIs, and demonstrate consistent personal commitment to quality excellence."
    )
    marking_points = [
        "Identifies top management commitment as the indispensable driver of organizational quality culture.",
        "Highlights the executive role in allocating resources, setting strategic vision, and modeling standards.",
    ]
    diag = build_deming_pdca_cycle_svg(seed, "PLAN")

    return make_quality_question(
        subskill_id="45_total_quality_management_top_management_commitment",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="delegating_tqm_entirely_to_junior_staff_without_leadership",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_46_correlation_management_competence_and_business_success(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What direct correlation exists between managerial decision-making competence and the commercial success "
        "of a South African enterprise?"
    )
    options = [
        "Competent management makes informed, timely decisions and inspires employee productivity, whereas ineffective leadership causes operational paralysis and failure.",
        "Managerial competence has zero impact on commercial success because business profitability is dictated solely by random luck.",
        "Competent managers are legally permitted to operate without registering their companies with CIPC.",
        "Ineffective management automatically qualifies a business to receive non-repayable sovereign state subsidies.",
    ]
    correct_idx = 0
    explanation = (
        "Management is the brain of the enterprise. Sound decision-making, clear vision, effective motivation, and structured problem-solving "
        "directly drive productivity, customer satisfaction, and commercial success. Poor leadership causes demotivation, waste, and insolvency."
    )
    marking_points = [
        "Articulates the direct positive correlation between managerial competence and business success.",
        "Explains that sound decision-making and motivation drive productivity, while poor management causes decline.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "GENERAL")

    return make_quality_question(
        subskill_id="46_correlation_management_competence_and_business_success",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="denying_the_causal_link_between_leadership_and_enterprise_performance",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_47_evaluating_internal_quality_strengths_and_weaknesses(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_quality_enterprise(rng)

    prompt = (
        f"A quality audit at {ent['name']} reveals modern SABS-certified machinery (strength) alongside high employee absenteeism "
        "and frequent supplier delivery delays (weaknesses). What strategic remediation should management execute?"
    )
    options = [
        "Leverage automated machine capacity while addressing absenteeism through HR incentive programs and vetting alternative, reliable purchasing suppliers.",
        "Sell the modern machinery immediately and rely exclusively on manual hand labor.",
        "Ignore the supplier delivery delays and blame retail customers for ordering too many goods.",
        "Close the business permanently and declare liquidation without investigating causes.",
    ]
    correct_idx = 0
    explanation = (
        "Strategic quality management analyzes internal strengths and weaknesses. Management builds on technical strengths (certified machines) "
        "while remedying functional weaknesses (HR employee motivation, purchasing supplier reliability) to restore balanced performance."
    )
    marking_points = [
        "Evaluates internal quality audit findings (strengths vs weaknesses).",
        "Formulates balanced remedial strategies addressing HR and purchasing bottlenecks.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PRODUCTION")

    return make_quality_question(
        subskill_id="47_evaluating_internal_quality_strengths_and_weaknesses",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="failing_to_remediate_diagnosed_functional_weaknesses",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Evaluating",
    )


def build_48_comparative_matrix_quality_across_8_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the 8 business functions quality matrix. Which comparative statement accurately contrasts "
        "the quality focus of the Financial function with that of the Human Resources function?"
    )
    options = [
        "Finance focuses on optimal cost of capital, disciplined cash budgeting, and tax compliance; HR focuses on fair recruitment, competitive pay, and employee retention.",
        "Finance designs television commercials; HR negotiates raw material bulk supplier discounts.",
        "Finance manages factory machine maintenance; HR audits public company financial prospectuses.",
        "Finance deals with negative media publicity; HR calculates machine scrap and defect percentages.",
    ]
    correct_idx = 0
    explanation = (
        "Each function has distinct quality indicators. Finance manages liquidity, funding costs, and statutory tax compliance. "
        "HR manages talent acquisition, fair compensation, workplace relations, and staff retention."
    )
    marking_points = [
        "Contrasts the financial quality focus (budgeting, capital cost, tax) with HR focus (recruitment, pay, retention).",
        "Recognizes the division of specialized responsibilities across business functions.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "FIN")

    return make_quality_question(
        subskill_id="48_comparative_matrix_quality_across_8_functions",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_functional_responsibilities_across_departments",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_49_quality_turnaround_remediation_action_plan(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "An enterprise experiencing a 25% customer return rate due to manufacturing defects initiates a quality turnaround. "
        "Which structured sequence of actions will achieve a sustainable quality remediation?"
    )
    options = [
        "Transition from reactive final-product inspection (QC) to process-wide prevention (QA), train workers in TQM standards, and establish Deming PDCA feedback loops.",
        "Triple the retail selling price of all products and refuse to accept any returned merchandise.",
        "Fire all quality inspectors and run assembly lines twice as fast.",
        "Print deceptive SABS approval stickers and attach them to uninspected items.",
    ]
    correct_idx = 0
    explanation = (
        "Sustainable turnaround shifts the organizational mindset from defect detection (QC) to defect prevention (QA), "
        "empowers staff with TQM training, and institutionalizes Deming PDCA cycles to eliminate root causes."
    )
    marking_points = [
        "Outlines a structured turnaround: shifting from reactive QC to proactive QA.",
        "Integrates TQM training, employee empowerment, and iterative Deming PDCA cycles.",
    ]
    diag = build_deming_pdca_cycle_svg(seed, "DO")

    return make_quality_question(
        subskill_id="49_quality_turnaround_remediation_action_plan",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="relying_on_cosmetic_fixes_rather_than_root_cause_turnaround",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Evaluating",
    )


def build_50_quality_management_master_enterprise_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_quality_enterprise(rng)

    prompt = (
        f"As managing director of {ent['name']} in {ent['city']}, how should leadership holistically coordinate "
        f"the 8 business functions to uphold {ent['standard']} across all operations?"
    )
    options = [
        "Embed quality benchmarks into every function—from ethical procurement and calibrated production to skilled HR and transparent administration—guided by top management commitment to TQM.",
        "Rely solely on the marketing department to advertise high quality while ignoring manufacturing defects.",
        "Instruct the financial department to cancel all quality audits to artificially boost short-term quarterly cash flow.",
        "Assume quality will take care of itself without management direction or employee training.",
    ]
    correct_idx = 0
    explanation = (
        "True quality excellence requires total systemic integration. Every business function must achieve its specific quality indicators, "
        "bound together by executive leadership, customer-centric focus, and continuous improvement across the whole value chain."
    )
    marking_points = [
        "Synthesizes the complete Total Quality Management framework across all 8 business functions.",
        "Demonstrates that cross-functional alignment and executive leadership sustain verified standards.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "ALL")

    return make_quality_question(
        subskill_id="50_quality_management_master_enterprise_case",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="failing_to_integrate_quality_across_all_business_functions",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Evaluating",
    )


# ---------------------------------------------------------------------------
# Registry Map 26 to 50
# ---------------------------------------------------------------------------
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_quality_indicators_general_management_resource_allocation": build_26_quality_indicators_general_management_resource_allocation,
    "27_quality_indicators_production_costing_and_pricing": build_27_quality_indicators_production_costing_and_pricing,
    "28_quality_indicators_production_machine_utilization": build_28_quality_indicators_production_machine_utilization,
    "29_quality_indicators_production_systems_mass_batch_jobbing": build_29_quality_indicators_production_systems_mass_batch_jobbing,
    "30_quality_indicators_production_sabs_accreditation": build_30_quality_indicators_production_sabs_accreditation,
    "31_quality_indicators_marketing_product_differentiation": build_31_quality_indicators_marketing_product_differentiation,
    "32_quality_indicators_marketing_customer_feedback": build_32_quality_indicators_marketing_customer_feedback,
    "33_quality_indicators_marketing_competitive_pricing": build_33_quality_indicators_marketing_competitive_pricing,
    "34_quality_indicators_marketing_market_share_growth": build_34_quality_indicators_marketing_market_share_growth,
    "35_quality_indicators_public_relations_reputation_defense": build_35_quality_indicators_public_relations_reputation_defense,
    "36_quality_indicators_public_relations_press_releases": build_36_quality_indicators_public_relations_press_releases,
    "37_quality_indicators_public_relations_csi_alignment": build_37_quality_indicators_public_relations_csi_alignment,
    "38_quality_indicators_purchasing_bulk_discounts": build_38_quality_indicators_purchasing_bulk_discounts,
    "39_quality_indicators_purchasing_supplier_reliability": build_39_quality_indicators_purchasing_supplier_reliability,
    "40_quality_indicators_purchasing_inventory_stock_control": build_40_quality_indicators_purchasing_inventory_stock_control,
    "41_quality_indicators_purchasing_timely_delivery": build_41_quality_indicators_purchasing_timely_delivery,
    "42_total_quality_management_customer_satisfaction_pillar": build_42_total_quality_management_customer_satisfaction_pillar,
    "43_total_quality_management_continuous_improvement_pillar": build_43_total_quality_management_continuous_improvement_pillar,
    "44_total_quality_management_employee_empowerment_pillar": build_44_total_quality_management_employee_empowerment_pillar,
    "45_total_quality_management_top_management_commitment": build_45_total_quality_management_top_management_commitment,
    "46_correlation_management_competence_and_business_success": build_46_correlation_management_competence_and_business_success,
    "47_evaluating_internal_quality_strengths_and_weaknesses": build_47_evaluating_internal_quality_strengths_and_weaknesses,
    "48_comparative_matrix_quality_across_8_functions": build_48_comparative_matrix_quality_across_8_functions,
    "49_quality_turnaround_remediation_action_plan": build_49_quality_turnaround_remediation_action_plan,
    "50_quality_management_master_enterprise_case": build_50_quality_management_master_enterprise_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

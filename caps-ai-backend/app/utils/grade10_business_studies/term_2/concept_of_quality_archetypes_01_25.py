"""Grade 10 Business Studies - Term 2 - Topic 12: The concept of quality.
Archetype builders 01 to 25.

Covers:
- Meaning and nature of quality, quality control, quality assurance
- Contrast between Quality Control (QC) and Quality Assurance (QA)
- Total Quality Management (TQM) principles & Kaizen
- Commercial importance of quality (reputation, sales, waste elimination)
- Methods used to indicate quality: Trademarks, Samples, Grades, SABS Commercial Standards, ISO certification
- Deming PDCA Continuous Quality Cycle (Plan, Do, Check, Act)
- Functional Quality Indicators: Human Resources (Recruitment, Remuneration, Retention)
- Functional Quality Indicators: Administration (Data Storage, Fast Retrieval, Documented Systems)
- Functional Quality Indicators: Financial Function (Capital Cost, Budgeting, Surplus Investment, Tax Compliance)
- Functional Quality Indicators: General Management (Strategy, Ethical Leadership)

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
# Archetype Builders 01 to 25
# ---------------------------------------------------------------------------

def build_01_concept_of_quality_definition_and_nature(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_quality_enterprise(rng)

    prompt = (
        "In South African commercial management, which statement accurately defines the overarching concept of 'quality' "
        "in products and services?"
    )
    options = [
        "The capacity of goods and services to satisfy customer needs, expectations, and fitness for purpose on a continuous basis.",
        "The total physical weight and mass of inventory items stored in a commercial retail warehouse.",
        "The highest price that can be charged to consumers before government price regulators intervene.",
        "The legal registration number assigned to a proprietary limited company by the CIPC.",
    ]
    correct_idx = 0
    explanation = (
        "Quality refers to the features and characteristics of a product or service that meet customer requirements, "
        "deliver excellence, and reliably satisfy consumer expectations over time."
    )
    marking_points = [
        "Defines quality as satisfying customer expectations and fitness for purpose continuously.",
        "Understands that quality encompasses degree of excellence and compliance with customer requirements.",
    ]
    diag = build_qc_vs_qa_continuum_svg(seed, "DEFINITIONS")

    return make_quality_question(
        subskill_id="01_concept_of_quality_definition_and_nature",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_quality_definition",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_02_quality_control_definition_and_inspection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the quality continuum diagram. What is the defining procedural characteristic of 'Quality Control' (QC) "
        "in a manufacturing environment?"
    )
    options = [
        "Inspecting the finished final product at the end of production to verify that it conforms to predetermined technical standards.",
        "Providing ergonomic seating for administration clerks during customer service telephone calls.",
        "Negotiating long-term commercial lease agreements with shopping mall property managers.",
        "Calculating company income tax liabilities payable to the South African Revenue Service.",
    ]
    correct_idx = 0
    explanation = (
        "Quality Control is a reactive, output-focused process where finished goods are inspected and tested against set specifications "
        "after manufacturing, identifying and rejecting defects before they reach customers."
    )
    marking_points = [
        "Defines Quality Control as inspection of the final finished product.",
        "Highlights that QC tests output against specifications to filter out defective items.",
    ]
    diag = build_qc_vs_qa_continuum_svg(seed, "QC")

    return make_quality_question(
        subskill_id="02_quality_control_definition_and_inspection",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_quality_control_with_general_management",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_03_quality_assurance_definition_prevention_focus(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the quality continuum diagram. How does 'Quality Assurance' (QA) operate during manufacturing "
        "to guarantee product excellence?"
    )
    options = [
        "It carries out continuous inspections during and throughout production, designing processes to get it right the first time and prevent defects.",
        "It inspects products only after customers have purchased and returned defective goods.",
        "It focuses exclusively on advertising finished goods on nationwide television networks.",
        "It eliminates all machine maintenance protocols to maximize short-term production speed.",
    ]
    correct_idx = 0
    explanation = (
        "Quality Assurance is proactive and process-driven. It builds quality into every stage of production—from raw material sourcing "
        "through assembly—ensuring processes are calibrated to 'get it right first time' and prevent defects."
    )
    marking_points = [
        "Defines Quality Assurance as process-wide inspection during all production stages.",
        "Emphasizes the core objective: defect prevention and getting it right the first time.",
    ]
    diag = build_qc_vs_qa_continuum_svg(seed, "QA")

    return make_quality_question(
        subskill_id="03_quality_assurance_definition_prevention_focus",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_quality_assurance_proactive_nature",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_04_quality_control_vs_quality_assurance_contrast(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the quality continuum diagram. Which statement accurately contrasts Quality Control (QC) with Quality Assurance (QA)?"
    )
    options = [
        "QC is reactive and inspects the final output after production, while QA is proactive and prevents defects during every operational stage.",
        "QC is applied only in service businesses, while QA is restricted to agricultural fruit farms.",
        "QC requires SABS commercial approval, while QA is illegal under the South African Consumer Protection Act.",
        "QC is executed by external customers, while QA is managed exclusively by trade union shop stewards.",
    ]
    correct_idx = 0
    explanation = (
        "Quality Control focuses on defect detection after manufacturing (reactive inspection of final products). "
        "Quality Assurance focuses on defect prevention during production (proactive process design and calibration)."
    )
    marking_points = [
        "Contrasts QC (reactive, final product, detection) with QA (proactive, process-wide, prevention).",
        "Distinguishes timing: after production (QC) versus during and after every operational step (QA).",
    ]
    diag = build_qc_vs_qa_continuum_svg(seed, "COMPARISON")

    return make_quality_question(
        subskill_id="04_quality_control_vs_quality_assurance_contrast",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="inverting_qc_and_qa_distinctions",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_05_quality_management_total_quality_framework(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is the comprehensive scope and operational philosophy of 'Total Quality Management' (TQM) "
        "within a commercial enterprise?"
    )
    options = [
        "An organization-wide management approach where every employee and department commits to continuous improvement and total customer satisfaction.",
        "A system where only the chief financial officer is held accountable for product quality.",
        "A one-time inspection conducted once every ten years by the Department of Trade and Industry.",
        "An automated computer program that prevents customers from returning damaged goods.",
    ]
    correct_idx = 0
    explanation = (
        "Total Quality Management (TQM) is an integrated, enterprise-wide philosophy that mobilizes all functions and employees "
        "to continuously improve processes, products, and services to satisfy internal and external customer expectations."
    )
    marking_points = [
        "Defines TQM as an integrated, enterprise-wide quality commitment.",
        "Highlights key pillars: customer satisfaction, continuous improvement (Kaizen), and employee involvement.",
    ]
    diag = build_deming_pdca_cycle_svg(seed, "TQM")

    return make_quality_question(
        subskill_id="05_quality_management_total_quality_framework",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="limiting_tqm_to_isolated_departments",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_06_importance_of_quality_reputation_and_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_quality_enterprise(rng)

    prompt = (
        f"How does consistently delivering high-quality {ent['product']} directly stimulate commercial growth "
        f"and profitability for {ent['name']}?"
    )
    options = [
        "It enhances brand reputation, attracts customer loyalty, justifies premium pricing, and fuels word-of-mouth market expansion.",
        "It guarantees that commercial competitors will voluntarily close their factories.",
        "It eliminates all requirements to submit annual employment equity reports to the Department of Labour.",
        "It forces suppliers to deliver all raw materials free of charge.",
    ]
    correct_idx = 0
    explanation = (
        "High quality builds brand equity, secures repeat purchases from satisfied customers, commands favorable pricing, "
        "and lowers customer acquisition costs, leading to sustained revenue and market share growth."
    )
    marking_points = [
        "Links consistent quality to enhanced brand reputation and customer loyalty.",
        "Explains how quality sustains pricing power, sales volume, and long-term profitability.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "MARKETING")

    return make_quality_question(
        subskill_id="06_importance_of_quality_reputation_and_sales",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="overstating_unrealistic_legal_privileges_of_quality",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_07_importance_of_quality_cost_reduction_wastage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why does implementing rigorous quality management actually decrease overall operating costs "
        "contrary to the misconception that quality is always expensive?"
    )
    options = [
        "It minimizes scrap, eliminates costly rework, reduces warranty claims, and prevents expensive customer compensation payouts.",
        "It allows the enterprise to cease paying statutory municipal property rates.",
        "It enables the enterprise to dismiss all machine maintenance technicians.",
        "It allows the business to replace skilled artisans with unpaid child laborers.",
    ]
    correct_idx = 0
    explanation = (
        "The 'cost of poor quality' (scrap, customer returns, rework, legal claims, lost reputation) far exceeds the cost of prevention. "
        "By doing things right the first time, wastage is minimized and operational cost per unit drops."
    )
    marking_points = [
        "Explains that preventing defects reduces scrap, rework, and warranty liabilities.",
        "Demonstrates understanding that quality assurance lowers total cost of production.",
    ]
    diag = build_deming_pdca_cycle_svg(seed, "CHECK")

    return make_quality_question(
        subskill_id="07_importance_of_quality_cost_reduction_wastage",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="believing_higher_quality_inevitably_increases_operating_costs",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_08_methods_indicating_quality_trademarks_brands(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How do registered Trademarks (distinctive brand names, logos, or slogans) serve as an indicator "
        "of product quality in competitive consumer markets?"
    )
    options = [
        "They signal a consistent standard of excellence and build trust, enabling consumers to instantly identify reputable manufacturers.",
        "They legally permit manufacturers to sell expired perishable food items without health warnings.",
        "They exempt businesses from paying value-added tax to the South African Revenue Service.",
        "They grant companies the right to seize competitor inventory without a court order.",
    ]
    correct_idx = 0
    explanation = (
        "Trademarks symbolize brand reputation and consistent quality. Consumers use trademarks as trusted visual shortcuts, "
        "associating the registered mark with proven reliability and customer satisfaction."
    )
    marking_points = [
        "Identifies trademarks as markers of consistent brand quality and consumer trust.",
        "Explains how brand recognition reduces purchase risk for buyers.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "MARKETING")

    return make_quality_question(
        subskill_id="08_methods_indicating_quality_trademarks_brands",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_trademark_quality_signaling",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_09_methods_indicating_quality_samples_and_trials(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "In South African retail and wholesale trade, how does distributing 'Samples' indicate quality "
        "and influence purchasing decisions?"
    )
    options = [
        "It provides customers with a miniature or trial version of the actual product to physically inspect and evaluate before purchasing in bulk.",
        "It forces customers to sign a binding debt contract agreeing to buy entire warehouse consignments.",
        "It allows manufacturers to dispose of toxic industrial waste legally in municipal suburbs.",
        "It transfers ownership of the retail store to the customer who receives the sample.",
    ]
    correct_idx = 0
    explanation = (
        "Samples allow prospective buyers to verify texture, taste, durability, or performance firsthand. "
        "Providing high-quality samples builds buyer confidence that full-sized or bulk orders will match the same standard."
    )
    marking_points = [
        "Defines samples as trial products allowing tangible customer evaluation.",
        "Explains how sampling reduces buyer risk and demonstrates product quality.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "MARKETING")

    return make_quality_question(
        subskill_id="09_methods_indicating_quality_samples_and_trials",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misinterpreting_sample_distribution_purpose",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_10_methods_indicating_quality_grades_classification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How is 'Grading' systematically applied to classify agricultural commodities and industrial materials "
        "according to quality tiers in South Africa?"
    )
    options = [
        "Products are ranked and sorted into standardized categories (e.g. Grade A meat, Choice grade fruit) based on uniform quality criteria.",
        "Employees are assigned school grades to determine their monthly overtime rates.",
        "Companies are graded on how many directors belong to local sporting clubs.",
        "Retail stores are graded according to the color of their storefront paint.",
    ]
    correct_idx = 0
    explanation = (
        "Grading sorts products into uniform quality bands (e.g. Grade 1, Extra Choice, Standard) based on measurable attributes "
        "like size, freshness, purity, and defect count, allowing transparent market pricing and buyer trust."
    )
    marking_points = [
        "Defines grading as sorting products into standardized quality tiers.",
        "Gives examples of agricultural and commodity grading (Grade A, Choice grade).",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PRODUCTION")

    return make_quality_question(
        subskill_id="10_methods_indicating_quality_grades_classification",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_commodity_grading_with_academic_grades",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_11_methods_indicating_quality_sabs_commercial_standards(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is the statutory role of the South African Bureau of Standards (SABS) in certifying product quality, "
        "and what does the SABS mark of approval signify to consumers?"
    )
    options = [
        "SABS establishes national standards; its mark certifies that products have been rigorously tested and comply with safety and quality specifications.",
        "SABS is a commercial bank that provides unsecured micro-loans to informal street vendors.",
        "SABS is an advertising agency that designs logos for luxury vehicle manufacturers.",
        "SABS is a municipal department that collects water and electricity rates from homeowners.",
    ]
    correct_idx = 0
    explanation = (
        "The SABS (South African Bureau of Standards) is the national statutory body that develops quality and safety specifications. "
        "The SABS stamp of approval assures consumers that the product meets rigorous national health, safety, and durability standards."
    )
    marking_points = [
        "Identifies SABS as the South African Bureau of Standards responsible for national quality standards.",
        "Explains that the SABS mark assures compliance with verified safety and durability specifications.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "PRODUCTION")

    return make_quality_question(
        subskill_id="11_methods_indicating_quality_sabs_commercial_standards",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_sabs_certification_role",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_12_iso_standards_and_international_certification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why do South African exporters seek International Organization for Standardization (ISO) certification "
        "(such as ISO 9001 for quality management systems)?"
    )
    options = [
        "It provides globally recognized proof of disciplined quality management systems, unlocking international trade markets and foreign corporate contracts.",
        "It exempts South African exporters from paying shipping freight tariffs across international maritime borders.",
        "It allows South African companies to print foreign currency notes in their local offices.",
        "It grants executive directors diplomatic immunity while traveling abroad.",
    ]
    correct_idx = 0
    explanation = (
        "ISO 9001 certification demonstrates that an organization adheres to rigorous international quality management protocols. "
        "Global buyers and multinational supply chains often require ISO certification as a prerequisite for commercial contracts."
    )
    marking_points = [
        "Explains that ISO certification provides globally recognized proof of quality systems.",
        "Highlights its essential role in facilitating export trade and securing international contracts.",
    ]
    diag = build_deming_pdca_cycle_svg(seed, "PLAN")

    return make_quality_question(
        subskill_id="12_iso_standards_and_international_certification",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_iso_certification_for_exporters",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Understanding",
    )


def build_13_deming_cycle_pdca_continuous_improvement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the Deming PDCA cycle diagram. What is the logical operational sequence of the four stages "
        "in W. Edwards Deming's continuous quality improvement loop?"
    )
    options = [
        "Plan (define standards and targets) -> Do (execute small-scale trials) -> Check (audit and measure results) -> Act (standardize successful practices).",
        "Produce (manufacture items) -> Discount (lower prices) -> Cancel (stop operations) -> Advertise (run television campaigns).",
        "Purchase (buy supplies) -> Distribute (ship goods) -> Claim (file lawsuits) -> Borrow (take bank loans).",
        "Promote (advertise) -> Demand (force sales) -> Calculate (count money) -> Audit (file tax returns).",
    ]
    correct_idx = 0
    explanation = (
        "Deming's PDCA cycle operates in an endless feedback loop: Plan (establish objectives), Do (implement changes on a pilot scale), "
        "Check (monitor and measure outcomes against targets), and Act (standardize proven gains and restart the cycle)."
    )
    marking_points = [
        "Outlines the correct four stages of Deming's cycle: Plan, Do, Check, Act.",
        "Explains that PDCA drives iterative, continuous quality improvement (Kaizen).",
    ]
    diag = build_deming_pdca_cycle_svg(seed, "PLAN")

    return make_quality_question(
        subskill_id="13_deming_cycle_pdca_continuous_improvement",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misordering_deming_pdca_cycle_phases",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_14_quality_indicators_human_resources_recruitment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the 8 business functions quality matrix. What is a key quality indicator of an effective "
        "Human Resources (HR) recruitment and selection policy?"
    )
    options = [
        "Implementing a fair, equitable, and transparent selection process that consistently attracts top-tier, skilled candidates aligned with job requirements.",
        "Hiring only family members of senior directors regardless of their technical qualifications.",
        "Conducting zero interviews and selecting job applicants by drawing lottery numbers from a hat.",
        "Forbidding prospective candidates from asking questions about their employment contracts.",
    ]
    correct_idx = 0
    explanation = (
        "A quality HR function uses structured job specifications, competitive advertising, and objective recruitment criteria "
        "to attract competent personnel, ensuring merit-based selection and high workforce capability."
    )
    marking_points = [
        "Identifies fair, objective, and merit-based recruitment as a core HR quality indicator.",
        "Highlights matching candidate competencies to specific job specifications.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "HR")

    return make_quality_question(
        subskill_id="14_quality_indicators_human_resources_recruitment",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="neglecting_merit_based_recruitment_standards",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_15_quality_indicators_human_resources_remuneration(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why is offering market-related compensation and performance-linked incentives considered a vital quality indicator "
        "of the Human Resources function?"
    )
    options = [
        "Fair, industry-aligned remuneration motivates employees, boosts labor productivity, and prevents skilled staff from defecting to competitors.",
        "It eliminates all payroll obligations under the Basic Conditions of Employment Act.",
        "It guarantees that employees will never take sick leave or family responsibility leave.",
        "It allows management to avoid providing safe working conditions on the factory floor.",
    ]
    correct_idx = 0
    explanation = (
        "Competitive salaries and performance incentives motivate workers, foster loyalty, enhance productivity, and enable the business "
        "to attract and retain high-performing talent in competitive labor markets."
    )
    marking_points = [
        "Links market-related pay and incentives to employee motivation and retention.",
        "Explains that fair remuneration protects against skilled staff attrition.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "HR")

    return make_quality_question(
        subskill_id="15_quality_indicators_human_resources_remuneration",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_remuneration_in_hr_quality",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_16_quality_indicators_human_resources_retention(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does maintaining a low employee turnover rate serve as a tangible indicator of quality "
        "in Human Resources management?"
    )
    options = [
        "It signals high employee job satisfaction, positive labor relations, reduced recruitment/training costs, and preserved institutional knowledge.",
        "It proves that the business operates without any disciplinary code or performance appraisals.",
        "It indicates that all employees have been legally forbidden from resigning under national emergency decrees.",
        "It guarantees that labor productivity will permanently remain stagnant.",
    ]
    correct_idx = 0
    explanation = (
        "Low staff turnover reflects good leadership, fair working conditions, and motivated staff. It avoids the recurring costs "
        "of advertising, onboarding, and training replacements while preserving valuable institutional expertise."
    )
    marking_points = [
        "Identifies low staff turnover as an indicator of positive workplace culture and sound HR leadership.",
        "Notes cost savings in recruitment and preservation of organizational skills.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "HR")

    return make_quality_question(
        subskill_id="16_quality_indicators_human_resources_retention",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="failing_to_recognize_turnover_as_a_quality_metric",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_17_quality_indicators_administration_data_storage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the 8 business functions quality matrix. What is a primary quality indicator of the Administration function "
        "regarding enterprise record-keeping and data storage?"
    )
    options = [
        "Collecting accurate, up-to-date data and storing all documentation securely and orderly using modern digital and physical filing systems.",
        "Storing confidential employee files in unlocked boxes on the sidewalk outside the office.",
        "Deleting all historical financial ledgers at the conclusion of every working week to save hard drive space.",
        "Writing business records exclusively in erasable pencil on discarded scrap paper.",
    ]
    correct_idx = 0
    explanation = (
        "Quality administration requires systematic, secure, and organized data management (cloud backups, encrypted databases, orderly archives) "
        "protecting institutional data integrity and complying with confidentiality laws (e.g. POPIA)."
    )
    marking_points = [
        "Identifies secure, orderly, and up-to-date data storage as an administrative quality indicator.",
        "Highlights the role of modern digital systems in safeguarding records.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "ADMIN")

    return make_quality_question(
        subskill_id="17_quality_indicators_administration_data_storage",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_data_security_in_administration",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_18_quality_indicators_administration_retrieval_speed(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why is the rapid retrieval of accurate documentation a critical quality indicator of the Administration function "
        "when executive management confronts urgent business decisions?"
    )
    options = [
        "Fast access to verified operational and financial data enables managers to make informed, timely decisions and respond promptly to client inquiries.",
        "It guarantees that commercial banks will waive all interest charges on company loans.",
        "It eliminates the need for general managers to attend scheduled board meetings.",
        "It prevents competitor businesses from hiring software programmers.",
    ]
    correct_idx = 0
    explanation = (
        "Information is a vital strategic asset. An efficient administration department provides reliable documentation on demand, "
        "preventing costly decision bottlenecks and ensuring swift customer service."
    )
    marking_points = [
        "Explains that rapid information retrieval enables timely, fact-based managerial decision-making.",
        "Highlights the administrative role in supporting operational speed and customer responsiveness.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "ADMIN")

    return make_quality_question(
        subskill_id="18_quality_indicators_administration_retrieval_speed",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="neglecting_retrieval_speed_in_administrative_efficacy",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_19_quality_indicators_administration_documented_systems(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What operational advantage is achieved when the Administration function fully documents all organizational systems, "
        "workflows, and Standard Operating Procedures (SOPs)?"
    )
    options = [
        "It ensures consistent process execution, simplifies staff training, minimizes operational errors, and preserves institutional memory during turnover.",
        "It legally forbids employees from taking sick leave or requesting annual vacation.",
        "It eliminates the need to pay wages to administrative support personnel.",
        "It forces suppliers to deliver goods at 90% below wholesale market prices.",
    ]
    correct_idx = 0
    explanation = (
        "Documenting standard operating procedures (SOPs) ensures consistency, guides new employees, eliminates ambiguity during handover, "
        "and ensures operations run smoothly even when key individuals are absent."
    )
    marking_points = [
        "Identifies SOP documentation as a foundation for consistent process execution and training.",
        "Highlights preservation of organizational workflow consistency and reduced operational errors.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "ADMIN")

    return make_quality_question(
        subskill_id="19_quality_indicators_administration_documented_systems",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_standard_operating_procedures",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_20_quality_indicators_financial_cost_of_capital(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the 8 business functions quality matrix. What is a key quality indicator of the Financial function "
        "when raising capital for enterprise expansion?"
    )
    options = [
        "Sourcing expansion capital from the most appropriate financial institutions at the lowest possible interest rates and borrowing costs.",
        "Borrowing money exclusively from informal loan sharks charging 50% monthly compounding interest.",
        "Spending all corporate cash reserves on executive luxury motor vehicles before securing project funding.",
        "Refusing to maintain records of loan repayment schedules or debt covenants.",
    ]
    correct_idx = 0
    explanation = (
        "A quality financial department analyzes capital structures and negotiates favorable loan terms, minimizing the weighted average "
        "cost of capital (WACC) and protecting business cash flow from excessive debt service burdens."
    )
    marking_points = [
        "Identifies sourcing capital at optimal rates and terms as a core financial quality indicator.",
        "Understands that minimizing borrowing costs protects net profitability and liquidity.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "FIN")

    return make_quality_question(
        subskill_id="20_quality_indicators_financial_cost_of_capital",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="ignoring_cost_of_capital_optimization",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_21_quality_indicators_financial_cash_budgeting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does compiling and strictly monitoring realistic cash budgets serve as a vital quality indicator "
        "of the Financial function?"
    )
    options = [
        "It ensures disciplined liquidity management, prevents financial waste, anticipates cash shortfalls early, and guarantees funds for planned activities.",
        "It guarantees that commercial suppliers will deliver materials without requiring payment invoices.",
        "It eliminates the statutory requirement to register employees for the Unemployment Insurance Fund (UIF).",
        "It allows the business to avoid filing tax returns with the South African Revenue Service.",
    ]
    correct_idx = 0
    explanation = (
        "A cash budget forecasts expected inflows and outflows. By monitoring variances between actual and budgeted expenditure, "
        "the financial function prevents insolvency, curbs unauthorized spending, and maintains operational solvency."
    )
    marking_points = [
        "Explains that cash budgeting ensures liquidity and prevents financial mismanagement.",
        "Highlights early anticipation of cash deficits and disciplined variance control.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "FIN")

    return make_quality_question(
        subskill_id="21_quality_indicators_financial_cash_budgeting",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_cash_budgeting_in_financial_quality",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_22_quality_indicators_financial_surplus_investment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What prudent financial strategy demonstrates high quality in managing idle surplus business funds?"
    )
    options = [
        "Investing excess cash in interest-bearing short-term deposits or growth portfolios to earn returns for future expansion rather than leaving money dormant.",
        "Distributing all corporate operating capital as unapproved personal gifts to executive managers.",
        "Gambling surplus cash on unregulated offshore lottery websites.",
        "Hiding banknotes in physical storage boxes beneath factory floorboards.",
    ]
    correct_idx = 0
    explanation = (
        "A quality finance function ensures idle cash generates returns. Surplus funds are strategically invested in secure, interest-yielding "
        "money market accounts or short-term deposits to build capital reserves for future growth."
    )
    marking_points = [
        "Identifies strategic investment of surplus funds in interest-bearing instruments as a quality indicator.",
        "Explains that generating returns on surplus cash preserves capital for future expansion.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "FIN")

    return make_quality_question(
        subskill_id="22_quality_indicators_financial_surplus_investment",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="neglecting_surplus_fund_management",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_23_quality_indicators_financial_tax_compliance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why is maintaining meticulous accounting records and achieving 100% tax compliance with SARS "
        "a non-negotiable quality indicator of the Financial function?"
    )
    options = [
        "It prevents severe financial penalties, interest charges, and criminal prosecution, preserving enterprise reputation and commercial licensing.",
        "It allows the enterprise to demand free electricity from the local municipality.",
        "It legally forces commercial banks to provide interest-free mortgage loans.",
        "It guarantees that trade unions will never declare an industrial strike.",
    ]
    correct_idx = 0
    explanation = (
        "Strict tax compliance (VAT, PAYE, corporate income tax) protects the company from damaging audits, hefty administrative fines, "
        "asset attachments, and reputational ruin, ensuring smooth operations and good corporate citizenship."
    )
    marking_points = [
        "Identifies full SARS tax compliance as a critical legal and financial quality indicator.",
        "Highlights protection against statutory penalties, audits, and reputational damage.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "FIN")

    return make_quality_question(
        subskill_id="23_quality_indicators_financial_tax_compliance",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_tax_compliance_in_quality_management",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_24_quality_indicators_general_management_strategy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the 8 business functions quality matrix. What is a primary quality indicator of the General Management function "
        "regarding enterprise strategy?"
    )
    options = [
        "Developing, communicating, and continuously monitoring effective strategic plans that align all functional departments with the company vision.",
        "Instructing each functional department to operate in complete isolation without sharing information.",
        "Operating without any business goals and reacting only to daily crises as they happen.",
        "Canceling all employee training to reduce overhead expenses.",
    ]
    correct_idx = 0
    explanation = (
        "General management is responsible for strategic direction. A quality general management team crafts clear long-term visions, "
        "aligns departmental goals, monitors execution, and adapts strategies to shifts in the macro environment."
    )
    marking_points = [
        "Identifies formulating, communicating, and monitoring strategic plans as the core general management indicator.",
        "Emphasizes cross-functional alignment and strategic adaptability.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "GENERAL")

    return make_quality_question(
        subskill_id="24_quality_indicators_general_management_strategy",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="failing_to_recognize_strategic_leadership_in_management",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_25_quality_indicators_general_management_ethics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does leadership demonstrating visible ethics, professionalism, and King Code corporate governance principles "
        "indicate quality within General Management?"
    )
    options = [
        "It sets an exemplary moral tone, establishes integrity across the organization, builds investor trust, and fosters a respectful workplace culture.",
        "It eliminates all company income tax obligations payable to the National Treasury.",
        "It guarantees that commercial competitors will voluntarily surrender their registered patents.",
        "It allows executive managers to disregard safety regulations established under the OHSA.",
    ]
    correct_idx = 0
    explanation = (
        "Quality leadership sets the moral standard. Exemplifying ethics, transparency, and accountability inspires employee trust, "
        "prevents corporate corruption, and satisfies King IV governance expectations, creating an enduring business reputation."
    )
    marking_points = [
        "Identifies ethical leadership and professionalism as vital general management quality benchmarks.",
        "Explains how modeling integrity fosters an ethical corporate culture and stakeholder trust.",
    ]
    diag = build_quality_indicators_matrix_svg(seed, "GENERAL")

    return make_quality_question(
        subskill_id="25_quality_indicators_general_management_ethics",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="overlooking_ethical_leadership_as_a_quality_metric",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


# ---------------------------------------------------------------------------
# Registry Map 01 to 25
# ---------------------------------------------------------------------------
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_concept_of_quality_definition_and_nature": build_01_concept_of_quality_definition_and_nature,
    "02_quality_control_definition_and_inspection": build_02_quality_control_definition_and_inspection,
    "03_quality_assurance_definition_prevention_focus": build_03_quality_assurance_definition_prevention_focus,
    "04_quality_control_vs_quality_assurance_contrast": build_04_quality_control_vs_quality_assurance_contrast,
    "05_quality_management_total_quality_framework": build_05_quality_management_total_quality_framework,
    "06_importance_of_quality_reputation_and_sales": build_06_importance_of_quality_reputation_and_sales,
    "07_importance_of_quality_cost_reduction_wastage": build_07_importance_of_quality_cost_reduction_wastage,
    "08_methods_indicating_quality_trademarks_brands": build_08_methods_indicating_quality_trademarks_brands,
    "09_methods_indicating_quality_samples_and_trials": build_09_methods_indicating_quality_samples_and_trials,
    "10_methods_indicating_quality_grades_classification": build_10_methods_indicating_quality_grades_classification,
    "11_methods_indicating_quality_sabs_commercial_standards": build_11_methods_indicating_quality_sabs_commercial_standards,
    "12_iso_standards_and_international_certification": build_12_iso_standards_and_international_certification,
    "13_deming_cycle_pdca_continuous_improvement": build_13_deming_cycle_pdca_continuous_improvement,
    "14_quality_indicators_human_resources_recruitment": build_14_quality_indicators_human_resources_recruitment,
    "15_quality_indicators_human_resources_remuneration": build_15_quality_indicators_human_resources_remuneration,
    "16_quality_indicators_human_resources_retention": build_16_quality_indicators_human_resources_retention,
    "17_quality_indicators_administration_data_storage": build_17_quality_indicators_administration_data_storage,
    "18_quality_indicators_administration_retrieval_speed": build_18_quality_indicators_administration_retrieval_speed,
    "19_quality_indicators_administration_documented_systems": build_19_quality_indicators_administration_documented_systems,
    "20_quality_indicators_financial_cost_of_capital": build_20_quality_indicators_financial_cost_of_capital,
    "21_quality_indicators_financial_cash_budgeting": build_21_quality_indicators_financial_cash_budgeting,
    "22_quality_indicators_financial_surplus_investment": build_22_quality_indicators_financial_surplus_investment,
    "23_quality_indicators_financial_tax_compliance": build_23_quality_indicators_financial_tax_compliance,
    "24_quality_indicators_general_management_strategy": build_24_quality_indicators_general_management_strategy,
    "25_quality_indicators_general_management_ethics": build_25_quality_indicators_general_management_ethics,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

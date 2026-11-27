"""Grade 12 Business Studies Term 2 Topic 10: Quality of performance.
Archetypes 26 to 50: PDCA Cycle Completion, Quality Circles, Poor Implementation Impacts,
Cost of Quality Framework, Scenario Diagnoses, Governance, and Master Synthesis.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict, List

from .quality_of_performance_common import (
    ENTERPRISE_QUALITY_BANK,
    build_cost_of_quality_pyramid_svg,
    build_pdca_cycle_continuous_improvement_svg,
    build_tqm_five_pillars_wheel_svg,
    make_6pillar_question,
)


def gen_26_pdca_cycle_check_analyse_data_evaluation(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Following the 30-day pilot trial of a modified logistics dispatch process at {ent['company']}:\n\n"
        f"What actions characterize the 'CHECK / ANALYSE' step of the PDCA continuous improvement cycle?"
    )

    correct = (
        "Gathering and analyzing empirical performance data from the pilot trial, establishing whether error rates dropped and delivery times improved, "
        "and evaluating whether the intervention achieved its planned quality benchmarks."
    )
    distractors = [
        "Discarding all trial data unread and returning immediately to old chaotic dispatch methods.",
        "Issuing public apologies in national newspapers claiming the entire logistics industry is impossible to manage.",
        "Firing all pilot depot drivers without inspecting vehicle GPS tracking or delivery timestamp records.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The CHECK (or Analyse) step is the empirical evaluation phase. Decision-makers assess objective performance data collected during "
        "the small-scale DO phase to determine whether the change delivered verified improvements against pre-set standards."
    )

    svg = build_pdca_cycle_continuous_improvement_svg(active_step="CHECK", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="PDCA Model: Application of the CHECK Phase",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="26_pdca_cycle_check_analyse_data_evaluation",
        misconception_tag="neglecting_data_driven_analysis_during_the_check_phase_of_pdca",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_27_pdca_cycle_act_as_needed_large_scale_rollout(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"The pilot trial at {ent['company']} successfully reduced delivery errors by 82% during the check phase.\n\n"
        f"How should executive management execute the 'ACT AS NEEDED' step of the PDCA model?"
    )

    correct = (
        "Standardizing the successful method across all operational divisions nationwide, updating standard operating procedures (SOPs), "
        "training all staff on the new protocol, and planning the next iterative cycle of improvement."
    )
    distractors = [
        "Canceling the successful new protocol and threatening employees who mention the pilot results.",
        "Keeping the successful procedure secret from other company branches to foster internal hostility.",
        "Dissolving the quality assurance department because one successful pilot means perfection has been permanently achieved.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The ACT step institutionalizes verified success. The proven solution is scaled across the enterprise, codified into training manuals, "
        "and monitored continuously, setting a new baseline for the next round of continuous improvement (Kaizen)."
    )

    svg = build_pdca_cycle_continuous_improvement_svg(active_step="ACT", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="PDCA Model: Application of the ACT Phase",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="27_pdca_cycle_act_as_needed_large_scale_rollout",
        misconception_tag="viewing_the_act_phase_as_a_finish_line_rather_than_a_stepping_stone_to_further_kaizen",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_28_quality_circles_meaning_and_composition(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"{ent['company']} incorporates 'Quality Circles' as part of its continuous improvement strategy.\n\n"
        f"Which statement accurately describes the meaning, structure, and composition of a Quality Circle?"
    )

    correct = (
        "A voluntary group of frontline employees from different levels and skills who meet regularly to identify, investigate, "
        "and analyze workplace quality problems and recommend practical solutions to management."
    )
    distractors = [
        "A disciplinary tribunal convened by external labor attorneys to terminate the contracts of underperforming factory staff.",
        "A closed executive boardroom meeting where outside institutional shareholders decide director dividend payouts.",
        "An informal social committee organized solely to plan annual corporate holiday parties.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Quality circles empower frontline workers. By bringing diverse employees together regularly, businesses tap into grassroots "
        "operational insights, solving root-cause bottlenecks and fostering employee pride and ownership of quality."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="improvement", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Circles: Meaning and Composition",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="28_quality_circles_meaning_and_composition",
        misconception_tag="confusing_quality_circles_with_disciplinary_tribunals_or_executive_boards",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_29_quality_circles_role_in_problem_solving(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"In assessing the operational contribution of Quality Circles at {ent['company']}:\n\n"
        f"What key roles do Quality Circles perform in driving continuous improvement and reducing costs?"
    )

    correct = (
        "Investigating operational defects, eliminating duplication of tasks, suggesting practical design and safety improvements, "
        "reinforcing smooth workflows, and enhancing employee loyalty and commitment to company quality goals."
    )
    distractors = [
        "Overriding South African labor courts to rewrite statutory minimum wage agreements unilaterally.",
        "Preventing management from inspecting factory premises or reading financial balance sheets.",
        "Demanding that all manufacturing equipment be replaced by hand-carved wooden tools.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Quality circles play a pivotal role in continuous improvement: they identify hidden frictions, propose workflow redesigns, "
        "eliminate redundant steps, boost safety, and strengthen workforce morale and collaborative problem-solving."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="improvement", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Role of Quality Circles in Operational Problem Solving",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="29_quality_circles_role_in_problem_solving",
        misconception_tag="underestimating_the_cost_reduction_impact_of_worker_led_quality_circles",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_30_impact_of_poorly_implemented_tqm_high_staff_turnover(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"A major manufacturing company poorly implements the TQM element of 'Continuous Skills Development / Education and Training'.\n\n"
        f"What direct negative impact does this failure inflict on the organization's workforce stability?"
    )

    correct = (
        "Employees become frustrated and demotivated due to lack of training, skills audits, and career growth, leading to high employee "
        "attrition (turnover), loss of institutional knowledge, and escalating recruitment and onboarding costs."
    )
    distractors = [
        "Employees are automatically appointed to the board of directors by order of the Competition Tribunal.",
        "The business is forced by law to double the salaries of all competitors' employees.",
        "The company is granted an automatic patent on all industrial products manufactured in Gauteng.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "When skills development is neglected, workers feel stagnant and undervalued. High staff turnover results, draining critical skills, "
        "lowering productivity, and increasing expensive hiring and retraining cycles."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="skills", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Poor TQM Impact: High Employee Turnover",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="30_impact_of_poorly_implemented_tqm_high_staff_turnover",
        misconception_tag="failing_to_link_poor_training_with_high_employee_attrition_rates",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_31_impact_of_poorly_implemented_tqm_product_defects_and_returns(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"{ent['company']} experiences superficial implementation of 'Continuous Improvement to Processes and Systems'.\n\n"
        f"What commercial consequences occur when production processes and systems are not continuously monitored and improved?"
    )

    correct = (
        "Machinery tolerances slip and operating errors compound, leading to frequent factory bottlenecks, high scrap volumes, "
        "defective product batches, surging customer return claims, and expensive product recalls."
    )
    distractors = [
        "Product defect rates drop to absolute zero without requiring any machine maintenance.",
        "Commercial customers pay double prices voluntarily to compensate the factory for making mistakes.",
        "The South African Bureau of Standards (SABS) automatically awards the company a gold medal.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Neglecting continuous process improvement breeds complacency. Outdated or drifting machinery produces defective output, "
        "triggering customer returns, warranty liabilities, and severe damage to customer goodwill."
    )

    svg = build_cost_of_quality_pyramid_svg(active_tier="external", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Poor TQM Impact: Product Defects and Return Claims",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="31_impact_of_poorly_implemented_tqm_product_defects_and_returns",
        misconception_tag="overlooking_how_process_complacency_directly_causes_expensive_product_returns",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_32_impact_of_poorly_implemented_tqm_loss_of_market_share(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"An enterprise fails to achieve 'Total Client/Customer Satisfaction' due to slow customer service and unaddressed complaints.\n\n"
        f"How does persistent customer dissatisfaction erode the market position and sustainability of a business?"
    )

    correct = (
        "Dissatisfied customers switch to competitors offering better service and reliable quality, causing declining sales revenues, "
        "loss of market share, negative online reviews, and long-term brand destruction."
    )
    distractors = [
        "The business automatically acquires 100% of all competing enterprises through municipal court order.",
        "Unhappy customers are legally required to buy triple quantities of products to help the company recover.",
        "The business is permanently exempted from all advertising and promotional expenditures.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "In modern competitive markets, consumers have abundant alternatives. Unresolved grievances and poor quality drive customer churn, "
        "eroding revenue and market share while handing a competitive advantage to rival firms."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="satisfaction", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Poor TQM Impact: Loss of Market Share and Customer Churn",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="32_impact_of_poorly_implemented_tqm_loss_of_market_share",
        misconception_tag="believing_a_business_can_sustain_market_share_despite_poor_customer_satisfaction",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_33_impact_of_poorly_implemented_tqm_investor_disinvestment(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Due to the failure of 'Monitoring and Evaluation of Quality Processes', a public company suffers repeated product scandals.\n\n"
        f"How does widespread quality failure influence institutional investors and corporate shareholders?"
    )

    correct = (
        "Falling profitability, escalating warranty liabilities, and reputational damage erode investor confidence, prompting asset managers "
        "to dump company shares (disinvestment), depressing the company's share price and choking future capital access."
    )
    distractors = [
        "Investors celebrate falling profits by doubling their equity capital investments without demanding accountability.",
        "The JSE automatically buys all company shares at a 200% premium to protect negligent directors.",
        "Shareholders are prohibited by the Companies Act from ever selling shares in a declining company.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Quality failure directly threatens financial returns. Institutional investors disinvest from companies with chronic quality defects "
        "and governance failures, leading to collapsed share prices and higher borrowing costs."
    )

    svg = build_cost_of_quality_pyramid_svg(active_tier="external", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Poor TQM Impact: Investor Disinvestment and Value Destruction",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="33_impact_of_poorly_implemented_tqm_investor_disinvestment",
        misconception_tag="failing_to_connect_operational_quality_failures_with_investor_capital_flight",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_34_ways_tqm_reduces_cost_of_quality_eliminating_duplication(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Executive {ent['executive']} conducts a workflow audit at {ent['company']} to reduce the Cost of Quality.\n\n"
        f"How does scheduling activities properly and eliminating duplication of tasks contribute to cost reduction?"
    )

    correct = (
        "It prevents multiple workers or departments from performing redundant overlapping checks, streamlines operational flow, "
        "reduces labor idle time, and ensures tasks are completed efficiently without wasted administrative effort."
    )
    distractors = [
        "It eliminates all production machinery and forces employees to write reports by hand.",
        "It requires every single product to be inspected simultaneously by forty different supervisors.",
        "It permanently bans inter-departmental telephone calls during working hours.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Eliminating duplication of tasks streamlines process velocity. Removing overlapping, redundant inspections and clarifying responsibilities "
        "reduces operational overheads and speeds up cycle times."
    )

    svg = build_cost_of_quality_pyramid_svg(active_tier="prevention", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Reducing Cost of Quality: Eliminating Duplication",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="34_ways_tqm_reduces_cost_of_quality_eliminating_duplication",
        misconception_tag="assuming_multiple_redundant_inspections_improve_quality_rather_than_add_waste",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_35_ways_tqm_reduces_cost_of_quality_supplier_collaboration(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Golden Sun Citrus Canners partners closely with its farming suppliers to improve input quality.\n\n"
        f"How does collaborative supplier relationship management reduce the Cost of Quality for a manufacturing enterprise?"
    )

    correct = (
        "By aligning on strict technical raw material specifications and quality standards at source, suppliers deliver certified defect-free inputs, "
        "greatly reducing the need for costly receiving inspections and preventing batch rejections during processing."
    )
    distractors = [
        "By withholding all payments to agricultural suppliers for five years in order to accumulate short-term bank interest on unpaid trade creditors.",
        "By deliberately purchasing uninspected, substandard produce at clearance prices to minimize initial raw material procurement invoices.",
        "By instituting High Court breach-of-contract litigation against every supplier prior to issuing initial seasonal purchase orders.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Supplier quality collaboration prevents defects before they enter the production facility (prevention cost). Certified quality inputs "
        "eliminate factory scrap, reduce testing delays, and ensure consistent high-quality end products."
    )

    svg = build_cost_of_quality_pyramid_svg(active_tier="prevention", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Reducing Cost of Quality: Supplier Collaboration",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="35_ways_tqm_reduces_cost_of_quality_supplier_collaboration",
        misconception_tag="treating_suppliers_as_adversaries_rather_than_collaborative_quality_partners",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_36_ways_tqm_reduces_cost_of_quality_preventative_maintenance(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"At {ent['company']}, plant engineers implement a proactive preventative maintenance schedule for all assembly robotics.\n\n"
        f"Why is preventative maintenance considered a highly cost-effective quality practice compared to breakdown repair?"
    )

    correct = (
        "Servicing machinery regularly prevents unexpected production stoppages, extends equipment lifespan, maintains calibration precision, "
        "and eliminates catastrophic manufacturing downtime that costs tenfold more than routine maintenance."
    )
    distractors = [
        "Preventative maintenance ensures that machines consume zero lubricants or electrical power.",
        "It guarantees that factory workers can take six months of paid leave while machines repair themselves.",
        "It eliminates all need for machine operators or factory safety equipment.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Preventative maintenance is an essential prevention cost. Regularly servicing equipment prevents catastrophic failures, "
        "avoids idle labor costs, and maintains calibration tolerances so products are produced right the first time."
    )

    svg = build_cost_of_quality_pyramid_svg(active_tier="prevention", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Reducing Cost of Quality: Preventative Maintenance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="36_ways_tqm_reduces_cost_of_quality_preventative_maintenance",
        misconception_tag="believing_running_machinery_to_breakdown_saves_money_on_routine_servicing",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_37_cost_of_quality_prevention_vs_appraisal_costs(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"In analyzing the Cost of Quality (CoQ) framework at {ent['company']}:\n\n"
        f"Which comparison accurately contrasts 'Prevention Costs' with 'Appraisal Costs'?"
    )

    correct = (
        "Prevention Costs are investments made to stop defects from occurring in the first place (e.g., staff training, equipment maintenance, quality circles), "
        "whereas Appraisal Costs are expenses incurred to inspect, test, and measure products to ensure they meet standards."
    )
    distractors = [
        "Prevention Costs are customer return refunds, while Appraisal Costs are executive holiday travel allowances.",
        "Prevention Costs are fines paid to SARS, while Appraisal Costs are municipal property taxes.",
        "Both terms refer identically to scrap metal dumped into local landfills.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Prevention costs build quality in (proactive design, staff training, preventative maintenance). Appraisal costs verify quality through "
        "inspection, lab assays, and calibration checks to weed out non-conforming items before dispatch."
    )

    svg = build_cost_of_quality_pyramid_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Cost of Quality: Prevention vs. Appraisal Costs",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="37_cost_of_quality_prevention_vs_appraisal_costs",
        misconception_tag="confusing_proactive_prevention_investments_with_inspection_appraisal_testing",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_38_cost_of_quality_internal_failure_vs_external_failure_costs(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Contrasting internal and external failure costs under the Cost of Quality framework:\n\n"
        f"Why are 'External Failure Costs' vastly more damaging and expensive to an enterprise than 'Internal Failure Costs'?"
    )

    correct = (
        "Internal failure costs occur before product dispatch (scrap, factory rework, discarded batches), whereas external failure costs "
        "occur after customers receive defective goods, incurring expensive warranty repairs, product recalls, lawsuits, and catastrophic brand loss."
    )
    distractors = [
        "Internal failure costs force the company to liquidate immediately, while external failure costs are always repaid by the United Nations.",
        "External failure costs are capped by law at R10, while internal failure costs must exceed R100,000,000.",
        "External failure costs only apply to agricultural farming, while internal failure costs only apply to digital banking apps.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The 1-10-100 Rule highlights this escalation: catching an error in design costs R1 (prevention); catching it in factory testing costs R10 (internal failure); "
        "catching it in customer hands costs R100+ (external failure) due to recalls, warranty claims, litigation, and lost reputation."
    )

    svg = build_cost_of_quality_pyramid_svg(active_tier="external", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Cost of Quality: Internal vs. External Failure Costs",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="38_cost_of_quality_internal_failure_vs_external_failure_costs",
        misconception_tag="underestimating_the_exponential_severity_of_external_customer_facing_defects",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_39_scenario_diagnosis_tqm_element_from_manufacturing_case(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Consider the following operational report from {ent['company']}:\n\n"
        f"\"Plant management conducted formal skills audits across all engineering divisions, followed by sponsoring technical "
        f"certifications for 45 robotic technicians to master precision calibration standards.\"\n\n"
        f"Which core TQM element is directly demonstrated in this scenario?"
    )

    correct = "Continuous skills development / Education and training"
    distractors = [
        "Adequate financing and capacity",
        "Total client / customer satisfaction",
        "Monitoring and evaluation of quality processes",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Conducting skills audits and financing specialized technical training for employees directly embodies the TQM element of "
        "Continuous Skills Development / Education and Training."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="skills", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario Diagnosis: Identifying TQM Element",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="39_scenario_diagnosis_tqm_element_from_manufacturing_case",
        misconception_tag="misclassifying_skills_audits_under_unrelated_tqm_dimensions",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_40_scenario_diagnosis_business_function_quality_indicator(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Review the following departmental milestone at {ent['company']}:\n\n"
        f"\"The department negotiated bulk supplier trade discounts, tracked inventory re-order levels accurately via automated barcode scanners, "
        f"and ensured that zero production line stoppages occurred due to material shortages during the peak season.\"\n\n"
        f"Which business function's quality indicator is described in this operational scenario?"
    )

    correct = "Purchasing (Procurement) Function"
    distractors = [
        "Public Relations Function",
        "Administration Function",
        "Human Resources Function",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Securing bulk supplier discounts, managing stock re-order thresholds, and guaranteeing uninterrupted raw material delivery to production "
        "are hallmarks of superior quality performance in the Purchasing Function."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario Diagnosis: Business Function Quality Indicator",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="40_scenario_diagnosis_business_function_quality_indicator",
        misconception_tag="confusing_purchasing_inventory_procurement_with_general_administration",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_41_scenario_diagnosis_qc_vs_qa_in_food_processing(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Golden Sun Citrus Canners installs automated temperature sensors that monitor fruit juice pasteurization throughout heating pipes, "
        f"automatically halting flow if heat drops below 72°C to prevent bacterial contamination.\n\n"
        f"Does this intervention represent Quality Control (QC) or Quality Assurance (QA), and why?"
    )

    correct = (
        "Quality Assurance (QA), because continuous in-process monitoring actively prevents defects during the production cycle, "
        "ensuring the process is designed to get the product 'right the first time'."
    )
    distractors = [
        "Quality Control (QC), because it involves tasting the final canned juice three weeks after shipping to retail supermarkets.",
        "Neither, because food safety is purely an advertising gimmick regulated by municipal tourism boards.",
        "Quality Control (QC), because all electronic temperature meters are legally classified as final inspection tools.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Quality Assurance focuses on process control during production to prevent defects. In-line sensors halting flow when pasteurization parameters "
        "drift prevents contaminated batches from being produced, embodying proactive QA."
    )

    svg = build_cost_of_quality_pyramid_svg(active_tier="appraisal", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario Diagnosis: In-Line Quality Assurance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="41_scenario_diagnosis_qc_vs_qa_in_food_processing",
        misconception_tag="confusing_in_process_preventative_sensors_with_end_of_line_qc_inspection",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_42_scenario_diagnosis_resolving_customer_complaints_via_pdca(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Naledi Retail Banking faces an influx of customer complaints regarding confusing mobile loan repayment debit dates.\n\n"
        f"How should the bank apply the four steps of the PDCA cycle sequentially to permanently resolve this quality failure?"
    )

    correct = (
        "Plan: Analyze customer complaint data and design clear SMS notification schedules -> Do: Test the revised SMS alerts on 5,000 pilot clients -> "
        "Check: Measure if client debit defaults and complaints drop significantly -> Act: Roll out the notification system nationwide to all 2,000,000 accounts."
    )
    distractors = [
        "Plan: Delete all customer complaint emails -> Do: Threaten to close complainant accounts -> Check: Count lost customers -> Act: Shut down operations.",
        "Plan: Immediately deploy untested software changes nationwide -> Do: Blame retail clients for bad math -> Check: Ignore debit failures -> Act: Cancel mobile app.",
        "Plan: Hire an outside pop singer to advertise loans -> Do: Increase interest rates -> Check: Borrow money from the Reserve Bank -> Act: Resign.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The PDCA sequence systematically resolves complaints: Plan (root-cause diagnosis & design), Do (controlled pilot trial), "
        "Check (data analysis of results), and Act (enterprise-wide standardization of the proven solution)."
    )

    svg = build_pdca_cycle_continuous_improvement_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario Diagnosis: Resolving Grievances via PDCA",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="42_scenario_diagnosis_resolving_customer_complaints_via_pdca",
        misconception_tag="scrambling_the_logical_sequence_of_the_four_pdca_stages",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_43_comparative_evaluation_tqm_in_large_vs_small_enterprises(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Contrasting the implementation of Total Quality Management in large corporations versus small businesses:\n\n"
        f"What structural advantage and corresponding vulnerability characterize TQM execution in large enterprises?"
    )

    correct = (
        "Advantage: Large businesses command substantial capital to fund training, dedicated QA departments, and cutting-edge testing labs; "
        "Vulnerability: Multi-tiered hierarchies and departmental silos can impede communication, slow down decision speed, and dilute frontline buy-in."
    )
    distractors = [
        "Advantage: Large businesses are legally exempt from customer complaints; Vulnerability: They cannot afford to hire staff.",
        "Advantage: Large businesses have zero competitors; Vulnerability: The South African Bureau of Standards bans all large firms.",
        "Both small and large enterprises experience identical communication velocity and capital access under TQM.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Scale brings both financial muscle and organizational complexity. Large corporations afford dedicated QMS infrastructure and training academies, "
        "but must overcome departmental silos, bureaucratic resistance, and communication lag to achieve genuine quality buy-in."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TQM Comparative Evaluation: Scale vs. Agility",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="43_comparative_evaluation_tqm_in_large_vs_small_enterprises",
        misconception_tag="overlooking_how_large_corporate_silos_can_strangle_quality_communication",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_44_evaluating_iso_9001_certification_and_sabs_standards(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"{ent['company']} achieves South African Bureau of Standards (SABS) approval and ISO 9001 certification.\n\n"
        f"What commercial significance and competitive leverage does formal SABS and ISO 9001 accreditation confer?"
    )

    correct = (
        "It provides internationally verified proof of consistent quality management and technical safety, satisfying stringent multinational "
        "procurement standards, unlocking high-value government tenders, and establishing credibility for global export contracts."
    )
    distractors = [
        "It grants the company permanent immunity from all future customer complaints under the Consumer Protection Act.",
        "It guarantees that company machines will never require maintenance or electrical power again.",
        "It allows the enterprise to sell counterfeit consumer goods legally within South Africa.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "ISO 9001 and SABS marks provide objective third-party assurance of consistent quality and safety compliance. "
        "Accreditation is frequently a mandatory prerequisite for state tenders and multinational supply contracts."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Evaluating SABS and ISO 9001 Quality Certification",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="44_evaluating_iso_9001_certification_and_sabs_standards",
        misconception_tag="treating_iso_certification_as_merely_decorative_rather_than_a_commercial_gateway",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_45_overcoming_departmental_silos_in_quality_management(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"At {ent['company']}, executive {ent['executive']} discovers that the Production, Marketing, and Customer Care divisions "
        f"operate in isolated 'departmental silos', blaming each other for product quality issues.\n\n"
        f"Which managerial intervention best breaks down silos to restore integrated Total Quality Management?"
    )

    correct = (
        "Establishing cross-functional quality committees, integrating shared customer satisfaction KPIs across all departmental executive scorecards, "
        "and instituting collaborative regular review forums where frontline staff share inter-departmental feedback."
    )
    distractors = [
        "Building physical brick walls between departments and forbidding staff from interacting across divisions.",
        "Deducting 100% of executive salaries and transferring company management to a foreign call center.",
        "Abolishing the customer service department to ensure that management never hears about quality issues.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Dismantling silos requires structural integration: cross-functional quality teams, shared customer satisfaction metrics, "
        "transparent communications, and shared accountability for the complete customer journey."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Overcoming Departmental Silos in TQM",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="45_overcoming_departmental_silos_in_quality_management",
        misconception_tag="assuming_isolated_departments_can_achieve_total_quality_without_cross_functional_alignment",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_46_benchmarking_quality_performance_against_competitors(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"{ent['company']} conducts an extensive industry benchmarking exercise against leading global manufacturers.\n\n"
        f"What is the operational purpose of 'Benchmarking' in the context of quality performance?"
    )

    correct = (
        "Measuring an enterprise's processes, cycle times, defect rates, and customer satisfaction metrics against industry leaders or best-in-class "
        "competitors to identify performance gaps and adopt superior practices to attain a competitive advantage."
    )
    distractors = [
        "Copying a competing manufacturer's registered trademark, logo, and retail packaging verbatim in order to mislead price-sensitive consumers.",
        "Using unauthorized malware software to infiltrate a competitor's confidential financial ledgers and undercut their wholesale supplier contracts.",
        "Issuing public media press releases claiming that all rival domestic manufacturers are unpatriotic and produce unsafe consumer goods.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Benchmarking is an essential quality tool: it provides objective comparative standards. By measuring internal performance against "
        "industry best practices, businesses identify performance gaps and set ambitious, realistic continuous improvement targets."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="monitoring", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Benchmarking Quality Performance Against Industry Leaders",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="46_benchmarking_quality_performance_against_competitors",
        misconception_tag="confusing_lawful_process_benchmarking_with_unlawful_industrial_espionage_or_plagiarism",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_47_quality_auditing_and_continuous_inspection_protocols(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"In assessing internal control mechanisms at {ent['company']}:\n\n"
        f"Why is conducting regular 'Quality Audits' vital for sustaining an effective Quality Management System (QMS)?"
    )

    correct = (
        "It systematically verifies whether operational processes adhere to documented quality procedures, ensures compliance with statutory safety "
        "and environmental regulations, and identifies emerging non-conformances before catastrophic failures occur."
    )
    distractors = [
        "It guarantees that the company will never have to file annual corporate tax returns with SARS.",
        "It eliminates all labor laws and allows management to enforce mandatory 18-hour shifts without overtime pay.",
        "It replaces the necessity for maintaining working capital bank accounts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Quality audits assess conformance between documented procedures and actual floor practice. They ensure consistency, uncover deviations early, "
        "and maintain compliance with ISO 9001 and regulatory safety frameworks."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="monitoring", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Auditing and Compliance Protocols",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="47_quality_auditing_and_continuous_inspection_protocols",
        misconception_tag="viewing_quality_audits_as_punitive_witch_hunts_rather_than_systemic_diagnostic_tools",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_48_managing_quality_in_service_oriented_enterprises(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Unlike physical goods manufacturing, service enterprises (e.g., banks, couriers, hospitals) produce intangible outputs.\n\n"
        f"How does managing quality in a service-oriented business differ fundamentally from physical goods manufacturing?"
    )

    correct = (
        "Services are intangible and experienced in real-time, making frontline employee interpersonal conduct, empathy, turnaround speed, "
        "and accurate communication the primary determinants of quality, rather than physical mechanical tolerances."
    )
    distractors = [
        "Service quality is measured strictly by weighing customer luggage on industrial scales.",
        "Service enterprises are legally exempt from customer satisfaction requirements under South African law.",
        "Service quality can be locked inside a warehouse and inspected using calipers before customers arrive.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Services are inseparable from their delivery and cannot be stored or inspected beforehand. Quality depends heavily on human interaction, "
        "empathy, competence, reliability, and responsiveness at the moment of customer contact."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="satisfaction", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Managing Quality in Service-Oriented Enterprises",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="48_managing_quality_in_service_oriented_enterprises",
        misconception_tag="applying_rigid_factory_assembly_metrics_to_intangible_service_interactions",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_49_strategic_integration_of_quality_into_corporate_culture(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Executive {ent['executive']} strives to embed a true 'culture of quality' throughout {ent['company']}.\n\n"
        f"Which leadership behavior is most critical for permanently integrating quality into the organizational culture?"
    )

    correct = (
        "Leadership leading by example, transparently communicating that quality takes precedence over cutting corners for short-term profit, "
        "rewarding employees who identify flaws, and empowering all staff to halt operations if safety or standards are compromised."
    )
    distractors = [
        "Punishing and firing any employee who speaks openly about machinery defects or product delays.",
        "Rewarding staff who successfully conceal customer complaints from external regulatory inspectors.",
        "Announcing that quality is purely the job of the junior cleaning staff while executives focus on bonuses.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A culture of quality is established from the top: leaders who model ethical standards, celebrate problem discovery rather than shoot the messenger, "
        "and empower every frontline worker to halt production to preserve quality create enduring corporate excellence."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Integrating Quality into Organizational Culture",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="49_strategic_integration_of_quality_into_corporate_culture",
        misconception_tag="assuming_superficial_posters_and_slogans_create_a_quality_culture_without_leadership_modeling",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_50_master_quality_of_performance_and_tqm_synthesis(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Synthesizing the complete Quality of Performance and Total Quality Management (TQM) curriculum at {ent['company']}:\n\n"
        f"Which comprehensive sequence accurately integrates the end-to-end quality architecture from business function indicators to long-term market dominance?"
    )

    correct = (
        "1. Establish clear quality indicators across all 8 business functions -> 2. Transition from reactive Quality Control to proactive Quality Assurance -> "
        "3. Embed the 5 TQM elements (Skills, Customer Satisfaction, Kaizen, Adequate Financing, Monitoring) -> 4. Execute continuous improvement cycles using the PDCA model -> "
        "5. Empower frontline Quality Circles -> 6. Minimize the Cost of Quality by maximizing Prevention and eliminating External Failure Costs."
    )
    distractors = [
        "1. Disregard business functions -> 2. Inspect products after customer purchase -> 3. Wait for external lawsuits -> "
        "4. Slash employee training to zero -> 5. Conceal defects from management -> 6. Liquidate enterprise.",
        "1. Purchase ISO 9001 certificates without implementing processes -> 2. Blame customers for product breakages -> "
        "3. Fire quality inspectors -> 4. Increase executive bonuses -> 5. Ignore machine maintenance -> 6. File for bankruptcy.",
        "1. Run television commercials claiming zero defects -> 2. Refuse to survey customer satisfaction -> "
        "3. Operate departments in strict silos -> 4. Delay PDCA planning indefinitely -> 5. Pay supplier invoices late -> 6. Conclude operations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The master quality architecture integrates functional quality indicators, proactive QA process engineering, whole-enterprise TQM elements, "
        "continuous PDCA problem-solving, quality circle empowerment, and minimizing total Cost of Quality to achieve sustainable market excellence."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Master Quality of Performance and TQM Synthesis",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="50_master_quality_of_performance_and_tqm_synthesis",
        misconception_tag="viewing_quality_as_isolated_checkpoints_rather_than_an_integrated_enterprise_wide_lifecycle",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


SUBSKILLS_26_50 = [
    ("26_pdca_cycle_check_analyse_data_evaluation", gen_26_pdca_cycle_check_analyse_data_evaluation),
    ("27_pdca_cycle_act_as_needed_large_scale_rollout", gen_27_pdca_cycle_act_as_needed_large_scale_rollout),
    ("28_quality_circles_meaning_and_composition", gen_28_quality_circles_meaning_and_composition),
    ("29_quality_circles_role_in_problem_solving", gen_29_quality_circles_role_in_problem_solving),
    ("30_impact_of_poorly_implemented_tqm_high_staff_turnover", gen_30_impact_of_poorly_implemented_tqm_high_staff_turnover),
    ("31_impact_of_poorly_implemented_tqm_product_defects_and_returns", gen_31_impact_of_poorly_implemented_tqm_product_defects_and_returns),
    ("32_impact_of_poorly_implemented_tqm_loss_of_market_share", gen_32_impact_of_poorly_implemented_tqm_loss_of_market_share),
    ("33_impact_of_poorly_implemented_tqm_investor_disinvestment", gen_33_impact_of_poorly_implemented_tqm_investor_disinvestment),
    ("34_ways_tqm_reduces_cost_of_quality_eliminating_duplication", gen_34_ways_tqm_reduces_cost_of_quality_eliminating_duplication),
    ("35_ways_tqm_reduces_cost_of_quality_supplier_collaboration", gen_35_ways_tqm_reduces_cost_of_quality_supplier_collaboration),
    ("36_ways_tqm_reduces_cost_of_quality_preventative_maintenance", gen_36_ways_tqm_reduces_cost_of_quality_preventative_maintenance),
    ("37_cost_of_quality_prevention_vs_appraisal_costs", gen_37_cost_of_quality_prevention_vs_appraisal_costs),
    ("38_cost_of_quality_internal_failure_vs_external_failure_costs", gen_38_cost_of_quality_internal_failure_vs_external_failure_costs),
    ("39_scenario_diagnosis_tqm_element_from_manufacturing_case", gen_39_scenario_diagnosis_tqm_element_from_manufacturing_case),
    ("40_scenario_diagnosis_business_function_quality_indicator", gen_40_scenario_diagnosis_business_function_quality_indicator),
    ("41_scenario_diagnosis_qc_vs_qa_in_food_processing", gen_41_scenario_diagnosis_qc_vs_qa_in_food_processing),
    ("42_scenario_diagnosis_resolving_customer_complaints_via_pdca", gen_42_scenario_diagnosis_resolving_customer_complaints_via_pdca),
    ("43_comparative_evaluation_tqm_in_large_vs_small_enterprises", gen_43_comparative_evaluation_tqm_in_large_vs_small_enterprises),
    ("44_evaluating_iso_9001_certification_and_sabs_standards", gen_44_evaluating_iso_9001_certification_and_sabs_standards),
    ("45_overcoming_departmental_silos_in_quality_management", gen_45_overcoming_departmental_silos_in_quality_management),
    ("46_benchmarking_quality_performance_against_competitors", gen_46_benchmarking_quality_performance_against_competitors),
    ("47_quality_auditing_and_continuous_inspection_protocols", gen_47_quality_auditing_and_continuous_inspection_protocols),
    ("48_managing_quality_in_service_oriented_enterprises", gen_48_managing_quality_in_service_oriented_enterprises),
    ("49_strategic_integration_of_quality_into_corporate_culture", gen_49_strategic_integration_of_quality_into_corporate_culture),
    ("50_master_quality_of_performance_and_tqm_synthesis", gen_50_master_quality_of_performance_and_tqm_synthesis),
]

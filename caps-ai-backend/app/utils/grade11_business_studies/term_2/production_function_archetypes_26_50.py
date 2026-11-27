"""Grade 11 Business Studies - Term 2 - Topic 16: The production function.
Archetypes 26 to 50: Safety Compliance & OHSA, Quality Management & TQM, Production Costs & Break-Even Analysis.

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

from app.utils.grade11_business_studies.term_2.production_function_common import (
    MANUFACTURING_SCENARIOS,
    build_break_even_analysis_chart_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 26–50
# ---------------------------------------------------------------------------

def build_26_precautionary_measures_when_handling_industrial_machinery(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Ensuring machines are fitted with safety guards, servicing equipment regularly, and training operators on emergency shut-off controls"
    distractors = [
        "Allowing operators to remove machine safety guards to speed up daily output targets",
        "Operating complex industrial machinery without providing any prior mechanical safety induction",
        "Encouraging operators to wear loose jewelry and flowing scarves near rapidly rotating machine spindles",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="26_precautionary_measures_when_handling_industrial_machinery",
        title="Precautionary Measures When Handling Industrial Machinery",
        question_text=(
            f"At {scenario['name']}, machine operators encounter severe mechanical hazards including {scenario['hazard']}. "
            f"Which precautionary measure must management enforce to protect workers handling industrial machinery?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Crucial precautionary measures when handling industrial machinery include: fitting interlocking safety guards, "
            "conducting regular preventative maintenance and servicing, providing comprehensive operational training, and ensuring immediate access to emergency stop buttons."
        ),
        hints=[
            "Safety guards, operator training, and emergency stops prevent catastrophic entanglement or crush injuries.",
            "Never bypass machine guards to increase speed.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify machine safety guards and physical interlocks", "marks": 2},
            {"step": "Explain operator safety training and regular equipment maintenance", "marks": 2},
        ],
        misconception_tags=["bypassing_safety_guards_for_speed", "neglecting_routine_machine_servicing"],
        diagram_spec=None,
        blooms_taxonomy="Applying",
    )


def build_27_personal_protective_equipment_ppe_requirements(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Mandatory provision and enforcement of suitable PPE including safety boots, protective goggles, hearing protection, and hard hats"
    distractors = [
        "Requiring workers to purchase their own industrial safety gear out of their basic monthly wages",
        "Permitting line workers to wear open sandals and t-shirts in hot chemical or metal-casting zones",
        "Supplying PPE only after an employee has experienced a severe disabling workplace accident",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="27_personal_protective_equipment_ppe_requirements",
        title="Personal Protective Equipment (PPE) Requirements",
        question_text=(
            f"To mitigate risks from {scenario['hazard']} at {scenario['name']}, "
            f"what is the employer's statutory obligation regarding Personal Protective Equipment (PPE) on the factory floor?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Under South African safety standards, employers are legally obligated to provide certified, suitable PPE "
            "(such as steel-toe boots, eye protection goggles, ear defenders, respirators, and hard hats) free of charge and enforce its consistent usage."
        ),
        hints=[
            "PPE must be supplied by the employer at company expense.",
            "Usage must be mandatory and strictly supervised.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "State employer's legal duty to provide PPE without charging workers", "marks": 2},
            {"step": "Identify specific PPE types (boots, goggles, hearing protection, hard hats)", "marks": 2},
        ],
        misconception_tags=["charging_employees_for_statutory_ppe", "viewing_ppe_as_optional"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_28_purpose_and_scope_of_ohsa_act_85_of_1993(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    correct = "To protect the health, safety, and welfare of employees at work and safeguard members of the public against workplace-related hazards"
    distractors = [
        "To establish maximum retail prices that manufacturing businesses are permitted to charge for consumer goods",
        "To regulate the distribution of corporate dividends and determine the composition of company boards",
        "To enforce compulsory membership of all manufacturing workers in state-controlled political organizations",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="28_purpose_and_scope_of_ohsa_act_85_of_1993",
        title="Purpose and Scope of OHSA (Act 85 of 1993)",
        question_text=(
            "What is the overarching legislative purpose and scope of the Occupational Health and Safety Act (OHSA No. 85 of 1993) "
            "in the South African manufacturing environment?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "The primary purpose of the OHSA (No. 85 of 1993) is to establish and enforce health, safety, and welfare standards "
            "for workers in the workplace, and to protect other individuals (such as visitors, clients, or neighboring residents) against hazards arising from workplace activities."
        ),
        hints=[
            "Focus on health, safety, worker welfare, and public protection.",
            "OHSA sets statutory duties for employers, employees, and suppliers.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "State core purpose of OHSA regarding employee health and safety", "marks": 2},
            {"step": "Identify protection of visitors and public from operational risks", "marks": 2},
        ],
        misconception_tags=["confusing_ohsa_with_bcea_or_lra", "narrowing_ohsa_to_factory_workers_only"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_29_employer_responsibilities_under_ohsa(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Provide and maintain safe plant and systems of work, identify hazards, supply PPE, and provide necessary training and supervision"
    distractors = [
        "Instruct employees to conceal minor chemical spills from government safety inspectors",
        "Transfer all legal liability for factory accidents directly onto junior contract apprentices",
        "Withhold first-aid supplies until an accident victim signs a waiver of company compensation rights",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="29_employer_responsibilities_under_ohsa",
        title="Employer Responsibilities Under OHSA",
        question_text=(
            f"Under the Occupational Health and Safety Act, what key statutory responsibility is {scenario['leader']} "
            f"mandated to fulfill as an employer at {scenario['name']}?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Under OHSA Section 8, employers must provide and maintain working environments and systems of work that are safe "
            "and without risk to health. They must assess hazards, provide information/training, enforce precautionary measures, and supply free protective gear."
        ),
        hints=[
            "Employers bear primary duty of care: safe machinery, hazard assessment, training, and free PPE.",
            "Employers cannot contract out or shift this legal liability.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "State duty to provide safe systems of work and equipment", "marks": 2},
            {"step": "Identify hazard assessment, training, and safety supervision duties", "marks": 2},
        ],
        misconception_tags=["shifting_employer_duties_to_workers", "assuming_safety_training_is_discretionary"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_30_employee_responsibilities_and_rights_under_ohsa(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Take reasonable care of their own safety, wear prescribed PPE, follow health rules, and report unsafe conditions immediately"
    distractors = [
        "Disregard factory safety instructions whenever production quotas are behind schedule",
        "Tamper with emergency stop buttons to prevent automated machinery from cutting out",
        "Refuse to report near-miss accidents or broken machine guards to safety representatives",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="30_employee_responsibilities_and_rights_under_ohsa",
        title="Employee Responsibilities and Rights Under OHSA",
        question_text=(
            f"At {scenario['name']}, what statutory legal duty is imposed directly upon machine operators "
            f"and factory floor employees under Section 14 of the Occupational Health and Safety Act?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Employees have explicit statutory duties under OHSA Section 14: they must take reasonable care for the health and safety "
            "of themselves and co-workers, cooperate with employer health measures, wear prescribed PPE, and report any unsafe conditions or incidents before the end of the shift."
        ),
        hints=[
            "Employees must take reasonable care, wear PPE, and report hazards.",
            "Safety is a shared statutory responsibility.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "State employee duty to take reasonable care and wear PPE", "marks": 2},
            {"step": "Identify obligation to cooperate and report unsafe incidents promptly", "marks": 2},
        ],
        misconception_tags=["assuming_employees_have_no_legal_duties", "treating_hazard_reporting_as_optional"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_31_health_and_safety_representatives_and_committees(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Appoint at least one representative for every 50 employees in a factory and establish a committee when two or more representatives exist"
    distractors = [
        "Appoint a single representative only when the enterprise employs more than 1 000 permanent workers",
        "Abolish safety committees whenever trade unions participate in annual wage negotiations",
        "Mandate that only external corporate lawyers may serve as workplace health and safety representatives",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="31_health_and_safety_representatives_and_committees",
        title="Health and Safety Representatives and Committees",
        question_text=(
            f"Under the Occupational Health and Safety Act, what are the statutory thresholds and requirements for {scenario['name']} "
            f"regarding Health and Safety Representatives and Health and Safety Committees?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Under OHSA Section 17 & 19: Employers with more than 20 employees must designate in writing health and safety representatives "
            "(at least 1 per 50 employees in manufacturing/factories). Where two or more representatives are designated, a Health and Safety Committee must be established to review safety matters."
        ),
        hints=[
            "1 representative per 50 workers in shops/offices or 1 per 50 in factories (more than 20 employees overall).",
            "A committee is required when there are 2 or more safety representatives.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "State statutory threshold for health and safety representatives", "marks": 2},
            {"step": "Explain formation of safety committees when >=2 representatives exist", "marks": 2},
        ],
        misconception_tags=["confusing_representative_ratios", "ignoring_statutory_committee_mandate"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_32_purpose_and_core_components_of_workplace_safety_policy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "A statement of intent, company details of responsible personnel, hazard control arrangements, and executive endorsement by the CEO"
    distractors = [
        "A pricing schedule, customer credit terms, and quarterly sales commission formulas",
        "A registry of shareholder voting rights and stock option vesting dates",
        "A summary of television advertising expenditure and seasonal marketing discounts",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="32_purpose_and_core_components_of_workplace_safety_policy",
        title="Purpose and Core Components of Workplace Safety Policy",
        question_text=(
            f"To establish a robust safety culture at {scenario['name']}, {scenario['leader']} is reviewing the company's "
            f"workplace safety policy. What three core components must be included in this foundational safety document?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "A workplace safety policy defines an organization's commitment to safety and must include three core sections: "
            "(1) Statement of Intent (executive commitment and goals), (2) Company Details (who is responsible for safety), "
            "and (3) Arrangements (how hazards are controlled, evaluated, and reviewed), officially signed and dated by the CEO."
        ),
        hints=[
            "Three core parts: Statement of intent (what), Company details (who), Arrangements (how).",
            "Must be officially endorsed by top management / CEO.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify three core components of safety policy", "marks": 2},
            {"step": "Explain executive endorsement and accountability requirement", "marks": 2},
        ],
        misconception_tags=["confusing_safety_policy_with_operational_rosters", "omitting_executive_endorsement"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_33_evaluating_and_recommending_improvements_to_safety_policy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Conducting regular safety audits, reviewing incident logs annually or when machinery changes, and updating hazard control measures"
    distractors = [
        "Archiving the safety policy in a secure executive safe and never showing it to shop-floor workers",
        "Deleting all records of past factory accidents to ensure the company achieves an unblemished safety score",
        "Reviewing the safety policy only once every twenty-five years when factory buildings undergo structural rebuilding",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="33_evaluating_and_recommending_improvements_to_safety_policy",
        title="Evaluating and Recommending Improvements to Safety Policy",
        question_text=(
            f"During an annual review at {scenario['name']}, internal safety audits revealed recurring minor injuries near {scenario['hazard']}. "
            f"Which recommendation should management implement to effectively evaluate and upgrade the workplace safety policy?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Safety policies must be dynamic living documents. Evaluating and improving a policy requires conducting regular safety audits, "
            "reviewing accident and near-miss registers at least every 12 months (or whenever new machinery is introduced), and updating risk controls."
        ),
        hints=[
            "Policies must be reviewed annually or when operational processes change.",
            "Use safety audit data and incident logs to improve hazard controls.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Explain continuous evaluation via safety audits and incident logs", "marks": 2},
            {"step": "Recommend annual policy review and dynamic hazard control updates", "marks": 2},
        ],
        misconception_tags=["treating_safety_policies_as_static", "ignoring_incident_data_in_reviews"],
        diagram_spec=None,
        blooms_taxonomy="Evaluating",
    )


def build_34_safe_risk_assessment_framework_implementation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    correct = "S: Spot the hazard; A: Assess the risk; F: Fix the problem; E: Evaluate the results"
    distractors = [
        "S: Sell the product; A: Advertise the brand; F: Finance the growth; E: Expand the market",
        "S: Schedule production; A: Allocate machines; F: Follow up progress; E: Expedite orders",
        "S: Standardize output; A: Audit finances; F: Fire underperformers; E: Eliminate competitors",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="34_safe_risk_assessment_framework_implementation",
        title="S.A.F.E. Risk Assessment Framework Implementation",
        question_text=(
            "South African production managers often utilize the 'S.A.F.E.' protocol to conduct structured workplace "
            "hazard assessments. What do the four letters in the S.A.F.E. acronym stand for?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "The S.A.F.E. four-step risk assessment methodology consists of: Spot the hazard (identify dangerous conditions), "
            "Assess the risk (determine likelihood and severity of harm), Fix the problem (implement control measures), and Evaluate results (monitor effectiveness)."
        ),
        hints=[
            "Think of the four logical steps of safety: identify, evaluate, eliminate, review.",
            "S = Spot, A = Assess, F = Fix, E = Evaluate.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Correctly identify four phases of S.A.F.E. model", "marks": 2},
            {"step": "Explain progression from hazard spotting to evaluation", "marks": 2},
        ],
        misconception_tags=["confusing_safe_with_production_planning_acronyms", "misidentifying_safe_steps"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_35_meaning_and_importance_of_quality_control(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Inspecting products against established standards to prevent defective goods from reaching customers and maintain brand reputation"
    distractors = [
        "Setting the highest possible prices to convince consumers that expensive items are inherently superior",
        "Eliminating all manual labor and relying solely on unmonitored automated conveyor systems",
        "Writing promotional marketing copy claiming superior quality without conducting any testing",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="35_meaning_and_importance_of_quality_control",
        title="Meaning and Importance of Quality Control",
        question_text=(
            f"At {scenario['name']}, management prioritizes quality control for its {scenario['product']}. "
            f"What is the operational meaning and strategic importance of quality control?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Quality control is the inspection process that ensures goods or services consistently meet predetermined standards. "
            "It is vital because it catches defects before distribution, reduces customer returns, preserves brand reputation, and minimizes wastage."
        ),
        hints=[
            "Quality control checks outputs against standards.",
            "It prevents defective products from reaching the market.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define quality control as inspection against standards", "marks": 2},
            {"step": "Explain business benefits (defect prevention, customer trust)", "marks": 2},
        ],
        misconception_tags=["confusing_quality_with_high_price", "confusing_quality_control_with_pure_marketing"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_36_quality_control_versus_quality_assurance_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    correct = "Quality control inspects final outputs reactively to detect defects, while Quality assurance manages processes proactively to prevent defects"
    distractors = [
        "Quality control is applied only by government tax inspectors, while Quality assurance is performed by trade unions",
        "Quality control is used exclusively in job production, while Quality assurance is used only in agriculture",
        "There is no operational difference; both terms refer solely to issuing warranty certificates after purchase",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="36_quality_control_versus_quality_assurance_distinction",
        title="Quality Control versus Quality Assurance Distinction",
        question_text=(
            "In modern production management, what is the crucial distinction between Quality Control (QC) "
            "and Quality Assurance (QA)?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Quality Control (QC) is product-oriented and reactive: it inspects finished goods to detect and reject defects. "
            "Quality Assurance (QA) is process-oriented and proactive: it designs and regulates manufacturing systems to ensure defects do not occur in the first place."
        ),
        hints=[
            "QC = checking the product (inspection/reactive).",
            "QA = managing the process (prevention/proactive).",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Contrast product inspection (QC) with process prevention (QA)", "marks": 2},
            {"step": "Distinguish reactive defect detection from proactive systems management", "marks": 2},
        ],
        misconception_tags=["assuming_qc_and_qa_are_identical", "inverting_product_versus_process_orientation"],
        diagram_spec=None,
        blooms_taxonomy="Analyzing",
    )


def build_37_total_quality_management_tqm_core_principles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Total organization-wide commitment to customer satisfaction, continuous improvement, and making quality the responsibility of every employee"
    distractors = [
        "Delegating all quality inspections exclusively to a single junior officer seated in the basement warehouse",
        "Focusing purely on rapid production volume while discarding customer complaints without investigation",
        "Limiting quality discussions solely to the annual executive board meeting of shareholders",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="37_total_quality_management_tqm_core_principles",
        title="Total Quality Management (TQM) Core Principles",
        question_text=(
            f"If {scenario['name']} adopts Total Quality Management (TQM) across its manufacturing operations, "
            f"which core operational philosophy will guide the enterprise?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Total Quality Management (TQM) is an integrated, organization-wide philosophy where customer satisfaction "
            "is the primary goal. Quality is everyone's responsibility (not just inspectors), and all processes undergo continuous improvement."
        ),
        hints=[
            "TQM involves every department and every employee.",
            "Key principles: customer focus, total involvement, continuous improvement.",
            f"The core philosophy states: {correct[:40]}...",
        ],
        marking_schema=[
            {"step": "Identify organization-wide involvement in TQM", "marks": 2},
            {"step": "Explain customer satisfaction and universal quality responsibility", "marks": 2},
        ],
        misconception_tags=["isolating_quality_to_one_department", "ignoring_customer_focus_in_tqm"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_38_continuous_improvement_kaizen_and_customer_satisfaction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Kaizen involves ongoing, incremental improvements in processes, tools, and skills to progressively eliminate waste and exceed customer expectations"
    distractors = [
        "Kaizen involves declaring a permanent freeze on all technological upgrades to preserve historical traditions",
        "Kaizen mandates doubling working hours without pay whenever an operational flaw is identified",
        "Kaizen requires purchasing brand-new robotic factories every six months regardless of profitability",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="38_continuous_improvement_kaizen_and_customer_satisfaction",
        title="Continuous Improvement (Kaizen) and Customer Satisfaction",
        question_text=(
            f"Within the TQM framework at {scenario['name']}, management introduces the principle of continuous improvement (Kaizen). "
            f"What does this concept signify in the production environment?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Continuous improvement (often associated with the Japanese concept of Kaizen) means that small, incremental improvements "
            "are continuously made across all operations, machinery, and employee habits, steadily reducing waste and elevating customer satisfaction."
        ),
        hints=[
            "Kaizen = continuous, incremental improvement.",
            "Small ongoing upgrades across all processes eliminate waste over time.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define Kaizen as continuous incremental process improvement", "marks": 2},
            {"step": "Link waste elimination to heightened customer satisfaction", "marks": 2},
        ],
        misconception_tags=["confusing_kaizen_with_one_off_reengineering", "viewing_improvement_as_top_down_only"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_39_role_of_south_african_bureau_of_standards_sabs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Sets national quality and safety standards, tests and certifies products, and awards the SABS mark of approval"
    distractors = [
        "Sets commercial lending interest rates for industrial commercial property acquisitions",
        "Resolves wage disputes between registered trade unions and employer federations at the CCMA",
        "Registers corporate trademarks and company intellectual property at the CIPC",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="39_role_of_south_african_bureau_of_standards_sabs",
        title="Role of the South African Bureau of Standards (SABS)",
        question_text=(
            f"When {scenario['name']} submits its {scenario['product']} for testing to earn the SABS mark of approval, "
            f"what key national role is being performed by the South African Bureau of Standards (SABS)?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "The SABS is South Africa's statutory standardization body headquartered in Pretoria. It develops and publishes national standards, "
            "tests products against quality and safety benchmarks, and awards the official SABS certification mark to compliant goods."
        ),
        hints=[
            "SABS sets national standards and tests products for quality and safety.",
            "The SABS mark assures consumers that products comply with strict standards.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify statutory standard-setting function of SABS", "marks": 2},
            {"step": "Explain product testing, certification, and the SABS mark of approval", "marks": 2},
        ],
        misconception_tags=["confusing_sabs_with_cipc_or_ccma", "assuming_sabs_sets_retail_prices"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_40_role_of_international_organisation_for_standardisation_iso(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Provides globally recognized standards (such as ISO 9001) that assure international consistency, quality management, and export credibility"
    distractors = [
        "Determines foreign exchange conversion rates between the South African Rand and US Dollar",
        "Provides commercial short-term loans to export manufacturers facing temporary cash crunches",
        "Issues passports and work visas for foreign skilled artisans entering South Africa",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="40_role_of_international_organisation_for_standardisation_iso",
        title="Role of International Organisation for Standardisation (ISO)",
        question_text=(
            f"Why is obtaining ISO 9001 certification highly beneficial for {scenario['name']} when exporting "
            f"its {scenario['product']} to international global markets?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "ISO (International Organisation for Standardisation) publishes internationally harmonized management standards (e.g. ISO 9001 for quality). "
            "Accreditation signals to global buyers that the firm follows rigorous quality assurance procedures, boosting export credibility and consistency."
        ),
        hints=[
            "ISO sets international standards across countries.",
            "ISO 9001 certification signals world-class quality management to foreign buyers.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "State role of ISO in setting international quality management standards", "marks": 2},
            {"step": "Explain export credibility and global customer assurance", "marks": 2},
        ],
        misconception_tags=["confusing_iso_with_imf_or_wto", "assuming_iso_only_applies_locally"],
        diagram_spec=None,
        blooms_taxonomy="Analyzing",
    )


def build_41_composition_and_functions_of_quality_circles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Small voluntary groups of 3 to 12 workers from different departments who meet regularly to analyze and resolve work-related quality problems"
    distractors = [
        "External government auditors who arrive unannounced once a decade to impound company vehicles",
        "A committee of majority shareholders who meet to vote on annual corporate dividend distributions",
        "An exclusive club of executive board members discussing personal golf club memberships",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="41_composition_and_functions_of_quality_circles",
        title="Composition and Functions of Quality Circles",
        question_text=(
            f"As part of its TQM strategy at {scenario['name']}, management establishes 'Quality Circles'. "
            f"What is the composition and operational function of a quality circle?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "A Quality Circle consists of a small voluntary group of 3 to 12 employees (often from cross-functional areas) "
            "who perform related work and meet regularly to identify, analyze, and brainstorm practical solutions to quality, safety, and productivity issues."
        ),
        hints=[
            "Group size is typically 3 to 12 workers.",
            "They meet voluntarily to analyze and solve quality/process problems.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify group size (3 to 12 members) and voluntary nature", "marks": 2},
            {"step": "Explain problem-solving function for quality, safety, and productivity", "marks": 2},
        ],
        misconception_tags=["confusing_quality_circles_with_board_committees", "assuming_circles_are_externally_mandated"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_42_primary_costs_direct_raw_materials_and_direct_labour(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    raw_material = rng.randint(40, 150) * 1000
    direct_labour = rng.randint(30, 120) * 1000
    primary_cost = raw_material + direct_labour

    correct = f"Primary cost = R{primary_cost:,.0f} (Direct raw materials of R{raw_material:,.0f} + Direct labour of R{direct_labour:,.0f})"
    distractors = [
        f"Primary cost = R{raw_material * 2:,.0f} (Calculated by doubling raw material costs)",
        f"Primary cost = R{abs(raw_material - direct_labour):,.0f} (Calculated by subtracting labour from raw materials)",
        f"Primary cost = R{primary_cost + 50000:,.0f} (Calculated by including factory building insurance)",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="42_primary_costs_direct_raw_materials_and_direct_labour",
        title="Primary Costs: Direct Raw Materials and Direct Labour",
        question_text=(
            f"A South African manufacturing enterprise incurs direct raw material costs of R{raw_material:,.0f} "
            f"and direct assembly line labour wages of R{direct_labour:,.0f} during a monthly production cycle. "
            f"What is the Primary Cost incurred by the enterprise?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            f"Primary Cost (Prime Cost) is the sum of direct material costs and direct labour costs. "
            f"Calculation: R{raw_material:,.0f} + R{direct_labour:,.0f} = R{primary_cost:,.0f}. Overhead expenses are excluded."
        ),
        hints=[
            "Formula: Primary Cost = Direct Material Cost + Direct Labour Cost.",
            "Do not add overhead expenses to prime costs.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "State Primary Cost formula (Direct Material + Direct Labour)", "marks": 2},
            {"step": "Perform accurate calculation yielding Primary Cost", "marks": 2},
        ],
        misconception_tags=["including_overheads_in_primary_cost", "confusing_direct_labour_with_indirect_salaries"],
        diagram_spec=None,
        blooms_taxonomy="Applying",
    )


def build_43_overhead_expenses_fixed_versus_variable_overheads(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    correct = "Fixed overheads remain constant regardless of output (e.g. factory rent, insurance), whereas Variable overheads fluctuate with production volume (e.g. machine electricity, glue and packaging)"
    distractors = [
        "Fixed overheads fluctuate every hour with worker shifts, whereas Variable overheads never change over a century",
        "Fixed overheads are paid exclusively to raw material farmers, whereas Variable overheads are paid to government tax officers",
        "Fixed overheads include only direct line wages, whereas Variable overheads include only company director dividends",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="43_overhead_expenses_fixed_versus_variable_overheads",
        title="Overhead Expenses: Fixed versus Variable Overheads",
        question_text=(
            "When analyzing factory overhead expenses in Business Studies, what is the fundamental difference "
            "between Fixed Overhead Expenses and Variable Overhead Expenses?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Overheads are indirect costs of production. Fixed overheads (e.g. factory rent, depreciation, insurance, supervisory salaries) "
            "do not change with output levels. Variable overheads (e.g. machine electricity, packaging materials, lubricants) increase or decrease in direct proportion to units produced."
        ),
        hints=[
            "Fixed costs do NOT change when output increases or decreases.",
            "Variable costs change directly as more or fewer units are produced.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define fixed overheads with valid examples (rent, insurance)", "marks": 2},
            {"step": "Define variable overheads with valid examples (electricity, packaging)", "marks": 2},
        ],
        misconception_tags=["confusing_fixed_and_variable_behaviors", "misclassifying_factory_rent_as_variable"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_44_calculation_of_total_fixed_costs_and_total_variable_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    rent = rng.randint(8, 20) * 1000
    insurance = rng.randint(4, 10) * 1000
    manager_salary = rng.randint(25, 45) * 1000
    
    electricity = rng.randint(5, 12) * 1000
    glue_screws = rng.randint(2, 6) * 1000

    total_fixed = rent + insurance + manager_salary
    total_variable = electricity + glue_screws

    correct = f"Total Fixed Costs = R{total_fixed:,.0f} | Total Variable Costs = R{total_variable:,.0f}"
    distractors = [
        f"Total Fixed Costs = R{total_fixed + electricity:,.0f} | Total Variable Costs = R{glue_screws:,.0f}",
        f"Total Fixed Costs = R{total_variable:,.0f} | Total Variable Costs = R{total_fixed:,.0f}",
        f"Total Fixed Costs = R{total_fixed - insurance:,.0f} | Total Variable Costs = R{total_variable + insurance:,.0f}",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="44_calculation_of_total_fixed_costs_and_total_variable_costs",
        title="Calculation of Total Fixed Costs and Total Variable Costs",
        question_text=(
            f"An industrial workshop reports the following monthly expenses:\n"
            f"• Factory Rent: R{rent:,.0f}\n"
            f"• Equipment Insurance: R{insurance:,.0f}\n"
            f"• Factory Manager's Salary: R{manager_salary:,.0f}\n"
            f"• Factory Electricity: R{electricity:,.0f}\n"
            f"• Consumable Screws & Glue: R{glue_screws:,.0f}\n"
            f"Calculate the Total Fixed Costs and Total Variable Costs."
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            f"Fixed Costs: Rent (R{rent:,.0f}) + Insurance (R{insurance:,.0f}) + Manager's Salary (R{manager_salary:,.0f}) = R{total_fixed:,.0f}.\n"
            f"Variable Costs: Electricity (R{electricity:,.0f}) + Consumables (R{glue_screws:,.0f}) = R{total_variable:,.0f}."
        ),
        hints=[
            "Fixed costs = Rent + Insurance + Manager's Salary.",
            "Variable costs = Electricity + Consumables (glue/screws).",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Sum fixed cost items correctly", "marks": 2},
            {"step": "Sum variable cost items correctly", "marks": 2},
        ],
        misconception_tags=["misallocating_electricity_to_fixed", "misallocating_manager_salary_to_variable"],
        diagram_spec=None,
        blooms_taxonomy="Applying",
    )


def build_45_calculation_of_total_production_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    primary_cost = rng.randint(80, 250) * 1000
    fixed_overhead = rng.randint(30, 80) * 1000
    variable_overhead = rng.randint(15, 50) * 1000
    total_cost = primary_cost + fixed_overhead + variable_overhead

    correct = f"Total Production Cost = R{total_cost:,.0f} (Primary Cost R{primary_cost:,.0f} + Overheads R{fixed_overhead + variable_overhead:,.0f})"
    distractors = [
        f"Total Production Cost = R{primary_cost + fixed_overhead:,.0f} (Omitting variable overheads)",
        f"Total Production Cost = R{primary_cost:,.0f} (Omitting all overhead expenses)",
        f"Total Production Cost = R{total_cost * 2:,.0f} (Doubling overhead expenses)",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="45_calculation_of_total_production_cost",
        title="Calculation of Total Production Cost",
        question_text=(
            f"A manufacturing company calculates its production expenses for the term as follows:\n"
            f"• Primary Cost (Direct Material + Direct Labour): R{primary_cost:,.0f}\n"
            f"• Fixed Overhead Expenses: R{fixed_overhead:,.0f}\n"
            f"• Variable Overhead Expenses: R{variable_overhead:,.0f}\n"
            f"What is the Total Production Cost incurred by the business?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            f"Total Production Cost = Primary Cost + Overhead Expenses (Fixed + Variable).\n"
            f"Total Production Cost = R{primary_cost:,.0f} + R{fixed_overhead:,.0f} + R{variable_overhead:,.0f} = R{total_cost:,.0f}."
        ),
        hints=[
            "Total Production Cost = Primary Cost + Total Overhead Expenses.",
            "Add primary costs to both fixed and variable overheads.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "State Total Cost formula (Primary Cost + Overhead Expenses)", "marks": 2},
            {"step": "Accurately compute total production expenditure", "marks": 2},
        ],
        misconception_tags=["omitting_variable_overheads_from_total_cost", "confusing_primary_cost_with_total_cost"],
        diagram_spec=None,
        blooms_taxonomy="Applying",
    )


def build_46_calculation_of_unit_cost_and_cost_price(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    units = rng.choice([2000, 4000, 5000, 10000, 20000])
    unit_cost_val = rng.choice([25, 40, 50, 75, 120])
    total_cost = units * unit_cost_val

    correct = f"Unit Cost = R{unit_cost_val:.2f} per unit (R{total_cost:,.0f} total cost ÷ {units:,.0f} units produced)"
    distractors = [
        f"Unit Cost = R{unit_cost_val * 2:.2f} per unit (Dividing total cost by half the units)",
        f"Unit Cost = R{total_cost - units:,.2f} per unit (Subtracting units from total cost)",
        f"Unit Cost = R{unit_cost_val / 2:.2f} per unit (Arbitrary half calculation)",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="46_calculation_of_unit_cost_and_cost_price",
        title="Calculation of Unit Cost and Cost Price",
        question_text=(
            f"An enterprise incurs a Total Production Cost of R{total_cost:,.0f} to manufacture {units:,.0f} units of a product. "
            f"What is the Unit Cost (Cost Price per unit) of each finished item?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            f"Unit Cost = Total Production Cost ÷ Number of Units Produced.\n"
            f"Unit Cost = R{total_cost:,.0f} ÷ {units:,.0f} units = R{unit_cost_val:.2f} per unit."
        ),
        hints=[
            "Formula: Unit Cost = Total Cost ÷ Output Units.",
            "Divide total expenditure by the number of units manufactured.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "State Unit Cost formula (Total Cost ÷ Units)", "marks": 2},
            {"step": "Calculate accurate unit cost", "marks": 2},
        ],
        misconception_tags=["multiplying_instead_of_dividing_units", "confusing_unit_cost_with_selling_price"],
        diagram_spec=None,
        blooms_taxonomy="Applying",
    )


def build_47_calculation_of_selling_price_with_markup_and_profit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost_price = rng.choice([50, 80, 100, 150, 200])
    markup_pct = rng.choice([25, 30, 40, 50, 60])
    profit_per_unit = cost_price * (markup_pct / 100.0)
    selling_price = cost_price + profit_per_unit

    correct = f"Selling Price = R{selling_price:.2f} (Cost Price R{cost_price:.2f} + {markup_pct}% Markup of R{profit_per_unit:.2f})"
    distractors = [
        f"Selling Price = R{cost_price - profit_per_unit:.2f} (Subtracting markup from cost price)",
        f"Selling Price = R{cost_price * (markup_pct / 10):.2f} (Incorrect decimal shift)",
        f"Selling Price = R{cost_price + markup_pct:.2f} (Adding markup percentage directly as Rands)",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="47_calculation_of_selling_price_with_markup_and_profit",
        title="Calculation of Selling Price with Markup and Profit",
        question_text=(
            f"A manufacturer calculates a unit cost price of R{cost_price:.2f}. "
            f"The business applies a {markup_pct}% profit markup on the cost price to determine its retail price. "
            f"What is the final Selling Price per unit?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            f"Selling Price = Cost Price + Profit Markup on Cost.\n"
            f"Profit Markup = R{cost_price:.2f} × {markup_pct}% = R{profit_per_unit:.2f}.\n"
            f"Selling Price = R{cost_price:.2f} + R{profit_per_unit:.2f} = R{selling_price:.2f}."
        ),
        hints=[
            "Formula: Selling Price = Cost Price + (Cost Price × Markup %).",
            f"Calculate {markup_pct}% of R{cost_price:.2f} and add it to the cost price.",
            f"The resulting selling price is: {correct[:35]}...",
        ],
        marking_schema=[
            {"step": "Calculate markup profit amount", "marks": 2},
            {"step": "Determine final selling price by adding markup to cost price", "marks": 2},
        ],
        misconception_tags=["adding_percentage_directly_to_rand_amount", "confusing_markup_on_cost_with_margin_on_sales"],
        diagram_spec=None,
        blooms_taxonomy="Applying",
    )


def build_48_calculation_of_contribution_margin_per_unit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selling_price = rng.choice([60, 80, 100, 120, 150, 200])
    variable_cost = rng.choice([25, 35, 45, 50, 70])
    if variable_cost >= selling_price:
        variable_cost = selling_price - 20
    contribution_margin = selling_price - variable_cost

    correct = f"Contribution Margin = R{contribution_margin:.2f} per unit (Selling price R{selling_price:.2f} – Variable cost R{variable_cost:.2f})"
    distractors = [
        f"Contribution Margin = R{selling_price + variable_cost:.2f} per unit (Adding selling price and variable cost)",
        f"Contribution Margin = R{selling_price * variable_cost:.2f} per unit (Multiplying price by variable cost)",
        f"Contribution Margin = R{variable_cost:.2f} per unit (Equal to variable cost)",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="48_calculation_of_contribution_margin_per_unit",
        title="Calculation of Contribution Margin per Unit",
        question_text=(
            f"An enterprise sells a manufactured item at a Selling Price of R{selling_price:.2f} per unit. "
            f"The Variable Cost incurred to produce each unit is R{variable_cost:.2f}. "
            f"What is the Contribution Margin per unit that contributes toward covering fixed costs?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            f"Contribution Margin per unit indicates how much revenue from each unit sold contributes toward covering fixed overheads.\n"
            f"Formula: Contribution Margin = Selling Price – Variable Cost per unit.\n"
            f"Calculation: R{selling_price:.2f} – R{variable_cost:.2f} = R{contribution_margin:.2f}."
        ),
        hints=[
            "Contribution Margin = Selling Price – Variable Cost per unit.",
            "Subtract unit variable cost from unit selling price.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "State Contribution Margin formula (Selling Price - Variable Cost)", "marks": 2},
            {"step": "Compute accurate unit contribution margin", "marks": 2},
        ],
        misconception_tags=["adding_variable_cost_to_selling_price", "confusing_contribution_margin_with_gross_profit"],
        diagram_spec=None,
        blooms_taxonomy="Applying",
    )


def build_49_calculation_of_break_even_point_in_units_and_revenue(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    fc = rng.choice([20000, 30000, 50000, 75000, 100000])
    sp = rng.choice([50, 80, 100, 120, 200])
    vc = rng.choice([20, 30, 40, 60, 100])
    if vc >= sp:
        vc = sp - 25

    cm = sp - vc
    bep_units = fc / cm
    bep_rev = bep_units * sp

    svg = build_break_even_analysis_chart_svg(seed, fc, vc, sp, bep_units)

    correct = f"Break-Even Point = {bep_units:,.1f} units | Break-Even Revenue = R{bep_rev:,.0f}"
    distractors = [
        f"Break-Even Point = {bep_units * 2:,.1f} units | Break-Even Revenue = R{bep_rev * 2:,.0f}",
        f"Break-Even Point = {fc / sp:,.1f} units | Break-Even Revenue = R{fc:,.0f}",
        f"Break-Even Point = {fc / vc:,.1f} units | Break-Even Revenue = R{bep_rev / 2:,.0f}",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="49_calculation_of_break_even_point_in_units_and_revenue",
        title="Calculation of Break-Even Point in Units and Revenue",
        question_text=(
            f"Refer to the break-even chart. A manufacturing business records Fixed Costs of R{fc:,.0f} per month, "
            f"a Selling Price of R{sp:.2f} per unit, and a Variable Cost of R{vc:.2f} per unit. "
            f"Calculate the Break-Even Point in units and the corresponding Break-Even Revenue."
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            f"Step 1: Calculate Contribution Margin = Selling Price – Variable Cost = R{sp:.2f} – R{vc:.2f} = R{cm:.2f}.\n"
            f"Step 2: Calculate Break-Even Point (Units) = Fixed Costs ÷ Contribution Margin = R{fc:,.0f} ÷ R{cm:.2f} = {bep_units:,.1f} units.\n"
            f"Step 3: Break-Even Revenue = Break-Even Units × Selling Price = {bep_units:,.1f} × R{sp:.2f} = R{bep_rev:,.0f}."
        ),
        hints=[
            "First find Contribution Margin: Selling Price – Variable Cost.",
            "Break-Even Units = Fixed Costs ÷ Contribution Margin.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Calculate Contribution Margin", "marks": 1},
            {"step": "Calculate Break-Even Point in units (Fixed Costs ÷ CM)", "marks": 2},
            {"step": "Calculate Break-Even Revenue (BEP units × Selling Price)", "marks": 1},
        ],
        misconception_tags=["dividing_fixed_costs_by_selling_price_instead_of_cm", "omitting_contribution_margin"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Applying",
    )


def build_50_graphical_interpretation_of_break_even_analysis_chart(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    fc = rng.choice([25000, 40000, 60000, 80000])
    sp = rng.choice([60, 90, 120, 150])
    vc = rng.choice([25, 35, 50, 70])
    if vc >= sp:
        vc = sp - 30

    cm = sp - vc
    bep_units = fc / cm

    svg = build_break_even_analysis_chart_svg(seed, fc, vc, sp, bep_units)

    correct = "The intersection where Total Cost equals Total Revenue; output below this point results in a financial loss, while output above generates profit"
    distractors = [
        "The point where variable costs equal fixed costs, after which all employee wages are completely eliminated",
        "The origin (0;0) where zero units are produced and zero rent or municipal utilities are owed",
        "The highest point on the graph where factory production capacity has broken down mechanically",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="50_graphical_interpretation_of_break_even_analysis_chart",
        title="Graphical Interpretation of Break-Even Analysis Chart",
        question_text=(
            "Refer to the break-even analysis chart. What is the fundamental graphical interpretation of the Break-Even Point (BEP) "
            "where the Total Cost (TC) line intersects the Total Revenue (TR) line?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "On a Break-Even Chart, the Break-Even Point is the intersection where Total Revenue exactly equals Total Costs (zero profit, zero loss). "
            "The area to the left/below this point represents the Loss Zone (where costs exceed revenue), while the area to the right/above represents the Profit Zone."
        ),
        hints=[
            "BEP is where Total Revenue line intersects Total Cost line.",
            "Below BEP = Loss; Above BEP = Profit.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify intersection of Total Revenue and Total Cost curves", "marks": 2},
            {"step": "Differentiate Loss Zone below BEP and Profit Zone above BEP", "marks": 2},
        ],
        misconception_tags=["confusing_loss_and_profit_zones", "misidentifying_bep_intersection"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


# ---------------------------------------------------------------------------
# Registry Map for 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_precautionary_measures_when_handling_industrial_machinery": build_26_precautionary_measures_when_handling_industrial_machinery,
    "27_personal_protective_equipment_ppe_requirements": build_27_personal_protective_equipment_ppe_requirements,
    "28_purpose_and_scope_of_ohsa_act_85_of_1993": build_28_purpose_and_scope_of_ohsa_act_85_of_1993,
    "29_employer_responsibilities_under_ohsa": build_29_employer_responsibilities_under_ohsa,
    "30_employee_responsibilities_and_rights_under_ohsa": build_30_employee_responsibilities_and_rights_under_ohsa,
    "31_health_and_safety_representatives_and_committees": build_31_health_and_safety_representatives_and_committees,
    "32_purpose_and_core_components_of_workplace_safety_policy": build_32_purpose_and_core_components_of_workplace_safety_policy,
    "33_evaluating_and_recommending_improvements_to_safety_policy": build_33_evaluating_and_recommending_improvements_to_safety_policy,
    "34_safe_risk_assessment_framework_implementation": build_34_safe_risk_assessment_framework_implementation,
    "35_meaning_and_importance_of_quality_control": build_35_meaning_and_importance_of_quality_control,
    "36_quality_control_versus_quality_assurance_distinction": build_36_quality_control_versus_quality_assurance_distinction,
    "37_total_quality_management_tqm_core_principles": build_37_total_quality_management_tqm_core_principles,
    "38_continuous_improvement_kaizen_and_customer_satisfaction": build_38_continuous_improvement_kaizen_and_customer_satisfaction,
    "39_role_of_south_african_bureau_of_standards_sabs": build_39_role_of_south_african_bureau_of_standards_sabs,
    "40_role_of_international_organisation_for_standardisation_iso": build_40_role_of_international_organisation_for_standardisation_iso,
    "41_composition_and_functions_of_quality_circles": build_41_composition_and_functions_of_quality_circles,
    "42_primary_costs_direct_raw_materials_and_direct_labour": build_42_primary_costs_direct_raw_materials_and_direct_labour,
    "43_overhead_expenses_fixed_versus_variable_overheads": build_43_overhead_expenses_fixed_versus_variable_overheads,
    "44_calculation_of_total_fixed_costs_and_total_variable_costs": build_44_calculation_of_total_fixed_costs_and_total_variable_costs,
    "45_calculation_of_total_production_cost": build_45_calculation_of_total_production_cost,
    "46_calculation_of_unit_cost_and_cost_price": build_46_calculation_of_unit_cost_and_cost_price,
    "47_calculation_of_selling_price_with_markup_and_profit": build_47_calculation_of_selling_price_with_markup_and_profit,
    "48_calculation_of_contribution_margin_per_unit": build_48_calculation_of_contribution_margin_per_unit,
    "49_calculation_of_break_even_point_in_units_and_revenue": build_49_calculation_of_break_even_point_in_units_and_revenue,
    "50_graphical_interpretation_of_break_even_analysis_chart": build_50_graphical_interpretation_of_break_even_analysis_chart,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

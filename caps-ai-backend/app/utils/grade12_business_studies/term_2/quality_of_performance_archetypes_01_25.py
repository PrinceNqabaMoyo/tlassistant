"""Grade 12 Business Studies Term 2 Topic 10: Quality of performance.
Archetypes 01 to 25: Foundational Quality Concepts, Business Function Indicators,
TQM Philosophy, Core Element Impacts, and PDCA Initial Phases.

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


def gen_01_meaning_and_concept_of_quality(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"At {ent['company']} in {ent['city']}, executive {ent['executive']} addresses the senior management team.\n\n"
        f"Which statement best defines the commercial meaning of 'Quality' in modern enterprise operations?"
    )

    correct = (
        "The ability of a product or service to consistently satisfy and exceed the explicit and latent needs of consumers, "
        "measured against specific criteria such as reliability, durability, safety, physical appearance, and after-sales service."
    )
    distractors = [
        "The arbitrary aesthetic personal preference of the factory floor supervisor without reference to consumer expectations.",
        "The statutory minimum quantity of scrap metal that a manufacturing facility is compelled to dump into landfills monthly.",
        "The practice of charging the highest possible retail price regardless of whether the product functions reliably.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "In Business Studies, quality is fundamentally customer-centric: it is the fitness for purpose and capacity of goods/services to satisfy consumer "
        "needs reliably, durably, and efficiently without defects or unnecessary delays."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Meaning and Concept of Quality",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="01_meaning_and_concept_of_quality",
        misconception_tag="equating_quality_solely_with_high_price_rather_than_customer_satisfaction",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_02_quality_control_vs_quality_assurance(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"During an operational audit at {ent['company']}, supervisors contrast Quality Control (QC) with Quality Assurance (QA).\n\n"
        f"Which operational comparison accurately distinguishes Quality Control from Quality Assurance?"
    )

    correct = (
        "Quality Control is a reactive system that inspects finished products at the end of the line to discard defects, "
        "whereas Quality Assurance is a proactive process-management framework carried out during and after production to build quality in and prevent defects."
    )
    distractors = [
        "Quality Control is conducted by external trade unions, whereas Quality Assurance is an informal advertising slogan.",
        "Quality Control prevents all machine breakdowns in advance, while Quality Assurance only counts scrap metal at year-end.",
        "Quality Control is used exclusively by retail banks, while Quality Assurance is only applicable to informal spaza shops.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Quality Control (QC) is 'checking for quality' at the end of the production line (reactive inspection of final outputs). "
        "Quality Assurance (QA) is 'building in quality' at every stage of the process to get it right the first time and prevent errors."
    )

    svg = build_cost_of_quality_pyramid_svg(active_tier="appraisal", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Control vs. Quality Assurance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="02_quality_control_vs_quality_assurance",
        misconception_tag="confusing_reactive_qc_inspection_with_proactive_qa_process_engineering",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_03_quality_management_vs_quality_performance(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Executive {ent['executive']} evaluates how top management policies translate into departmental results at {ent['company']}.\n\n"
        f"How does 'Quality Management' differ from 'Quality Performance' in business operations?"
    )

    correct = (
        "Quality Management refers to the overarching techniques, tools, and policies designed by leadership to achieve consistent standards, "
        "whereas Quality Performance is the measured, actual output of each department benchmarked against those specified standards."
    )
    distractors = [
        "Quality Management is the total number of customer returns, while Quality Performance is the legal registration fee paid to CIPC.",
        "Quality Management only applies to the cleaning staff, while Quality Performance is measured only by the CEO's personal salary.",
        "Both terms are identical in legal scope and refer exclusively to double-entry financial bookkeeping.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Quality Management encompasses the strategic tools, guidelines, and systems established by management to drive consistency. "
        "Quality Performance is the operational execution and empirical metric achieved by departments when measured against those benchmarks."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Management vs. Quality Performance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="03_quality_management_vs_quality_performance",
        misconception_tag="failing_to_distinguish_managerial_frameworks_from_operational_departmental_outputs",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_04_quality_management_systems_qms_benefits(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"{ent['company']} successfully implements an ISO 9001 certified Quality Management System (QMS).\n\n"
        f"Which set of strategic benefits does an enterprise secure through an effective Quality Management System?"
    )

    correct = (
        "Resource waste and production delays are minimized, customer retention and brand loyalty increase, employee morale improves through clear procedures, "
        "and the business strengthens its competitive edge in domestic and export markets."
    )
    distractors = [
        "The enterprise is excused from paying corporate tax to SARS and receives free municipal water indefinitely.",
        "All employee performance reviews are permanently banned by the Department of Employment and Labour.",
        "The company is granted a monopoly license prohibiting all competitors from trading in South Africa.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A structured QMS standardizes best practices across the organization. It eliminates redundant activities, prevents costly errors, "
        "ensures consistent customer satisfaction, and builds international credibility for global market expansion."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Benefits of a Quality Management System (QMS)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="04_quality_management_systems_qms_benefits",
        misconception_tag="viewing_qms_as_empty_administrative_bureaucracy_rather_than_a_productivity_driver",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_05_general_management_function_quality_indicators(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Evaluating the contribution of the General Management Function to overall business success at {ent['company']}:\n\n"
        f"Which indicator provides clear evidence of high-quality performance in General Management?"
    )

    correct = (
        "Developing, communicating, and executing effective strategic plans, setting clear organizational priorities, allocating resources efficiently, "
        "and leading by example regarding ethics, professionalism, and productivity."
    )
    distractors = [
        "Personally inspecting every bolt on the factory floor while neglecting long-term strategic market positioning.",
        "Operating without budgets or performance metrics to ensure maximum chaos and unpredictability in operations.",
        "Concealing corporate vision and values from staff members to keep them guessing about company goals.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "General Management succeeds by setting strategic vision, establishing clear norms and control mechanisms, allocating resources "
        "judiciously across all eight functions, and embodying exemplary ethical leadership."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Indicators: General Management Function",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="05_general_management_function_quality_indicators",
        misconception_tag="confusing_general_management_strategic_governance_with_low_level_manual_tasks",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_06_production_function_quality_indicators(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"In assessing the operational performance of the Production Function at {ent['company']}:\n\n"
        f"Which operational practice reflects a key quality indicator for the Production Function?"
    )

    correct = (
        "Manufacturing products strictly according to design specifications at the lowest possible cost, monitoring processes to identify root causes "
        "of defects, and ensuring finished goods are safe, reliable, and durable."
    )
    distractors = [
        "Bypassing all machine maintenance to produce defective items as quickly as possible.",
        "Refusing to communicate product blueprints or safety guidelines to factory machine operators.",
        "Using substandard, hazardous raw materials to maximize short-term cash margins regardless of consumer safety.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Production quality indicators center on rigorous production planning, adhering to precise engineering specifications, "
        "minimizing waste and unit costs, and identifying root causes of breakdowns to maintain product safety and reliability."
    )

    svg = build_cost_of_quality_pyramid_svg(active_tier="prevention", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Indicators: Production Function",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="06_production_function_quality_indicators",
        misconception_tag="prioritizing_speed_and_volume_over_precision_specifications_and_safety",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_07_purchasing_function_quality_indicators(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"The Purchasing (Procurement) Function at {ent['company']} plays a vital role in supply chain integrity.\n\n"
        f"Which set of actions demonstrates high-quality performance within the Purchasing Function?"
    )

    correct = (
        "Ordering the right quantities of raw materials at competitive prices, selecting reliable and vetted suppliers, ensuring timeous delivery, "
        "and maintaining accurate inventory control systems to prevent stockouts and pilferage."
    )
    distractors = [
        "Purchasing raw materials haphazardly from untraceable black-market vendors without checking quality standards.",
        "Placing orders months late and ignoring production schedules so that factory assembly lines stand idle.",
        "Hoarding five years of perishable raw materials in unventilated warehouses until they rot.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Purchasing quality requires the 'five rights' of procurement: right quality, right quantity, right time, right price, and right supplier. "
        "Close coordination with production ensures smooth manufacturing flow without excess holding costs."
    )

    svg = build_cost_of_quality_pyramid_svg(active_tier="prevention", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Indicators: Purchasing Function",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="07_purchasing_function_quality_indicators",
        misconception_tag="believing_purchasing_is_merely_buying_the_cheapest_input_regardless_of_quality",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_08_marketing_function_quality_indicators(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"In assessing how the Marketing Function contributes to the commercial success of {ent['company']}:\n\n"
        f"Which quality indicator reflects exemplary marketing execution under South African consumer standards?"
    )

    correct = (
        "Conducting rigorous market research to identify customer needs, adhering strictly to ethical advertising standards without misleading claims, "
        "differentiating products effectively, and providing exceptional customer service to foster long-term brand loyalty."
    )
    distractors = [
        "Running deceptive advertising campaigns that exaggerate product capabilities to trick vulnerable consumers.",
        "Refusing to conduct any customer surveys or competitive analysis on the assumption that products sell themselves.",
        "Fixing prices in secret collusion with competitors in violation of the Competition Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Marketing quality indicators include ethical advertising (ASA code adherence), customer-centric service, insightful market research, "
        "product differentiation, and strategic pricing that earns sustainable market share and customer trust."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="satisfaction", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Indicators: Marketing Function",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="08_marketing_function_quality_indicators",
        misconception_tag="equating_marketing_quality_with_deceptive_or_aggressive_hard_sell_tactics",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_09_financial_function_quality_indicators(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"The Financial Function at {ent['company']} manages capital resources and monetary controls.\n\n"
        f"Which indicator represents high-quality performance in the Financial Function?"
    )

    correct = (
        "Preparing accurate budgets, negotiating favorable interest rates to reduce borrowing costs, updating financial records timeously, "
        "enforcing strict internal controls to prevent fraud, and ensuring accurate and prompt tax remittances to SARS."
    )
    distractors = [
        "Falsifying ledger entries to hide trading losses from external auditors and tax authorities.",
        "Borrowing capital at exorbitant predatory rates without evaluating the company's debt servicing capacity.",
        "Allowing trade debtors to default for twelve months without issuing reminders or enforcing credit policies.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Financial function quality indicators include robust budgeting, cash flow velocity management, fraud prevention controls, "
        "optimal debt-equity structuring, and full statutory tax compliance under SARS."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="finance", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Indicators: Financial Function",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="09_financial_function_quality_indicators",
        misconception_tag="neglecting_internal_fraud_controls_as_a_core_quality_dimension_of_finance",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_10_public_relations_function_quality_indicators(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Following an operational mishap at {ent['company']}, the Public Relations (PR) Function takes charge of external communication.\n\n"
        f"Which quality indicator reflects professional excellence in the Public Relations Function?"
    )

    correct = (
        "Responding instantly and transparently to negative publicity, releasing truthful press releases, cultivating positive stakeholder relationships, "
        "and implementing sustainable Corporate Social Investment (CSI) programs that enhance corporate reputation."
    )
    distractors = [
        "Denying verified industrial accidents and threatening journalists who report on factory safety violations.",
        "Bribing municipal officials to suppress negative environmental pollution findings.",
        "Ignoring all customer inquiries and shutting down telephone switchboards during public crises.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "PR quality indicators encompass rapid crisis communication, positive community engagement through meaningful CSI, "
        "professional telephone etiquette, and transparent stakeholder alignment that safeguards the corporate brand."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Indicators: Public Relations Function",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="10_public_relations_function_quality_indicators",
        misconception_tag="viewing_public_relations_as_unethical_spin_doctoring_or_cover_ups",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_11_administration_function_quality_indicators(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"The Administration Function at {ent['company']} provides vital operational backbone services across all departments.\n\n"
        f"Which indicator demonstrates superior quality performance in the Administration Function?"
    )

    correct = (
        "Operating fast, secure, and reliable data-capturing systems, storing documentation neatly for quick retrieval, "
        "leveraging modern office technology, and making accurate information available promptly to support executive decision-making."
    )
    distractors = [
        "Losing invoices inside disorganized cardboard boxes and taking six weeks to locate a customer order.",
        "Refusing to update computer software and relying exclusively on broken typewriter ribbons.",
        "Disclosing confidential customer credit card numbers on public bulletin boards in the reception lobby.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Administration quality indicators center on fast, reliable information management, secure document archival and retrieval, "
        "effective IT integration, and timely reporting to facilitate agile management decisions."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Indicators: Administration Function",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="11_administration_function_quality_indicators",
        misconception_tag="underestimating_the_strategic_impact_of_prompt_accurate_data_administration",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_12_human_resources_function_quality_indicators(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"In assessing how the Human Resources (HR) Function influences enterprise quality at {ent['company']}:\n\n"
        f"Which set of outcomes reflects high-quality HR management?"
    )

    correct = (
        "Fair and legally compliant recruitment and selection, industry-aligned remuneration and performance incentives, regular upskilling programs, "
        "healthy labor relations, and maintaining low employee attrition (turnover) rates."
    )
    distractors = [
        "Hiring unqualified candidates based on nepotism while ignoring employment equity legislation.",
        "Refusing to provide any workplace safety training to reduce departmental expenditure.",
        "Enforcing arbitrarily high staff turnover by firing 20% of skilled technicians every quarter.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "HR quality indicators focus on fair recruitment, competitive remuneration, continuous skills development, positive workplace climate, "
        "and low employee attrition, ensuring a capable, motivated workforce that drives quality outputs."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="skills", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Quality Indicators: Human Resources Function",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="12_human_resources_function_quality_indicators",
        misconception_tag="failing_to_link_low_employee_turnover_with_high_quality_human_resource_performance",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_13_meaning_and_philosophy_of_tqm(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Executive {ent['executive']} champions a 'thought revolution' at {ent['company']} through Total Quality Management (TQM).\n\n"
        f"What is the foundational philosophy and organizational scope of Total Quality Management?"
    )

    correct = (
        "An integrated, organization-wide management philosophy that commits every employee at every level to continuous improvement "
        "of processes and systems, with total customer satisfaction driving all business activities."
    )
    distractors = [
        "A temporary disciplinary campaign enforced exclusively on factory floor workers while management remains exempt.",
        "An accounting formula used solely to compute statutory corporate income tax rebates at fiscal year-end.",
        "A marketing campaign that outsources all customer service calls to automated overseas answering machines.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "TQM is an all-encompassing managerial thought revolution. It integrates quality across all eight business functions, "
        "empowering every worker to take personal ownership of quality in pursuit of exceeding customer expectations."
    )

    svg = build_tqm_five_pillars_wheel_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Meaning and Philosophy of Total Quality Management",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="13_meaning_and_philosophy_of_tqm",
        misconception_tag="restricting_tqm_to_shop_floor_manufacturing_rather_than_whole_enterprise_culture",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_14_tqm_continuous_skills_development_positives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"A major corporation in {ent['city']} invests heavily in 'Continuous Skills Development / Education and Training' as a TQM element.\n\n"
        f"What major advantage does a large business gain from committing to continuous skills development?"
    )

    correct = (
        "Large businesses can conduct professional skills audits, afford expert trainers, and upskill employees across all levels, "
        "improving technical competence, reducing production errors, and boosting employee productivity and morale."
    )
    distractors = [
        "Employees who receive training are legally barred from ever resigning or seeking market salary adjustments.",
        "Continuous training automatically eliminates the need for raw materials in the manufacturing process.",
        "The business is exempt from all corporate income tax for ten consecutive financial years.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Continuous skills development enables large businesses to align staff competencies with evolving technology and quality standards. "
        "Dedicated HR training departments conduct regular skills audits, ensuring employees perform work accurately the first time."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="skills", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TQM Element: Continuous Skills Development (Advantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="14_tqm_continuous_skills_development_positives",
        misconception_tag="underestimating_how_skills_audits_and_training_directly_reduce_product_defects",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_15_tqm_continuous_skills_development_negatives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Despite investing millions in employee training programs, a large industrial corporation faces operational frustrations.\n\n"
        f"Which disadvantage or negative impact is associated with continuous skills development in large organizations?"
    )

    correct = (
        "Newly trained and highly skilled employees may be poached by competitors offering higher salaries, and demotivation can occur "
        "if employees receive no recognition, promotion, or reward following grueling training programs."
    )
    distractors = [
        "Training employees causes factory machines to break down automatically due to excessive intellectual energy.",
        "The Companies Act imposes criminal fines on any business that trains more than five employees per year.",
        "Employees who acquire new skills permanently lose the ability to speak to customers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A key risk of continuous skills development is staff turnover (poaching by rival firms). Additionally, poor internal communication, "
        "lack of recognition for acquired qualifications, and high training costs can undermine program ROI."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="skills", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TQM Element: Continuous Skills Development (Disadvantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="15_tqm_continuous_skills_development_negatives",
        misconception_tag="overlooking_employee_poaching_and_lack_of_recognition_as_training_risks",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_16_tqm_total_client_satisfaction_positives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"At {ent['company']}, executive leadership prioritizes 'Total Client/Customer Satisfaction' as its core TQM anchor.\n\n"
        f"What positive business impact results from successfully attaining total client satisfaction?"
    )

    correct = (
        "Higher customer retention and brand advocacy, reduced advertising spend due to positive word-of-mouth, the ability to charge premium prices, "
        "and enhanced access to competitive global export markets."
    )
    distractors = [
        "Immediate exemption from the National Credit Act and Consumer Protection Act regulations.",
        "Customers are compelled by law to purchase products even if they no longer need them.",
        "The business is permitted to stop paying all commercial suppliers and trade creditors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Exceeding customer expectations drives loyalty and customer lifetime value. Satisfied clients become brand ambassadors, "
        "lowering customer acquisition costs, insulating the firm from price wars, and opening international distribution channels."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="satisfaction", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TQM Element: Total Client Satisfaction (Advantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="16_tqm_total_client_satisfaction_positives",
        misconception_tag="failing_to_recognize_how_customer_loyalty_enables_premium_pricing_power",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_17_tqm_total_client_satisfaction_negatives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"In evaluating the hurdles of pursuing 'Total Client/Customer Satisfaction' in a large corporate enterprise:\n\n"
        f"Which operational challenge or vulnerability can undermine this TQM element?"
    )

    correct = (
        "Employees who have no direct customer contact (e.g., back-office or warehouse staff) often fail to grasp customer needs, "
        "and market research delays can prevent the organization from adapting quickly to rapidly changing consumer preferences."
    )
    distractors = [
        "Satisfying external customers automatically forces commercial banks to cancel all existing corporate credit lines and working capital overdrafts.",
        "Retail customers consistently become dissatisfied and refuse to purchase products whenever manufacturing quality control standards are tightened.",
        "The Consumer Protection Act strictly prohibits businesses from conducting customer satisfaction surveys or collecting post-purchase feedback.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Large organizations often suffer from silo mentalities: back-office staff may not feel accountable to external customers. "
        "Furthermore, bureaucratic delays in analyzing market research can leave the company trailing behind shifting consumer trends."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="satisfaction", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TQM Element: Total Client Satisfaction (Challenges)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="17_tqm_total_client_satisfaction_negatives",
        misconception_tag="assuming_all_employees_naturally_understand_customer_needs_without_structured_alignment",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_18_tqm_continuous_improvement_processes_systems_positives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"{ent['company']} embeds 'Continuous Improvement to Processes and Systems' (Kaizen) across its factory divisions.\n\n"
        f"What positive advantage does a large manufacturing corporation derive from continuous process improvement?"
    )

    correct = (
        "It fosters an agile culture of continuous innovation, utilizes quality circles to optimize workflows, and leverages ample capital "
        "to invest in advanced automated machinery, staying well ahead of competitors in productivity and defect reduction."
    )
    distractors = [
        "It guarantees that no factory employee will ever need to operate, monitor, or maintain automated production machinery again.",
        "It eliminates all fixed operating overheads and enables manufacturing plants to operate continuously without electrical power or raw materials.",
        "It legally exempts the manufacturing corporation from adhering to SABS technical safety standards and statutory occupational health inspections.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Continuous improvement prevents complacency. Large corporations have dedicated process re-engineering teams, quality circles, "
        "and the capital to invest in robotics and updated systems, driving compounding gains in operational efficiency."
    )

    svg = build_pdca_cycle_continuous_improvement_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TQM Element: Continuous Process Improvement (Advantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="18_tqm_continuous_improvement_processes_systems_positives",
        misconception_tag="treating_continuous_improvement_as_a_one_time_fix_rather_than_an_ongoing_discipline",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_19_tqm_continuous_improvement_processes_systems_negatives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"When attempting to implement 'Continuous Improvement to Processes and Systems' across a sprawling enterprise:\n\n"
        f"What risk or negative operational consequence can arise if process changes are poorly managed?"
    )

    correct = (
        "Constantly altering workflows can cause change fatigue, disrupt well-functioning operational areas unnecessarily, "
        "and encounter severe communication delays and employee resistance across multi-layered corporate hierarchies."
    )
    distractors = [
        "Improving processes forces the South African Reserve Bank to devalue the national currency.",
        "Factory machinery automatically dissolves when newer software updates are installed.",
        "Process improvements make it illegal for the enterprise to sell goods to retail consumers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Risks of continuous process tinkering include 'tampering' (disrupting stable, working processes based on faulty feedback), "
        "worker change fatigue, and long delays in securing cross-departmental buy-in across complex corporate divisions."
    )

    svg = build_pdca_cycle_continuous_improvement_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TQM Element: Continuous Process Improvement (Disadvantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="19_tqm_continuous_improvement_processes_systems_negatives",
        misconception_tag="ignoring_employee_change_fatigue_and_disruption_of_stable_workflows",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_20_tqm_adequate_financing_and_capacity_positives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"In assessing the TQM element of 'Adequate Financing and Capacity' at {ent['company']}:\n\n"
        f"How does substantial financial capacity contribute positively to total quality implementation in large firms?"
    )

    correct = (
        "It provides the financial liquidity to pilot-test all new systems thoroughly, procure premium grade raw materials, "
        "install cutting-edge testing laboratories, and hire specialized high-caliber quality engineers and trainers."
    )
    distractors = [
        "It allows executive directors to keep suitcases of cash unrecorded in boardroom safes.",
        "It eliminates the need to maintain financial statements or undergo independent annual audits.",
        "It guarantees that commercial competitors will voluntarily surrender their market share.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Adequate financing is the fuel for TQM. Without dedicated capital, businesses cannot afford preventative equipment maintenance, "
        "accredited laboratory testing, high-grade input materials, or comprehensive workforce training."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="finance", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TQM Element: Adequate Financing and Capacity (Advantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="20_tqm_adequate_financing_and_capacity_positives",
        misconception_tag="believing_tqm_can_be_executed_effectively_without_dedicated_capital_allocation",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_21_tqm_adequate_financing_and_capacity_negatives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"A rapidly growing manufacturing corporation expands its factory facilities to meet surging product demand.\n\n"
        f"Which financial vulnerability related to 'Adequate Financing and Capacity' can trigger operational distress?"
    )

    correct = (
        "Rapid over-expansion can rapidly consume liquid working capital, leaving the firm cash-strapped if heavy capital investments "
        "in machinery yield delayed returns or if order surges outpace the cash needed to purchase raw material stock (overtrading)."
    )
    distractors = [
        "Having adequate working capital reserves automatically causes commercial banks to recall corporate loans and file for involuntary liquidation.",
        "Holding surplus cash reserves legally compels CIPC to revoke the company's registered trademarks and intellectual property licences.",
        "Investing capital in automated factory machinery makes it illegal to manufacture consumer goods under South African competition legislation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Overtrading is a classic risk: a company grows rapidly, spending heavily on equipment and capacity, but exhausts its cash flow "
        "before customer payments materialize. Poor budgeting or accumulated debt can paralyze debt service capacity."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="finance", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TQM Element: Adequate Financing and Capacity (Vulnerabilities)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="21_tqm_adequate_financing_and_capacity_negatives",
        misconception_tag="overlooking_the_perils_of_overtrading_and_cash_flow_exhaustion_during_rapid_expansion",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_22_tqm_monitoring_and_evaluation_positives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"At {ent['company']}, executive {ent['executive']} institutes rigorous 'Monitoring and Evaluation of Quality Processes'.\n\n"
        f"What major operational advantage does continuous monitoring and evaluation deliver to a large enterprise?"
    )

    correct = (
        "It detects quality deviations early before defective items reach customers, minimizes warranty claims, prevents equipment breakdowns "
        "through proactive data checks, and enables timely modification of interventions to optimize resource efficiency."
    )
    distractors = [
        "It guarantees that no customer will ever return a product, even if damaged in transit by external storms.",
        "It eliminates all administrative paperwork and dismisses the entire human resources department.",
        "It allows management to set arbitrary prices without reference to market supply and demand.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Monitoring and evaluation provides real-time data visibility. By catching micro-deviations early, businesses prevent widespread batch defects, "
        "reduce machine downtime, and continually fine-tune workflows to maintain high productivity."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="monitoring", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TQM Element: Monitoring and Evaluation (Advantages)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="22_tqm_monitoring_and_evaluation_positives",
        misconception_tag="failing_to_appreciate_how_early_data_detection_prevents_catastrophic_batch_defects",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_23_tqm_monitoring_and_evaluation_negatives(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"In assessing the potential shortcomings of 'Monitoring and Evaluation of Quality Processes' in large organizations:\n\n"
        f"Which factor can hinder the effectiveness of monitoring and evaluation systems?"
    )

    correct = (
        "Large enterprises often operate in isolated departmental silos with poor communication, and some managers may treat evaluations "
        "as a superficial tick-box routine rather than an authentic tool for corrective action."
    )
    distractors = [
        "Monitoring processes makes it impossible for employees to receive their monthly salaries.",
        "Evaluation data is automatically confiscated by foreign competitors through satellite espionage.",
        "The Companies Act strictly limits quality checks to a maximum of two minutes per year.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Silo mentality in large corporations impedes cross-functional quality feedback. If managers treat monitoring as an empty compliance chore "
        "or if sampling fails to catch latent flaws, quality issues remain unaddressed until external customer complaints emerge."
    )

    svg = build_tqm_five_pillars_wheel_svg(active_pillar="monitoring", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TQM Element: Monitoring and Evaluation (Hurdles)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="23_tqm_monitoring_and_evaluation_negatives",
        misconception_tag="treating_monitoring_and_evaluation_as_a_superficial_administrative_formality",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_24_pdca_cycle_plan_step_application(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Ingonyama Express Logistics experiences late package deliveries across Gauteng. Managing director Nkosinathi initiates the PDCA cycle.\n\n"
        f"What actions must the management team execute during the 'PLAN' phase of the PDCA model?"
    )

    correct = (
        "Identify the root cause of the delivery delays, formulate clear quality objectives, and develop a logical, sequential action plan "
        "detailing 'what to do' and 'how to do it' to improve routing processes and systems."
    )
    distractors = [
        "Deploy the untested system across all 50 national delivery depots overnight without prior testing.",
        "Blame courier drivers publicly on social media and deduct 50% of their monthly salaries.",
        "Permanently close down the logistics business and liquidate all delivery trucks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The PLAN step of PDCA identifies the specific quality problem, performs root-cause analysis (e.g., using 5 Whys or Fishbone diagrams), "
        "and designs a structured, sequential improvement plan with clear success metrics."
    )

    svg = build_pdca_cycle_continuous_improvement_svg(active_step="PLAN", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="PDCA Model: Application of the PLAN Phase",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="24_pdca_cycle_plan_step_application",
        misconception_tag="skipping_root_cause_analysis_and_jumping_into_unplanned_operational_changes",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_25_pdca_cycle_do_step_small_scale_trial(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_QUALITY_BANK)

    prompt = (
        f"Following the design of a revised dispatch process at Ingonyama Express Logistics, the company moves to the 'DO' step of PDCA.\n\n"
        f"Why is it essential to execute the 'DO' step on a small scale (e.g., a single depot pilot) rather than an immediate nationwide rollout?"
    )

    correct = (
        "Implementing the change on a small scale allows the business to test feasibility and evaluate real-world performance accurately "
        "with minimal operational risk before committing full corporate resources to a wider rollout."
    )
    distractors = [
        "Small-scale trials are mandatory to satisfy the South African Maritime Safety Authority bylaws.",
        "Executing changes on a small scale guarantees that competitors will voluntarily withdraw their marketing campaigns.",
        "Small-scale implementation allows the enterprise to evade value-added tax payments on delivery revenue.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The DO step is a controlled pilot experiment. Testing on a small scale validates whether the planned improvement is viable "
        "and surfaces unforeseen operational snags without disrupting the entire corporate enterprise."
    )

    svg = build_pdca_cycle_continuous_improvement_svg(active_step="DO", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="PDCA Model: Application of the DO Phase",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="25_pdca_cycle_do_step_small_scale_trial",
        misconception_tag="underestimating_the_risk_reduction_value_of_pilot_testing_before_full_scale_rollout",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


SUBSKILLS_01_25 = [
    ("01_meaning_and_concept_of_quality", gen_01_meaning_and_concept_of_quality),
    ("02_quality_control_vs_quality_assurance", gen_02_quality_control_vs_quality_assurance),
    ("03_quality_management_vs_quality_performance", gen_03_quality_management_vs_quality_performance),
    ("04_quality_management_systems_qms_benefits", gen_04_quality_management_systems_qms_benefits),
    ("05_general_management_function_quality_indicators", gen_05_general_management_function_quality_indicators),
    ("06_production_function_quality_indicators", gen_06_production_function_quality_indicators),
    ("07_purchasing_function_quality_indicators", gen_07_purchasing_function_quality_indicators),
    ("08_marketing_function_quality_indicators", gen_08_marketing_function_quality_indicators),
    ("09_financial_function_quality_indicators", gen_09_financial_function_quality_indicators),
    ("10_public_relations_function_quality_indicators", gen_10_public_relations_function_quality_indicators),
    ("11_administration_function_quality_indicators", gen_11_administration_function_quality_indicators),
    ("12_human_resources_function_quality_indicators", gen_12_human_resources_function_quality_indicators),
    ("13_meaning_and_philosophy_of_tqm", gen_13_meaning_and_philosophy_of_tqm),
    ("14_tqm_continuous_skills_development_positives", gen_14_tqm_continuous_skills_development_positives),
    ("15_tqm_continuous_skills_development_negatives", gen_15_tqm_continuous_skills_development_negatives),
    ("16_tqm_total_client_satisfaction_positives", gen_16_tqm_total_client_satisfaction_positives),
    ("17_tqm_total_client_satisfaction_negatives", gen_17_tqm_total_client_satisfaction_negatives),
    ("18_tqm_continuous_improvement_processes_systems_positives", gen_18_tqm_continuous_improvement_processes_systems_positives),
    ("19_tqm_continuous_improvement_processes_systems_negatives", gen_19_tqm_continuous_improvement_processes_systems_negatives),
    ("20_tqm_adequate_financing_and_capacity_positives", gen_20_tqm_adequate_financing_and_capacity_positives),
    ("21_tqm_adequate_financing_and_capacity_negatives", gen_21_tqm_adequate_financing_and_capacity_negatives),
    ("22_tqm_monitoring_and_evaluation_positives", gen_22_tqm_monitoring_and_evaluation_positives),
    ("23_tqm_monitoring_and_evaluation_negatives", gen_23_tqm_monitoring_and_evaluation_negatives),
    ("24_pdca_cycle_plan_step_application", gen_24_pdca_cycle_plan_step_application),
    ("25_pdca_cycle_do_step_small_scale_trial", gen_25_pdca_cycle_do_step_small_scale_trial),
]

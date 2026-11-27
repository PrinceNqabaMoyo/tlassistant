"""Grade 12 Business Studies - Term 3 - Topic 3: Human rights inclusivity & environmental issues.
Archetypes 26 to 50: Health & Safety Responsibilities, Representatives, Environmental Strategies, and Master Synthesis.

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

from .human_rights_inclusivity_common import (
    WORKPLACE_SCENARIOS,
    build_human_rights_framework_pillars_svg,
    build_environmental_sustainability_hierarchy_svg,
    make_6pillar_question,
)


def generate_archetype_26(seed: int) -> Dict[str, Any]:
    """26_employer_safety_equipment_maintenance"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"At {scen['name']}, several industrial hydraulic presses have worn cables and uncalibrated safety pressure gauges. "
        f"According to the Occupational Health and Safety Act (OHSA), what is the employer's core legal responsibility?"
    )
    options = [
        "Provide and regularly maintain working plant, machinery, and equipment in a safe operating condition",
        "Instruct operators to mend severed cables using duct tape to avoid production stoppages",
        "Transfer financial and legal liability for equipment maintenance directly to machine operators",
        "Postpone all machinery inspections until an employee sustains a compensable physical injury",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-26-{seed % 1000:03d}",
        "caption": "Employer Machinery & Operational Maintenance Duties",
    }

    return make_6pillar_question(
        subskill_id="26_employer_safety_equipment_maintenance",
        title="Employer Responsibility: Providing & Maintaining Safe Machinery",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Under OHSA, employers have a statutory duty to provide and maintain safe systems of work, machinery, and equipment "
            "so that workers are not exposed to operational hazards."
        ),
        hints=[
            "Recall the general duties of employers outlined in the OHSA.",
            "Who bears the legal responsibility for ensuring factory machinery is serviced and safe?",
            "Employers must provide and maintain safe machinery and working equipment.",
        ],
        marking_schema=[
            {"point": "State employer legal duty to maintain equipment safely", "marks": 1},
            {"point": "Reference compliance with Occupational Health and Safety Act", "marks": 1},
        ],
        misconception_tags=["operator_maintenance_shifting", "reactive_maintenance_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_27(seed: int) -> Dict[str, Any]:
    """27_employer_hazard_elimination_floor_surfaces"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"A safety audit at {scen['name']} reveals that smooth workshop floors are routinely slick with spilled oil, "
        f"and emergency fire exits are blocked by inventory crates. What immediate action must the employer take?"
    )
    options = [
        "Eliminate potential hazards immediately by applying non-slip floor treatments and clearing all emergency egress routes",
        "Order workers to run cautiously across oily surfaces to maintain hourly dispatch deadlines",
        "Remove emergency exit signs to prevent workers from leaving during sudden fire alarms",
        "Require workers to purchase specialized spiked footwear out of their monthly wages",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-27-{seed % 1000:03d}",
        "caption": "Workplace Hazard Elimination & Emergency Egress Routes",
    }

    return make_6pillar_question(
        subskill_id="27_employer_hazard_elimination_floor_surfaces",
        title="Employer Responsibility: Hazard Elimination & Safe Physical Surfaces",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Employers must identify potential dangers and eliminate or mitigate them, ensuring non-slippery floor surfaces, "
            "clear emergency routes, and clearly marked, unblocked fire exits."
        ),
        hints=[
            "What must employers do regarding obvious environmental hazards like oil slicks?",
            "Can emergency fire exits be blocked with stock?",
            "Eliminating slip hazards and unblocking exits is a mandatory employer safety duty.",
        ],
        marking_schema=[
            {"point": "Identify employer duty to eliminate slip hazards and keep exits unobstructed", "marks": 1},
            {"point": "Explain proactive prevention of physical occupational accidents", "marks": 1},
        ],
        misconception_tags=["slip_hazard_negligence", "fire_exit_obstruction_error"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_28(seed: int) -> Dict[str, Any]:
    """28_employer_ppe_protective_clothing_supply"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"At {scen['name']}, operations involve molten metals and caustic cleaning chemicals. "
        f"What is the employer's legal obligation regarding Personal Protective Equipment (PPE)?"
    )
    options = [
        "Supply appropriate PPE (acid-resistant aprons, face shields, steel-toe boots) free of charge to all affected workers",
        "Sell second-hand protective equipment to workers through monthly salary deductions",
        "Advise workers to wrap their arms in household plastic cling wrap when handling hot chemicals",
        "Issue protective gear only to supervisory managers while operators work unprotected",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=2)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-28-{seed % 1000:03d}",
        "caption": "Mandatory Free Supply of Personal Protective Equipment",
    }

    return make_6pillar_question(
        subskill_id="28_employer_ppe_protective_clothing_supply",
        title="Employer Responsibility: Free Provision of Certified PPE",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Employers are strictly forbidden under South African law from charging workers for mandatory protective gear. "
            "The employer must supply suitable PPE free of charge and ensure it is properly worn."
        ),
        hints=[
            "Can an employer deduct the cost of hard hats or safety goggles from an employee's salary?",
            "Who must pay for certified protective equipment?",
            "Employers must provide all mandatory PPE completely free of charge.",
        ],
        marking_schema=[
            {"point": "State employer duty to supply certified PPE at zero cost to employees", "marks": 1},
            {"point": "Ensure equipment is matched to specific chemical and thermal hazards", "marks": 1},
        ],
        misconception_tags=["ppe_cost_deduction_fallacy", "substandard_gear_compromise"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_29(seed: int) -> Dict[str, Any]:
    """29_employer_hazardous_substance_monitoring"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"{scen['name']} utilizes toxic industrial solvents. How must management monitor the storage, "
        f"processing, and transport of these hazardous substances to protect human health?"
    )
    options = [
        "Implement sealed containment systems, exhaust ventilation, Material Safety Data Sheets (MSDS), and air quality monitoring",
        "Store toxic chemicals in unlabelled open plastic drums next to the employee dining hall",
        "Discharge solvent vapors into communal office corridors to accelerate paint drying times",
        "Transport concentrated acids in open flatbed pickup trucks without tie-down restraints",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=3)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-29-{seed % 1000:03d}",
        "caption": "Hazardous Chemical Handling & Environmental Containment",
    }

    return make_6pillar_question(
        subskill_id="29_employer_hazardous_substance_monitoring",
        title="Employer Responsibility: Hazardous Substance Monitoring & Containment",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Employers must carefully monitor the production, storage, and handling of hazardous substances, ensuring proper "
            "ventilation, secure containment, clear MSDS labelling, and regular occupational hygiene tests."
        ),
        hints=[
            "How should toxic chemicals be stored and ventilated in a modern workplace?",
            "Consider labelling, containment, ventilation, and air monitoring.",
            "Employers must systematically control and monitor hazardous chemical exposure.",
        ],
        marking_schema=[
            {"point": "Recommend sealed containment, ventilation, and MSDS compliance", "marks": 1},
            {"point": "Monitor air quality and chemical exposure to prevent occupational illnesses", "marks": 1},
        ],
        misconception_tags=["toxic_substance_laxity", "chemical_storage_indifference"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_30(seed: int) -> Dict[str, Any]:
    """30_employer_supervision_trained_operators"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"A newly appointed untrained warehouse worker at {scen['name']} is instructed to operate a 5-ton "
        f"forklift without a driver's license or safety training. What employer responsibility was breached?"
    )
    options = [
        "The statutory duty to ensure dangerous machinery is operated strictly by or under the direct supervision of trained personnel",
        "The requirement to promote young workers directly to supervisory management positions",
        "The duty to provide company vehicles for personal weekend recreation",
        "The right to test employee reflexes by assigning unguided hazardous tasks",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-30-{seed % 1000:03d}",
        "caption": "Operator Competence & Designated Supervision Controls",
    }

    return make_6pillar_question(
        subskill_id="30_employer_supervision_trained_operators",
        title="Employer Responsibility: Supervision & Certified Equipment Operators",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "OHSA requires that hazardous equipment must only be operated by qualified, certified workers or under the active, "
            "direct supervision of a designated trained supervisor."
        ),
        hints=[
            "Can an untrained employee be ordered to operate heavy industrial plant machinery?",
            "What level of competence and supervision does the OHSA demand?",
            "Dangerous machinery requires licensed certification and designated trained supervision.",
        ],
        marking_schema=[
            {"point": "Identify breach of duty to ensure equipment is used by trained operators", "marks": 1},
            {"point": "Affirm employer requirement for designated supervision of hazardous plant", "marks": 1},
        ],
        misconception_tags=["unlicensed_operation_excuse", "trial_by_fire_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_31(seed: int) -> Dict[str, Any]:
    """31_health_safety_rep_ppe_inspection"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"An elected Health and Safety (H&S) Representative at {scen['name']} conducts morning floor rounds. "
        f"Which daily operational function directly fulfills their role regarding PPE?"
    )
    options = [
        "Inspecting whether all on-duty operators have received the correct PPE and are consistently wearing it",
        "Purchasing bulk protective clothing from private funds and reselling it to employees",
        "Disciplining workers by withholding their weekly overtime pay packets",
        "Allowing operators to remove earplugs and dust masks during noisy sanding operations",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=2)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-31-{seed % 1000:03d}",
        "caption": "Health & Safety Representative PPE Inspection Walkthrough",
    }

    return make_6pillar_question(
        subskill_id="31_health_safety_rep_ppe_inspection",
        title="H&S Representative Role: Monitoring PPE Supply & Daily Usage",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "A core statutory role of H&S representatives is to check that appropriate protective clothing is supplied to workers "
            "and verify that workers are wearing it diligently while performing duties."
        ),
        hints=[
            "What does an elected H&S representative inspect during daily workplace walkthroughs?",
            "Do H&S reps check whether PPE is supplied and correctly worn?",
            "H&S reps verify that workers possess and consistently use correct protective gear.",
        ],
        marking_schema=[
            {"point": "Identify H&S rep role in inspecting PPE provision and compliance", "marks": 1},
            {"point": "Distinguish representative oversight from formal HR disciplinary functions", "marks": 1},
        ],
        misconception_tags=["hns_rep_as_disciplinary_officer", "ppe_oversight_indifference"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_32(seed: int) -> Dict[str, Any]:
    """32_health_safety_rep_hazard_identification"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"During a monthly walkthrough at {scen['name']}, an H&S representative notes a cracked support beam "
        f"and an unshielded rotating drive belt. What is the representative's primary responsibility?"
    )
    options = [
        "Document the potential hazards immediately, notify management, and request urgent corrective containment",
        "Ignore the structural defects because structural integrity is outside their personal job description",
        "Encourage workers to climb over the unshielded belt to test structural resilience",
        "Conceal the hazards from Department of Employment and Labour occupational inspectors",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-32-{seed % 1000:03d}",
        "caption": "Hazard Identification & Risk Escalation Protocol",
    }

    return make_6pillar_question(
        subskill_id="32_health_safety_rep_hazard_identification",
        title="H&S Representative Role: Hazard Identification & Risk Reporting",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Health and safety representatives are mandated to identify potential hazards in the workplace (such as loose handrails, "
            "exposed gears, or structural damage) and escalate them formally to management."
        ),
        hints=[
            "What is the first step an H&S rep takes when detecting an unsafe physical situation?",
            "They identify the hazard and report it to management for corrective action.",
            "Documenting and formally reporting hazards is a primary duty of H&S reps.",
        ],
        marking_schema=[
            {"point": "Identify H&S representative duty to detect and record hazards", "marks": 1},
            {"point": "Explain formal reporting and escalation to management for rectification", "marks": 1},
        ],
        misconception_tags=["hazard_omission_bias", "bypassing_safety_reporting"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_33(seed: int) -> Dict[str, Any]:
    """33_health_safety_rep_liaison_with_management"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"How does an elected Health and Safety Representative serve as a critical bridge between workers "
        f"and executive management at {scen['name']}?"
    )
    options = [
        "By attending Health and Safety Committee meetings to table worker concerns and review the efficacy of safety protocols",
        "By negotiating individual executive bonus packages and golden handshakes",
        "By acting as an undercover informant to facilitate the dismissal of union leaders",
        "By unilaterally setting product market prices and advertising budgets",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-33-{seed % 1000:03d}",
        "caption": "Joint Health & Safety Committee Collaborative Governance",
    }

    return make_6pillar_question(
        subskill_id="33_health_safety_rep_liaison_with_management",
        title="H&S Representative Role: Liaison with Management & Safety Committees",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "H&S representatives act as a liaison between employees and management, participating in statutory Health & Safety "
            "Committees to review safety measures, inspect incident logs, and monitor environmental effectiveness."
        ),
        hints=[
            "What committee do H&S reps attend alongside management representatives?",
            "How do worker concerns reach upper management in a structured manner?",
            "Participating in Health and Safety Committees bridges worker concerns and management action.",
        ],
        marking_schema=[
            {"point": "Explain role of H&S rep as liaison in Health & Safety Committee meetings", "marks": 1},
            {"point": "Highlight joint review and continuous monitoring of workplace safety measures", "marks": 1},
        ],
        misconception_tags=["safety_rep_adversarial_myth", "committee_redundancy_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_34(seed: int) -> Dict[str, Any]:
    """34_health_safety_rep_accident_investigation_coida"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"A furnace technician at {scen['name']} sustains a second-degree burn. What is the role of the H&S representative "
        f"regarding accident investigation and compliance with COIDA (Compensation for Occupational Injuries and Diseases Act)?"
    )
    options = [
        "Investigate the root cause, ensure first-aid care, verify that management logs the incident, and confirm COIDA forms are filed",
        "Instruct the technician to conceal the burn from family and medical doctors to protect company statistics",
        "Order the injured technician to resume furnace operations immediately without treatment",
        "Shred the plant accident register to avoid regulatory scrutiny by the Department of Labour",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-34-{seed % 1000:03d}",
        "caption": "Accident Investigation & COIDA Statutory Reporting Chain",
    }

    return make_6pillar_question(
        subskill_id="34_health_safety_rep_accident_investigation_coida",
        title="H&S Representative Role: Accident Investigation & COIDA Compliance",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "H&S reps investigate workplace accidents, identify preventive controls, and ensure employers comply with COIDA "
            "by submitting required incident reports (W.Cl.2) to the Compensation Commissioner."
        ),
        hints=[
            "What happens immediately after a workplace injury occurs?",
            "Consider the statutory role under COIDA regarding reporting and compensation claims.",
            "Investigating root causes and confirming COIDA claim filing protects worker welfare.",
        ],
        marking_schema=[
            {"point": "Identify H&S rep role in investigating occupational accidents", "marks": 1},
            {"point": "Ensure compliance with COIDA injury reporting and documentation", "marks": 1},
        ],
        misconception_tags=["accident_coverup_culture", "coida_exemption_myth"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_35(seed: int) -> Dict[str, Any]:
    """35_health_safety_rep_safety_training_oversight"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"To prevent catastrophic industrial incidents at {scen['name']}, the H&S representative conducts an audit "
        f"of emergency readiness. Which duty falls directly within the representative's scope of oversight?"
    )
    options = [
        "Verifying that management provides regular fire drill simulations, first-aid training, and hazardous equipment courses",
        "Authoring private insurance policies and charging workers commission for attendance",
        "Cancelling scheduled fire drills because alarms interrupt production volume quotas",
        "Locking fire extinguishers in executive vaults to prevent unauthorized handling",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-35-{seed % 1000:03d}",
        "caption": "Workplace Emergency Training & Fire Drill Verification",
    }

    return make_6pillar_question(
        subskill_id="35_health_safety_rep_safety_training_oversight",
        title="H&S Representative Role: Safety Training & Emergency Preparedness",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "H&S representatives ensure that management provides necessary health and safety training (including fire drills, "
            "first aid, and hazardous machinery instruction) to prevent workplace accidents."
        ),
        hints=[
            "How do workplaces prepare employees for emergencies like fires or chemical leaks?",
            "What does the H&S rep verify regarding employee safety drills and education?",
            "Ensuring regular training and emergency drills minimizes workplace injuries.",
        ],
        marking_schema=[
            {"point": "Confirm H&S rep oversight of regular staff safety training and fire drills", "marks": 1},
            {"point": "Explain role in promoting proactive disaster and emergency readiness", "marks": 1},
        ],
        misconception_tags=["emergency_drill_trivialization", "safety_training_cost_bias"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_36(seed: int) -> Dict[str, Any]:
    """36_worker_health_safety_rules_compliance"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"An experienced assembly worker at {scen['name']} finds safety goggles uncomfortable and deliberately "
        f"removes them in an active grinding bay. Which statutory employee responsibility under OHSA is violated?"
    )
    options = [
        "The employee's duty to comply with safety rules, obey lawful instructions, and wear prescribed protective gear",
        "The employee's right to declare personal immunity from company occupational rules",
        "The managerial duty to permit voluntary compliance based on employee comfort",
        "The trade union privilege to override statutory safety clothing mandates",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=2)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-36-{seed % 1000:03d}",
        "caption": "Worker Compliance Mandate & Personal Safety Discipline",
    }

    return make_6pillar_question(
        subskill_id="36_worker_health_safety_rules_compliance",
        title="Worker Responsibility: Compliance with Safety Rules & Mandatory PPE",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Employees have a legal obligation under OHSA to take care of their own safety, obey lawful safety rules, and "
            "wear prescribed protective gear (such as safety goggles, hard hats, and boots) at all times."
        ),
        hints=[
            "Are employees legally allowed to ignore safety rules if equipment feels slightly uncomfortable?",
            "What does OHSA Section 14 state regarding employee general duties?",
            "Workers have a statutory duty to obey safety rules and wear supplied PPE.",
        ],
        marking_schema=[
            {"point": "State worker legal responsibility to comply with safety rules", "marks": 1},
            {"point": "Enforce mandatory wearing of prescribed protective clothing", "marks": 1},
        ],
        misconception_tags=["voluntary_ppe_fallacy", "worker_safety_immunity_myth"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_37(seed: int) -> Dict[str, Any]:
    """37_worker_reporting_unsafe_working_conditions"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"While working a night shift at {scen['name']}, an employee notices that an exhaust ventilation fan has stopped, "
        f"causing chemical fumes to accumulate. What is the worker's direct legal responsibility?"
    )
    options = [
        "Report the unsafe condition immediately to the shift supervisor or designated H&S representative",
        "Continue working silently until fainting occurs to avoid delaying the production run",
        "Attempt to dismantle the electrical high-voltage fan motor with a kitchen knife",
        "Post speculative rumors on social media while abandoning fellow shift operators",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-37-{seed % 1000:03d}",
        "caption": "Worker Hazard Reporting & Escalation Protocol",
    }

    return make_6pillar_question(
        subskill_id="37_worker_reporting_unsafe_working_conditions",
        title="Worker Responsibility: Prompt Reporting of Unsafe Working Conditions",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "OHSA requires every employee who notices an unsafe or unhealthy working condition to report it as soon as "
            "practicable to the employer or the health and safety representative."
        ),
        hints=[
            "What should a worker do when they notice a hazard like noxious chemical fumes?",
            "Reporting unsafe conditions promptly saves lives and prevents toxic exposure.",
            "Workers must immediately report hazards to their supervisor or safety representative.",
        ],
        marking_schema=[
            {"point": "Identify worker duty to report unsafe conditions promptly", "marks": 1},
            {"point": "Direct report to immediate supervisor or health and safety representative", "marks": 1},
        ],
        misconception_tags=["silent_bystander_effect", "fear_of_reporting_penalties"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_38(seed: int) -> Dict[str, Any]:
    """38_worker_accident_reporting_documentation"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"An employee at {scen['name']} drops a heavy steel mold on their foot, sustaining a deep contusion. "
        f"Why is it essential for the worker to report the incident to management before the end of the shift?"
    )
    options = [
        "To enable immediate medical treatment, complete the accident register, and safeguard statutory COIDA compensation rights",
        "To allow management to deduct the medical costs from the worker's monthly wages",
        "To ensure the employee is immediately fired before taking sick leave",
        "To transfer ownership of the damaged steel mold to the worker's private estate",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-38-{seed % 1000:03d}",
        "caption": "Timely Incident Logging & COIDA Entitlement Preservation",
    }

    return make_6pillar_question(
        subskill_id="38_worker_accident_reporting_documentation",
        title="Worker Responsibility: Timely Accident Reporting & COIDA Rights",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Workers must report any accident or injury to their employer before the end of the shift so that immediate medical "
            "aid is administered, the incident is logged in the register, and statutory COIDA claims can be processed."
        ),
        hints=[
            "Why must workplace injuries be reported on the same shift they occur?",
            "Consider medical assistance and legal claim validity under COIDA.",
            "Reporting accidents promptly guarantees treatment and protects COIDA compensation claims.",
        ],
        marking_schema=[
            {"point": "Explain worker duty to report injuries before shift end", "marks": 1},
            {"point": "Link prompt reporting to COIDA statutory claim processing and medical assistance", "marks": 1},
        ],
        misconception_tags=["delayed_reporting_risk", "unreported_injury_culture"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_39(seed: int) -> Dict[str, Any]:
    """39_worker_disclosure_medical_fitness_duties"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"A tower crane operator at {scen['name']} is diagnosed with severe epilepsy causing sudden dizzy blackouts. "
        f"What is the operator's responsibility regarding health and safety in the workplace?"
    )
    options = [
        "Disclose the medical condition timeously to the employer to prevent catastrophic hazards to themselves and ground crew",
        "Conceal the diagnosis completely and continue operating 50 meters above ground",
        "Disable the crane's emergency brakes to prove personal resilience",
        "Demand a salary increase in exchange for working with a life-threatening impairment",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-39-{seed % 1000:03d}",
        "caption": "Worker Medical Fitness Disclosure & Duty of Care",
    }

    return make_6pillar_question(
        subskill_id="39_worker_disclosure_medical_fitness_duties",
        title="Worker Responsibility: Health Disclosure for Safety-Critical Roles",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Employees have a duty to inform their employer of any health condition or medication that may impair their ability "
            "to perform safety-critical tasks, preventing danger to themselves and co-workers."
        ),
        hints=[
            "What duty of care does an employee have when an illness impacts safety-critical duties?",
            "Can an operator with sudden fainting spells safely drive heavy cranes over other workers?",
            "Workers must timeously disclose health conditions that affect operational safety.",
        ],
        marking_schema=[
            {"point": "Identify worker duty to disclose illnesses affecting safety-critical work", "marks": 1},
            {"point": "Explain duty of care to protect co-workers from preventable catastrophes", "marks": 1},
        ],
        misconception_tags=["reckless_medical_concealment", "fitness_disclosure_denial"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_40(seed: int) -> Dict[str, Any]:
    """40_environmental_strategy_nema_compliance"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"Under the National Environmental Management Act (NEMA) and sustainable business practice, "
        f"how should {scen['name']} balance commercial profitability with ecological protection?"
    )
    options = [
        "Operate sustainably without generating profit at the expense of environmental degradation or public health",
        "Maximize short-term quarterly profit by dumping untreated chemical runoff into municipal stormwater drains",
        "Lobby local authorities to repeal all environmental clean-air emissions standards",
        "Relocate polluting smokestacks directly adjacent to residential primary school playgrounds",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-40-{seed % 1000:03d}",
        "caption": "NEMA Environmental Governance & Sustainable Enterprise",
    }

    return make_6pillar_question(
        subskill_id="40_environmental_strategy_nema_compliance",
        title="Environmental Strategy: NEMA Principles & Sustainable Operations",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses must comply with NEMA and environmental legislation, recognizing that commercial profit must not be "
            "pursued at the expense of ecological degradation, habitat destruction, or human health."
        ),
        hints=[
            "Recall the core mandate of NEMA and the triple bottom line (People, Planet, Profit).",
            "Can a business sacrifice the environment to maximize profit?",
            "Businesses must operate sustainably without harming the environment or human wellbeing.",
        ],
        marking_schema=[
            {"point": "State NEMA principle that profit must not compromise environmental integrity", "marks": 1},
            {"point": "Advocate sustainable development and ecological preservation", "marks": 1},
        ],
        misconception_tags=["profit_over_planet_doctrine", "regulatory_evasion_fallacy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_41(seed: int) -> Dict[str, Any]:
    """41_environmental_strategy_waste_hierarchy_reduction"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"Applying the national waste hierarchy at {scen['name']}, which intervention represents the highest-priority, "
        f"most environmentally desirable strategy?"
    )
    options = [
        "Waste reduction and source prevention by adopting lean manufacturing and eliminating single-use packaging",
        "Incinerating plastic scrap in open outdoor metal burn barrels",
        "Exporting untreated toxic effluent to municipal municipal landfill dumps",
        "Burying non-biodegradable synthetic fibers under staff parking lots",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-41-{seed % 1000:03d}",
        "caption": "Waste Hierarchy: Tier 1 - Source Reduction & Prevention",
    }

    return make_6pillar_question(
        subskill_id="41_environmental_strategy_waste_hierarchy_reduction",
        title="Waste Hierarchy: Top Priority - Source Reduction & Prevention",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Under the Waste Act hierarchy, 'Reduce / Prevention' sits at the very apex as the most desirable strategy. "
            "It eliminates waste before it is generated through cleaner production and lean packaging."
        ),
        hints=[
            "Look at the top of the waste hierarchy pyramid.",
            "What is better than recycling or disposing of waste?",
            "Preventing and reducing waste at the source is the highest priority.",
        ],
        marking_schema=[
            {"point": "Identify source reduction/prevention as the apex of the waste hierarchy", "marks": 1},
            {"point": "Give practical example such as cleaner production or packaging elimination", "marks": 1},
        ],
        misconception_tags=["recycling_as_top_tier_fallacy", "waste_generation_inevitability"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_42(seed: int) -> Dict[str, Any]:
    """42_environmental_strategy_waste_reuse_circularity"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"In moving towards a circular economy at {scen['name']}, how can management operationalize "
        f"the 'Reuse' tier of the environmental waste management hierarchy?"
    )
    options = [
        "Implement returnable, sanitized transport crates, wooden pallet return schemes, and closed-loop wash-water recycling",
        "Discard heavy timber pallets into municipal rubbish bins after a single usage",
        "Burn glass bottles in thermal blast furnaces to clear warehouse storage bays",
        "Mandate that all packaging must be made exclusively from single-use unrecyclable plastics",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=2)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-42-{seed % 1000:03d}",
        "caption": "Waste Hierarchy: Tier 2 - Reuse & Closed-Loop Logistics",
    }

    return make_6pillar_question(
        subskill_id="42_environmental_strategy_waste_reuse_circularity",
        title="Waste Hierarchy: Tier 2 - Reusing Materials in Circular Operations",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "The 'Reuse' tier entails repurposing materials without destructive reprocessing. Examples include returnable "
            "delivery containers, refurbished wooden pallets, and recycled process rinse water."
        ),
        hints=[
            "What does 'reuse' mean compared to 'recycle'?",
            "Reusing uses items repeatedly in their original form without re-melting or re-pulping.",
            "Returnable crates, reusable pallets, and closed-loop systems exemplify the reuse tier.",
        ],
        marking_schema=[
            {"point": "Define reuse within circular production logistics", "marks": 1},
            {"point": "Provide examples like returnable crates and refurbished pallets", "marks": 1},
        ],
        misconception_tags=["reuse_vs_recycle_confusion", "disposable_convenience_bias"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_43(seed: int) -> Dict[str, Any]:
    """43_environmental_strategy_waste_recycling_composting"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"{scen['name']} generates significant volumes of cardboard, scrap aluminum, and canteen food waste. "
        f"Which comprehensive recycling and composting programme aligns with best environmental practice?"
    )
    options = [
        "Install segregated recycling sorting bays for paper, metal, and plastic, and route organic food scraps to agricultural composters",
        "Dump all waste materials mixed together into a nearby river stream",
        "Forbid workers from separating waste into designated recycling bins",
        "Incinerate paper and plastic in open office dustbins to produce warmth",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=3)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-43-{seed % 1000:03d}",
        "caption": "Waste Hierarchy: Tier 3 - Multi-Stream Recycling & Composting",
    }

    return make_6pillar_question(
        subskill_id="43_environmental_strategy_waste_recycling_composting",
        title="Waste Hierarchy: Tier 3 - Segregated Recycling & Organic Composting",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Recycling involves sorting waste streams (paper, plastics, glass, metals) for secondary remanufacturing, and converting "
            "organic canteen scraps into nutrient-rich compost, preventing landfill congestion."
        ),
        hints=[
            "How does waste segregation support circular recycling?",
            "Where should organic cafeteria food scraps be diverted instead of landfills?",
            "Sorting recyclables and composting organic food waste aligns with the recycling tier.",
        ],
        marking_schema=[
            {"point": "Recommend multi-stream waste segregation (paper, plastic, metal)", "marks": 1},
            {"point": "Suggest organic composting of canteen scraps to divert waste from landfills", "marks": 1},
        ],
        misconception_tags=["mixed_waste_landfill_habit", "composting_impracticality_myth"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_44(seed: int) -> Dict[str, Any]:
    """44_environmental_strategy_toxic_waste_safe_disposal"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"Heavy metal residues and toxic chemical sludge are generated by {scen['name']}. "
        f"How must the business safely manage disposal according to South African environmental legislation?"
    )
    options = [
        "Partner with certified hazardous waste management operators to ensure neutralisation and regulated hazardous landfill disposal",
        "Bury toxic chemical barrels covertly in nearby public nature reserves at midnight",
        "Pour liquid heavy metals into the municipal residential drinking water reservoirs",
        "Mix toxic sludge with potting soil and distribute it to local community vegetable gardens",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=5)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-44-{seed % 1000:03d}",
        "caption": "Safe Hazardous Waste Disposal & Regulatory Oversight",
    }

    return make_6pillar_question(
        subskill_id="44_environmental_strategy_toxic_waste_safe_disposal",
        title="Safe Disposal: Handling Toxic Sludge & Hazardous Effluent",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Safe disposal is the least desirable tier of the waste hierarchy, but when hazardous waste is unavoidable, "
            "it must be handled strictly by accredited waste contractors in compliance with NEMA and the Waste Act."
        ),
        hints=[
            "Can hazardous chemical sludge be disposed of in ordinary municipal dumps or rivers?",
            "What type of specialized, accredited contractors handle toxic chemical waste?",
            "Hazardous waste requires certified treatment, neutralisation, and regulated disposal.",
        ],
        marking_schema=[
            {"point": "State legal requirement for accredited hazardous waste contractors", "marks": 1},
            {"point": "Comply with NEMA and safe containment regulations to prevent toxic contamination", "marks": 1},
        ],
        misconception_tags=["illegal_toxic_dumping", "hazardous_waste_misclassification"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_45(seed: int) -> Dict[str, Any]:
    """45_environmental_strategy_green_technology_energy"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"To reduce carbon emissions and minimize dependence on fossil fuels, {scen['name']} evaluates green energy solutions. "
        f"Which technological investment best aligns with environmental sustainability strategies?"
    )
    options = [
        "Installing rooftop solar photovoltaic (PV) arrays, variable speed motor inverters, and energy-efficient LED lighting",
        "Purchasing diesel generators with disconnected exhaust scrubbers to run continuously",
        "Increasing factory operating temperatures to eliminate electric ventilation systems",
        "Switching plant heating boilers from natural gas to unrefined heavy bunker coal",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-45-{seed % 1000:03d}",
        "caption": "Green Technology Adoption & Solar Energy Transition",
    }

    return make_6pillar_question(
        subskill_id="45_environmental_strategy_green_technology_energy",
        title="Green Technology & Renewable Energy Transition",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses protect the environment by altering production techniques in favor of cleaner, greener technologies, "
            "such as solar PV energy, energy-efficient LED lighting, and regenerative drives."
        ),
        hints=[
            "What renewable energy sources reduce industrial carbon footprints?",
            "Consider solar panels, inverter technology, and energy-efficient illumination.",
            "Solar arrays and energy-efficient equipment constitute green technology investments.",
        ],
        marking_schema=[
            {"point": "Recommend adopting clean renewable technology (solar PV, LED systems)", "marks": 1},
            {"point": "Explain reduction of industrial carbon footprint and fossil fuel reliance", "marks": 1},
        ],
        misconception_tags=["green_tech_as_mere_expense", "fossil_fuel_fatalism"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_46(seed: int) -> Dict[str, Any]:
    """46_environmental_strategy_water_quality_conservation"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"Water is a scarce national resource in South Africa. How should {scen['name']} implement water conservation "
        f"and protect water quality in and around its operating premises?"
    )
    options = [
        "Conduct periodic laboratory testing of drinking water, treat industrial effluent on-site, and install rainwater harvesting tanks",
        "Discharge heavy industrial acids directly into municipal stormwater sewers to save water",
        "Shut off all employee restroom water supplies completely during daytime operational hours",
        "Allow chemical runoff to soak freely into the subterranean groundwater table",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=2)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-46-{seed % 1000:03d}",
        "caption": "Industrial Water Quality Assurance & Rainwater Harvesting",
    }

    return make_6pillar_question(
        subskill_id="46_environmental_strategy_water_quality_conservation",
        title="Water Conservation & Potable Quality Assurance",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses must test workplace drinking water regularly for human safety, harvest rainwater for non-potable needs, "
            "and treat industrial effluent before discharge to prevent groundwater pollution."
        ),
        hints=[
            "Recall the social right to clean drinking water and the duty to protect water tables.",
            "What initiatives conserve water and verify its quality?",
            "Regular water testing, effluent treatment, and rainwater harvesting ensure water sustainability.",
        ],
        marking_schema=[
            {"point": "Recommend routine laboratory testing of drinking water quality", "marks": 1},
            {"point": "Implement rainwater harvesting and effluent treatment before discharge", "marks": 1},
        ],
        misconception_tags=["water_wastefulness_bias", "effluent_dilution_myth"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_47(seed: int) -> Dict[str, Any]:
    """47_workplace_physical_environment_ventilation_lighting"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"Workers in an enclosed packing hall at {scen['name']} suffer from eye strain, lethargy, and heat exhaustion. "
        f"Which environmental improvement to physical working conditions directly resolves these issues?"
    )
    options = [
        "Upgrading to balanced mechanical ventilation, maximizing natural daylight, and installing ergonomic task lighting",
        "Removing all windows and sealing room doors to minimize outside sound interference",
        "Requiring workers to perform complex sorting tasks in pitch darkness",
        "Lowering ceiling heights to reduce room volume and save on paint costs",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-47-{seed % 1000:03d}",
        "caption": "Ergonomic Physical Conditions: Ventilation & Lighting",
    }

    return make_6pillar_question(
        subskill_id="47_workplace_physical_environment_ventilation_lighting",
        title="Optimizing Physical Working Conditions: Lighting & Ventilation",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses must evaluate and improve physical working conditions by providing adequate ventilation, natural airflow, "
            "and optimal lighting to reduce occupational fatigue, promote human health, and prevent accidents."
        ),
        hints=[
            "What physical environmental factors directly affect worker alertness, eye strain, and comfort?",
            "Consider airflow, ambient temperature, natural light, and task illumination.",
            "Adequate ventilation and task lighting optimize physical working conditions.",
        ],
        marking_schema=[
            {"point": "Recommend improving mechanical ventilation and task lighting", "marks": 1},
            {"point": "Explain impact on worker health, eye strain reduction, and accident prevention", "marks": 1},
        ],
        misconception_tags=["poor_lighting_tolerance", "stale_air_indifference"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_48(seed: int) -> Dict[str, Any]:
    """48_occupational_hygiene_sanitation_protocols"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"To prevent the spread of infectious diseases and maintain occupational hygiene among {scen['workforce']} "
        f"at {scen['name']}, which policy should management enforce across all facilities?"
    )
    options = [
        "Provide touchless hand-washing stations, regular sanitization of shared equipment, and employee hygiene education",
        "Instruct staff to share common cloth towels and unwashed drinking cups",
        "Prohibit employees from washing hands during their working shifts",
        "Abolish all janitorial and cleaning services to minimize overhead expenses",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-48-{seed % 1000:03d}",
        "caption": "Workplace Sanitation & Occupational Hygiene Protocol",
    }

    return make_6pillar_question(
        subskill_id="48_occupational_hygiene_sanitation_protocols",
        title="Occupational Hygiene & Sanitation Standards",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses must educate workers on personal hygiene, maintain clean sanitary conveniences, provide hand-washing "
            "stations with soap/sanitizer, and sanitize shared tools to curb infectious disease transmission."
        ),
        hints=[
            "How does proper workplace hygiene prevent the transmission of communicable illnesses?",
            "Look for hand-washing facilities, sanitization routines, and staff health education.",
            "Hand sanitizing stations, equipment cleaning, and hygiene education maintain workplace health.",
        ],
        marking_schema=[
            {"point": "Recommend hand-washing amenities and equipment sanitization protocols", "marks": 1},
            {"point": "Educate workforce on disease transmission and hygiene practices", "marks": 1},
        ],
        misconception_tags=["hygiene_neglect_bias", "sanitation_cost_aversion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_49(seed: int) -> Dict[str, Any]:
    """49_preventative_health_screenings_checkups"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"HR Director {scen['hr_director']} at {scen['name']} introduces free, voluntary preventative health check-ups "
        f"(blood pressure, glucose, vision, and audiometric hearing tests) for all employees. What is the key business and human benefit?"
    )
    options = [
        "Early detection of chronic occupational illnesses, reduced absenteeism, improved productivity, and longer worker vitality",
        "Immediate identification of employees to retrench without statutory severance packages",
        "Empowering management to publish private personal health scores on company marketing brochures",
        "Exempting the enterprise from paying basic employee wages during scheduled leave",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_environmental_sustainability_hierarchy_svg(seed, highlight_tier=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-49-{seed % 1000:03d}",
        "caption": "Preventative Health Screenings & Early Diagnosis Benefits",
    }

    return make_6pillar_question(
        subskill_id="49_preventative_health_screenings_checkups",
        title="Preventative Health Screenings & Occupational Health Check-ups",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Encouraging regular health check-ups (blood pressure, sugar levels, vision, audiometry) promotes employee health, "
            "allows early medical intervention, reduces chronic absenteeism, and enhances long-term workforce vitality."
        ),
        hints=[
            "How does early medical detection benefit both employee wellbeing and corporate productivity?",
            "Consider lower sick absenteeism, higher morale, and preventative intervention.",
            "Voluntary check-ups detect chronic illnesses early and sustain workforce wellbeing.",
        ],
        marking_schema=[
            {"point": "Highlight early detection of occupational and lifestyle illnesses", "marks": 1},
            {"point": "Explain mutual benefits in reduced absenteeism and elevated productivity", "marks": 1},
        ],
        misconception_tags=["health_check_as_retrenchment_tool", "preventative_care_cynicism"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_50(seed: int) -> Dict[str, Any]:
    """50_master_human_rights_inclusivity_audit"""
    rng = random.Random(seed)
    scen = rng.choice(WORKPLACE_SCENARIOS)
    
    question_text = (
        f"An independent ESG (Environmental, Social, and Governance) referee conducts a comprehensive audit of {scen['name']} "
        f"in {scen['location']}. Which integrated policy framework reflects full mastery of human rights, inclusivity, "
        f"and environmental sustainability in Grade 12 Business Studies?"
    )
    options = [
        "Upholding constitutional workplace rights, proactively managing diversity dimensions, enforcing OHSA safety duties, and executing waste hierarchy strategies",
        "Prioritizing short-term quarterly executive profit margins above all labour standards and environmental laws",
        "Restricting diversity initiatives exclusively to public relations marketing campaigns without internal reforms",
        "Operating an unregulated factory floor where workers bear all environmental and physical accident liabilities",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_human_rights_framework_pillars_svg(seed, highlight_category="cultural")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-HR-50-{seed % 1000:03d}",
        "caption": "Master Synthesis: Human Rights, Diversity & Environmental Sustainability",
    }

    return make_6pillar_question(
        subskill_id="50_master_human_rights_inclusivity_audit",
        title="Master Synthesis: Integrating Human Rights, Diversity & Environmental Protection",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Mastery of this topic requires an integrated approach: respecting civil/economic/social/cultural workplace rights, "
            "accommodating diversity (race, gender, disability, age, language, religion, poverty), fulfilling OHSA health/safety duties, "
            "and driving sustainability through NEMA waste hierarchy compliance."
        ),
        hints=[
            "Synthesize all three core units: Human Rights, Workplace Diversity, and Environmental Protection.",
            "Look for the comprehensive, multi-pillar policy covering rights, diversity, safety, and waste hierarchy.",
            "True business excellence harmonizes constitutional rights, inclusive diversity, and ecological sustainability.",
        ],
        marking_schema=[
            {"point": "Synthesize constitutional workplace human rights and social/cultural protections", "marks": 1},
            {"point": "Integrate workforce diversity accommodation and NEMA environmental waste hierarchy", "marks": 1},
        ],
        misconception_tags=["siloed_compliance_fallacy", "esg_as_cosmetic_branding"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Creating",
    )


# ---------------------------------------------------------------------------
# Registry Map for 26-50
# ---------------------------------------------------------------------------

BUILDERS_26_50 = {
    "26_employer_safety_equipment_maintenance": generate_archetype_26,
    "27_employer_hazard_elimination_floor_surfaces": generate_archetype_27,
    "28_employer_ppe_protective_clothing_supply": generate_archetype_28,
    "29_employer_hazardous_substance_monitoring": generate_archetype_29,
    "30_employer_supervision_trained_operators": generate_archetype_30,
    "31_health_safety_rep_ppe_inspection": generate_archetype_31,
    "32_health_safety_rep_hazard_identification": generate_archetype_32,
    "33_health_safety_rep_liaison_with_management": generate_archetype_33,
    "34_health_safety_rep_accident_investigation_coida": generate_archetype_34,
    "35_health_safety_rep_safety_training_oversight": generate_archetype_35,
    "36_worker_health_safety_rules_compliance": generate_archetype_36,
    "37_worker_reporting_unsafe_working_conditions": generate_archetype_37,
    "38_worker_accident_reporting_documentation": generate_archetype_38,
    "39_worker_disclosure_medical_fitness_duties": generate_archetype_39,
    "40_environmental_strategy_nema_compliance": generate_archetype_40,
    "41_environmental_strategy_waste_hierarchy_reduction": generate_archetype_41,
    "42_environmental_strategy_waste_reuse_circularity": generate_archetype_42,
    "43_environmental_strategy_waste_recycling_composting": generate_archetype_43,
    "44_environmental_strategy_toxic_waste_safe_disposal": generate_archetype_44,
    "45_environmental_strategy_green_technology_energy": generate_archetype_45,
    "46_environmental_strategy_water_quality_conservation": generate_archetype_46,
    "47_workplace_physical_environment_ventilation_lighting": generate_archetype_47,
    "48_occupational_hygiene_sanitation_protocols": generate_archetype_48,
    "49_preventative_health_screenings_checkups": generate_archetype_49,
    "50_master_human_rights_inclusivity_audit": generate_archetype_50,
}

SUBSKILLS_26_50 = list(BUILDERS_26_50.keys())


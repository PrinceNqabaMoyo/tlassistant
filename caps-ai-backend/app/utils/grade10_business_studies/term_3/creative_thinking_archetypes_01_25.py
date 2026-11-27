"""Grade 10 Business Studies - Term 3 - Topic 11: Creative thinking and problem solving.
Archetype builders 01 to 25.

Covers:
- Meaning and nature of creative thinking vs routine thinking
- Benefits of creative thinking in the workplace (competitiveness, productivity, morale)
- Designing stimulating workplace environments & rewarding innovation
- Indigenous knowledge in problem solving & entrepreneurial opportunities
- Problem-solving definition vs decision-making distinction
- Individual vs team problem-solving dynamics
- The 7-step Problem-Solving Cycle (Identify, Define, Formulate, Implement, Allocate, Monitor, Evaluate)
- Force Field Analysis (Definition, Drivers vs Restraints, Numerical Scoring, Viability Decision, Action Planning)
- Empty Chair Technique (Mechanism, Multiple Perspectives, Conflict Resolution)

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

from app.utils.grade10_business_studies.term_3.creative_thinking_common import (
    build_force_field_analysis_svg,
    build_problem_solving_cycle_svg,
    make_creative_question,
    pick_innovation_enterprise,
)

# ---------------------------------------------------------------------------
# Archetype Builders 01 to 25
# ---------------------------------------------------------------------------

def build_01_creative_thinking_definition_and_nature(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_innovation_enterprise(rng)

    prompt = (
        "In South African business practice, which statement most accurately describes the core nature "
        "and meaning of 'creative thinking'?"
    )
    options = [
        "The cognitive process of generating innovative, imaginative ideas and exploring unconventional approaches to solve problems.",
        "The routine repetition of standardized administrative filing procedures according to municipal protocols.",
        "The legal procedure of registering intellectual property patents with the High Court of South Africa.",
        "The mechanical calculation of company income tax liabilities using SARS electronic filing software.",
    ]
    correct_idx = 0
    explanation = (
        "Creative thinking involves the ability to see challenges in fresh ways, generate novel and imaginative ideas, "
        "and design unique solutions to complex commercial and operational problems."
    )
    marking_points = [
        "Defines creative thinking as generating innovative, imaginative ideas.",
        "Recognizes creative thinking as approaching problems from fresh, non-conventional perspectives.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="01_creative_thinking_definition_and_nature",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_creative_thinking_definition",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_02_creative_vs_routine_thinking_contrast(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does creative thinking contrast fundamentally with routine (conventional) thinking in a business context?"
    )
    options = [
        "Creative thinking explores non-conventional connections and new possibilities, whereas routine thinking follows established habits and predictable procedures.",
        "Creative thinking is strictly prohibited by South African commercial law, whereas routine thinking is mandatory.",
        "Routine thinking requires lateral thinking methods like SCAMPER, whereas creative thinking relies exclusively on historical ledgers.",
        "Creative thinking is performed solely by external government inspectors, while routine thinking is conducted by company founders.",
    ]
    correct_idx = 0
    explanation = (
        "Routine thinking relies on habitual, standard ways of operating that maintain stability. Creative thinking breaks away "
        "from conventional patterns to invent new products, services, or workflow improvements."
    )
    marking_points = [
        "Contrasts non-conventional exploration with habitual, established procedures.",
        "Explains that creative thinking generates novel alternatives while routine thinking follows precedent.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="02_creative_vs_routine_thinking_contrast",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_creative_and_routine_thinking",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_03_benefits_of_creative_thinking_competitiveness(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_innovation_enterprise(rng)

    prompt = (
        f"Consider an enterprise such as {ent['name']} in {ent['city']}. How does fostering creative thinking "
        "among employees directly reinforce the enterprise's competitive advantage?"
    )
    options = [
        "It enables the enterprise to differentiate its offerings, anticipate market trends, and innovate ahead of competitors.",
        "It permanently eliminates the need to pay value-added tax (VAT) on retail sales transactions.",
        "It allows the enterprise to ignore all occupational health and safety regulations without penalty.",
        "It guarantees that commercial competitors will voluntarily withdraw their rival products from the market.",
    ]
    correct_idx = 0
    explanation = (
        "Creative thinking generates unique products, enhanced service delivery, and operational efficiencies that allow a business "
        "to stay ahead of industry competitors and attract customer loyalty in changing markets."
    )
    marking_points = [
        "Explains how innovative differentiation creates sustainable competitive advantage.",
        "Identifies that staying ahead of market trends prevents commercial obsolescence.",
    ]
    diag = build_force_field_analysis_svg(seed, "COMPETITIVENESS")

    return make_creative_question(
        subskill_id="03_benefits_of_creative_thinking_competitiveness",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="overstating_unrealistic_commercial_benefits",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_04_benefits_of_creative_thinking_productivity_morale(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why does an organizational culture that invites and values creative input lead to higher workforce productivity and morale?"
    )
    options = [
        "Employees feel respected and empowered as active contributors to solutions, which boosts job satisfaction, engagement, and commitment.",
        "Management is able to dismiss half of the workforce without paying statutory severance packages.",
        "Employees are permitted to arrive at work at whatever time they choose without completing scheduled tasks.",
        "The Department of Employment and Labour subsidizes 100% of the enterprise's monthly payroll expenses.",
    ]
    correct_idx = 0
    explanation = (
        "When managers actively encourage creative contributions, workers feel valued and psychologically invested in business outcomes. "
        "This shared ownership increases motivation, reduces absenteeism, and elevates operational productivity."
    )
    marking_points = [
        "Links employee empowerment in problem-solving to elevated motivation and morale.",
        "Recognizes positive impact on staff engagement, retention, and overall productivity.",
    ]
    diag = build_force_field_analysis_svg(seed, "STAFF MORALE")

    return make_creative_question(
        subskill_id="04_benefits_of_creative_thinking_productivity_morale",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="failing_to_link_creativity_to_employee_morale",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_05_stimulating_creative_workplace_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which practical intervention can management implement to cultivate a physical and organizational workplace environment "
        "that stimulates creative thinking?"
    )
    options = [
        "Establish collaborative innovation hubs, install physical and digital suggestion boxes, and schedule regular brainstorming workshops.",
        "Enforce complete silence across all departments and penalize employees who propose changes to standard procedures.",
        "Mandate that all business communication must be conducted exclusively via handwritten telegrams.",
        "Lock all office doors and forbid staff members from speaking to colleagues in different functional departments.",
    ]
    correct_idx = 0
    explanation = (
        "Stimulating creativity requires supportive physical spaces (flexible layout, whiteboards), accessible feedback channels "
        "(suggestion boxes), cross-functional workshops, and an open culture where all ideas are received enthusiastically."
    )
    marking_points = [
        "Identifies practical creativity enablers: suggestion boxes, workshops, collaborative spaces.",
        "Emphasizes open communication channels and supportive management response.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="05_stimulating_creative_workplace_environment",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misidentifying_creative_environment_enablers",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_06_management_practices_rewarding_innovation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What management practice is most effective in sustaining a continuous stream of entrepreneurial ideas from frontline staff?"
    )
    options = [
        "Publicly acknowledging innovative contributions and rewarding viable implemented ideas through financial or non-financial incentives.",
        "Taking sole personal credit for employee ideas and threatening dissenters with summary dismissal.",
        "Ignoring employee suggestions until staff stop submitting proposals.",
        "Reporting any employee who suggests a process improvement to local municipal law enforcement.",
    ]
    correct_idx = 0
    explanation = (
        "Recognition and rewards (bonuses, awards, public commendation, career growth) incentivize employees to continually seek improvements "
        "and signal that management genuinely respects and supports creative problem solving."
    )
    marking_points = [
        "Highlights the role of recognition and incentives in sustaining employee innovation.",
        "Explains that rewarding viable contributions fosters an open, motivated organizational culture.",
    ]
    diag = build_force_field_analysis_svg(seed, "REWARD SYSTEM")

    return make_creative_question(
        subskill_id="06_management_practices_rewarding_innovation",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_incentives_in_workplace_creativity",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_07_indigenous_knowledge_in_creative_opportunities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How can South African entrepreneurs constructively utilize indigenous knowledge systems (IKS) "
        "to generate unique commercial opportunities?"
    )
    options = [
        "By integrating local heritage, traditional botanicals (e.g. Rooibos, Aloe ferox), and indigenous crafting techniques into authentic market offerings.",
        "By refusing to use modern technology or internet banking for any business transaction.",
        "By declaring that all imported raw materials are strictly illegal under municipal zoning bylaws.",
        "By copying foreign mass-manufactured plastic goods and re-branding them as traditional artifacts.",
    ]
    correct_idx = 0
    explanation = (
        "Indigenous knowledge comprises unique cultural practices, traditional botanical applications, and heritage craftsmanship. "
        "Incorporating IKS into cosmetics, herbal teas, textiles, and ecotourism creates distinct, authentic value propositions."
    )
    marking_points = [
        "Recognizes indigenous knowledge systems (IKS) as a rich source of entrepreneurial innovation.",
        "Gives examples of traditional botanicals, heritage designs, and cultural practices generating unique market value.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 1)

    return make_creative_question(
        subskill_id="07_indigenous_knowledge_in_creative_opportunities",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misinterpreting_indigenous_knowledge_in_modern_business",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_08_problem_solving_definition_and_scope(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which of the following best defines 'problem-solving' in the context of business operations?"
    )
    options = [
        "A systematic, multi-phase process of identifying difficulties, diagnosing root causes, generating solutions, and implementing action plans.",
        "The spontaneous emotional reaction of a supervisor when an unexpected equipment breakdown occurs on the factory floor.",
        "The permanent closure of a business enterprise immediately upon recording a financial quarterly loss.",
        "A legal mechanism through which an employer files for bankruptcy protection to avoid settling supplier accounts.",
    ]
    correct_idx = 0
    explanation = (
        "Problem-solving is a structured cognitive and managerial process requiring analytical diagnosis and creative thinking "
        "to overcome obstacles, remediate deviations, and achieve desired operational goals."
    )
    marking_points = [
        "Defines problem-solving as a systematic process of diagnosing causes and executing solutions.",
        "Emphasizes the integration of analytical diagnosis and creative thinking.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 1)

    return make_creative_question(
        subskill_id="08_problem_solving_definition_and_scope",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misdefining_problem_solving_process",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_09_decision_making_vs_problem_solving_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How is 'decision-making' distinguished from 'problem-solving' in South African management curriculum standards?"
    )
    options = [
        "Decision-making involves choosing the best alternative from several options, whereas problem-solving is the broader process of diagnosing and resolving a difficult issue.",
        "Decision-making requires mathematical calculus, whereas problem-solving is performed exclusively by trade unions.",
        "Problem-solving is conducted solely by an individual manager, whereas decision-making always requires a referendum of all employees.",
        "Decision-making occurs only during liquidation, whereas problem-solving occurs only during initial company registration.",
    ]
    correct_idx = 0
    explanation = (
        "Decision-making is a specific stage—choosing between existing alternatives (often by an individual). "
        "Problem-solving is a comprehensive, cyclical process involving problem identification, root cause definition, solution generation, and evaluation."
    )
    marking_points = [
        "Distinguishes decision-making (choosing an alternative) from problem-solving (comprehensive resolution cycle).",
        "Clarifies that decision-making is a component within the broader problem-solving process.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="09_decision_making_vs_problem_solving_distinction",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_decision_making_with_problem_solving",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_10_individual_vs_team_problem_solving(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is a principal comparative advantage of using a diverse team for complex business problem-solving "
        "rather than relying on an individual manager?"
    )
    options = [
        "A team brings diverse perspectives, specialized skills, and mutual error-checking, resulting in richer solutions and higher employee commitment.",
        "A team is guaranteed to make immediate decisions within ten seconds without any debate or disagreement.",
        "A team completely eliminates all operational expenses associated with implementing the agreed solution.",
        "A team legally insulates the enterprise from complying with South African employment equity targets.",
    ]
    correct_idx = 0
    explanation = (
        "Team problem-solving harnesses complementary viewpoints and domain expertise, reduces individual cognitive blind spots, "
        "and secures buy-in from staff responsible for executing the solution."
    )
    marking_points = [
        "Highlights pooling of diverse perspectives and expertise in team problem-solving.",
        "Explains that collaborative involvement improves buy-in and solution robustness.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 2)

    return make_creative_question(
        subskill_id="10_individual_vs_team_problem_solving",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="overlooking_synergy_in_team_problem_solving",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_11_problem_solving_cycle_step1_identify(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_innovation_enterprise(rng)

    prompt = (
        "Refer to the problem-solving cycle diagram. In Step 1 (Identify the problem), what critical task "
        "must management accomplish before moving to subsequent stages?"
    )
    options = [
        "Clearly pinpoint the exact problem and develop a precise problem statement detailing its measurable impact on business performance.",
        "Immediately purchase expensive new industrial machinery without verifying the underlying issue.",
        "Terminate the employment contracts of all workers in the affected operating department.",
        "Distribute final audited annual financial reports to the Johannesburg Stock Exchange.",
    ]
    correct_idx = 0
    explanation = (
        "Step 1 requires explicitly identifying what the problem is and articulating a detailed problem statement that outlines "
        "the specific operational or financial distress the business is experiencing."
    )
    marking_points = [
        "Identifies Step 1 as recognizing the specific problem and drafting a problem statement.",
        "Understands that measurable impact on the business must be captured early.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 1)

    return make_creative_question(
        subskill_id="11_problem_solving_cycle_step1_identify",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="skipping_problem_identification_and_impact_scoping",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_12_problem_solving_cycle_step2_define(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the problem-solving cycle diagram. How does Step 2 (Define the problem) differ fundamentally "
        "from merely describing the outward symptoms of the issue?"
    )
    options = [
        "It investigates the root causes of the problem by gathering comprehensive facts and data, rather than reacting to superficial symptoms.",
        "It focuses on assigning blame to individual machine operators to justify disciplinary sanctions.",
        "It requires management to calculate corporate income tax deductions on damaged raw materials.",
        "It dictates that the problem must be rewritten in three official European languages.",
    ]
    correct_idx = 0
    explanation = (
        "Defining the problem involves in-depth investigation into underlying root causes (e.g., poor maintenance vs faulty parts) "
        "to ensure the team solves the true source of trouble rather than treating superficial symptoms."
    )
    marking_points = [
        "Defines Step 2 as uncovering underlying root causes through factual investigation.",
        "Distinguishes diagnosing true causes from treating surface symptoms.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 2)

    return make_creative_question(
        subskill_id="12_problem_solving_cycle_step2_define",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_superficial_symptoms_with_root_causes",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_13_problem_solving_cycle_step3_formulate_strategy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the problem-solving cycle diagram. During Step 3 (Formulate a strategy), what role do creative thinking techniques "
        "(such as brainstorming, SCAMPER, or mind mapping) fulfill?"
    )
    options = [
        "They stimulate the generation of a wide spectrum of possible alternative solutions and courses of action to change the situation.",
        "They calculate the statutory depreciation rates for manufacturing assets over five years.",
        "They formulate standard legal contracts for sub-contracting logistics fleets.",
        "They monitor daily biometric attendance logs of production shift workers.",
    ]
    correct_idx = 0
    explanation = (
        "Step 3 is the creative phase where diverse solution strategies are generated without premature judgment, "
        "allowing the business to consider multiple innovative pathways before selecting the best action plan."
    )
    marking_points = [
        "Explains that Step 3 generates multiple alternative solution strategies.",
        "Recognizes that creative techniques expand options before final decision-making.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="13_problem_solving_cycle_step3_formulate_strategy",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="prematurely_limiting_solution_options_in_step_3",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_14_problem_solving_cycle_step4_implement_action_plan(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the problem-solving cycle diagram. What essential operational tool must be prepared "
        "to execute Step 4 (Implement the strategy) effectively?"
    )
    options = [
        "A detailed Action Plan specifying scheduled activities, deadlines, individual accountabilities, and execution milestones.",
        "A revised Memorandum of Incorporation submitted to the Registrar of Deeds.",
        "A printed certificate of commendation distributed to all retail customers.",
        "An informal verbal suggestion communicated during an unscheduled coffee break.",
    ]
    correct_idx = 0
    explanation = (
        "Implementing a strategy requires translating ideas into tangible actions via an Action Plan that defines who does what, "
        "when each task must be completed, and what specific operational milestones indicate progress."
    )
    marking_points = [
        "Identifies Action Plan as the essential implementation tool in Step 4.",
        "Details core components: activities, timelines, responsibilities, and milestones.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 4)

    return make_creative_question(
        subskill_id="14_problem_solving_cycle_step4_implement_action_plan",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_importance_of_structured_action_plans",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_15_problem_solving_cycle_step5_allocate_resources(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the problem-solving cycle diagram. In Step 5 (Allocate resources), what resources "
        "must management deploy to ensure the action plan can be successfully executed?"
    )
    options = [
        "Financial budgets, human personnel with required competencies, necessary equipment/technology, and scheduled working time.",
        "Solely personal funds borrowed by the chief executive officer from family relatives.",
        "Public welfare grants issued under the Social Assistance Act to unemployed citizens.",
        "Zero resources, because creative ideas are legally expected to execute without funding.",
    ]
    correct_idx = 0
    explanation = (
        "Execution fails if adequate resources are not committed. Resource allocation requires provisioning capital/budget, "
        "assigning trained personnel, providing physical equipment and software, and scheduling operational hours."
    )
    marking_points = [
        "Identifies comprehensive resource requirements: financial, human, technological, and time.",
        "Understands that adequate resource provisioning is essential for plan viability.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 5)

    return make_creative_question(
        subskill_id="15_problem_solving_cycle_step5_allocate_resources",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="neglecting_resource_provisioning_in_execution",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_16_problem_solving_cycle_step6_monitor_implementation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the problem-solving cycle diagram. What is the primary objective of Step 6 (Monitor problem solving) "
        "during the rollout of a new operational process?"
    )
    options = [
        "To observe execution against milestones, collect ongoing feedback, and detect deviations early so corrective adjustments can be made promptly.",
        "To rewrite the enterprise's registered company name on all corporate bank accounts.",
        "To immediately halt all business activities whenever an employee asks a clarifying question.",
        "To ensure that no records or data are collected during the operational rollout.",
    ]
    correct_idx = 0
    explanation = (
        "Monitoring involves continuous observation and feedback collection. It ensures activities proceed according to schedule "
        "and allows managers to identify bottlenecks or unintended consequences before they cause substantial harm."
    )
    marking_points = [
        "States the objective of Step 6: ongoing observation and feedback collection.",
        "Explains that early detection of deviations allows proactive corrective interventions.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 6)

    return make_creative_question(
        subskill_id="16_problem_solving_cycle_step6_monitor_implementation",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_ongoing_monitoring_with_final_evaluation",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_17_problem_solving_cycle_step7_evaluate_process(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the problem-solving cycle diagram. Why is Step 7 (Evaluate the problem-solving process) "
        "considered essential even when the initial difficulty appears to have subsided?"
    )
    options = [
        "It critically evaluates the entire outcome against initial benchmarks, determines whether the problem was genuinely resolved, and feeds lessons into future cycles.",
        "It is required by the Companies Act to assess criminal liability against the founding entrepreneurs.",
        "It allows the business to reverse all product improvements and revert to outdated methods.",
        "It enables the enterprise to avoid submitting tax returns to the South African Revenue Service.",
    ]
    correct_idx = 0
    explanation = (
        "Evaluation weighs the strengths and weaknesses of the implemented solution, verifies whether the root problem was permanently fixed, "
        "and provides institutional learning to refine organizational processes in future cycles."
    )
    marking_points = [
        "Explains that Step 7 verifies permanent problem resolution and assesses overall effectiveness.",
        "Recognizes that evaluation closes the loop by providing learning for continuous improvement.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 7)

    return make_creative_question(
        subskill_id="17_problem_solving_cycle_step7_evaluate_process",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="omitting_evaluation_and_learning_phase",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Evaluating",
    )


def build_18_force_field_analysis_definition_and_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the Force Field Analysis diagram. What is the fundamental theoretical concept and purpose "
        "of conducting a Force Field Analysis in business decision-making?"
    )
    options = [
        "To weigh driving forces (pressures supporting change) against restraining forces (pressures resisting change) to determine whether a proposed change is viable.",
        "To measure physical gravitational pull exerted by factory machinery on warehouse foundations.",
        "To calculate the maximum electrical voltage delivered to commercial solar battery storage arrays.",
        "To forecast foreign exchange currency depreciation using econometric regression equations.",
    ]
    correct_idx = 0
    explanation = (
        "Developed by Kurt Lewin, Force Field Analysis models decision-making by contrasting forces that push for change (driving forces) "
        "against forces that obstruct or resist change (restraining forces), enabling managers to assess project feasibility."
    )
    marking_points = [
        "Defines Force Field Analysis as balancing driving forces versus restraining forces.",
        "Explains its role in evaluating project viability and managing change strategically.",
    ]
    diag = build_force_field_analysis_svg(seed, "EXPANSION")

    return make_creative_question(
        subskill_id="18_force_field_analysis_definition_and_purpose",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_force_field_analysis_purpose",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_19_force_field_analysis_driving_vs_restraining_forces(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "In a Force Field Analysis assessing a proposed transition to automated inventory barcode scanners, "
        "which of the following pairs correctly identifies a driving force and a restraining force?"
    )
    options = [
        "Driving force: Reduced inventory picking errors; Restraining force: High initial equipment cost and staff anxiety.",
        "Driving force: Severe staff resistance to new technology; Restraining force: Increased stocktaking speed.",
        "Driving force: Outdated manual clipboards; Restraining force: Faster order fulfillment cycles.",
        "Driving force: Substantial software licensing fees; Restraining force: Strong customer demand for accuracy.",
    ]
    correct_idx = 0
    explanation = (
        "Driving forces push towards achieving the goal (efficiency, fewer errors, speed). Restraining forces hinder or push against "
        "the change (capital expense, fear of job loss, training disruption)."
    )
    marking_points = [
        "Correctly categorizes driving forces (positive motivators for change).",
        "Correctly categorizes restraining forces (barriers, costs, and resistance).",
    ]
    diag = build_force_field_analysis_svg(seed, "AUTOMATION")

    return make_creative_question(
        subskill_id="19_force_field_analysis_driving_vs_restraining_forces",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="inverting_driving_and_restraining_forces",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_20_force_field_analysis_numerical_scoring_scale(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "When applying Force Field Analysis under South African curriculum guidelines, what numerical scoring scale "
        "is allocated to each identified force to quantify its relative influence?"
    )
    options = [
        "A numerical rating from 1 (weak force) to 5 (strong force).",
        "A binary rating where 0 indicates complete failure and 100 indicates legal immunity.",
        "A negative logarithmic scale based on international credit default swap rates.",
        "An alphabetical score ranging from Grade A to Grade F.",
    ]
    correct_idx = 0
    explanation = (
        "In Force Field Analysis, each driving and restraining force is assigned a numerical score on a 1 to 5 scale, "
        "where 1 represents a weak or minimal influence and 5 denotes an extremely powerful, critical force."
    )
    marking_points = [
        "Identifies standard scoring scale: 1 (weak) to 5 (strong).",
        "Explains that numerical weighting quantifies the relative impact of each force.",
    ]
    diag = build_force_field_analysis_svg(seed, "NEW PRODUCT")

    return make_creative_question(
        subskill_id="20_force_field_analysis_numerical_scoring_scale",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misapplying_force_field_scoring_scale",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_21_force_field_analysis_calculating_viability_decision(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the Force Field Analysis diagram. When the sum of all driving force scores exceeds the sum "
        "of all restraining force scores, what strategic conclusion should management reach?"
    )
    options = [
        "The proposed initiative is viable and favorable for implementation, provided restraining forces are managed constructively.",
        "The project must be abandoned immediately because any presence of restraining forces makes business change illegal.",
        "The business must declare bankruptcy and liquidate all retail stock to creditors.",
        "The driving forces should be weakened to ensure perfect numerical equilibrium with restraining forces.",
    ]
    correct_idx = 0
    explanation = (
        "When total driving force scores outweigh restraining forces, the organizational momentum for positive change is viable. "
        "Management should proceed while actively devising methods to neutralize or diminish the resisting forces."
    )
    marking_points = [
        "Interprets numerical results: driving forces > restraining forces indicates project viability.",
        "Recommends proceeding with implementation while actively mitigating restraining factors.",
    ]
    diag = build_force_field_analysis_svg(seed, "DELIVERY")

    return make_creative_question(
        subskill_id="21_force_field_analysis_calculating_viability_decision",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misinterpreting_force_field_viability_threshold",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_22_force_field_analysis_action_plan_strengthening_drivers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "If a Force Field Analysis indicates that restraining forces narrowly exceed driving forces, "
        "how can management proactively modify the dynamics to make the project viable?"
    )
    options = [
        "Develop targeted action plans to weaken restraining forces (e.g. provide staff training to reduce anxiety) and bolster driving forces.",
        "Falsify the numerical evaluation scores to mislead corporate shareholders.",
        "Force employees to work overtime without pay to punish them for resisting organizational change.",
        "Cancel all future business planning and operate without corporate goals.",
    ]
    correct_idx = 0
    explanation = (
        "Management can alter the balance by weakening restraining forces (e.g. addressing concerns through communication and training) "
        "or strengthening driving forces (e.g. demonstrating clear commercial gains and customer demand)."
    )
    marking_points = [
        "Recommends strategies to diminish restraining forces through training and communication.",
        "Explains how strengthening driving forces tips the balance towards viable implementation.",
    ]
    diag = build_force_field_analysis_svg(seed, "MODIFICATION")

    return make_creative_question(
        subskill_id="22_force_field_analysis_action_plan_strengthening_drivers",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="assuming_restraining_forces_are_unalterable",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Applying",
    )


def build_23_empty_chair_technique_definition_mechanism(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How is the 'Empty Chair Technique' practically executed as a creative problem-solving and perspective-taking exercise?"
    )
    options = [
        "A participant sits across an empty chair, imagines a specific person (e.g. dissatisfied customer or skeptical manager) sitting there, and speaks aloud to explore their viewpoint.",
        "A broken office chair is sold at a public auction to raise emergency petty cash for the business.",
        "An empty chair is placed in the boardroom to signal that the founding director has retired from commercial life.",
        "Employees compete in musical chairs to determine which worker receives an annual promotion.",
    ]
    correct_idx = 0
    explanation = (
        "The Empty Chair Technique is a role-play exercise where an individual sits facing an empty chair, imagines another stakeholder "
        "(client, competitor, employee) sitting in it, verbalizes thoughts, and role-plays the other party's likely response."
    )
    marking_points = [
        "Defines the Empty Chair Technique as an imaginative role-play facing an empty seat.",
        "Explains that speaking and listening from an imagined perspective unlocks fresh insight.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 2)

    return make_creative_question(
        subskill_id="23_empty_chair_technique_definition_mechanism",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misinterpreting_empty_chair_technique",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_24_empty_chair_technique_perspective_taking_benefits(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What cognitive and emotional benefit does an entrepreneur gain by utilizing the Empty Chair Technique "
        "when designing a new consumer service?"
    )
    options = [
        "It fosters empathy, clarifies external objections, and reveals blind spots by actively viewing the proposed service through the customer's eyes.",
        "It eliminates all consumer protection liabilities established under the National Consumer Protection Act.",
        "It replaces the statutory requirement to register new companies with CIPC.",
        "It automatically converts private trade debts into sovereign government bonds.",
    ]
    correct_idx = 0
    explanation = (
        "By simulating the perspective of customers or critics, the Empty Chair Technique illuminates potential friction points, "
        "unconscious assumptions, and emotional reactions, leading to more user-centric, robust solutions."
    )
    marking_points = [
        "Highlights development of empathy and identification of unexamined blind spots.",
        "Explains how viewing solutions through external eyes improves customer-centric design.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 3)

    return make_creative_question(
        subskill_id="24_empty_chair_technique_perspective_taking_benefits",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_empathy_in_problem_solving",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_25_empty_chair_technique_application_in_conflict_resolution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How can a department manager use the Empty Chair Technique to defuse an escalating interpersonal conflict "
        "between two team members?"
    )
    options = [
        "Ask each member in turn to occupy the chair and voice the other person's perspective, fostering mutual understanding and shared concessions.",
        "Place the empty chair in the parking lot and lock the disputing employees outside the company premises.",
        "Instruct both employees to throw the chair out of the window to release workplace frustration.",
        "Use the chair as physical collateral to settle unpaid municipal utility accounts.",
    ]
    correct_idx = 0
    explanation = (
        "In conflict mediation, inviting disputants to articulate the position and feelings of their counterpart via the empty chair "
        "diffuses defensiveness, encourages psychological perspective-taking, and paves the way for constructive reconciliation."
    )
    marking_points = [
        "Applies the Empty Chair Technique to interpersonal dispute resolution.",
        "Explains that adopting the counterpart's perspective fosters mutual empathy and compromise.",
    ]
    diag = build_problem_solving_cycle_svg(seed, 2)

    return make_creative_question(
        subskill_id="25_empty_chair_technique_application_in_conflict_resolution",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="failing_to_apply_empty_chair_to_mediation",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


# ---------------------------------------------------------------------------
# Registry Map 01 to 25
# ---------------------------------------------------------------------------
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_creative_thinking_definition_and_nature": build_01_creative_thinking_definition_and_nature,
    "02_creative_vs_routine_thinking_contrast": build_02_creative_vs_routine_thinking_contrast,
    "03_benefits_of_creative_thinking_competitiveness": build_03_benefits_of_creative_thinking_competitiveness,
    "04_benefits_of_creative_thinking_productivity_morale": build_04_benefits_of_creative_thinking_productivity_morale,
    "05_stimulating_creative_workplace_environment": build_05_stimulating_creative_workplace_environment,
    "06_management_practices_rewarding_innovation": build_06_management_practices_rewarding_innovation,
    "07_indigenous_knowledge_in_creative_opportunities": build_07_indigenous_knowledge_in_creative_opportunities,
    "08_problem_solving_definition_and_scope": build_08_problem_solving_definition_and_scope,
    "09_decision_making_vs_problem_solving_distinction": build_09_decision_making_vs_problem_solving_distinction,
    "10_individual_vs_team_problem_solving": build_10_individual_vs_team_problem_solving,
    "11_problem_solving_cycle_step1_identify": build_11_problem_solving_cycle_step1_identify,
    "12_problem_solving_cycle_step2_define": build_12_problem_solving_cycle_step2_define,
    "13_problem_solving_cycle_step3_formulate_strategy": build_13_problem_solving_cycle_step3_formulate_strategy,
    "14_problem_solving_cycle_step4_implement_action_plan": build_14_problem_solving_cycle_step4_implement_action_plan,
    "15_problem_solving_cycle_step5_allocate_resources": build_15_problem_solving_cycle_step5_allocate_resources,
    "16_problem_solving_cycle_step6_monitor_implementation": build_16_problem_solving_cycle_step6_monitor_implementation,
    "17_problem_solving_cycle_step7_evaluate_process": build_17_problem_solving_cycle_step7_evaluate_process,
    "18_force_field_analysis_definition_and_purpose": build_18_force_field_analysis_definition_and_purpose,
    "19_force_field_analysis_driving_vs_restraining_forces": build_19_force_field_analysis_driving_vs_restraining_forces,
    "20_force_field_analysis_numerical_scoring_scale": build_20_force_field_analysis_numerical_scoring_scale,
    "21_force_field_analysis_calculating_viability_decision": build_21_force_field_analysis_calculating_viability_decision,
    "22_force_field_analysis_action_plan_strengthening_drivers": build_22_force_field_analysis_action_plan_strengthening_drivers,
    "23_empty_chair_technique_definition_mechanism": build_23_empty_chair_technique_definition_mechanism,
    "24_empty_chair_technique_perspective_taking_benefits": build_24_empty_chair_technique_perspective_taking_benefits,
    "25_empty_chair_technique_application_in_conflict_resolution": build_25_empty_chair_technique_application_in_conflict_resolution,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

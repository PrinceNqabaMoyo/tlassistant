"""Grade 11 Business Studies - Term 2 - Topic 8: Creative thinking & problem solving.
Archetypes 26 to 50: Delphi Technique Intermediate & Final Stages, Force Field Analysis Complete Sequence,
Collaborative Group Problem Solving, and Master Creative Problem Solving Synthesis.

Strictly compliant with:
- 6-Pillar Generator Contract
- 25 distinct semantic snake_case subskills (zero _subskill_N shims)
- Dynamic seed variation (random.Random(seed))
- VECTOR_2D_OR_GRAPH diagram specs
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .creative_thinking_common import (
    SA_CREATIVE_SCENARIOS,
    build_delphi_technique_consensus_funnel_svg,
    build_force_field_analysis_balance_svg,
    build_routine_vs_creative_thinking_brain_matrix_svg,
    make_creative_question,
)

# ---------------------------------------------------------------------------
# Archetype Builders 26 to 50
# ---------------------------------------------------------------------------

def q26_delphi_step_3_individual_responses(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_delphi_technique_consensus_funnel_svg(seed, highlight="ROUND 1")
    
    prompt = (
        f"Experts studying product challenges at {sc['company']} review the initial questionnaire. "
        "How must panel members complete and return their responses during Step 3 of the Delphi Technique?"
    )
    options = [
        "Individually and independently, suggesting specific improvements without consulting or being influenced by other panelists.",
        "By shouting their answers during an open Zoom conference with all other panelists.",
        "By meeting secretly in a local restaurant to formulate a single shared answer.",
        "By copying the published opinions of competitor company directors.",
    ]
    correct_idx = 0
    expl = "Step 3 requires each expert to respond to the questionnaire independently and confidentially, returning individual suggestions and assessments without inter-panelist collusion."
    points = [
        "Panelists complete questionnaires individually and independently.",
        "Ensures completely unbiased suggestions without peer pressure or conformity.",
    ]
    return make_creative_question(
        "26_delphi_technique_step_3_individual_expert_responses",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_independent_completion_with_open_zoom_debates_or_collusion",
        diagram_spec=diag,
    )


def q27_delphi_step_4_feedback_report(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_delphi_technique_consensus_funnel_svg(seed, highlight="ROUND 2")
    
    prompt = (
        f"Once all expert questionnaires are returned to {sc['company']}, what is the facilitator's primary duty in Step 4?"
    )
    options = [
        "Collate, categorize, and summarize all expert responses into an anonymous, comprehensive feedback report.",
        "Throw away all questionnaires that contradict the Chief Executive Officer's personal opinion.",
        "Publish the experts' confidential names and individual scores on a public billboard.",
        "Dismiss the expert panel and cancel the problem-solving investigation.",
    ]
    correct_idx = 0
    expl = "In Step 4, the facilitator synthesizes all expert answers into an anonymous summary feedback report, highlighting central themes, agreements, and divergent perspectives."
    points = [
        "Collates and summarizes expert responses into an anonymous feedback report.",
        "Synthesizes emerging themes, innovative suggestions, and points of agreement.",
    ]
    return make_creative_question(
        "27_delphi_technique_step_4_compiling_first_feedback_report",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_facilitators_discard_contrarian_expert_opinions",
        diagram_spec=diag,
    )


def q28_delphi_step_5_second_questionnaire(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_delphi_technique_consensus_funnel_svg(seed, highlight="ROUND 2")
    
    prompt = (
        f"During Step 5 of the Delphi process at {sc['company']}, what documentation is sent back to the panel members?"
    )
    options = [
        "The first feedback summary report along with a second, refined set of questions based directly on the initial findings.",
        "A formal summons ordering the experts to appear in the Labour Court.",
        "A bill requiring the experts to pay for the facilitator's administrative costs.",
        "An employment contract appointing each expert as a full-time factory manager.",
    ]
    correct_idx = 0
    expl = "Step 5 sends the anonymous feedback report back to each expert alongside a second questionnaire, allowing them to see group trends and reconsider or refine their positions."
    points = [
        "Distributes first feedback report alongside a second refined questionnaire.",
        "Allows experts to review the collective group perspective anonymously.",
    ]
    return make_creative_question(
        "28_delphi_technique_step_5_distributing_second_questionnaire",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_second_questionnaire_with_court_summons_or_bills",
        diagram_spec=diag,
    )


def q29_delphi_step_6_further_input(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_delphi_technique_consensus_funnel_svg(seed, highlight="ROUND 2")
    
    prompt = (
        "After studying the first feedback report, what are expert panelists asked to do in Step 6 of the Delphi Technique?"
    )
    options = [
        "Provide deeper input, clarify rationales, and refine recommendations in light of the collective feedback.",
        "Withdraw from the panel if they disagree with the majority of other respondents.",
        "Sign an oath pledging that they will never consult for another South African business.",
        "Transfer personal money into the company's corporate bank account.",
    ]
    correct_idx = 0
    expl = "In Step 6, panelists re-evaluate their initial answers against the group summary, clarifying justifications and narrowing the range of alternative solutions toward consensus."
    points = [
        "Panelists re-evaluate answers and provide refined, deeper inputs.",
        "Narrows differences and clarifies rationales for differing perspectives.",
    ]
    return make_creative_question(
        "29_delphi_technique_step_6_further_input_and_iteration",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_dissenting_experts_must_withdraw_from_panel",
        diagram_spec=diag,
    )


def q30_delphi_step_7_final_report(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_delphi_technique_consensus_funnel_svg(seed, highlight="ROUND 3")
    
    prompt = (
        f"Following multiple iterative questionnaire rounds at {sc['company']}, what is compiled in the final stage of the Delphi Technique?"
    )
    options = [
        "A comprehensive final summary report detailing agreed methods and recommendations to solve the business challenge.",
        "A formal strike declaration published in the Government Gazette under the LRA.",
        "A deed of sale transferring company ownership to international venture capitalists.",
        "A list of employees who should be subjected to disciplinary hearings.",
    ]
    correct_idx = 0
    expl = "The final step compiles a conclusive summary report presenting the refined solutions, consensus findings, and actionable recommendations approved by the expert panel."
    points = [
        "Prepares a comprehensive final feedback summary report.",
        "Outlines validated methods and consensus solutions for management implementation.",
    ]
    return make_creative_question(
        "30_delphi_technique_step_7_final_summary_report",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_delphi_final_report_with_strike_declarations_or_deeds_of_sale",
        diagram_spec=diag,
    )


def q31_delphi_reaching_consensus(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_delphi_technique_consensus_funnel_svg(seed, highlight="ROUND 3")
    
    prompt = (
        "How is the ultimate solution chosen at the conclusion of a successful Delphi Technique exercise?"
    )
    options = [
        "Management selects the optimal solution after clear expert consensus has been reached across iterative questionnaire cycles.",
        "The facilitator flips a coin to decide between opposing proposals.",
        "The loudest panelist's opinion is chosen regardless of expert consensus.",
        "The decision is outsourced to an automated lottery drawing machine.",
    ]
    correct_idx = 0
    expl = "The purpose of iterative Delphi rounds is to converge expert opinion. Once consensus is established, management adopts the highest-rated, agreed-upon solution."
    points = [
        "Ultimate solution is selected based on reached expert consensus.",
        "Guarantees that the chosen path is grounded in verified, objective agreement.",
    ]
    return make_creative_question(
        "31_delphi_technique_reaching_expert_consensus",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_delphi_solutions_are_chosen_by_coin_tosses_or_lotteries",
        diagram_spec=diag,
    )


def q32_delphi_product_scenarios(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_delphi_technique_consensus_funnel_svg(seed)
    
    prompt = (
        f"Mpho Carpets receives customer complaints about carpet durability in hotel lobbies. "
        "Why is the Delphi Technique the ideal problem-solving method to solve this complex quality issue?"
    )
    options = [
        "It engages textile chemical, weaving, and hospitality engineering experts anonymously, generating objective technical solutions without bias.",
        "It allows Mpho Carpets to sue all complaining hotel customers for defamation.",
        "It legally forces hotels to replace their carpet flooring every thirty days.",
        "It eliminates the need for Mpho Carpets to pay for raw wool materials.",
    ]
    correct_idx = 0
    expl = "Complex technical and material quality problems require specialized, independent scientific analysis. Delphi gathers input from leading chemical and textile experts without boardroom politics."
    points = [
        "Harnesses specialized external scientific expertise anonymously.",
        "Provides an objective, consensus-driven technical solution to intricate quality defects.",
    ]
    return make_creative_question(
        "32_delphi_technique_complex_product_quality_scenarios",
        seed, prompt, options, correct_idx, expl, points,
        "suggests_defamation_lawsuits_against_customers_as_a_quality_solution",
        diagram_spec=diag,
    )


def q33_force_field_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        f"{sc['company']} is planning a major digital transformation. "
        "What is the definition and core purpose of 'Force Field Analysis' in CAPS Business Studies?"
    )
    options = [
        "A change management decision-making model based on the assumption that any situation is influenced by driving forces for change and restraining forces against change.",
        "An engineering safety test measuring the gravitational pull of heavy industrial stamping presses.",
        "A military combat strategy used to repel armed bank robbers from corporate premises.",
        "A financial ledger balancing debits and credits under double-entry accounting rules.",
    ]
    correct_idx = 0
    expl = "Force Field Analysis, formulated by Kurt Lewin, is a change management tool that analyzes the balance of power between forces driving change and forces restraining (opposing) change."
    points = [
        "Change management decision-making framework.",
        "Evaluates the balance between driving forces supporting change and restraining forces opposing change.",
    ]
    return make_creative_question(
        "33_force_field_analysis_definition_and_change_management",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_force_field_analysis_with_gravitational_physics_or_accounting_ledgers",
        diagram_spec=diag,
    )


def q34_driving_forces(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_force_field_analysis_balance_svg(seed, highlight="driving")
    
    prompt = (
        "In a Force Field Analysis, what are 'driving forces' and what role do they play in organisational transformation?"
    )
    options = [
        "Positive forces, pressures, and incentives that support, initiate, and push forward the proposed business change.",
        "Negative forces and obstacles that attempt to keep the organisation in its current status quo.",
        "Mechanical diesel engines that power logistics delivery vehicles.",
        "Police officers who enforce municipal traffic bylaws.",
    ]
    correct_idx = 0
    expl = "Driving forces are positive pressures that encourage change, such as competitive threats, cost-saving opportunities, customer demand, technological advances, or proactive leadership."
    points = [
        "Driving forces push the organization toward the desired change.",
        "Includes customer demand, cost efficiency, technology, and management vision.",
    ]
    return make_creative_question(
        "34_force_field_driving_forces_supporting_change",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_driving_forces_with_vehicle_diesel_engines",
        diagram_spec=diag,
    )


def q35_restraining_forces(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_force_field_analysis_balance_svg(seed, highlight="restraining")
    
    prompt = (
        "In a Force Field Analysis, what are 'restraining forces' and how do they impact proposed business changes?"
    )
    options = [
        "Forces, barriers, and resistance—such as fear of the unknown, high costs, or lack of skills—that resist change and maintain the status quo.",
        "Physical handcuffs placed on unruly customers in retail stores.",
        "Statutory price controls imposed on staple food items by the National Treasury.",
        "Speed governors installed on delivery trucks to prevent highway speeding.",
    ]
    correct_idx = 0
    expl = "Restraining forces are obstacles and negative pressures that hold back change, such as employee anxiety, fear of retrenchment, training costs, legacy habits, and technical downtime."
    points = [
        "Restraining forces oppose and resist proposed changes.",
        "Stems from fear of the unknown, financial costs, habits, and resource constraints.",
    ]
    return make_creative_question(
        "35_force_field_restraining_forces_resisting_change",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_restraining_forces_with_handcuffs_or_speed_governors",
        diagram_spec=diag,
    )


def q36_ffa_step_1_current_desired(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        f"{sc['company']} initiates a Force Field Analysis. "
        "What is the first essential step in applying Force Field Analysis under standard South African principles?"
    )
    options = [
        "Clearly describe the current situation or problem and the desired future situation or solution.",
        "Immediately retrench all employees who resist the proposed transformation.",
        "Apply for an emergency loan from the International Monetary Fund.",
        "Purchase television advertising slots before designing the new product.",
    ]
    correct_idx = 0
    expl = "Step 1 of Force Field Analysis requires framing the challenge by defining the current baseline situation (status quo) and explicitly articulating the desired future state."
    points = [
        "Define and describe the current baseline problem/situation.",
        "Clearly articulate the desired future objective or solution.",
    ]
    return make_creative_question(
        "36_force_field_step_1_describing_current_vs_desired_situation",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_ffa_step_1_with_premature_retrenchments_or_imf_loans",
        diagram_spec=diag,
    )


def q37_ffa_step_2_inaction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        f"In Step 2 of Force Field Analysis at {sc['company']}, what crucial question must management evaluate regarding inaction?"
    )
    options = [
        "Identify and analyze what will happen to the business if no action is taken (the cost of doing nothing).",
        "Determine how many vacation days directors can take if the project is cancelled.",
        "Calculate the scrap metal value of the factory building.",
        "Assess whether employees can be forced to work without electricity.",
    ]
    correct_idx = 0
    expl = "Step 2 requires assessing the consequences of inaction: What are the risks, lost market share, or financial penalties if the status quo is allowed to persist without change?"
    points = [
        "Analyze what will occur if no action is taken by the business.",
        "Examines the operational and financial risks of preserving the status quo.",
    ]
    return make_creative_question(
        "37_force_field_step_2_assessing_consequences_of_inaction",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_inaction_analysis_with_vacation_planning_or_scrap_valuation",
        diagram_spec=diag,
    )


def q38_ffa_step_3_listing_forces(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        "What specific task must be undertaken during Step 3 of Force Field Analysis?"
    )
    options = [
        "List all driving forces that will support change and all restraining forces that will resist change in two opposing columns.",
        "Order all workers to sign unconditional agreement waivers.",
        "Publish the company's full customer database in a national newspaper.",
        "Liquidate all company vehicle assets into cash reserves.",
    ]
    correct_idx = 0
    expl = "Step 3 involves mapping out the complete battlefield of change: identifying and listing every positive driving force and every negative restraining force that impacts the decision."
    points = [
        "List all driving forces supporting the change.",
        "List all restraining forces resisting and opposing the change.",
    ]
    return make_creative_question(
        "38_force_field_step_3_listing_driving_and_restraining_forces",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_listing_forces_with_liquidating_vehicles_or_publishing_databases",
        diagram_spec=diag,
    )


def q39_ffa_step_4_scoring(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        "In standard South African practice, what numerical scoring system is used in Step 4 of Force Field Analysis to rate the strength of each force?"
    )
    options = [
        "A numerical scale from 1 (weak) to 5 (strong) allocated to each individual driving and restraining force.",
        "A percentage scale from -100% to +1000% calculated by artificial intelligence.",
        "A pass/fail binary grade assigned by the Department of Employment and Labour.",
        "A lottery number drawn randomly from a spinning prize wheel.",
    ]
    correct_idx = 0
    expl = "In Step 4, team members rate each force using a standard numerical scale from 1 to 5, where 1 indicates a weak influence and 5 indicates an extremely powerful influence."
    points = [
        "Allocates scores on a scale from 1 (weak) to 5 (strong).",
        "Quantifies the relative impact and power of each opposing force.",
    ]
    return make_creative_question(
        "39_force_field_step_4_scoring_forces_scale_1_to_5",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_1_to_5_scoring_with_lotteries_or_percentage_extremes",
        diagram_spec=diag,
    )


def q40_ffa_step_5_net_scores(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        "A team calculates a Total Driving Force score of 17 and a Total Restraining Force score of 11. "
        "What does comparing net force scores reveal in Step 5 of Force Field Analysis?"
    )
    options = [
        "Driving forces outweigh restraining forces, indicating strong momentum and viability to proceed with the proposed change.",
        "The project is impossible and must be immediately abandoned.",
        "Restraining forces are dominant and the business must maintain the status quo.",
        "The calculation is an accounting error and all scores must be deleted.",
    ]
    correct_idx = 0
    expl = "Comparing total scores reveals the balance of power. When driving forces exceed restraining forces (e.g. 17 vs 11), the momentum supports change, indicating project viability."
    points = [
        "Compares total driving score against total restraining score.",
        "Higher driving scores indicate viability and positive momentum for change.",
    ]
    return make_creative_question(
        "40_force_field_step_5_calculating_and_comparing_net_scores",
        seed, prompt, options, correct_idx, expl, points,
        "misinterprets_positive_driving_score_as_project_failure",
        diagram_spec=diag,
    )


def q41_ffa_step_6_evaluating_viability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        "In Step 6 of Force Field Analysis, how does management make the final evaluation regarding project viability?"
    )
    options = [
        "Evaluate the balance of positives and negatives to decide whether to proceed, pause, modify, or abandon the proposed project.",
        "Ignore the scores completely and follow emotional executive intuition.",
        "Instruct company attorneys to file a lawsuit against all restraining forces.",
        "Declare the entire workforce redundant without notice.",
    ]
    correct_idx = 0
    expl = "Step 6 weighs the total evidence: if driving forces comfortably outweigh resistance and critical barriers can be managed, the project is declared viable and approved for implementation."
    points = [
        "Evaluates the overall balance of driving versus restraining forces.",
        "Decides whether the project is commercially and operationally viable.",
    ]
    return make_creative_question(
        "41_force_field_step_6_evaluating_project_viability",
        seed, prompt, options, correct_idx, expl, points,
        "suggests_ignoring_data_or_filing_lawsuits_against_restraining_forces",
        diagram_spec=diag,
    )


def q42_ffa_step_7_strengthening_driving(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_force_field_analysis_balance_svg(seed, highlight="driving")
    
    prompt = (
        f"{sc['company']} wants to ensure successful change adoption. "
        "How can management strategically strengthen 'driving forces' in Step 7 of Force Field Analysis?"
    )
    options = [
        "Highlight financial gains, showcase customer enthusiasm, offer performance incentives, and communicate clear strategic leadership vision.",
        "Threaten employees with physical eviction from company property.",
        "Borrow money from predatory micro-lenders at 60% monthly interest.",
        "Refuse to answer worker inquiries regarding future operational schedules.",
    ]
    correct_idx = 0
    expl = "Management boosts driving forces by increasing communication, demonstrating customer demand, offering incentives, and highlighting competitive and financial rewards of successful change."
    points = [
        "Amplifies positive incentives, training, and strategic leadership vision.",
        "Demonstrates tangible competitive and financial benefits to build change momentum.",
    ]
    return make_creative_question(
        "42_force_field_step_7_strengthening_driving_forces",
        seed, prompt, options, correct_idx, expl, points,
        "advocates_threats_or_predatory_borrowing_to_drive_change",
        diagram_spec=diag,
    )


def q43_ffa_step_8_mitigating_restraining(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_force_field_analysis_balance_svg(seed, highlight="restraining")
    
    prompt = (
        f"Employees at {sc['company']} fear that new automation software will lead to retrenchments. "
        "How should management analyze and reduce 'restraining forces' in Step 8 of Force Field Analysis?"
    )
    options = [
        "Provide reassuring communication, guarantee job redeployment, deliver hands-on training, and involve staff in phased rollout planning.",
        "Dismiss the nervous employees immediately without notice or severance pay.",
        "Lock factory doors to prevent employees from discussing their anxieties.",
        "Conceal software implementation until the day it goes live.",
    ]
    correct_idx = 0
    expl = "The most effective way to manage change is reducing restraining forces: address employee fears through honest communication, provide retraining, ensure job security, and invite participation."
    points = [
        "Analyzes root causes of employee resistance (fear of unknown, lack of skills).",
        "Reduces resistance through training, transparent communication, and participation.",
    ]
    return make_creative_question(
        "43_force_field_step_8_mitigating_restraining_forces",
        seed, prompt, options, correct_idx, expl, points,
        "advocates_coercion_dismissals_or_deception_to_crush_resistance",
        diagram_spec=diag,
    )


def q44_ffa_step_9_action_plan(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        f"What is the final culmination of a completed Force Field Analysis at {sc['company']} (Step 9)?"
    )
    options = [
        "Identifying action priorities, assigning responsibilities, establishing timelines, and executing a structured action plan for change.",
        "Filing a petition for company dissolution with the Master of the High Court.",
        "Distributing free lottery tickets to all municipal residents.",
        "Closing the factory permanently to avoid future operational changes.",
    ]
    correct_idx = 0
    expl = "The culmination of Force Field Analysis is turning insights into reality: creating a detailed strategic action plan with milestones, assigned owners, and resources to implement change smoothly."
    points = [
        "Identifies priorities and assigns implementation responsibilities.",
        "Develops and executes a structured, timed action plan to manage change.",
    ]
    return make_creative_question(
        "44_force_field_step_9_developing_strategic_action_plan",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_action_plans_with_company_dissolution_or_factory_closures",
        diagram_spec=diag,
    )


def q45_working_with_others_perspectives(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        "In standard South African practice, why is 'considering different perspectives' a prime advantage of working collaboratively with others to solve problems?"
    )
    options = [
        "It is difficult to be creative and innovative alone; multiple viewpoints reveal blind spots and generate richer, well-rounded solutions.",
        "It guarantees that every team member will hold identical religious and political opinions.",
        "It allows employees to blame colleagues when individual tasks are incomplete.",
        "It eliminates all need for the company to produce financial balance sheets.",
    ]
    correct_idx = 0
    expl = "Working with colleagues surfaces diverse angles, life experiences, and professional viewpoints that a single individual cannot generate alone, preventing narrow blind spots."
    points = [
        "Gathers diverse perspectives that cannot be discovered alone.",
        "Prevents blind spots and enriches solution quality through varied viewpoints.",
    ]
    return make_creative_question(
        "45_advantages_of_working_with_others_different_perspectives",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_collaboration_exists_to_shift_blame_or_enforce_uniformity",
        diagram_spec=diag,
    )


def q46_working_with_others_broader_knowledge(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        f"A multi-disciplinary team at {sc['company']} combines financial, marketing, and chemical engineering skills to solve a packaging flaw. "
        "What advantage of collaborative problem-solving does this demonstrate?"
    )
    options = [
        "Access to a broader base of specialized skills, knowledge, and practical experiences that exceed the capacity of any single specialist.",
        "It guarantees that all team members will be promoted to company directors.",
        "It allows the team to operate outside South African labour and safety legislation.",
        "It forces competitors to transfer their proprietary research to the team.",
    ]
    correct_idx = 0
    expl = "Cross-functional teams harness broad multi-disciplinary knowledge, combining technical, financial, and operational skills to craft comprehensive solutions."
    points = [
        "Access to a broader reservoir of skills, technical knowledge, and operational experience.",
        "Enables sound cross-functional decision-making by pooling specialized capabilities.",
    ]
    return make_creative_question(
        "46_advantages_of_working_with_others_broader_knowledge_base",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_teams_are_exempt_from_labour_and_safety_laws",
        diagram_spec=diag,
    )


def q47_working_with_others_triggering_ideas(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        "During an open discussion, one employee's remark about customer returns triggers an innovative packaging redesign in another colleague's mind. "
        "Which collaborative problem-solving dynamic does this illustrate?"
    )
    options = [
        "Hearing other people express ideas triggers new thoughts and inspires creative associations that would not occur in isolation.",
        "An act of intellectual property theft that must be reported to the High Court.",
        "A breach of employee confidentiality under the Protection of Personal Information Act.",
        "An unauthorized alteration of the company's Memorandum of Incorporation.",
    ]
    correct_idx = 0
    expl = "In collaborative settings, hearing peers share thoughts stimulates mental associations, triggering new ideas in others and creating an expansive ripple effect of creative insights."
    points = [
        "Bouncing ideas off others triggers new thought patterns and creative associations.",
        "Stimulates collective creative momentum and sparks breakthrough innovations.",
    ]
    return make_creative_question(
        "47_advantages_of_working_with_others_triggering_new_ideas",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_collaborative_ideation_with_ip_theft_or_popia_breaches",
        diagram_spec=diag,
    )


def q48_working_with_others_peer_learning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        "How does working in collaborative problem-solving teams facilitate continuous professional peer learning in the workplace?"
    )
    options = [
        "Colleagues explain concepts to one another, mentor peers, and transfer practical skills across departments while solving real challenges.",
        "It requires junior employees to do all homework assignments for executive directors.",
        "It eliminates the need for the company to provide accredited skills learnerships.",
        "It forces all employees to register for identical university degree courses.",
    ]
    correct_idx = 0
    expl = "Collaborative problem-solving turns daily challenges into learning opportunities where peers teach and mentor one another, transferring practical knowledge across the organization."
    points = [
        "Facilitates mutual peer learning, coaching, and cross-skilling.",
        "Strengthens overall workforce capabilities through practical knowledge exchange.",
    ]
    return make_creative_question(
        "48_advantages_of_working_with_others_mutual_peer_learning",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_collaboration_forces_employees_into_identical_university_degrees",
        diagram_spec=diag,
    )


def q49_working_with_others_workload_synergy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        "In Business Studies, what does the principle of 'synergy' mean in collaborative problem-solving?"
    )
    options = [
        "The combined output and effectiveness of a collaborative team is greater than the sum of their individual separate efforts (1 + 1 = 3).",
        "The mathematical subtraction of employee wages during slow production weeks.",
        "The electrical current generated by solar photovoltaic inverter batteries.",
        "An agreement to outsource 100% of factory production to an overseas supplier.",
    ]
    correct_idx = 0
    expl = "Synergy occurs when collaborative teamwork produces a collective result far superior to what each member could achieve alone, while distributing workload and reducing individual stress."
    points = [
        "Combined team effort produces results greater than the sum of individual efforts.",
        "Decreases individual workload stress while maximizing collective problem-solving output.",
    ]
    return make_creative_question(
        "49_advantages_of_working_with_others_workload_and_synergy",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_synergy_with_wage_deductions_or_photovoltaic_electricity",
        diagram_spec=diag,
    )


def q50_master_creative_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        f"At {sc['company']} in {sc['city']}, management faces {sc['challenge']}. "
        "To achieve a successful, sustainable turnaround, how should management combine creative thinking and structured problem-solving?"
    )
    options = [
        "Apply Force Field Analysis to score driving vs restraining forces, convene a Delphi expert panel for technical consensus, and foster collaborative staff ideation.",
        "Dismiss the entire marketing department, ban all employee suggestions, and revert strictly to 1980s routine manual production.",
        "Borrow money from unaccredited loan sharks, conceal customer complaints, and sue complaining customers in the High Court.",
        "Liquidate all business assets into cryptocurrency and shut down the factory permanently.",
    ]
    correct_idx = 0
    expl = "A master business turnaround integrates structured techniques (Force Field Analysis to balance change forces, Delphi for objective technical consensus) with an open, collaborative ideation culture."
    points = [
        "Deploys structured Force Field Analysis to evaluate and score change forces.",
        "Harnesses Delphi expert consensus and fosters open collaborative staff innovation.",
    ]
    return make_creative_question(
        "50_master_creative_problem_solving_case_synthesis",
        seed, prompt, options, correct_idx, expl, points,
        "advocates_cryptocurrency_liquidation_or_authoritarian_bans_on_ideation",
        diagram_spec=diag,
    )


# ---------------------------------------------------------------------------
# Registry Export for Archetypes 26-50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_delphi_technique_step_3_individual_expert_responses": q26_delphi_step_3_individual_responses,
    "27_delphi_technique_step_4_compiling_first_feedback_report": q27_delphi_step_4_feedback_report,
    "28_delphi_technique_step_5_distributing_second_questionnaire": q28_delphi_step_5_second_questionnaire,
    "29_delphi_technique_step_6_further_input_and_iteration": q29_delphi_step_6_further_input,
    "30_delphi_technique_step_7_final_summary_report": q30_delphi_step_7_final_report,
    "31_delphi_technique_reaching_expert_consensus": q31_delphi_reaching_consensus,
    "32_delphi_technique_complex_product_quality_scenarios": q32_delphi_product_scenarios,
    "33_force_field_analysis_definition_and_change_management": q33_force_field_definition,
    "34_force_field_driving_forces_supporting_change": q34_driving_forces,
    "35_force_field_restraining_forces_resisting_change": q35_restraining_forces,
    "36_force_field_step_1_describing_current_vs_desired_situation": q36_ffa_step_1_current_desired,
    "37_force_field_step_2_assessing_consequences_of_inaction": q37_ffa_step_2_inaction,
    "38_force_field_step_3_listing_driving_and_restraining_forces": q38_ffa_step_3_listing_forces,
    "39_force_field_step_4_scoring_forces_scale_1_to_5": q39_ffa_step_4_scoring,
    "40_force_field_step_5_calculating_and_comparing_net_scores": q40_ffa_step_5_net_scores,
    "41_force_field_step_6_evaluating_project_viability": q41_ffa_step_6_evaluating_viability,
    "42_force_field_step_7_strengthening_driving_forces": q42_ffa_step_7_strengthening_driving,
    "43_force_field_step_8_mitigating_restraining_forces": q43_ffa_step_8_mitigating_restraining,
    "44_force_field_step_9_developing_strategic_action_plan": q44_ffa_step_9_action_plan,
    "45_advantages_of_working_with_others_different_perspectives": q45_working_with_others_perspectives,
    "46_advantages_of_working_with_others_broader_knowledge_base": q46_working_with_others_broader_knowledge,
    "47_advantages_of_working_with_others_triggering_new_ideas": q47_working_with_others_triggering_ideas,
    "48_advantages_of_working_with_others_mutual_peer_learning": q48_working_with_others_peer_learning,
    "49_advantages_of_working_with_others_workload_and_synergy": q49_working_with_others_workload_synergy,
    "50_master_creative_problem_solving_case_synthesis": q50_master_creative_synthesis,
}

SUBSKILLS_26_50 = list(BUILDERS_26_50.keys())

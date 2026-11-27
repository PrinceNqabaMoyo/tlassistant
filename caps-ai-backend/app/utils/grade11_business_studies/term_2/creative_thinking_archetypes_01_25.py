"""Grade 11 Business Studies - Term 2 - Topic 8: Creative thinking & problem solving.
Archetypes 01 to 25: Creative vs Routine Thinking, Conventional vs Non-Conventional Solutions,
Stimulating Workplace Creativity, Advantages of Creative Thinking, Problem Solving Overview,
and Delphi Technique Core Concepts & Initial Stages.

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
# Archetype Builders 01 to 25
# ---------------------------------------------------------------------------

def q01_creative_thinking_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed, highlight="creative")
    
    prompt = (
        f"At {sc['company']} in {sc['city']}, management encourages staff to think outside conventional boundaries. "
        "Which statement best defines 'creative thinking' in CAPS Business Studies?"
    )
    options = [
        "The ability to think of original, diverse, or novel ideas and apply imaginative approaches to solve business challenges.",
        "The routine repetition of historical management decisions without reviewing changing circumstances.",
        "The automatic termination of employees who question standard operating procedures.",
        "The mandatory submission of audited financial accounts to the South African Reserve Bank.",
    ]
    correct_idx = 0
    expl = "Creative thinking is the ability to generate original, diverse, and resourceful ideas to resolve business problems, exploring unconventional approaches to achieve better outcomes."
    points = [
        "Ability to think of original, diverse, or new ideas.",
        "Applies imagination and resourceful approaches to solve business problems.",
    ]
    return make_creative_question(
        "01_creative_thinking_definition_and_resourcefulness",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_creative_thinking_with_routine_repetition_or_financial_filings",
        diagram_spec=diag,
    )


def q02_routine_vs_creative_brain(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        "In cognitive theory covered by CAPS, how are routine thinking and creative thinking traditionally contrasted in terms of brain hemisphere functions?"
    )
    options = [
        "Routine thinking is associated with logical, methodical LEFT-brain functions, while creative thinking is associated with imaginative, artistic RIGHT-brain functions.",
        "Routine thinking is purely emotional right-brain, while creative thinking is purely mathematical left-brain.",
        "Both thinking styles operate exclusively in the spinal nervous system without involving the brain.",
        "Routine thinking is restricted to children, while creative thinking only occurs after retirement.",
    ]
    correct_idx = 0
    expl = "Routine thinking is linked to left-brain operations focusing on logic, sequence, and methodical order. Creative thinking is linked to right-brain functions using intuition, imagination, and synthesis."
    points = [
        "Routine thinking: Left-brain function focused on logical, methodical thought.",
        "Creative thinking: Right-brain function focused on imagination, art, and new ideas.",
    ]
    return make_creative_question(
        "02_routine_thinking_vs_creative_thinking_left_right_brain",
        seed, prompt, options, correct_idx, expl, points,
        "inverts_left_and_right_brain_cognitive_associations",
        diagram_spec=diag,
    )


def q03_routine_thinking_past_decisions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed, highlight="routine")
    
    prompt = (
        "An enterprise consistently applies past historical decisions to address current operational bottlenecks. "
        "What is the inevitable business outcome of relying strictly on 'routine thinking'?"
    )
    options = [
        "Doing things in the same old way produces the exact same results, failing to generate new ideas or adapt to market changes.",
        "The enterprise automatically invents groundbreaking international patents every month.",
        "Employee job satisfaction and workplace morale increase to 100%.",
        "The enterprise is legally exempt from paying corporate income tax to SARS.",
    ]
    correct_idx = 0
    expl = "Routine thinking relies on repeating past decisions. Because no new ideas or thought patterns are explored, it leads to the same predictable results and leaves the firm unable to adapt to dynamic shifts."
    points = [
        "Produces identical past results because methods never change.",
        "Fails to generate novel ideas, rendering the firm vulnerable to changing markets.",
    ]
    return make_creative_question(
        "03_routine_thinking_logical_methodical_past_decisions",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_routine_thinking_sparks_groundbreaking_inventions",
        diagram_spec=diag,
    )


def q04_creative_thinking_originality(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed, highlight="creative")
    
    prompt = (
        f"Faced with {sc['challenge']}, {sc['company']} tasked staff to develop creative solutions. "
        "What key characteristics distinguish creative thinking from standard administrative problem-solving?"
    )
    options = [
        "Using imagination, insight, lateral thinking, and unconventional methods to solve problems differently from how things were done before.",
        "Calculating mathematical compound interest formulas using standardized accounting tables.",
        "Filing disciplinary grievance charges against trade union shop stewards.",
        "Signing long-term vehicle lease agreements with commercial fleet lessors.",
    ]
    correct_idx = 0
    expl = "Creative thinking uses imagination, lateral thinking, and artistic insight to challenge established norms and produce breakthrough solutions that depart from traditional precedents."
    points = [
        "Harnesses imagination, lateral insight, and unconventional perspectives.",
        "Produces original solutions distinctly different from past practices.",
    ]
    return make_creative_question(
        "04_creative_thinking_imagination_and_originality",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_creative_thinking_with_compound_interest_or_disciplinary_hearings",
        diagram_spec=diag,
    )


def q05_conventional_vs_non_conventional(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        "How does CAPS Business Studies distinguish between 'conventional solutions' and 'non-conventional solutions' in business practice?"
    )
    options = [
        "Conventional solutions are expected, traditional, and followed by everyone, whereas non-conventional solutions are creative, unique, and break away from the norm.",
        "Conventional solutions are illegal under South African law, while non-conventional solutions are mandated by parliament.",
        "Conventional solutions apply only to international exports, while non-conventional solutions apply only to spaza shops.",
        "There is zero distinction; both terms refer to standard routine clerical tasks.",
    ]
    correct_idx = 0
    expl = "Conventional solutions represent standard, predictable responses that follow established norms. Non-conventional solutions are creative, innovative, and challenge traditional assumptions."
    points = [
        "Conventional: Expected, normal, standard solutions followed by most businesses.",
        "Non-conventional: Unique, creative, breakthrough solutions that challenge the norm.",
    ]
    return make_creative_question(
        "05_conventional_vs_non_conventional_solutions_overview",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_conventional_solutions_are_illegal",
        diagram_spec=diag,
    )


def q06_conventional_solutions_examples(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed, highlight="routine")
    
    prompt = (
        "A wine estate in the Western Cape decides to add a restaurant offering food pairings alongside its wine tasting. "
        "In standard South African practice, why is this classified as a 'conventional solution'?"
    )
    options = [
        "It is an expected, predictable, and customary commercial response that appears normal and is followed by many similar businesses.",
        "It violates municipal zoning bylaws and requires a special presidential pardon.",
        "It is an extreme high-risk financial speculation funded by cryptocurrency.",
        "It requires the wine farm to convert into a registered state-owned company (SOC Ltd).",
    ]
    correct_idx = 0
    expl = "Adding a restaurant to a wine farm is a classic conventional solution cited in CAPS: it is standard, widely expected, and follows the established industry norm for agricultural hospitality."
    points = [
        "Represents an expected, standard, and customary response to a business situation.",
        "Follows the established norm that consumers anticipate in that industry.",
    ]
    return make_creative_question(
        "06_conventional_solutions_expected_and_traditional_norms",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_conventional_solutions_with_cryptocurrency_or_zoning_violations",
        diagram_spec=diag,
    )


def q07_non_conventional_solutions_novel(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed, highlight="creative")
    
    prompt = (
        f"{sc['company']} introduces {sc['solution']}. "
        "Why is an innovative, disruptive strategy classified as a 'non-conventional solution'?"
    )
    options = [
        "It does not follow standard industry habits or traditional norms, offering a novel, creative approach that provides a competitive edge.",
        "It is strictly prohibited by the South African Bureau of Standards (SABS).",
        "It requires all company employees to work without employment contracts.",
        "It forces competing businesses to liquidate their assets immediately.",
    ]
    correct_idx = 0
    expl = "Non-conventional solutions do not follow established routines. They apply fresh creative thinking to deliver unique, innovative results that competitors have not anticipated."
    points = [
        "Breaks away from established industry norms and standard practices.",
        "Produces unique, creative, and highly differentiated market outcomes.",
    ]
    return make_creative_question(
        "07_non_conventional_solutions_innovative_and_novel",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_non_conventional_solutions_with_sabs_prohibitions",
        diagram_spec=diag,
    )


def q08_workplace_environment_creativity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        f"Management at {sc['company']} wants to cultivate a culture of innovation among staff. "
        "How can a business create a workplace environment that actively stimulates creative thinking?"
    )
    options = [
        "Emphasize that all ideas are valued, inspire staff to experiment, plan regular brainstorming sessions, and accommodate diverse perspectives.",
        "Punish employees with wage deductions whenever a creative proposal fails to generate immediate profit.",
        "Prohibit employees from discussing new ideas during working hours.",
        "Install surveillance cameras to ensure staff strictly perform only repetitive manual tasks.",
    ]
    correct_idx = 0
    expl = "To stimulate creativity, management must foster psychological safety, celebrate idea generation, hold regular brainstorming workshops, and ensure no employee feels belittled for voicing thoughts."
    points = [
        "Encourages open expression of ideas without fear of ridicule or punishment.",
        "Hosts regular ideation workshops and welcomes diverse, alternative working methods.",
    ]
    return make_creative_question(
        "08_workplace_environment_stimulating_creativity",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_management_should_punish_failed_creative_experiments",
        diagram_spec=diag,
    )


def q09_open_communication_suggestion_boxes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        f"{sc['company']} places suggestion boxes across its facilities and sets up an internal digital ideas channel. "
        "Why is maintaining open communication channels essential for stimulating workplace creative thinking?"
    )
    options = [
        "It provides all employees with an accessible, anonymous platform to contribute ideas, ensuring grassroots insights reach executive decision-makers.",
        "It allows executive directors to monitor personal gossip between factory line workers.",
        "It replaces the statutory requirement to maintain audited financial statements.",
        "It enables the company to cancel all annual performance reviews.",
    ]
    correct_idx = 0
    expl = "Suggestion boxes and open digital forums give front-line workers an easy, low-barrier way to submit suggestions, ensuring practical workplace improvements are captured by management."
    points = [
        "Ensures two-way communication channels remain open across all employee levels.",
        "Captures valuable front-line suggestions that might otherwise be overlooked.",
    ]
    return make_creative_question(
        "09_open_communication_channels_suggestion_boxes",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_suggestion_boxes_with_surveillance_or_tax_exemptions",
        diagram_spec=diag,
    )


def q10_brainstorming_workshops(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        f"During quarterly offsite sessions, {sc['company']} hosts structured brainstorming workshops. "
        "What is the primary objective of hosting regular brainstorming sessions in a commercial business?"
    )
    options = [
        "To rapidly generate a high volume of diverse, unfiltered ideas from collaborative team members before evaluating their feasibility.",
        "To allow shift supervisors to reprimand underperforming machine operators publicly.",
        "To calculate exact PAYE tax deductions for the South African Revenue Service.",
        "To select which employees should be retrenched due to company restructuring.",
    ]
    correct_idx = 0
    expl = "Brainstorming encourages participants to generate as many ideas as possible without immediate criticism. Quantity breeds quality, triggering cross-pollination of thoughts and breakthrough ideas."
    points = [
        "Generates a large volume of diverse ideas in a collaborative environment.",
        "Suspends premature criticism to allow uninhibited creative problem solving.",
    ]
    return make_creative_question(
        "10_brainstorming_workshops_and_idea_generation",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_brainstorming_with_disciplinary_reprimands_or_retrenchments",
        diagram_spec=diag,
    )


def q11_creative_training_mind_mapping(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        f"{sc['company']} invests in staff development workshops covering mind mapping and lateral thinking. "
        "How does formal training in creative thinking techniques benefit business employees?"
    )
    options = [
        "It equips staff with structured tools to visualize relationships, break out of rigid thought patterns, and solve complex problems systematically.",
        "It guarantees that employees will automatically receive 50% salary increases from SARS.",
        "It allows employees to ignore all factory health and safety protocols.",
        "It replaces the need to keep written contracts with commercial clients.",
    ]
    correct_idx = 0
    expl = "Mind mapping and lateral thinking tools help staff visually connect concepts, deconstruct complex problems, and systematically approach challenges from novel angles."
    points = [
        "Equips employees with structured creative tools (mind mapping, lateral thinking).",
        "Empowers staff to analyze problems visually and uncover non-obvious solutions.",
    ]
    return make_creative_question(
        "11_creative_thinking_training_mind_mapping_lateral_thinking",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_training_exempts_employees_from_safety_protocols",
        diagram_spec=diag,
    )


def q12_job_exchanges_creativity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        f"{sc['company']} arranges temporary job exchanges where marketing staff spend two weeks in the factory warehouse. "
        "How do internal and external job exchanges stimulate creativity in the workplace?"
    )
    options = [
        "Exposing staff to different operational functions challenges comfort zones, fosters cross-functional empathy, and sparks fresh perspectives.",
        "Job exchanges permanently cancel employee accrued annual leave days.",
        "Job exchanges legally eliminate the employer's obligation to contribute to the UIF.",
        "They force employees to work without receiving their contracted monthly remuneration.",
    ]
    correct_idx = 0
    expl = "Job rotations expose employees to different viewpoints and workflows. Experiencing other roles breaks routine habits, challenges comfort zones, and cross-pollinates creative ideas across departments."
    points = [
        "Exposes workers to diverse operational realities and challenges comfort zones.",
        "Fosters cross-departmental understanding and inspires fresh creative insights.",
    ]
    return make_creative_question(
        "12_job_exchanges_and_cross_functional_creativity",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_job_exchanges_strip_leave_entitlements_or_uif",
        diagram_spec=diag,
    )


def q13_competitive_advantage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed, highlight="creative")
    
    prompt = (
        f"By continuously introducing original product features in {sc['city']}, {sc['company']} outperformed rival firms. "
        "What major commercial advantage does creative thinking provide in a competitive market?"
    )
    options = [
        "It generates unique products, services, and operational strategies that give the business a sustainable competitive advantage.",
        "It grants the firm a legal monopoly enforceable by police arrest against competitors.",
        "It eliminates all utility water and electricity bills charged by the municipality.",
        "It exempts the enterprise from registering its business with the CIPC.",
    ]
    correct_idx = 0
    expl = "Creative thinking leads to differentiated products, superior customer service, and efficient processes that rivals cannot easily replicate, securing a durable competitive advantage."
    points = [
        "Develops unique, differentiated strategies and product offerings.",
        "Creates a sustainable competitive advantage that outpaces market rivals.",
    ]
    return make_creative_question(
        "13_advantages_of_creative_thinking_competitive_advantage",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_competitive_advantage_with_police_enforced_monopolies",
        diagram_spec=diag,
    )


def q14_productivity_and_savings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed, highlight="creative")
    
    prompt = (
        f"Employees at {sc['company']} devised a redesigned conveyor sorting layout that cut material handling time by 30%. "
        "How does creative thinking directly enhance business productivity and operational efficiency?"
    )
    options = [
        "It discovers smarter, less wasteful ways of working that save time and money, directly boosting enterprise productivity and margins.",
        "It allows the enterprise to cease paying wages to manufacturing technicians.",
        "It prevents machinery from ever experiencing mechanical friction or wear.",
        "It eliminates the need for the enterprise to maintain audited accounting records.",
    ]
    correct_idx = 0
    expl = "Creative solutions streamline workflows, reduce bottlenecks, and cut material wastage, saving substantial time and money while driving up total operational productivity."
    points = [
        "Streamlines workflows and eliminates operational bottlenecks.",
        "Saves time and financial resources, directly increasing productivity and profitability.",
    ]
    return make_creative_question(
        "14_advantages_of_creative_thinking_productivity_and_savings",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_creativity_defies_physics_or_eliminates_accounting_obligations",
        diagram_spec=diag,
    )


def q15_morale_and_motivation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed, highlight="creative")
    
    prompt = (
        f"Staff at {sc['company']} report high job satisfaction because their ideas are actively implemented by management. "
        "How does a creative workplace culture impact employee morale and organizational commitment?"
    )
    options = [
        "Employees feel respected and motivated when contributing to problem-solving, which fosters high morale, confidence, and loyalty.",
        "Employees demand to be appointed as executive board members immediately.",
        "It causes widespread absenteeism as employees spend all day painting abstract art.",
        "It eliminates the necessity of having formal employment contracts.",
    ]
    correct_idx = 0
    expl = "When management values and implements employee ideas, staff develop ownership, pride, and enthusiasm for their work, resulting in elevated morale and reduced employee turnover."
    points = [
        "Boosts workforce morale, self-confidence, and emotional ownership.",
        "Enhances job satisfaction and loyalty as workers feel their inputs are valued.",
    ]
    return make_creative_question(
        "15_advantages_of_creative_thinking_employee_morale_and_motivation",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_creativity_causes_widespread_absenteeism_and_contract_abandonment",
        diagram_spec=diag,
    )


def q16_keeping_abreast_tech(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed, highlight="creative")
    
    prompt = (
        f"Operating in the dynamic {sc['industry']} sector, {sc['company']} continually experiments with digital automation and AI. "
        "How does creative thinking assist managers and employees in staying abreast of rapidly changing technology?"
    )
    options = [
        "It encourages proactive curiosity, experimentation, and early adoption of technological innovations before competitors do.",
        "It legally prohibits foreign technology firms from exporting software to South Africa.",
        "It makes the enterprise immune to global load shedding and electrical grid failures.",
        "It guarantees that older technology will never suffer mechanical breakdown.",
    ]
    correct_idx = 0
    expl = "Creative thinkers embrace change rather than fearing it. They explore emerging digital tools, find innovative applications for new tech, and keep the enterprise ahead of industry curves."
    points = [
        "Fosters an open mindset toward technological change and digital tools.",
        "Enables early adoption and creative application of emerging technologies.",
    ]
    return make_creative_question(
        "16_advantages_of_creative_thinking_keeping_abreast_of_tech",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_creative_thinking_bans_foreign_software_exports",
        diagram_spec=diag,
    )


def q17_problem_solving_meaning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        "In Business Studies, what is the precise definition and objective of 'problem-solving'?"
    )
    options = [
        "The systematic process of studying a situation, gathering facts, diagnosing causes, and executing creative solutions to bring about positive change.",
        "The arbitrary dismissal of all employees who arrive five minutes late for work.",
        "The mechanical repair of broken delivery truck fan belts by traffic officers.",
        "An informal conversation between competitors to fix identical retail prices.",
    ]
    correct_idx = 0
    expl = "Problem-solving is the purposeful, analytical process of studying a situation, defining issues, identifying root causes, generating alternatives, and implementing corrective changes."
    points = [
        "Systematic process of studying a situation to bring about positive change.",
        "Involves collecting facts, analyzing causes, and executing creative remedies.",
    ]
    return make_creative_question(
        "17_problem_solving_meaning_and_study_of_change",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_problem_solving_with_arbitrary_dismissals_or_price_fixing",
        diagram_spec=diag,
    )


def q18_problem_finding_shaping(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        f"Before rushing to solutions at {sc['company']}, {sc['leader']} gathers facts to distinguish underlying causes from visible symptoms. "
        "What do the stages of 'problem finding' and 'problem shaping' involve in problem-solving?"
    )
    options = [
        "Identifying that an issue exists, defining its exact boundaries, collecting objective facts, and clarifying the root cause.",
        "Falsifying accounting records to conceal factory inventory shrinkages.",
        "Reporting all staff disagreements directly to the South African Police Service.",
        "Selling the company's delivery fleet to clear outstanding municipal traffic fines.",
    ]
    correct_idx = 0
    expl = "Problem finding and shaping are the diagnostic front-end of problem-solving: recognizing an anomaly, collecting relevant data, scoping the problem boundaries, and framing the core issue accurately."
    points = [
        "Problem finding: Detecting and discovering that a problem exists.",
        "Problem shaping: Gathering facts and structuring the problem to uncover root causes.",
    ]
    return make_creative_question(
        "18_problem_finding_and_problem_shaping_stages",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_problem_shaping_with_accounting_falsification_or_police_reports",
        diagram_spec=diag,
    )


def q19_evaluating_alternatives(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_force_field_analysis_balance_svg(seed)
    
    prompt = (
        f"After generating five different potential solutions to {sc['challenge']}, management at {sc['company']} evaluates each option. "
        "Which criteria should a business use to evaluate alternative solutions against business reality?"
    )
    options = [
        "Assessing financial cost, operational feasibility, risk levels, human resource capability, and alignment with strategic objectives.",
        "Choosing whichever option allows executive directors to leave work earliest on Fridays.",
        "Selecting the option that generates the most social media likes regardless of cost.",
        "Adopting the solution used by an overseas airline without considering local conditions.",
    ]
    correct_idx = 0
    expl = "Evaluating solutions requires assessing practicality: Does the firm have the capital, skills, and technology? What are the risks and expected returns? Does it fit the business reality and strategy?"
    points = [
        "Evaluates financial viability, operational feasibility, and risk profiles.",
        "Ensures solutions are practical, resource-backed, and aligned with company goals.",
    ]
    return make_creative_question(
        "19_generating_and_evaluating_alternative_solutions",
        seed, prompt, options, correct_idx, expl, points,
        "advocates_superficial_or_frivolous_solution_selection_criteria",
        diagram_spec=diag,
    )


def q20_individual_vs_collaborative(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_routine_vs_creative_thinking_brain_matrix_svg(seed)
    
    prompt = (
        "Why is collaborative group problem-solving generally superior to isolated individual decision-making for complex business challenges?"
    )
    options = [
        "Groups pool diverse perspectives, broad knowledge, and cross-functional skills, sparking synergy and ensuring greater commitment during implementation.",
        "Individual decisions are always legally void under the South African Companies Act.",
        "Group decision-making guarantees that zero disagreements or debates will ever occur.",
        "Group members are personally exempt from paying taxes on company profits.",
    ]
    correct_idx = 0
    expl = "Complex problems demand diverse expertise. Group collaboration brings multiple viewpoints, enables peer cross-fertilization of ideas, and secures employee buy-in when executing solutions."
    points = [
        "Pools diverse skills, knowledge bases, and multi-disciplinary perspectives.",
        "Enhances solution quality through synergy and secures broad employee commitment.",
    ]
    return make_creative_question(
        "20_individual_vs_collaborative_group_problem_solving",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_individual_decisions_are_illegal_under_companies_act",
        diagram_spec=diag,
    )


def q21_delphi_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_delphi_technique_consensus_funnel_svg(seed, highlight="ROUND 1")
    
    prompt = (
        f"{sc['company']} needs to solve a complex product quality issue. "
        "Which statement defines the 'Delphi Technique' as a specialized problem-solving method in CAPS?"
    )
    options = [
        "A structured technique where a panel of experts who never meet face-to-face answer iterative questionnaires to reach consensus on complex problems.",
        "A legal tribunal where trade union representatives cross-examine factory managers under oath.",
        "A physical obstacle course designed to test the athletic stamina of warehouse staff.",
        "An accounting formula used to calculate Value Added Tax refunds from SARS.",
    ]
    correct_idx = 0
    expl = "The Delphi Technique uses an independent panel of experts who never meet face-to-face. They answer sequential questionnaires anonymously, allowing objective consensus to emerge without peer pressure."
    points = [
        "Problem-solving technique utilizing a panel of knowledgeable experts.",
        "Panel members never meet face-to-face, answering sequential questionnaires remotely.",
    ]
    return make_creative_question(
        "21_delphi_technique_definition_and_panel_of_experts",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_delphi_technique_with_legal_tribunals_or_obstacle_courses",
        diagram_spec=diag,
    )


def q22_delphi_no_face_to_face(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_delphi_technique_consensus_funnel_svg(seed, highlight="ROUND 1")
    
    prompt = (
        "Why is it a foundational rule of the Delphi Technique that panel experts do NOT meet face-to-face in a boardroom?"
    )
    options = [
        "To eliminate personality clashes, prevent dominant individuals from intimidating others, and avoid lengthy, drawn-out meetings.",
        "Because South African municipal bylaws strictly ban business meetings of more than two people.",
        "To ensure that experts do not discover the company's physical street address.",
        "Because experts are legally prohibited from traveling on commercial airlines.",
    ]
    correct_idx = 0
    expl = "Boardroom meetings are often hijacked by loud or senior personalities, triggering conformity and groupthink. By remaining anonymous and geographically separated, experts give honest, uninhibited advice."
    points = [
        "Eliminates peer pressure and intimidation by dominant or senior personalities.",
        "Prevents groupthink and avoids wasting time in unproductive, contentious meetings.",
    ]
    return make_creative_question(
        "22_delphi_technique_absence_of_face_to_face_meetings",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_face_to_face_meetings_are_banned_by_municipal_bylaws",
        diagram_spec=diag,
    )


def q23_delphi_avoiding_groupthink(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_delphi_technique_consensus_funnel_svg(seed, highlight="ROUND 1")
    
    prompt = (
        "When traditional committees meet, participants often censor their own opinions to agree with high-ranking executives. "
        "What psychological bias does the anonymous nature of the Delphi Technique effectively overcome?"
    )
    options = [
        "Groupthink and social conformity, allowing objective expert insights to be judged purely on scientific merit rather than hierarchical status.",
        "Inflation bias, where raw material prices rise automatically during meetings.",
        "Deliberate go-slow actions organized by factory workers under the LRA.",
        "The risk of industrial machinery breaking down due to lack of lubrication.",
    ]
    correct_idx = 0
    expl = "Groupthink occurs when the desire for harmony causes a committee to rubber-stamp poor decisions. Delphi's anonymity ensures proposals are evaluated solely on factual merit and logic."
    points = [
        "Overcomes groupthink and blind deference to organizational authority.",
        "Ensures expert ideas are evaluated purely on technical merit and factual validity.",
    ]
    return make_creative_question(
        "23_delphi_technique_avoiding_groupthink_and_domination",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_groupthink_with_inflation_or_machine_breakdowns",
        diagram_spec=diag,
    )


def q24_delphi_step_1_invitation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_delphi_technique_consensus_funnel_svg(seed, highlight="ROUND 1")
    
    prompt = (
        f"{sc['company']} initiates a formal Delphi study to resolve complex technical challenges in {sc['city']}. "
        "What is the first procedural step in applying the Delphi Technique?"
    )
    options = [
        "Identify and invite a panel of knowledgeable experts in the specific problem field, who will be contacted individually.",
        "Immediately implement a controversial factory policy without consulting anyone.",
        "File an urgent interdict in the Labour Appeal Court to halt all staff leave.",
        "Hold a press conference announcing that the company has solved all its problems.",
    ]
    correct_idx = 0
    expl = "Step 1 of Delphi requires the business to identify, select, and invite recognized external and internal experts who possess specialized knowledge relevant to the challenge."
    points = [
        "Identify and invite a panel of credible experts with domain expertise.",
        "Experts are contacted individually without requiring face-to-face gathering.",
    ]
    return make_creative_question(
        "24_delphi_technique_step_1_inviting_expert_panel",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_delphi_step_1_with_premature_policy_implementation_or_press_conferences",
        diagram_spec=diag,
    )


def q25_delphi_step_2_questionnaire(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_CREATIVE_SCENARIOS)
    diag = build_delphi_technique_consensus_funnel_svg(seed, highlight="ROUND 1")
    
    prompt = (
        f"Following panel confirmation at {sc['company']}, the facilitator drafts the initial communication. "
        "What is the second procedural step in the Delphi Technique?"
    )
    options = [
        "Design a comprehensive questionnaire covering the core issues and distribute it individually to all panel members.",
        "Order all experts to attend an in-person public debate broadcast on national radio.",
        "Instruct the experts to submit tax clearance certificates to SARS.",
        "Publish the experts' private home telephone numbers on social media.",
    ]
    correct_idx = 0
    expl = "Step 2 involves designing a well-structured questionnaire detailing the challenge (e.g. product quality complaints) and distributing it individually and confidentially to each expert panelist."
    points = [
        "Design a structured questionnaire focused on the business challenge.",
        "Distribute the questionnaire individually to expert panel members for completion.",
    ]
    return make_creative_question(
        "25_delphi_technique_step_2_distributing_first_questionnaire",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_questionnaire_distribution_with_public_debates_or_tax_filings",
        diagram_spec=diag,
    )


# ---------------------------------------------------------------------------
# Registry Export for Archetypes 01-25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_creative_thinking_definition_and_resourcefulness": q01_creative_thinking_definition,
    "02_routine_thinking_vs_creative_thinking_left_right_brain": q02_routine_vs_creative_brain,
    "03_routine_thinking_logical_methodical_past_decisions": q03_routine_thinking_past_decisions,
    "04_creative_thinking_imagination_and_originality": q04_creative_thinking_originality,
    "05_conventional_vs_non_conventional_solutions_overview": q05_conventional_vs_non_conventional,
    "06_conventional_solutions_expected_and_traditional_norms": q06_conventional_solutions_examples,
    "07_non_conventional_solutions_innovative_and_novel": q07_non_conventional_solutions_novel,
    "08_workplace_environment_stimulating_creativity": q08_workplace_environment_creativity,
    "09_open_communication_channels_suggestion_boxes": q09_open_communication_suggestion_boxes,
    "10_brainstorming_workshops_and_idea_generation": q10_brainstorming_workshops,
    "11_creative_thinking_training_mind_mapping_lateral_thinking": q11_creative_training_mind_mapping,
    "12_job_exchanges_and_cross_functional_creativity": q12_job_exchanges_creativity,
    "13_advantages_of_creative_thinking_competitive_advantage": q13_competitive_advantage,
    "14_advantages_of_creative_thinking_productivity_and_savings": q14_productivity_and_savings,
    "15_advantages_of_creative_thinking_employee_morale_and_motivation": q15_morale_and_motivation,
    "16_advantages_of_creative_thinking_keeping_abreast_of_tech": q16_keeping_abreast_tech,
    "17_problem_solving_meaning_and_study_of_change": q17_problem_solving_meaning,
    "18_problem_finding_and_problem_shaping_stages": q18_problem_finding_shaping,
    "19_generating_and_evaluating_alternative_solutions": q19_evaluating_alternatives,
    "20_individual_vs_collaborative_group_problem_solving": q20_individual_vs_collaborative,
    "21_delphi_technique_definition_and_panel_of_experts": q21_delphi_definition,
    "22_delphi_technique_absence_of_face_to_face_meetings": q22_delphi_no_face_to_face,
    "23_delphi_technique_avoiding_groupthink_and_domination": q23_delphi_avoiding_groupthink,
    "24_delphi_technique_step_1_inviting_expert_panel": q24_delphi_step_1_invitation,
    "25_delphi_technique_step_2_distributing_first_questionnaire": q25_delphi_step_2_questionnaire,
}

SUBSKILLS_01_25 = list(BUILDERS_01_25.keys())

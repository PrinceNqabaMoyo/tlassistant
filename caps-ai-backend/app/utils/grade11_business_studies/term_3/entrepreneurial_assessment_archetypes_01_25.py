"""Grade 11 Business Studies - Term 3 - Topic 19: Assessment of enterpreneural qualities in business.
Archetypes 01 to 25: Qualities of an Entrepreneur and Core Business Success Factors.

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

from app.utils.grade11_business_studies.term_3.entrepreneurial_assessment_common import (
    ENTREPRENEUR_SCENARIOS,
    build_business_sustainability_pillars_svg,
    build_entrepreneurial_assessment_spider_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 01–25
# ---------------------------------------------------------------------------

def build_01_meaning_of_entrepreneur_and_entrepreneurship(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_entrepreneurial_assessment_spider_svg(seed, scenario["radar_scores"])

    correct = "An individual who converts a viable business idea into a commercial venture by organizing resources and accepting financial risks to make a profit"
    distractors = [
        "A tenured civil servant who administers government tender regulations for provincial departments",
        "A commercial retail customer who files warranty return claims for defective electronic goods",
        "An appointed bankruptcy liquidator who auctions off insolvent company assets to settle debts",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="01_meaning_of_entrepreneur_and_entrepreneurship",
        title="Meaning of Entrepreneur and Entrepreneurship",
        question_text=(
            f"Refer to the capability benchmarking diagram. In evaluating the establishment of {scenario['name']} "
            f"by {scenario['founder']}, which definition accurately describes an entrepreneur in the South African business environment?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "An entrepreneur is someone who identifies a market opportunity and transforms a business idea into a commercial venture. "
            "Entrepreneurs mobilize resources (capital, labor, materials), take calculated financial risks, and create self-employment and wealth."
        ),
        hints=[
            "Focus on converting an idea into a commercial business venture.",
            "Entrepreneurs mobilize resources and take calculated risks.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define entrepreneur as innovator and risk-taker", "marks": 2},
            {"step": "Highlight conversion of idea into profitable business venture", "marks": 2},
        ],
        misconception_tags=["confusing_entrepreneur_with_administrator", "ignoring_calculated_risk_element"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_02_desire_for_responsibility_and_accountability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_entrepreneurial_assessment_spider_svg(seed, scenario["radar_scores"])

    correct = "Entrepreneurs prefer being creators of their own future, taking full personal accountability for business decisions and outcomes"
    distractors = [
        "Entrepreneurs prefer being micromanaged by external corporate supervisors to avoid making independent choices",
        "Entrepreneurs delegate all legal and ethical liabilities to entry-level factory apprentices",
        "Entrepreneurs refuse to accept any personal ownership when strategic business mistakes occur",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="02_desire_for_responsibility_and_accountability",
        title="Desire for Responsibility and Accountability",
        question_text=(
            f"Refer to the radar audit diagram. When {scenario['founder']} launched {scenario['name']} in {scenario['location']}, "
            f"they exhibited a strong 'desire for responsibility'. How does this entrepreneurial quality manifest in business leadership?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Entrepreneurs have a strong internal locus of control and a desire for responsibility. They prefer creating their own future, "
            "find it difficult to be micromanaged by others, and willingly shoulder full accountability for their strategic successes and failures."
        ),
        hints=[
            "Desire for responsibility means taking ownership of your own destiny.",
            "Entrepreneurs do not blame others for business outcomes.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify desire for responsibility and independence", "marks": 2},
            {"step": "Explain accountability for operational decisions and outcomes", "marks": 2},
        ],
        misconception_tags=["confusing_responsibility_with_authoritarianism", "assuming_entrepreneurs_avoid_accountability"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_03_taking_calculated_risks_versus_gambling(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_entrepreneurial_assessment_spider_svg(seed, scenario["radar_scores"])

    correct = "Weighing potential losses against projected gains, conducting market research, and preparing contingency plans rather than relying on blind chance"
    distractors = [
        "Investing the company's entire working capital on casino roulette tables to pay month-end salaries",
        "Refusing to make any business investments unless the government guarantees 100% risk-free returns",
        "Ignoring all financial statements, competitor data, and customer feedback when launching new ventures",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="03_taking_calculated_risks_versus_gambling",
        title="Taking Calculated Risks versus Gambling",
        question_text=(
            f"Refer to the capability benchmarking diagram. In developing {scenario['product']}, {scenario['founder']} "
            f"demonstrated 'calculated risk-taking'. How does taking a calculated business risk differ fundamentally from reckless gambling?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "A calculated risk is carefully considered: the entrepreneur analyzes market data, weighs what might be lost against potential gains, "
            "risks capital prudently, and develops backup plans. In contrast, gambling depends on blind luck without control over the outcome."
        ),
        hints=[
            "Calculated risks involve research, weighing pros/cons, and mitigation plans.",
            "Entrepreneurs evaluate the probability of success before committing capital.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Distinguish calculated risk from reckless gambling", "marks": 2},
            {"step": "Explain market analysis and contingency planning", "marks": 2},
        ],
        misconception_tags=["equating_entrepreneurship_with_blind_gambling", "assuming_entrepreneurs_are_reckless"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_04_good_management_and_leadership_qualities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_entrepreneurial_assessment_spider_svg(seed, scenario["radar_scores"])

    correct = "Inspiring employees to embrace the company vision, communicating clearly, resolving conflict, and recruiting people whose strengths complement their weaknesses"
    distractors = [
        "Threatening employees with immediate dismissal whenever operational disagreements arise",
        "Insisting on performing every single minor clerical task personally without ever delegating",
        "Withholding company strategic objectives from staff to ensure complete dependency on the founder",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="04_good_management_and_leadership_qualities",
        title="Good Management and Leadership Qualities",
        question_text=(
            f"Refer to the capability benchmarking diagram. As {scenario['name']} grew its workforce, {scenario['founder']} "
            f"relied on management and leadership skills. Which leadership practice best demonstrates effective entrepreneurial leadership?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Good entrepreneurial leadership involves inspiring and motivating others, communicating a compelling vision, "
            "resolving team conflict constructively, and strategically hiring talented staff whose strengths offset the founder's own skill limitations."
        ),
        hints=[
            "Leaders inspire, communicate vision, and build complementary teams.",
            "Effective leaders recognize their own weaknesses and empower others.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify vision transmission and motivational communication", "marks": 2},
            {"step": "Explain team empowerment and complementary talent recruitment", "marks": 2},
        ],
        misconception_tags=["confusing_leadership_with_autocratic_micromanagement", "ignoring_delegation"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Applying",
    )


def build_05_high_energy_levels_and_stress_resilience(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Physical stamina and mental resilience to endure long working hours, overcome operational setbacks, and cope with executive stress"
    distractors = [
        "Consuming large amounts of caffeinated stimulants while neglecting basic factory hygiene rules",
        "Refusing to rest for several months until experiencing a severe medical breakdown",
        "Delegating all difficult decisions to third-party consultants to avoid emotional discomfort",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="05_high_energy_levels_and_stress_resilience",
        title="High Energy Levels and Stress Resilience",
        question_text=(
            f"Founding and scaling {scenario['name']} required {scenario['founder']} to exhibit high energy levels and emotional resilience. "
            f"Why is stamina and stress resilience an indispensable entrepreneurial quality?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Launching a new business involves intense physical and emotional demands: extended working hours, high-pressure problem solving, "
            "cash flow uncertainty, and demanding clients. High energy and psychological resilience enable the founder to sustain momentum and lead under pressure."
        ),
        hints=[
            "Entrepreneurship involves long hours and high financial pressure.",
            "Stamina and mental resilience prevent burnout and sustain business momentum.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "State importance of physical stamina and endurance in entrepreneurship", "marks": 2},
            {"step": "Explain psychological resilience in managing commercial stress and uncertainty", "marks": 2},
        ],
        misconception_tags=["underestimating_emotional_stress_of_startup", "confusing_stamina_with_reckless_overwork"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_06_dreams_with_a_clear_vision_and_long_term_goals(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=1)

    correct = "Having an ambitious long-term destination, articulating that vision clearly, and translating abstract aspirations into an actionable strategic plan"
    distractors = [
        "Daydreaming about sudden wealth while refusing to compile a formal business or marketing plan",
        "Changing corporate goals every morning based on random social media celebrity endorsements",
        "Restricting business planning strictly to the next 24 hours without any long-term objectives",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="06_dreams_with_a_clear_vision_and_long_term_goals",
        title="Dreams with a Clear Vision and Long-Term Goals",
        question_text=(
            f"Refer to the sustainability pillars diagram. When establishing {scenario['name']}, {scenario['founder']} "
            f"operated with 'dreams and a clear vision'. What does this quality enable an entrepreneur to achieve?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Entrepreneurs are visionaries: they imagine future possibilities, articulate a compelling long-term roadmap to stakeholders, "
            "and systematically translate their dreams into concrete milestones, operational budgets, and measurable business plans."
        ),
        hints=[
            "Vision links big dreams to realistic, actionable plans.",
            "A clear vision inspires employees and guides resource allocation.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define entrepreneurial vision as long-term strategic direction", "marks": 2},
            {"step": "Explain conversion of abstract vision into actionable business milestones", "marks": 2},
        ],
        misconception_tags=["confusing_vision_with_unrealistic_daydreaming", "ignoring_strategic_planning_link"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_07_confidence_in_ability_to_succeed_and_positivity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Self-belief and an assertive, optimistic mindset that focuses on solutions and opportunities rather than obsessing over potential failures"
    distractors = [
        "Arrogant refusal to seek legal or accounting advice when drafting multimillion-rand contracts",
        "Assuming that success is guaranteed by luck without putting in any operational effort",
        "Blaming the South African national economy for all internal operational bookkeeping mistakes",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="07_confidence_in_ability_to_succeed_and_positivity",
        title="Confidence in Ability to Succeed and Positivity",
        question_text=(
            f"Despite initial market doubts regarding {scenario['product']}, {scenario['founder']} demonstrated "
            f"unwavering self-confidence and positivity. How does confidence in one's ability to succeed benefit an entrepreneur?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Confidence and optimism are essential for entrepreneurship. Self-belief provides the courage to pitch to investors, "
            "negotiate with suppliers, and overcome skepticism. Optimistic leaders focus constructive energy on solutions rather than being paralyzed by fear of failure."
        ),
        hints=[
            "Self-confidence breeds assertiveness and solution-focused thinking.",
            "It helps the founder pitch boldly and inspire market confidence.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define self-belief and optimism in entrepreneurial context", "marks": 2},
            {"step": "Explain how confidence enables bold decision-making and investor persuasion", "marks": 2},
        ],
        misconception_tags=["confusing_healthy_confidence_with_reckless_hubris", "viewing_positivity_as_ignoring_reality"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_08_flexibility_and_adaptability_to_market_changes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_entrepreneurial_assessment_spider_svg(seed, scenario["radar_scores"])

    correct = "Willingness to modify business strategies, adopt new technologies, and pivot products in response to shifting consumer trends and competition"
    distractors = [
        "Stubbornly adhering to obsolete manufacturing methods even as customer orders drop to zero",
        "Abandoning the entire business model every week without ever testing any strategy to maturity",
        "Imposing legal fines on consumers who choose to buy newer products from industry rivals",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="08_flexibility_and_adaptability_to_market_changes",
        title="Flexibility and Adaptability to Market Changes",
        question_text=(
            f"Refer to the capability benchmarking diagram. In an evolving commercial landscape, {scenario['founder']} "
            f"maintained operational 'flexibility'. Why is adaptability a vital entrepreneurial attribute for {scenario['name']}?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "The external business environment is dynamic and volatile. Flexible entrepreneurs listen to market feedback, "
            "admit when a strategy is failing, embrace technological innovations, and pivot their product or distribution models to maintain competitive advantage."
        ),
        hints=[
            "Flexibility allows an enterprise to pivot when market conditions change.",
            "It means adapting to new technologies, regulations, and consumer tastes.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define operational flexibility and willingness to pivot", "marks": 2},
            {"step": "Explain adaptation to technological and competitive dynamics", "marks": 2},
        ],
        misconception_tags=["confusing_flexibility_with_lack_of_direction", "assuming_rigid_plans_guarantee_success"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_09_willpower_to_overcome_obstacles_and_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Tenacious determination and mental grit that drives an entrepreneur to persevere through crises, cash flow crunches, and regulatory barriers"
    distractors = [
        "Filing for liquidation at the first sign of an operational delay or supplier price increase",
        "Demanding unconditional financial subsidies from local municipalities whenever sales slow down",
        "Refusing to communicate with banking partners during temporary financial difficulties",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="09_willpower_to_overcome_obstacles_and_challenges",
        title="Willpower to Overcome Obstacles and Challenges",
        question_text=(
            f"During the early days of {scenario['name']}, {scenario['founder']} faced severe obstacles including {scenario['weakness']}. "
            f"How does strong entrepreneurial willpower enable business survival in the face of daunting challenges?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Obstacles (competitor aggression, load shedding, cash flow squeezes) are inevitable in business. "
            "Willpower is the psychological grit and tenacity that compels an entrepreneur to confront problems head-on, find innovative workarounds, and refuse to give up."
        ),
        hints=[
            "Willpower = tenacity, grit, and refusal to surrender when challenges arise.",
            "It turns obstacles into learning opportunities and keeps the business alive.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify willpower as tenacity and perseverance under adversity", "marks": 2},
            {"step": "Explain problem-solving and survival through commercial crises", "marks": 2},
        ],
        misconception_tags=["assuming_entrepreneurs_never_face_failure", "confusing_willpower_with_denial"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_10_recognising_market_gaps_and_business_opportunities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_entrepreneurial_assessment_spider_svg(seed, scenario["radar_scores"])

    correct = "Spotting unmet consumer needs, underserved customer niches, or inefficient processes and developing profitable solutions to fill the gap"
    distractors = [
        "Copying an existing saturated product line without offering any unique value, price advantage, or differentiation",
        "Waiting for government departments to issue instructions detailing which products should be manufactured",
        "Producing items that have zero customer demand simply because the founder has surplus personal hobby materials",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="10_recognising_market_gaps_and_business_opportunities",
        title="Recognising Market Gaps and Business Opportunities",
        question_text=(
            f"Refer to the capability benchmarking diagram. In launching {scenario['product']}, {scenario['founder']} "
            f"excelled at 'recognising opportunities'. What does this foundational entrepreneurial skill involve?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Recognising opportunities is the heart of entrepreneurship. It requires acute market awareness to detect unmet consumer needs, "
            "emerging trends, or gaps where existing competitors fail, and the commercial acumen to convert those gaps into viable ventures."
        ),
        hints=[
            "Opportunity recognition is spotting an unmet customer need or market gap.",
            "It turns consumer problems into profitable commercial products.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define opportunity recognition as identifying market gaps", "marks": 2},
            {"step": "Explain conversion of unmet needs into commercially viable ventures", "marks": 2},
        ],
        misconception_tags=["confusing_hobby_with_viable_opportunity", "ignoring_customer_demand_validation"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_11_showing_perseverance_and_learning_from_setbacks(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Viewing setbacks and failures as constructive learning experiences, refining methods, and persisting until strategic goals are accomplished"
    distractors = [
        "Repeating identical failed marketing campaigns dozens of times without ever analyzing customer feedback",
        "Blaming the workforce for all executive planning flaws and dismissing the entire staff after minor delays",
        "Refusing to acknowledge that an experiment failed and continuing to invest capital into dead-end prototypes",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="11_showing_perseverance_and_learning_from_setbacks",
        title="Showing Perseverance and Learning from Setbacks",
        question_text=(
            f"When initial product trials at {scenario['name']} failed to generate expected revenues, "
            f"{scenario['founder']} displayed 'perseverance'. How do successful entrepreneurs treat commercial setbacks?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Entrepreneurs exhibit perseverance: they do not abandon their vision when initial attempts fail. "
            "They maintain a constructive attitude toward failure, extract empirical lessons from mistakes, iterate their business model, and persist until they succeed."
        ),
        hints=[
            "Perseverance means learning from failure and persisting toward the goal.",
            "Successful entrepreneurs iterate their ideas based on feedback.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define perseverance as constructive resilience after failure", "marks": 2},
            {"step": "Explain continuous learning, iteration, and goal achievement", "marks": 2},
        ],
        misconception_tags=["confusing_perseverance_with_stubborn_error_repetition", "viewing_failure_as_permanent_defeat"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_12_organisational_skills_and_time_management(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_entrepreneurial_assessment_spider_svg(seed, scenario["radar_scores"])

    correct = "Prioritizing high-impact tasks, coordinating schedules, managing inventory, and establishing structured operating systems for maximum productivity"
    distractors = [
        "Allowing factory operations to proceed haphazardly without any timetables, checklists, or work rosters",
        "Spending entire working days organizing office stationery drawers while ignoring customer deliveries",
        "Eliminating all accounting ledgers and relying entirely on unrecorded cash transactions",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="12_organisational_skills_and_time_management",
        title="Organisational Skills and Time Management",
        question_text=(
            f"Refer to the capability benchmarking diagram. In managing {scenario['name']}, {scenario['founder']} "
            f"relies heavily on organisational skills and time management. Why are these skills critical for an entrepreneurial venture?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Organisational skills (planning, scheduling, resource coordination, and time management) ensure that scarce entrepreneurial time "
            "and capital are allocated to highest-priority tasks. Structured systems prevent bottlenecks, eliminate chaos, and ensure reliable customer fulfillment."
        ),
        hints=[
            "Organisational skills bring order to the startup environment.",
            "Time management prioritizes high-impact strategic tasks over minor distractions.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify core organisational skills (planning, scheduling, prioritization)", "marks": 2},
            {"step": "Explain operational benefits (bottleneck prevention, timely fulfillment)", "marks": 2},
        ],
        misconception_tags=["assuming_entrepreneurs_can_succeed_in_unstructured_chaos", "trivializing_time_management"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_13_passion_and_enthusiasm_for_the_business_venture(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Genuine enthusiasm and deep belief in the product that fuels tireless dedication, inspires the team, and sustains motivation through difficult times"
    distractors = [
        "A purely mercenary desire to extract immediate cash out of a company before liquidating it within six months",
        "Exhibiting wild emotional outbursts that intimidate employees and drive valued clients away",
        "Pretending to care about quality only when news reporters or industry regulators are visiting the site",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="13_passion_and_enthusiasm_for_the_business_venture",
        title="Passion and Enthusiasm for the Business Venture",
        question_text=(
            f"under standard South African principles case studies, Betty of Elsabe Health Products and {scenario['founder']} of {scenario['name']} "
            f"share immense 'passion' for their ventures. What is the business significance of founder passion?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Passion is the emotional engine of entrepreneurship. A founder who genuinely believes in their product projects enthusiasm "
            "that attracts customers, motivates staff, and inspires investors. Passion also sustains the entrepreneur's internal motivation when profits are initially slow."
        ),
        hints=[
            "Passion keeps founders motivated when facing financial and market hardships.",
            "Enthusiasm is contagious: it motivates staff and persuades buyers.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define entrepreneurial passion as deep belief in venture", "marks": 2},
            {"step": "Explain motivation, resilience, and inspiration of stakeholders", "marks": 2},
        ],
        misconception_tags=["dismissing_passion_as_unprofessional", "confusing_passion_with_erratic_emotionalism"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_14_high_degree_of_commitment_and_personal_sacrifices(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Unwavering dedication to see the venture succeed, refusing to accept mediocrity, and making personal financial and leisure sacrifices"
    distractors = [
        "Abandoning customer contracts on a Friday afternoon to attend private social leisure parties",
        "Demanding executive salaries ten times higher than revenue before the business breaks even",
        "Refusing to work more than three hours per day while expecting the business to grow exponentially",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="14_high_degree_of_commitment_and_personal_sacrifices",
        title="High Degree of Commitment and Personal Sacrifices",
        question_text=(
            f"Building {scenario['name']} required {scenario['founder']} to demonstrate a high degree of commitment. "
            f"How does an entrepreneur tangibly demonstrate high commitment in building a business?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Entrepreneurs demonstrate deep commitment by investing their personal time, capital, and energy into the venture. "
            "They make personal sacrifices (forgoing vacations, reinvesting profits, working long hours), set uncompromising quality standards, and reject mediocrity."
        ),
        hints=[
            "Commitment means staying dedicated through hardships and making personal sacrifices.",
            "Great entrepreneurs reject mediocrity and work tirelessly for their vision.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify tangible personal sacrifices (reinvesting earnings, long hours)", "marks": 2},
            {"step": "Explain dedication to quality standards and rejection of mediocrity", "marks": 2},
        ],
        misconception_tags=["assuming_commitments_require_no_sacrifices", "expecting_instant_unearned_leisure"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_15_product_and_customer_focus_satisfaction_driver(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_entrepreneurial_assessment_spider_svg(seed, scenario["radar_scores"])

    correct = "Understanding and prioritizing customer needs, delivering consistent value, and building products that make consumers' lives easier"
    distractors = [
        "Designing products strictly to satisfy the founder's personal taste while ignoring buyer preferences",
        "Prioritizing short-term predatory profits by selling substandard products that damage consumer trust",
        "Refusing to communicate with buyers after payment has been cleared by the commercial bank",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="15_product_and_customer_focus_satisfaction_driver",
        title="Product and Customer Focus as a Satisfaction Driver",
        question_text=(
            f"Refer to the capability benchmarking diagram. At {scenario['name']}, {scenario['founder']} maintains "
            f"an intense 'product and customer focus'. Why is customer focus the primary driver of long-term commercial success?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Successful entrepreneurs do not merely focus on profit; they focus on solving real customer problems. "
            "A product and customer focus ensures the business designs offerings that genuinely satisfy user desires, generating repeat business and brand advocacy."
        ),
        hints=[
            "Customer focus develops products with the consumer's needs in mind.",
            "Satisfied customers create repeat sales and word-of-mouth growth.",
            f"The primary driver is: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Define customer and product focus as priority on consumer needs", "marks": 2},
            {"step": "Link customer satisfaction to repeat patronage and sustainable revenue", "marks": 2},
        ],
        misconception_tags=["focusing_on_profit_at_expense_of_customer_satisfaction", "ignoring_post_sale_service"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_16_creativity_and_innovative_thinking_in_business(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_entrepreneurial_assessment_spider_svg(seed, scenario["radar_scores"])

    correct = "Thinking beyond traditional solutions, producing novel concepts, and transforming commercial threats or constraints into profitable opportunities"
    distractors = [
        "Copying identical promotional brochures from a neighboring competitor and changing only the company name",
        "Refusing to adopt modern computers or digital technology to preserve outdated mechanical filing cabinets",
        "Discarding all innovative staff suggestions to ensure that only the founder's original ideas are implemented",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="16_creativity_and_innovative_thinking_in_business",
        title="Creativity and Innovative Thinking in Business",
        question_text=(
            f"Refer to the capability benchmarking diagram. In manufacturing {scenario['product']}, {scenario['founder']} "
            f"applied 'creative thinking'. How does creativity create a powerful competitive edge for an entrepreneur?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Creativity allows an entrepreneur to think beyond conventional boundaries. It generates unique product features, "
            "novel business models, cost-saving operational techniques, and enables the enterprise to turn threats into high-value opportunities."
        ),
        hints=[
            "Creativity turns threats into opportunities through novel thinking.",
            "It differentiates the business from copycat competitors.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define entrepreneurial creativity as unconventional novel thinking", "marks": 2},
            {"step": "Explain conversion of commercial threats into differentiated opportunities", "marks": 2},
        ],
        misconception_tags=["confusing_creativity_with_impractical_gimmicks", "assuming_creativity_cannot_be_commercialized"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_17_scenario_identification_of_entrepreneurial_qualities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = f"Recognising opportunities (identifying unmet market demand) and Passion (enthusiastic commitment to {scenario['product']})"
    distractors = [
        "Unwillingness to take risks and complete refusal to accept operational responsibility",
        "Autocratic suppression of all employee feedback and indifference to customer complaints",
        "Total reliance on government grants and lack of any long-term strategic vision",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="17_scenario_identification_of_entrepreneurial_qualities",
        title="Scenario Identification of Entrepreneurial Qualities",
        question_text=(
            f"Read the following excerpt:\n"
            f"'{scenario['founder']} identified a severe shortage of high-quality {scenario['product']} in {scenario['location']}. "
            f"They spent months testing formulas in a small garage, motivated by a deep passion for craftsmanship, despite repeated initial setbacks.'\n"
            f"Which two entrepreneurial qualities are most prominently displayed in this scenario?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            f"The scenario clearly demonstrates: (1) Recognising opportunities (spotting the shortage and market gap for {scenario['product']}), "
            "and (2) Passion and perseverance (tireless testing fueled by enthusiasm despite setbacks)."
        ),
        hints=[
            "Look for quotes about spotting market gaps (Opportunity recognition).",
            "Look for quotes about enthusiasm and working through setbacks (Passion & Perseverance).",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Extract scenario textual cues for opportunity recognition", "marks": 2},
            {"step": "Identify passion and perseverance in problem-solving", "marks": 2},
        ],
        misconception_tags=["misidentifying_entrepreneurial_traits_from_quotes", "confusing_passion_with_routine_labour"],
        diagram_spec=None,
        blooms_taxonomy="Applying",
    )


def build_18_assessing_business_founders_against_entrepreneurial_traits(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_entrepreneurial_assessment_spider_svg(seed, scenario["radar_scores"])

    correct = "Systematically benchmarking founder competencies against recognized traits to identify leadership strengths and address capability gaps"
    distractors = [
        "Publicly humiliating the founder in press advertisements whenever quarterly sales dip",
        "Mandating that the founder surrender all company equity to municipal trade union representatives",
        "Ignoring founder behaviors completely because leadership qualities have zero impact on business success",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="18_assessing_business_founders_against_entrepreneurial_traits",
        title="Assessing Business Founders Against Entrepreneurial Traits",
        question_text=(
            f"Refer to the capability benchmarking diagram. In evaluating the operational management of {scenario['name']}, "
            f"consultants assess {scenario['founder']} against entrepreneurial qualities. What is the objective of this assessment?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Assessing a founder against entrepreneurial benchmarks identifies key strengths (e.g. innovation, customer focus) "
            "and reveals blind spots (e.g. weak administrative systems or slow risk calculations), allowing the firm to hire complementary talent or undergo executive coaching."
        ),
        hints=[
            "Benchmarking identifies strengths and capability gaps.",
            "It allows the enterprise to recruit staff who compensate for founder weaknesses.",
            f"The objective is: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Explain purpose of benchmarking founder qualities", "marks": 2},
            {"step": "Identify strategic remediation via complementary talent recruitment", "marks": 2},
        ],
        misconception_tags=["viewing_assessment_as_merely_punitive", "assuming_founders_must_be_flawless_in_every_trait"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Evaluating",
    )


def build_19_meaning_and_dimensions_of_key_success_factors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_business_sustainability_pillars_svg(seed)

    correct = "Vital operational and strategic elements—including profitability, customer loyalty, sustainability, and good governance—required for long-term viability"
    distractors = [
        "Decorative marketing slogans displayed on coffee mugs given to corporate visitors",
        "Temporary promotional discounts offered on clearance items during Black Friday sales",
        "The personal astrological signs and lottery numbers favored by majority shareholders",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="19_meaning_and_dimensions_of_key_success_factors",
        title="Meaning and Dimensions of Key Success Factors",
        question_text=(
            "Refer to the sustainability pillars diagram. What is the fundamental meaning and strategic importance "
            "of 'Key Success Factors' (KSFs) in evaluating an enterprise?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Key Success Factors are the essential competencies, competitive capabilities, and operational prerequisites "
            "(such as strategic focus, financial profitability, customer retention, and sound governance) that a business must deliver to survive and outperform rivals."
        ),
        hints=[
            "Key Success Factors are foundational pillars of survival and competitive edge.",
            "Examples include profitability, customer base, governance, and stable workforce.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define Key Success Factors as foundational competitive requirements", "marks": 2},
            {"step": "Identify core dimensions (profitability, customer base, sustainability)", "marks": 2},
        ],
        misconception_tags=["confusing_ksfs_with_temporary_promotions", "narrowing_ksfs_to_pure_luck"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_20_strategic_focus_as_a_key_success_factor(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=1)

    correct = "Clear alignment of leadership, planning, and resource allocation around a unified core mission to avoid diluting organizational focus"
    distractors = [
        "Attempting to manufacture hundreds of completely unrelated products in every possible global industry",
        "Changing the core mission statement every Monday based on unverified internet gossip blogs",
        "Eliminating all management roles and allowing workers to choose random daily factory tasks",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="20_strategic_focus_as_a_key_success_factor",
        title="Strategic Focus as a Key Success Factor",
        question_text=(
            f"Refer to the sustainability pillars diagram. At {scenario['name']}, {scenario['founder']} maintains "
            f"a sharp 'strategic focus'. Why is strategic focus essential to building a successful enterprise?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Strategic focus concentrates company resources, management time, and capital on doing what the business does best. "
            "It aligns leadership, long-term planning, and operational execution with a clear vision, preventing costly distraction into unprofitable ventures."
        ),
        hints=[
            "Strategic focus prevents spreading resources too thinly.",
            "It aligns leadership, vision, and operational execution.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define strategic focus as core competence alignment", "marks": 2},
            {"step": "Explain prevention of resource dilution and operational drift", "marks": 2},
        ],
        misconception_tags=["confusing_strategic_focus_with_inflexibility", "over-diversifying_unrelated_products"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_21_profitability_and_financial_viability_success_factor(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=1)

    correct = "Generating positive operating profits and returns on capital that sustain operations, reward owners, and attract investment capital for growth"
    distractors = [
        "Operating continuously at massive financial losses while accumulating high-interest personal debt",
        "Hiding accounting books from the South African Revenue Service (SARS) to avoid paying taxes",
        "Distributing 100% of daily gross revenues as personal cash bonuses without paying factory suppliers",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="21_profitability_and_financial_viability_success_factor",
        title="Profitability and Financial Viability as a Success Factor",
        question_text=(
            f"Refer to the sustainability pillars diagram. Pillar 1 identifies 'Profitability'. "
            f"Why is consistent profitability the fundamental financial bedrock of business sustainability for {scenario['name']}?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Without profitability, an enterprise cannot survive. Consistent profits generate internal cash flow to maintain equipment, "
            "pay wages, service loans, reinvest in R&D, and provide returns that attract external investors to fund future expansion."
        ),
        hints=[
            "Profits reward risk, pay bills, and fund future business expansion.",
            "Profitable firms attract investors and weather economic downturns.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify profitability as return on invested capital", "marks": 2},
            {"step": "Explain how retained profits fuel operational solvency and growth", "marks": 2},
        ],
        misconception_tags=["confusing_gross_revenue_with_net_profit", "assuming_unprofitable_firms_can_survive_indefinitely"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_22_sustainability_and_triple_bottom_line_focus(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=5)

    correct = "Balancing economic profitability with social equity (People) and environmental conservation (Planet) to ensure indefinite operations without ecological destruction"
    distractors = [
        "Maximizing short-term quarterly profit by dumping untreated chemical toxins into municipal rivers",
        "Exploiting factory workers on sub-minimum wages to boast about record executive dividends",
        "Refusing to comply with environmental regulations because ecological protection increases overheads",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="22_sustainability_and_triple_bottom_line_focus",
        title="Sustainability and Triple Bottom Line Focus",
        question_text=(
            f"Refer to the sustainability pillars diagram. At {scenario['name']}, management embeds the 'Triple Bottom Line'. "
            f"What does a genuine commitment to business sustainability entail?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Sustainability means meeting present needs without compromising future generations. Under the Triple Bottom Line "
            "(Profit, People, Planet), a business must manage its economic prosperity, respect employee and community welfare, and conserve natural resources."
        ),
        hints=[
            "Triple Bottom Line: Profit, People, Planet.",
            "Sustainability balances commercial profits with social and ecological responsibility.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Define sustainability and Triple Bottom Line (Profit, People, Planet)", "marks": 2},
            {"step": "Explain environmental stewardship and community responsibility", "marks": 2},
        ],
        misconception_tags=["narrowing_sustainability_only_to_financial_cash", "treating_eco_protection_as_a_waste_of_money"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_23_in_depth_market_knowledge_and_competitive_intelligence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Detailed understanding of consumer demographics, competitor strengths/weaknesses, supply chain shifts, and statutory regulatory trends"
    distractors = [
        "Relying entirely on rumors overheard at weekend braais without ever conducting verified market research",
        "Ignoring rival businesses completely under the assumption that competition is illegal in South Africa",
        "Assuming all consumer purchasing decisions across the country are identical regardless of income or age",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="23_in_depth_market_knowledge_and_competitive_intelligence",
        title="In-Depth Market Knowledge and Competitive Intelligence",
        question_text=(
            f"To sustain {scenario['name']}'s competitive edge in {scenario['location']}, {scenario['founder']} "
            f"maintains comprehensive 'market knowledge'. What does comprehensive market knowledge encompass?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Market knowledge involves a granular understanding of the operating landscape: target customer buying behaviors, "
            "competitor strategies and pricing, emerging industry technologies, supplier reliability, and relevant regulatory changes."
        ),
        hints=[
            "Market knowledge covers customers, competitors, suppliers, and regulations.",
            "It informs pricing, marketing channels, and product design.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "Identify components of market knowledge (customers, rivals, trends)", "marks": 2},
            {"step": "Explain application to strategic decision-making and risk mitigation", "marks": 2},
        ],
        misconception_tags=["assuming_market_knowledge_is_static", "ignoring_competitor_moves"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


def build_24_building_and_maintaining_a_strong_customer_base(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)
    svg = build_business_sustainability_pillars_svg(seed, highlight_pillar=2)

    correct = "Delivering exceptional quality and service consistently to foster customer loyalty, drive repeat purchases, and stimulate positive word-of-mouth referral"
    distractors = [
        "Treating customers as one-time transactional targets with zero interest in customer retention or satisfaction",
        "Refusing to honor return policies or respond to legitimate customer warranty claims",
        "Charging double prices to loyal returning buyers while subsidizing random new walk-in clients",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="24_building_and_maintaining_a_strong_customer_base",
        title="Building and Maintaining a Strong Customer Base",
        question_text=(
            f"Refer to the sustainability pillars diagram. Pillar 2 emphasizes a 'Strong Customer Base'. "
            f"Why is cultivating customer loyalty and retention vital for the long-term success of {scenario['name']}?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Retaining existing customers is significantly cheaper than acquiring new ones. A loyal customer base provides "
            "predictable recurring revenue, acts as unpaid brand ambassadors via word-of-mouth, and provides valuable feedback for product improvement."
        ),
        hints=[
            "Retaining loyal customers costs less than finding new ones.",
            "Loyal customers provide predictable cash flows and word-of-mouth growth.",
            f"The core rationale emphasizes: {correct[:45]}...",
        ],
        marking_schema=[
            {"step": "Explain cost-efficiency of customer retention versus new acquisition", "marks": 2},
            {"step": "Link loyalty to recurring revenue stability and word-of-mouth advocacy", "marks": 2},
        ],
        misconception_tags=["prioritizing_one_off_sales_over_customer_retention", "ignoring_word_of_mouth_value"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_25_inspirational_leadership_and_vision_transmission(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(ENTREPRENEUR_SCENARIOS)

    correct = "Communicating a compelling vision, fostering enthusiasm and urgency, and creating a supportive workplace culture where employees thrive"
    distractors = [
        "Issuing autocratic threats to dock employee pay whenever staff suggest operational improvements",
        "Locking oneself in an executive suite and communicating with factory workers only through security guards",
        "Refusing to recognize outstanding staff accomplishments or provide any career progression opportunities",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="25_inspirational_leadership_and_vision_transmission",
        title="Inspirational Leadership and Vision Transmission",
        question_text=(
            f"As {scenario['name']} expanded, {scenario['founder']} prioritized 'good leadership'. "
            f"How does inspirational leadership directly enhance operational productivity on the factory floor?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Effective leaders inspire, motivate, and transmit a clear sense of urgency and shared purpose. "
            "This energizes the workforce, fosters loyalty, reduces absenteeism, and empowers employees to perform at their highest potential."
        ),
        hints=[
            "Good leaders energize and motivate rather than rule by fear.",
            "Transmitting vision creates shared purpose and high employee morale.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
        ],
        marking_schema=[
            {"step": "State qualities of inspirational leadership (vision, motivation, culture)", "marks": 2},
            {"step": "Link high leadership energy to employee productivity and lower turnover", "marks": 2},
        ],
        misconception_tags=["confusing_leadership_with_fear_tactics", "assuming_pay_is_the_only_motivator"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


# ---------------------------------------------------------------------------
# Registry Map for 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_meaning_of_entrepreneur_and_entrepreneurship": build_01_meaning_of_entrepreneur_and_entrepreneurship,
    "02_desire_for_responsibility_and_accountability": build_02_desire_for_responsibility_and_accountability,
    "03_taking_calculated_risks_versus_gambling": build_03_taking_calculated_risks_versus_gambling,
    "04_good_management_and_leadership_qualities": build_04_good_management_and_leadership_qualities,
    "05_high_energy_levels_and_stress_resilience": build_05_high_energy_levels_and_stress_resilience,
    "06_dreams_with_a_clear_vision_and_long_term_goals": build_06_dreams_with_a_clear_vision_and_long_term_goals,
    "07_confidence_in_ability_to_succeed_and_positivity": build_07_confidence_in_ability_to_succeed_and_positivity,
    "08_flexibility_and_adaptability_to_market_changes": build_08_flexibility_and_adaptability_to_market_changes,
    "09_willpower_to_overcome_obstacles_and_challenges": build_09_willpower_to_overcome_obstacles_and_challenges,
    "10_recognising_market_gaps_and_business_opportunities": build_10_recognising_market_gaps_and_business_opportunities,
    "11_showing_perseverance_and_learning_from_setbacks": build_11_showing_perseverance_and_learning_from_setbacks,
    "12_organisational_skills_and_time_management": build_12_organisational_skills_and_time_management,
    "13_passion_and_enthusiasm_for_the_business_venture": build_13_passion_and_enthusiasm_for_the_business_venture,
    "14_high_degree_of_commitment_and_personal_sacrifices": build_14_high_degree_of_commitment_and_personal_sacrifices,
    "15_product_and_customer_focus_satisfaction_driver": build_15_product_and_customer_focus_satisfaction_driver,
    "16_creativity_and_innovative_thinking_in_business": build_16_creativity_and_innovative_thinking_in_business,
    "17_scenario_identification_of_entrepreneurial_qualities": build_17_scenario_identification_of_entrepreneurial_qualities,
    "18_assessing_business_founders_against_entrepreneurial_traits": build_18_assessing_business_founders_against_entrepreneurial_traits,
    "19_meaning_and_dimensions_of_key_success_factors": build_19_meaning_and_dimensions_of_key_success_factors,
    "20_strategic_focus_as_a_key_success_factor": build_20_strategic_focus_as_a_key_success_factor,
    "21_profitability_and_financial_viability_success_factor": build_21_profitability_and_financial_viability_success_factor,
    "22_sustainability_and_triple_bottom_line_focus": build_22_sustainability_and_triple_bottom_line_focus,
    "23_in_depth_market_knowledge_and_competitive_intelligence": build_23_in_depth_market_knowledge_and_competitive_intelligence,
    "24_building_and_maintaining_a_strong_customer_base": build_24_building_and_maintaining_a_strong_customer_base,
    "25_inspirational_leadership_and_vision_transmission": build_25_inspirational_leadership_and_vision_transmission,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

"""Grade 12 Business Studies - Term 2 - Topic 8: Management & leadership.
Archetype Builders 01 to 25.

Strictly compliant with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy with kind: inline_svg
- Zero description leaks
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_business_studies.term_2.management_and_leadership_common import (
    LEADERSHIP_SCENARIOS,
    build_leadership_styles_spectrum_svg,
    build_management_vs_leadership_balance_svg,
    build_situational_leadership_grid_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetypes 01 to 25 Builders
# ---------------------------------------------------------------------------

def build_01_meaning_of_management(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed, emphasis="management")

    prompt = (
        f"At {sc['name']} in {sc['location']}, the board requires an operational executive who can coordinate "
        f"available resources to ensure daily targets and safety standards are systematically met. "
        f"According to South African Business Studies standards, which statement accurately defines the core role of management?"
    )
    options = [
        "The act of planning, organising, leading, and controlling available resources efficiently and effectively to achieve specified organisational goals.",
        "The informal process of using personal charisma and magnetic charm to convince workers to accept radical changes.",
        "The delegation of all operational decision-making to shop-floor workers without managerial oversight or accountability.",
        "The exclusive reliance on financial incentives and disciplinary warnings to force adherence to sales quotas.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="01_meaning_of_management",
        title="Core Meaning and Function of Management",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Management refers to the act of getting people together to accomplish desired goals and objectives "
            "using available human, financial, and physical resources efficiently and effectively through planning, "
            "organising, directing, and controlling (the POLC framework)."
        ),
        hints=[
            "Recall the classic functional definition of management in Business Studies.",
            "Consider the POLC framework: planning, organising, leading, and controlling resources.",
            "Management coordinates resources systematically to achieve measurable organizational targets.",
        ],
        diagram_svg=svg,
        misconception_tags=["management_definition_confusion", "polc_framework_error"],
        difficulty="easy",
    )


def build_02_meaning_of_leadership(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed, emphasis="leadership")

    prompt = (
        f"{sc['executive']}, the {sc['role']} of {sc['name']}, seeks to inspire the workforce to embrace "
        f"a long-term shared vision of excellence. In the context of business studies, which statement "
        f"provides the most precise definition of leadership?"
    )
    options = [
        "The process by which an individual guides, inspires, and influences the behaviour, attitude, and work of employees towards achieving the organisation's shared vision.",
        "The formal administrative control exercised through positional hierarchy, employment contracts, and punitive measures.",
        "The rigid adherence to predetermined budget allocations and standard operating procedures set by top management.",
        "The micro-management of daily tasks by continuously issuing direct commands to factory workers.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="02_meaning_of_leadership",
        title="Core Meaning and Function of Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Leadership is the human, inspirational process of guiding, influencing, and motivating employees to "
            "voluntarily exert their best efforts and creativity towards achieving the organization's vision and mission."
        ),
        hints=[
            "Leadership focuses on the human dimension: influencing, guiding, and inspiring.",
            "Unlike formal administrative control, leadership engages employees' hearts and minds.",
            "Look for the option highlighting guiding and inspiring people towards a shared vision.",
        ],
        diagram_svg=svg,
        misconception_tags=["leadership_definition_confusion", "influence_vs_positional_power"],
        difficulty="easy",
    )


def build_03_management_vs_leadership_core_focus(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed)

    prompt = (
        f"During an executive workshop at {sc['name']}, the HR director contrasts operational supervisors "
        f"with executive leaders. Which distinction correctly highlights the primary focus of a manager compared to a leader?"
    )
    options = [
        "Managers focus on immediate targets and operational processes, whereas leaders focus on long-term vision, mission, and people potential.",
        "Managers focus exclusively on motivating employees emotionally, whereas leaders administer daily time-sheets and technical production logs.",
        "Managers eliminate all structural rules, whereas leaders establish strict disciplinary procedures and financial penalties.",
        "Managers avoid all decision-making responsibilities, whereas leaders delegate total authority to newly appointed apprentices.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="03_management_vs_leadership_core_focus",
        title="Distinguishing Focus: Targets and Process vs Vision and People",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Managers maintain order by focusing on immediate organizational targets and production processes, "
            "while leaders focus on the broader horizon, setting the vision, inspiring people, and driving innovation."
        ),
        hints=[
            "Think of the contrast between 'the head' (order, tasks, targets) and 'the heart' (vision, inspiration, people).",
            "Managers ensure daily operational processes run smoothly.",
            "Leaders define where the organization is heading in the future.",
        ],
        diagram_svg=svg,
        misconception_tags=["management_leadership_focus_dichotomy", "operational_vs_visionary"],
        difficulty="medium",
    )


def build_04_management_vs_leadership_authority_vs_influence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed)

    prompt = (
        f"At {sc['name']}, the operations manual states that supervisors rely on formal position, while change champions "
        f"rely on personal credibility. Which statement correctly contrasts how managers and leaders exercise their influence?"
    )
    options = [
        "Managers manage processes by using positional authority and instructional approaches, whereas leaders guide employees by inspiring, motivating, and exercising personal influence.",
        "Managers use personal charisma to bypass corporate policies, whereas leaders rely exclusively on legal subpoenas and court orders.",
        "Managers encourage employees to question every procedure, whereas leaders demand blind obedience without ever providing a vision.",
        "Managers derive power from peer votes, whereas leaders obtain authority solely through registered trade union mandates.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="04_management_vs_leadership_authority_vs_influence",
        title="Authority vs Influence in Workplace Execution",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Managers manage processes through legitimate positional authority and an instructional approach ('do this as specified'), "
            "whereas leaders lead by inspiring and motivating employees, exercising personal influence rather than relying solely on rank."
        ),
        hints=[
            "Positional authority is conferred by the organizational hierarchy.",
            "Personal influence is earned through trust, vision, and inspirational conduct.",
            "Identify the option contrasting positional authority with personal inspiration.",
        ],
        diagram_svg=svg,
        misconception_tags=["authority_vs_influence_confusion", "hierarchical_legitimacy"],
        difficulty="medium",
    )


def build_05_management_vs_leadership_process_vs_creativity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed)

    prompt = (
        f"When faced with competitive disruption, the management of {sc['name']} insisted on executing the existing "
        f"annual plan, whereas the executive director urged the team to explore innovative methods. "
        f"How does CAPS Business Studies differentiate managers and leaders regarding execution and problem solving?"
    )
    options = [
        "Managers follow and administer plans as set out by top management, whereas leaders promote creativity and innovation to overcome challenges.",
        "Managers continually alter company goals without notice, whereas leaders strictly enforce rigid five-year plans without variation.",
        "Managers reject all financial accounting principles, whereas leaders focus exclusively on cost audits and variance sheets.",
        "Managers depend entirely on brainstorming games, whereas leaders forbid employees from speaking during strategic forums.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="05_management_vs_leadership_process_vs_creativity",
        title="Administering Plans vs Fostering Innovation",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A core curriculum distinction is that managers administer plans as formulated by top management to achieve set targets, "
            "whereas leaders can be creative and innovative when dealing with challenges and promote creativity in employees."
        ),
        hints=[
            "Managers are charged with reliable implementation of existing plans.",
            "Leaders challenge conventional approaches and encourage innovative solutions.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["plan_administration_vs_innovation", "problem_solving_orientation"],
        difficulty="medium",
    )


def build_06_management_vs_leadership_control_vs_empowerment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed)

    prompt = (
        f"In assessing how supervisors interact with the {sc['workforce']} at {sc['name']}, an organizational psychologist "
        f"distinguishes between controlling behavior and empowering behavior. What is the fundamental difference?"
    )
    options = [
        "Managers control the actions of employees to ensure tasks conform to standards, whereas leaders empower employees and focus on unlocking their human potential.",
        "Managers empower workers to ignore all safety protocols, whereas leaders exercise rigid totalitarian control over every physical movement.",
        "Managers delegate all authority to external consultants, whereas leaders micro-manage the clock-in times of all staff.",
        "Managers focus exclusively on employee feelings, whereas leaders only evaluate machinery depreciation schedules.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="06_management_vs_leadership_control_vs_empowerment",
        title="Controlling Actions vs Unlocking Potential",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Managers control the actions of employees to minimize deviations from standard operating procedures, "
            "whereas leaders focus on the potential of employees, empowering them to take initiative and develop their skills."
        ),
        hints=[
            "Management enforces compliance with standard procedures.",
            "Leadership focuses on employee growth and potential.",
            "Look for the pair contrasting controlling actions with unlocking human potential.",
        ],
        diagram_svg=svg,
        misconception_tags=["control_vs_empowerment_confusion", "employee_potential_valuation"],
        difficulty="medium",
    )


def build_07_democratic_leadership_definition_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Democratic")

    prompt = (
        f"At {sc['name']}, {sc['executive']} regularly convenes cross-functional meetings where staff members "
        f"are invited to contribute ideas and debate strategic options before final decisions are adopted. "
        f"Which leadership style is demonstrated, and what is its core characteristic?"
    )
    options = [
        "Democratic (participative) leadership style; employees are invited to be part of the decision-making process, fostering collaboration and shared ownership.",
        "Autocratic leadership style; the leader makes all decisions unilaterally and instructs workers to execute orders without discussion.",
        "Laissez-faire leadership style; the leader completely abdicates all responsibility and leaves workers unsupervised.",
        "Transactional leadership style; the leader solely relies on piece-rate wage bonuses and punitive salary deductions.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="07_democratic_leadership_definition_mechanics",
        title="Democratic (Participative) Leadership Definition and Mechanics",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The democratic (participative) leadership style involves employees directly in the decision-making process. "
            "The leader recognizes the collective power of employee inputs, which enhances buy-in, morale, and commitment."
        ),
        hints=[
            "Notice the practice of inviting employees to discuss ideas and participate in decision-making.",
            "This style is also termed 'participative'.",
            "Democratic leaders tap into the collective knowledge of their workforce.",
        ],
        diagram_svg=svg,
        misconception_tags=["democratic_style_misidentification", "participative_mechanics_error"],
        difficulty="easy",
    )


def build_08_democratic_leadership_workplace_application(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Democratic")

    prompt = (
        f"{sc['executive']} of {sc['name']} is considering when it is most appropriate to apply the democratic "
        f"leadership style. In which workplace situation is the democratic leadership style recommended by the South African National Curriculum Standards?"
    )
    options = [
        "When employees are experienced, knowledgeable, or experts in their field, and the leader values diverse perspectives to solve complex problems.",
        "When an immediate chemical explosion occurs and the factory must be cleared within 90 seconds to prevent loss of life.",
        "When workers are brand new apprentices who lack basic technical skills and require step-by-step instructional commands.",
        "When company structures are completely fixed and strict individual piece-rate quotas must be enforced without variation.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="08_democratic_leadership_workplace_application",
        title="Appropriate Workplace Application of Democratic Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Democratic leadership is best applied when employees are experienced experts who can provide valuable insights, "
            "when teamwork is encouraged, or when complex challenges require multi-faceted perspectives rather than a single viewpoint."
        ),
        hints=[
            "Democratic leadership thrives when employees have valuable expertise to contribute.",
            "In emergencies, democratic consultation takes too long.",
            "Look for the situation involving skilled, experienced staff and complex problem solving.",
        ],
        diagram_svg=svg,
        misconception_tags=["democratic_application_mismatch", "emergency_vs_consultation_suitability"],
        difficulty="medium",
    )


def build_09_democratic_leadership_advantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Democratic")

    prompt = (
        f"The human resources department at {sc['name']} evaluates the organizational benefits of using a democratic "
        f"leadership style. Which set of statements represents verified advantages (positives) of this style?"
    )
    options = [
        "Employees contribute diverse and innovative ideas, feel empowered and motivated, and regular communication improves decision-making quality.",
        "Decisions are made instantaneously without meeting delays, and the leader exercises complete unilateral control over all operations.",
        "Employees work without any deadlines or quality inspections, completely eliminating managerial workload.",
        "Disciplinary warnings are automatically eliminated, ensuring that no employee can ever be held accountable for substandard work.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="09_democratic_leadership_advantages",
        title="Positives and Advantages of Democratic Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Key advantages of democratic leadership include: leaders do not rely solely on their own knowledge; "
            "employees contribute innovative ideas; worker empowerment increases motivation and productivity; "
            "and two-way communication enhances trust."
        ),
        hints=[
            "Consider the benefits of collective employee input.",
            "Employee empowerment leads to higher motivation and better solutions.",
            "Identify the option highlighting innovative ideas, worker empowerment, and communication.",
        ],
        diagram_svg=svg,
        misconception_tags=["democratic_advantages_misattribution", "employee_empowerment_benefits"],
        difficulty="medium",
    )


def build_10_democratic_leadership_disadvantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Democratic")

    prompt = (
        f"Despite its strengths, the board of {sc['name']} notes several drawbacks when applying democratic leadership "
        f"across all departments. Which of the following is a recognized disadvantage (negative) of the democratic style?"
    )
    options = [
        "Decision-making can be delayed significantly while waiting for inputs, making it unsuitable during urgent workplace emergencies.",
        "Workers develop high technical competence too rapidly, creating excessive competition for managerial promotions.",
        "The leader is legally prohibited from signing company financial statements or attending shareholder meetings.",
        "Customers refuse to purchase manufactured goods unless all factory workers sign each individual retail receipt.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="10_democratic_leadership_disadvantages",
        title="Negatives and Limitations of Democratic Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A major limitation of democratic leadership is that decision-making is time-consuming and can lead to missed deadlines. "
            "It is ineffective during emergencies where rapid, decisive action is essential, and input from inexperienced staff may degrade decisions."
        ),
        hints=[
            "What happens when you need to make an emergency decision while consulting dozens of people?",
            "Consensus-seeking requires time and coordination.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["democratic_disadvantages_confusion", "time_delay_in_decision_making"],
        difficulty="medium",
    )


def build_11_autocratic_leadership_definition_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Autocratic")

    prompt = (
        f"During the night shift at {sc['name']}, the plant supervisor issues direct, non-negotiable instructions "
        f"to machinery operators without soliciting their feedback or opinions. "
        f"Which leadership style is this, and how does it operate?"
    )
    options = [
        "Autocratic leadership style; the leader makes all decisions unilaterally without consulting employees and expects immediate compliance.",
        "Democratic leadership style; decisions are voted on by a show of hands among shift technicians.",
        "Charismatic leadership style; workers are charmed into volunteering extra hours through dynamic emotional speeches.",
        "Laissez-faire leadership style; employees decide among themselves how to run the industrial machinery.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="11_autocratic_leadership_definition_mechanics",
        title="Autocratic Leadership Definition and Core Mechanics",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Under the autocratic leadership style, the leader makes all decisions alone without employee involvement. "
            "Instructions are top-down and directive, with the expectation that employees execute tasks without questioning."
        ),
        hints=[
            "Notice the unilateral, non-negotiable nature of the supervisor's instructions.",
            "Autocratic leaders retain centralized authority and do not consult subordinates.",
            "Look for the option describing unilateral decision-making and direct instruction.",
        ],
        diagram_svg=svg,
        misconception_tags=["autocratic_definition_confusion", "centralized_authority_error"],
        difficulty="easy",
    )


def build_12_autocratic_leadership_workplace_application(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Autocratic")

    prompt = (
        f"At {sc['name']}, {sc['autocratic_trigger']}. In this critical moment, why is the autocratic "
        f"leadership style the most appropriate approach under standard South African principles principles?"
    )
    options = [
        "In an emergency or crisis, rapid and unambiguous instructions are necessary to prevent injuries or catastrophic losses without consensus delays.",
        "The leader wishes to gather diverse perspectives on industrial psychology before taking evacuation steps.",
        "It gives junior apprentices the opportunity to lead the safety committee and develop their public speaking skills.",
        "It allows workers to negotiate piece-rate overtime payments before evacuating the premises.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="12_autocratic_leadership_workplace_application",
        title="Appropriate Workplace Application of Autocratic Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Autocratic leadership is essential in emergencies or crisis situations where immediate action is required "
            "to prevent loss of life, injury, or catastrophic damage. There is no time to convene meetings or debate options."
        ),
        hints=[
            "In life-threatening or operational crises, speed and decisive commands are paramount.",
            "Consultative voting in an emergency can be catastrophic.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["autocratic_crisis_application", "emergency_decision_making_speed"],
        difficulty="medium",
    )


def build_13_autocratic_leadership_advantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Autocratic")

    prompt = (
        f"A newly appointed production manager at {sc['name']} oversees an assembly line of newly recruited workers. "
        f"Which of the following represents a valid advantage of using the autocratic leadership style with this cohort?"
    )
    options = [
        "Clear, consistent instructions provide certainty to inexperienced workers, and work is completed promptly according to strict schedules.",
        "Employees enjoy total autonomy to design their own machine components without managerial supervision.",
        "Workers are empowered to take unlimited personal leave days without needing supervisor approval.",
        "It eliminates all administrative record-keeping and corporate reporting requirements.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="13_autocratic_leadership_advantages",
        title="Positives and Advantages of Autocratic Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Advantages of autocratic leadership include: quick decision-making; clear and direct instructions that benefit "
            "inexperienced staff; unambiguous accountability; and tight monitoring that ensures work gets done on schedule."
        ),
        hints=[
            "Inexperienced staff benefit from structure and clarity.",
            "Autocratic leadership removes ambiguity about what must be done and when.",
            "Identify the option highlighting clear guidance, certainty for new staff, and timely execution.",
        ],
        diagram_svg=svg,
        misconception_tags=["autocratic_advantages_misconception", "instructional_clarity_for_novices"],
        difficulty="medium",
    )


def build_14_autocratic_leadership_disadvantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Autocratic")

    prompt = (
        f"If the leadership of {sc['name']} relies strictly on the autocratic style for all routine operations, "
        f"what negative impact is most likely to affect the business?"
    )
    options = [
        "Employees may become demoralized and resentful, resulting in high absenteeism, reduced productivity, and the loss of innovative ideas.",
        "The company will immediately be liquidated by the South African Revenue Service (SARS).",
        "Decision-making will become paralyzed due to endless voting procedures and committee meetings.",
        "Workers will demand that the leader attend weekly trade union executive coaching courses.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="14_autocratic_leadership_disadvantages",
        title="Negatives and Detrimental Impact of Autocratic Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Over-reliance on autocratic leadership suppresses worker initiative, creates tension, lowers morale, "
            "increases staff turnover and absenteeism, and causes the business to miss out on valuable employee suggestions."
        ),
        hints=[
            "When workers are never consulted, how does it affect their motivation and loyalty?",
            "Lack of recognition leads to frustration, absenteeism, and lost creativity.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["autocratic_disadvantages_misattribution", "workforce_demotivation_impact"],
        difficulty="medium",
    )


def build_15_laissez_faire_leadership_definition_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Laissez-Faire")

    prompt = (
        f"In the specialized technical wing of {sc['name']}, {sc['executive']} delegates full decision-making "
        f"authority to senior specialist engineers, allowing them to determine their own schedules and problem-solving methods. "
        f"Which leadership style is described?"
    )
    options = [
        "Laissez-faire (free-reign) leadership style; the leader delegates decision-making to trusted, competent employees and adopts a hands-off approach.",
        "Autocratic leadership style; the leader closely supervises each calculation and forbids independent thinking.",
        "Transactional leadership style; the leader docks pay for every five-minute delay in submitting design drawings.",
        "Bureaucratic leadership style; every activity must receive prior written clearance from a state magistrate.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="15_laissez_faire_leadership_definition_mechanics",
        title="Laissez-Faire (Free-Reign) Leadership Definition",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Under the laissez-faire (free-reign) style, the leader delegates power and authority to trusted, competent employees, "
            "allowing them to make decisions independently within their areas of expertise while remaining accessible for support."
        ),
        hints=[
            "French term meaning 'allow to do' or 'let it be'.",
            "Characterized by high delegation and autonomy granted to trusted specialists.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["laissez_faire_definition_error", "free_reign_mechanics"],
        difficulty="easy",
    )


def build_16_laissez_faire_leadership_workplace_application(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Laissez-Faire")

    prompt = (
        f"At {sc['name']}, {sc['laissez_faire_trigger']}. Why is the laissez-faire leadership style "
        f"ideally suited for this department?"
    )
    options = [
        "Employees possess specialized expertise, high self-discipline, and deep knowledge surpassing the leader's own technical specialization in that domain.",
        "The department is in the middle of a toxic gas evacuation and needs immediate centralized evacuation commands.",
        "The staff are brand-new seasonal interns who do not know how to operate basic computer software.",
        "The enterprise wants to enforce rigid hourly production output quotas backed by immediate salary penalties.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="16_laissez_faire_leadership_workplace_application",
        title="Appropriate Workplace Application of Laissez-Faire Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Laissez-faire leadership succeeds when workers are highly educated, experienced specialists (such as research scientists, "
            "chartered accountants, or design engineers) who take professional responsibility and require creative autonomy."
        ),
        hints=[
            "When do employees work best with minimal managerial interference?",
            "When they are seasoned experts with higher domain knowledge than general managers.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["laissez_faire_application_suitability", "specialist_autonomy_match"],
        difficulty="medium",
    )


def build_17_laissez_faire_leadership_advantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Laissez-Faire")

    prompt = (
        f"The executive team at {sc['name']} reflects on how the laissez-faire style benefits their expert teams. "
        f"Which of the following is an authentic advantage of this leadership approach?"
    )
    options = [
        "Employees experience significant personal growth and motivation as they exercise autonomy, fostering internal leadership talent.",
        "The leader can permanently cease all corporate communications and stop filing statutory VAT returns.",
        "Productivity is guaranteed to be 100% higher even if employees lack training or educational qualifications.",
        "All workplace conflicts are automatically resolved by an algorithmic computer program.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="17_laissez_faire_leadership_advantages",
        title="Positives and Advantages of Laissez-Faire Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Advantages of laissez-faire leadership include: employees feel trusted and valued, which boosts motivation; "
            "independent decision-making drives personal and professional growth; and emerging leaders develop naturally."
        ),
        hints=[
            "Autonomy and trust lead to empowerment.",
            "Employees develop leadership skills when given responsibility for real outcomes.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["laissez_faire_advantages_confusion", "employee_autonomy_growth"],
        difficulty="medium",
    )


def build_18_laissez_faire_leadership_disadvantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Laissez-Faire")

    prompt = (
        f"When applied to teams lacking self-discipline, what serious disadvantage does the laissez-faire "
        f"leadership style create within an organization like {sc['name']}?"
    )
    options = [
        "Lack of clear guidance can lead to role ambiguity, missed project deadlines, interpersonal friction, and drifting off strategic targets.",
        "Workers will launch an immediate constitutional challenge in the Labour Appeal Court demanding autocratic commands.",
        "Production costs will instantly drop to zero, confusing the corporate accounting system.",
        "Employees will unilaterally rebrand the company name without notifying customers or suppliers.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="18_laissez_faire_leadership_disadvantages",
        title="Negatives and Pitfalls of Laissez-Faire Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Disadvantages include: without clear direction, employees may feel uncertain and demotivated; deadlines may be missed; "
            "dominant personalities may clash without managerial mediation; and productivity collapses if workers lack competence."
        ),
        hints=[
            "What happens if there is no leader to provide direction or enforce deadlines?",
            "Teams may experience confusion, drift, and interpersonal friction.",
            "Identify the option describing role ambiguity, missed deadlines, and lack of direction.",
        ],
        diagram_svg=svg,
        misconception_tags=["laissez_faire_disadvantages_misattribution", "role_ambiguity_pitfall"],
        difficulty="medium",
    )


def build_19_charismatic_leadership_definition_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Charismatic")

    prompt = (
        f"{sc['executive']} addresses a mass gathering of staff at {sc['name']}, speaking with infectious enthusiasm, "
        f"captivating personal charm, and visionary optimism that reignites worker dedication. "
        f"Which leadership style is being demonstrated?"
    )
    options = [
        "Charismatic leadership style; the leader uses exceptional personal magnetism, charm, and emotional passion to inspire and motivate employees.",
        "Transactional leadership style; the leader offers piece-rate monetary vouchers for each affirmative audience response.",
        "Autocratic leadership style; the leader threatens immediate dismissal for anyone failing to smile during the address.",
        "Laissez-faire leadership style; the leader steps down from the podium and tells workers to organize their own factory.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="19_charismatic_leadership_definition_mechanics",
        title="Charismatic Leadership Definition and Mechanics",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Charismatic leadership relies on the leader's personality, charm, energy, and communication skills to captivate, "
            "inspire, and energize employees to overcome doubts and commit wholeheartedly to the business vision."
        ),
        hints=[
            "Focus on the personal magnetism, infectious enthusiasm, and emotional connection.",
            "This style relies on personal charisma rather than formal contracts or harsh rules.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["charismatic_definition_confusion", "personality_driven_influence"],
        difficulty="easy",
    )


def build_20_charismatic_leadership_workplace_application(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Charismatic")

    prompt = (
        f"At {sc['name']}, {sc['charismatic_trigger']}. Why is the charismatic leadership style particularly "
        f"effective in this circumstance?"
    )
    options = [
        "When employee morale is low or uncertainty is high, a charismatic leader instills confidence, dispels fear, and mobilizes emotional commitment.",
        "Because charismatic leaders are legally certified to override South African occupational health and safety regulations.",
        "It replaces the need for any formal product quality testing or financial bookkeeping.",
        "It ensures that all future labor disputes are automatically decided in the company's favor.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="20_charismatic_leadership_workplace_application",
        title="Appropriate Workplace Application of Charismatic Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Charismatic leadership is ideal when an organization is implementing challenging changes, recovering from crises, "
            "or facing demotivated workers who need renewed faith, energy, and enthusiasm to believe in the company's future."
        ),
        hints=[
            "When employees are demotivated or uncertain, what kind of leadership restores faith?",
            "Inspirational energy and emotional conviction overcome fatigue and fear.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["charismatic_application_context", "crisis_morale_restoration"],
        difficulty="medium",
    )


def build_21_charismatic_leadership_advantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Charismatic")

    prompt = (
        f"What is a primary advantage (positive) of charismatic leadership within an organization like {sc['name']}?"
    )
    options = [
        "Employees are inspired by the leader's passion, feel valued and energized, and are motivated to exceed standard expectations.",
        "The leader never has to consult any board members or file audited financial statements.",
        "All employee salaries can be permanently replaced by motivational poetry and verbal commendations.",
        "It guarantees that no competitor will ever enter the regional South African marketplace.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="21_charismatic_leadership_advantages",
        title="Positives and Strengths of Charismatic Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Advantages of charismatic leadership: leaders communicate vision clearly; their passion is contagious; "
            "employees feel inspired to overcome personal limitations; and organizational commitment and productivity rise."
        ),
        hints=[
            "Passion and inspiration drive employees to do more than the minimum.",
            "Employees feel energized and emotionally connected to the enterprise's success.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["charismatic_advantages_confusion", "inspirational_energy_benefit"],
        difficulty="medium",
    )


def build_22_charismatic_leadership_disadvantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Charismatic")

    prompt = (
        f"Corporate governance analysts raise concerns about an enterprise over-relying on a single charismatic figure at {sc['name']}. "
        f"Which statement describes a recognized risk or disadvantage of this leadership style?"
    )
    options = [
        "The business may become excessively dependent on one individual, creating vulnerability if the leader departs, or blinding staff to the leader's flaws.",
        "The leader will inevitably be forced by law to convert the business into a non-profit welfare organisation.",
        "Workers will refuse to accept any performance bonuses because they find money offensive.",
        "The enterprise will be disqualified from using modern enterprise resource planning (ERP) computer software.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="22_charismatic_leadership_disadvantages",
        title="Negatives and Institutional Vulnerabilities of Charismatic Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Disadvantages include: over-dependence on a single person; potential collapse of morale if the leader leaves; "
            "risk that the leader prioritizes personal ego over organizational health; and employees' reluctance to challenge flawed ideas."
        ),
        hints=[
            "What happens if an organization is built entirely around one person's magnetic personality?",
            "If that person leaves or makes poor choices, the whole system is exposed.",
            "Identify the option describing excessive organizational dependency and vulnerability.",
        ],
        diagram_svg=svg,
        misconception_tags=["charismatic_disadvantages_misattribution", "over_dependence_risk"],
        difficulty="medium",
    )


def build_23_transactional_leadership_definition_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Transactional")

    prompt = (
        f"At {sc['name']}, the operations manager introduces an explicit performance policy: employees who exceed monthly "
        f"quotas receive cash bonuses, while those who fail to reach basic targets face disciplinary deduction hearings. "
        f"Which leadership style is this?"
    )
    options = [
        "Transactional leadership style; the leader uses a contractual system of rewards (incentives) and punishments to direct and motivate employee performance.",
        "Democratic leadership style; workers collaboratively vote on who should receive financial bonuses.",
        "Transformational leadership style; workers are motivated solely by internal spiritual enlightenment.",
        "Laissez-faire leadership style; workers decide their own compensation without managerial intervention.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="23_transactional_leadership_definition_mechanics",
        title="Transactional Leadership Definition and Reward/Punishment Mechanics",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The transactional leadership style is based on an exchange or transaction: employees are motivated by contingent rewards "
            "(bonuses, recognition) for meeting targets, and face corrective penalties or punishments if targets are missed."
        ),
        hints=[
            "Notice the exchange mechanism: rewards for success and punishments for failure.",
            "This style treats work as a transaction between employer and employee.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["transactional_definition_confusion", "contingent_reward_mechanics"],
        difficulty="easy",
    )


def build_24_transactional_leadership_workplace_application(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Transactional")

    prompt = (
        f"Under which workplace conditions is the transactional leadership style most suitably applied at {sc['name']}?"
    )
    options = [
        "When business operations and targets are clear and stable, deadlines must be met on short notice, and employees are motivated by tangible performance rewards.",
        "When an artistic team is brainstorming avant-garde architectural concepts with no fixed deadlines or specifications.",
        "When an ammonia refrigerant gas pipe bursts and the building must be immediately evacuated.",
        "When the business wants to flatten all hierarchies and abolish all performance tracking systems.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="24_transactional_leadership_workplace_application",
        title="Appropriate Workplace Application of Transactional Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Transactional leadership is effective when business goals and structures are clear and established, "
            "when short-term deadlines must be met under pressure, or when workers respond well to tangible incentives and defined metrics."
        ),
        hints=[
            "Transactional leadership fits structured, goal-oriented environments.",
            "It works best when metrics are quantitative and tasks are standardized.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["transactional_application_fit", "structured_target_environment"],
        difficulty="medium",
    )


def build_25_transactional_leadership_advantages_disadvantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Transactional")

    prompt = (
        f"A senior HR consultant audits the transactional approach at {sc['name']}. "
        f"Which statement accurately pairs a verified advantage with a verified disadvantage of this style?"
    )
    options = [
        "Advantage: Clear expectations and performance incentives drive productivity; Disadvantage: Fear of punishment can cause high stress and undermine team collaboration.",
        "Advantage: Eliminates the need for managers to monitor work; Disadvantage: Forces workers to work 24 hours per day without sleep.",
        "Advantage: Fosters boundless artistic creativity; Disadvantage: The South African government bans financial bonus payments.",
        "Advantage: Guarantees 100% employee retention; Disadvantage: Increases spending on international luxury cruise trips.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="25_transactional_leadership_advantages_disadvantages",
        title="Synthesizing Advantages and Disadvantages of Transactional Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Advantages: workers have absolute clarity on targets, and incentives drive efficiency. "
            "Disadvantages: employees can feel demoralized by punishments; constant monitoring is exhausting for managers; "
            "and teamwork suffers when individuals compete selfishly for individual incentives."
        ),
        hints=[
            "On the upside: clear targets and rewarding performance.",
            "On the downside: punitive stress, micromanagement, and compromised teamwork.",
            "Identify the balanced pair of clear incentives versus stress and compromised teamwork.",
        ],
        diagram_svg=svg,
        misconception_tags=["transactional_tradeoffs_confusion", "incentive_vs_stress_balance"],
        difficulty="hard",
    )


# ---------------------------------------------------------------------------
# Registry Map for Subskills 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_meaning_of_management": build_01_meaning_of_management,
    "02_meaning_of_leadership": build_02_meaning_of_leadership,
    "03_management_vs_leadership_core_focus": build_03_management_vs_leadership_core_focus,
    "04_management_vs_leadership_authority_vs_influence": build_04_management_vs_leadership_authority_vs_influence,
    "05_management_vs_leadership_process_vs_creativity": build_05_management_vs_leadership_process_vs_creativity,
    "06_management_vs_leadership_control_vs_empowerment": build_06_management_vs_leadership_control_vs_empowerment,
    "07_democratic_leadership_definition_mechanics": build_07_democratic_leadership_definition_mechanics,
    "08_democratic_leadership_workplace_application": build_08_democratic_leadership_workplace_application,
    "09_democratic_leadership_advantages": build_09_democratic_leadership_advantages,
    "10_democratic_leadership_disadvantages": build_10_democratic_leadership_disadvantages,
    "11_autocratic_leadership_definition_mechanics": build_11_autocratic_leadership_definition_mechanics,
    "12_autocratic_leadership_workplace_application": build_12_autocratic_leadership_workplace_application,
    "13_autocratic_leadership_advantages": build_13_autocratic_leadership_advantages,
    "14_autocratic_leadership_disadvantages": build_14_autocratic_leadership_disadvantages,
    "15_laissez_faire_leadership_definition_mechanics": build_15_laissez_faire_leadership_definition_mechanics,
    "16_laissez_faire_leadership_workplace_application": build_16_laissez_faire_leadership_workplace_application,
    "17_laissez_faire_leadership_advantages": build_17_laissez_faire_leadership_advantages,
    "18_laissez_faire_leadership_disadvantages": build_18_laissez_faire_leadership_disadvantages,
    "19_charismatic_leadership_definition_mechanics": build_19_charismatic_leadership_definition_mechanics,
    "20_charismatic_leadership_workplace_application": build_20_charismatic_leadership_workplace_application,
    "21_charismatic_leadership_advantages": build_21_charismatic_leadership_advantages,
    "22_charismatic_leadership_disadvantages": build_22_charismatic_leadership_disadvantages,
    "23_transactional_leadership_definition_mechanics": build_23_transactional_leadership_definition_mechanics,
    "24_transactional_leadership_workplace_application": build_24_transactional_leadership_workplace_application,
    "25_transactional_leadership_advantages_disadvantages": build_25_transactional_leadership_advantages_disadvantages,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

"""Grade 12 Business Studies - Term 2 - Topic 8: Management & leadership.
Archetype Builders 26 to 50.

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
# Archetypes 26 to 50 Builders
# ---------------------------------------------------------------------------

def build_26_situational_leadership_theory_principles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_situational_leadership_grid_svg(seed)

    prompt = (
        f"At {sc['name']}, {sc['executive']} uses different leadership styles depending on whether the task involves "
        f"routine assembly, an emergency plant shutdown, or high-level strategic research. "
        f"Which core principle of Situational Leadership Theory explains this approach?"
    )
    options = [
        "Effective leaders analyse the prevailing workplace circumstances and adapt their leadership style to match the specific situation and follower maturity level.",
        "Leaders must strictly maintain the identical leadership style across all departments regardless of operational circumstances.",
        "Followers determine corporate strategy by voting on executive appointments at the end of every work week.",
        "Leadership effectiveness depends exclusively on the physical height and vocal volume of the supervising manager.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="26_situational_leadership_theory_principles",
        title="Principles of Situational Leadership Theory",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Situational leadership theory posits that there is no single best leadership style. "
            "Effective leaders assess the operational situation, task complexity, and employee competence/commitment (maturity level), "
            "and flexibly adapt their style to achieve optimal organizational outcomes."
        ),
        hints=[
            "No single style fits every circumstance.",
            "The leader assesses the situation and adapts their behavior accordingly.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["situational_theory_confusion", "one_size_fits_all_fallacy"],
        difficulty="medium",
    )


def build_27_situational_leadership_theory_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_situational_leadership_grid_svg(seed)

    prompt = (
        f"While {sc['executive']} successfully adapts styles across {sc['name']}, some employees complain about "
        f"perceived inconsistencies in managerial behavior. What is a recognized risk or disadvantage of the situational leadership theory?"
    )
    options = [
        "Employees may perceive the leader as inconsistent, unpredictable, or unfair if different styles are applied to different individuals or situations.",
        "The company is automatically barred from applying for public sector procurement tenders in South Africa.",
        "The theory requires managers to surrender their monthly salaries to employee training trusts.",
        "It eliminates all formal employment contracts under the Basic Conditions of Employment Act.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="27_situational_leadership_theory_impact",
        title="Impact and Perceived Inconsistency in Situational Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "While situational leadership provides operational agility, a recognized disadvantage is that employees "
            "may view changing styles as inconsistency, favoritism, or lack of firm principles if the leader does not clearly "
            "communicate the rationale for different approaches."
        ),
        hints=[
            "What happens if a leader is directive with one group and hands-off with another?",
            "Workers might see this variance as inconsistency or favoritism.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["situational_impact_misconception", "perceived_inconsistency_risk"],
        difficulty="medium",
    )


def build_28_transformational_leadership_theory_principles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Charismatic")

    prompt = (
        f"When {sc['name']} faced complete industry digitalization, {sc['executive']} championed a radical "
        f"restructuring, using clear communication, passion, and personal example to convince employees to embrace the future. "
        f"Which leadership theory is being demonstrated, and when is it most effective?"
    )
    options = [
        "Transformational (transitional) leadership theory; best applied during periods of drastic, radical organizational change to shift employee mindsets toward a long-term vision.",
        "Transactional leadership theory; best applied when fine-tuning unchanged assembly-line speed by 1% through piece-rate fines.",
        "Autocratic leadership theory; best applied when firing the entire workforce without notice.",
        "Laissez-faire leadership theory; best applied when top management goes on permanent sabbatical during a merger.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="28_transformational_leadership_theory_principles",
        title="Principles of Transformational (Transitional) Leadership Theory",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Transformational (transitional) leadership is adopted during periods of radical organizational transformation. "
            "The leader uses strategic vision, passion, and strong interpersonal communication to inspire employees to accept "
            "major structural shifts and transcend self-interest for the organization's future."
        ),
        hints=[
            "Key term: 'transformational' or 'transitional'.",
            "Most relevant during periods of radical change and structural reorganization.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["transformational_theory_confusion", "radical_change_leadership"],
        difficulty="medium",
    )


def build_29_transformational_leadership_theory_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Charismatic")

    prompt = (
        f"The transformation program at {sc['name']} has energized the workforce, but after 18 months of continuous "
        f"restructuring, some employees report high stress. What represents an authentic evaluation of the impact of transformational leadership?"
    )
    options = [
        "Positively, workers take greater ownership of goals and embrace innovation; negatively, continuous radical change can cause employee fatigue and stress.",
        "Positively, it eliminates all financial production costs; negatively, it requires closing all physical retail branches.",
        "Positively, no manager ever has to work overtime; negatively, employees refuse to speak to the managing director.",
        "Positively, it guarantees permanent monopoly status; negatively, it replaces corporate dividends with charitable donations.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="29_transformational_leadership_theory_impact",
        title="Evaluating the Impact and Challenges of Transformational Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Transformational leadership drives high motivation, ownership, and innovation, but prolonged radical change "
            "can lead to 'change fatigue', anxiety, and stress among employees if not balanced with periods of consolidation."
        ),
        hints=[
            "Transformational leadership achieves high motivation and visionary buy-in.",
            "However, constant upheaval and high performance demands can trigger burnout.",
            "Identify the balanced evaluation: worker ownership versus change fatigue and stress.",
        ],
        diagram_svg=svg,
        misconception_tags=["transformational_impact_misconception", "change_fatigue_tradeoff"],
        difficulty="hard",
    )


def build_30_leaders_and_followers_theory_dynamics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed)

    prompt = (
        f"The training academy at {sc['name']} introduces the 'Leaders and Followers' leadership theory. "
        f"Which statement describes the core dynamic of this theory under standard South African principles guidelines?"
    )
    options = [
        "There is a reciprocal relationship where leaders guide by example and provide incentives, while followers execute instructions, collaborate, and accept accountability for targets.",
        "Followers act as independent contractors who are legally exempt from obeying managerial instructions.",
        "Leaders perform all manual physical labor while followers sit in executive boardrooms.",
        "The relationship is purely adversarial and managed entirely through the Commission for Conciliation, Mediation and Arbitration (CCMA).",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="30_leaders_and_followers_theory_dynamics",
        title="Dynamics of Leaders and Followers Theory",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The Leaders and Followers theory emphasizes that leadership is an interactive relationship. "
            "Leaders guide, inspire, lead by example, and support innovation, while followers respect instructions, "
            "take responsibility for outcomes, and collectively work toward organizational goals."
        ),
        hints=[
            "Leadership cannot exist without willing followers.",
            "The relationship is reciprocal: leaders inspire and set examples; followers execute and take accountability.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["leaders_followers_dynamics_error", "reciprocal_leadership_relation"],
        difficulty="medium",
    )


def build_31_leaders_and_followers_theory_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed)

    prompt = (
        f"When examining the impact of the Leaders and Followers theory at {sc['name']}, what potential drawback "
        f"must management guard against when followers become overly submissive?"
    )
    options = [
        "Innovation and independent creativity can be stifled if followers simply follow the leader passively without critically evaluating instructions.",
        "Workers will spontaneously establish duplicate rival companies using company machinery.",
        "The leader will be legally removed by the Companies and Intellectual Property Commission (CIPC).",
        "Followers will demand that executive meetings be broadcast live on national television.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="31_leaders_and_followers_theory_impact",
        title="Impact and Critical Thinking in Leaders and Followers Theory",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A key curriculum point under Leaders and Followers theory is that if followers become too compliant, "
            "their own creativity and initiative are stifled as they merely wait for instructions rather than offering proactive solutions."
        ),
        hints=[
            "What happens if followers only do what they are told and never speak up?",
            "Passive compliance kills creative problem-solving.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["followers_passivity_risk", "creativity_stifling_pitfall"],
        difficulty="medium",
    )


def build_32_personal_attitude_leadership_potential(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed, emphasis="leadership")

    prompt = (
        f"In executive coaching sessions at {sc['name']}, mentors stress that a leader's mental state directly "
        f"determines organizational success. How does a positive personal attitude influence leadership potential?"
    )
    options = [
        "A positive personal attitude releases latent leadership potential, inspires self-confidence, and enables leaders to persevere through severe business challenges.",
        "A positive attitude allows a leader to run a business without any accounting controls or operational staff.",
        "It guarantees that a company will never experience any equipment breakdowns or market recessions.",
        "It entitles the leader to violate corporate tax laws with complete immunity.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="32_personal_attitude_leadership_potential",
        title="Role of Personal Attitude in Unlocking Leadership Potential",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "South African National Curriculum Standards explicitly notes that a positive attitude releases leadership potential. "
            "A leader's good attitude influences success, gives confidence, enables resilience in the face of setbacks, "
            "and sets the tone for employee commitment."
        ),
        hints=[
            "Attitude shapes mindset and capability.",
            "A positive attitude releases latent potential and drives resilience.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["personal_attitude_role_confusion", "leadership_potential_unlocking"],
        difficulty="easy",
    )


def build_33_personal_attitude_modelling_behaviour(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed, emphasis="leadership")

    prompt = (
        f"{sc['executive']} arrives promptly at 06:45 each morning at {sc['name']}, treats all workers with dignity, "
        f"and rigorously follows factory safety standards. Which principle of personal attitude in leadership does this embody?"
    )
    options = [
        "Leaders must model the positive behaviour, punctuality, and ethical values that they expect their team members to demonstrate.",
        "Leaders should deliberately violate safety rules to demonstrate their hierarchical superiority over factory workers.",
        "Leaders must avoid showing any personal emotion or enthusiasm to keep employees fearful.",
        "Leaders should never perform any visible actions at work to maintain an aura of mystery.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="33_personal_attitude_modelling_behaviour",
        title="Modelling Exemplary Behaviour and Professionalism",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A central tenet of leadership in CAPS Business Studies is that leaders should model the behaviour "
            "they want to see in team members. Exemplifying integrity, punctuality, and dedication sets a powerful standard that employees emulate."
        ),
        hints=[
            "Actions speak louder than words in leadership.",
            "Great leaders 'walk the talk' and demonstrate the standards they demand from others.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["modelling_behaviour_confusion", "exemplary_conduct_standard"],
        difficulty="easy",
    )


def build_34_personal_attitude_adversity_resilience(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed, emphasis="leadership")

    prompt = (
        f"When unexpected supply chain disruptions halted exports at {sc['name']}, {sc['executive']} remained calm, "
        f"reassured staff, and focused energy on alternative domestic distribution channels. "
        f"How does a positive personal attitude assist leaders during business adversity?"
    )
    options = [
        "It fosters resilience, enabling leaders to stay focused on the task and discover constructive solutions regardless of difficulties or obstacles.",
        "It magically convinces international suppliers to deliver raw materials free of charge.",
        "It absolves the managing director from having to communicate with the company board of directors.",
        "It forces competitors to voluntarily shut down their rival factories.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="34_personal_attitude_adversity_resilience",
        title="Resilience and Tenacity in the Face of Business Adversity",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "As highlighted in the South African National Curriculum Standards, a positive attitude is critical for good leadership because "
            "effective leaders stay with the task regardless of difficulties or challenges, turning obstacles into learning and growth opportunities."
        ),
        hints=[
            "Adversity tests a leader's character.",
            "A constructive attitude sustains focus and problem-solving under pressure.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["adversity_resilience_confusion", "tenacity_in_leadership"],
        difficulty="medium",
    )


def build_35_personal_attitude_team_dynamics_climate(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed, emphasis="leadership")

    prompt = (
        f"A human resources survey at {sc['name']} revealed that the enthusiasm and optimism displayed by {sc['executive']} "
        f"significantly raised departmental morale and reduced workplace tension. "
        f"Why is a leader's personal attitude considered contagious in team dynamics?"
    )
    options = [
        "A leader's attitude sets the workplace atmosphere and emotional tone, directly shaping team members' thoughts, motivation, and collective commitment.",
        "Because South African labor law mandates that employees copy their supervisor's facial expressions.",
        "A positive attitude permanently eliminates the need for paying salaries or employee benefits.",
        "It allows team members to bypass all quality control testing without consequence.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="35_personal_attitude_team_dynamics_climate",
        title="Creating a Positive Team Climate Through Personal Attitude",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The South African National Curriculum Standards emphasizes that great leaders understand that the right attitude sets the right atmosphere. "
            "A leader's attitude influences employees' thoughts and behaviors; enthusiasm produces confidence and fosters a productive team climate."
        ),
        hints=[
            "The leader's attitude sets the tone for the entire team.",
            "Enthusiasm and optimism inspire confidence and lift team morale.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["team_climate_attitude_link", "contagious_enthusiasm_effect"],
        difficulty="medium",
    )


def build_36_scenario_identification_democratic_style(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Democratic")

    prompt = (
        f"Scenario Analysis: '{sc['executive']} of {sc['name']} gathers departmental heads and experienced artisans "
        f"to brainstorm ways to {sc['democratic_trigger']}. After active debate where all inputs are evaluated, "
        f"a consensus plan is adopted.' Identify the leadership style demonstrated and its curriculum justification."
    )
    options = [
        "Democratic leadership style; justified because employees are invited to be part of the decision-making process and their expertise is actively utilized.",
        "Autocratic leadership style; justified because the executive called a meeting in person.",
        "Laissez-faire leadership style; justified because the executive left the country during the meeting.",
        "Transactional leadership style; justified because no cash payments were made during the brainstorming session.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="36_scenario_identification_democratic_style",
        title="Scenario Diagnosis: Democratic Leadership Style",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The scenario clearly demonstrates the democratic style: employees participate in decision-making, "
            "their expertise is respected, and decisions are reached through consensus and collective input."
        ),
        hints=[
            "Look at the evidence: consulting employees, debating options, and reaching consensus.",
            "This is textbook democratic / participative leadership.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["scenario_diagnosis_error", "democratic_evidence_recognition"],
        difficulty="medium",
    )


def build_37_scenario_identification_autocratic_style(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Autocratic")

    prompt = (
        f"Scenario Analysis: '{sc['executive']} arrives at the facility following {sc['autocratic_trigger']}. "
        f"Without asking for opinions, the leader firmly commands all supervisors to shut main valves and execute "
        f"the emergency evacuation protocol immediately.' Identify the leadership style demonstrated and its validity."
    )
    options = [
        "Autocratic leadership style; justified because the leader makes unilateral decisions and gives direct orders, which is vital during an emergency.",
        "Laissez-faire leadership style; justified because supervisors are permitted to walk to the exit gates.",
        "Democratic leadership style; justified because workers are evacuated together as a group.",
        "Charismatic leadership style; justified because the emergency sirens have an exciting rhythm.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="37_scenario_identification_autocratic_style",
        title="Scenario Diagnosis: Autocratic Leadership in Emergencies",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The unilateral, top-down commands issued during an urgent crisis exemplify autocratic leadership. "
            "In emergencies, autocratic decision-making is necessary to save lives and prevent destruction."
        ),
        hints=[
            "Unilateral orders with zero consultation during an emergency.",
            "This is the textbook application of the autocratic style.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["scenario_diagnosis_error", "autocratic_crisis_justification"],
        difficulty="medium",
    )


def build_38_scenario_identification_laissez_faire_style(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Laissez-Faire")

    prompt = (
        f"Scenario Analysis: 'At {sc['name']}, {sc['executive']} grants full autonomy to {sc['laissez_faire_trigger']}. "
        f"The leader establishes high-level objectives but leaves day-to-day experimental designs and methodologies entirely "
        f"to their professional discretion.' Identify the leadership style and motivation."
    )
    options = [
        "Laissez-faire leadership style; motivated by trusting highly experienced and qualified specialists to make independent professional decisions.",
        "Autocratic leadership style; motivated by issuing minute-by-minute commands to the scientists.",
        "Transactional leadership style; motivated by docking pay for every failed scientific hypothesis.",
        "Democratic leadership style; motivated by forcing factory workers to vote on chemical laboratory molecular structures.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="38_scenario_identification_laissez_faire_style",
        title="Scenario Diagnosis: Laissez-Faire Leadership in Specialist Units",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The scenario illustrates laissez-faire (free-reign) leadership: the leader delegates authority to trusted, "
            "highly qualified specialists, allowing them independence to innovate without routine interference."
        ),
        hints=[
            "Notice the granting of full operational autonomy to qualified specialists.",
            "This hands-off delegation defines laissez-faire.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["scenario_diagnosis_error", "laissez_faire_evidence_recognition"],
        difficulty="medium",
    )


def build_39_scenario_identification_charismatic_style(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Charismatic")

    prompt = (
        f"Scenario Analysis: 'Following an industry slump, {sc['executive']} at {sc['name']} holds a series of town-hall "
        f"addresses. With magnetic charm, deep empathy, and infectious enthusiasm, the executive restores faith in the company's "
        f"future and motivates employees to voluntarily commit to overtime.' Which style is evident?"
    )
    options = [
        "Charismatic leadership style; the leader leverages personal magnetism, charm, and emotional inspiration to uplift morale and influence behavior.",
        "Autocratic leadership style; the leader forced employees to sign overtime pledges under threat of police arrest.",
        "Transactional leadership style; the leader offered no vision and merely reduced hourly wage rates.",
        "Laissez-faire leadership style; the leader stayed at home and sent an automated computer email.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="39_scenario_identification_charismatic_style",
        title="Scenario Diagnosis: Charismatic Leadership and Inspiration",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The evidence of magnetic charm, personal passion, and emotional uplift that restores confidence and voluntary commitment "
            "identifies charismatic leadership according to South African Business Studies standards."
        ),
        hints=[
            "Personal magnetism, charm, and emotional appeal to restore morale.",
            "Charisma engages the heart and instills collective belief.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["scenario_diagnosis_error", "charismatic_evidence_recognition"],
        difficulty="medium",
    )


def build_40_scenario_identification_transactional_style(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Transactional")

    prompt = (
        f"Scenario Analysis: 'To achieve {sc['transactional_trigger']} at {sc['name']}, management announces that staff "
        f"achieving the target will receive a 25% performance bonus, while shifts that lag behind will forfeit quarterly incentives "
        f"and undergo formal disciplinary reviews.' Which leadership style is this?"
    )
    options = [
        "Transactional leadership style; characterized by a structured system of contingent rewards (bonuses) and punishments to achieve specific targets.",
        "Democratic leadership style; characterized by employee brainstorming forums and open discussion.",
        "Transformational leadership theory; characterized by spiritual personal reinvention without financial metrics.",
        "Laissez-faire leadership style; characterized by total employee freedom to ignore production schedules.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="40_scenario_identification_transactional_style",
        title="Scenario Diagnosis: Transactional Leadership Mechanics",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The structured link between specific output targets, financial bonuses (rewards), and disciplinary penalties (punishments) "
            "is the hallmark of transactional leadership."
        ),
        hints=[
            "Clear contingent rewards for hitting quotas and penalties for falling short.",
            "Work performance treated as a transaction.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["scenario_diagnosis_error", "transactional_evidence_recognition"],
        difficulty="medium",
    )


def build_41_scenario_identification_situational_theory(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_situational_leadership_grid_svg(seed)

    prompt = (
        f"Scenario Analysis: '{sc['executive']} uses autocratic commands during an emergency chemical leak, "
        f"collaborates democratically with senior engineers when planning new equipment, and leaves the research chemists "
        f"to work using a laissez-faire style.' Which leadership theory explains this multifaceted approach?"
    )
    options = [
        "Situational leadership theory; the leader analyzes different workplace contexts and applies the specific leadership style best suited to each situation.",
        "Great Man theory; the leader believes they were genetically predestined to rule over other humans.",
        "Bureaucratic leadership theory; the leader strictly adheres to a single government gazette regulation.",
        "Laissez-faire theory; the leader has no interest in business results.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="41_scenario_identification_situational_theory",
        title="Scenario Diagnosis: Situational Leadership Theory",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Adapting between autocratic, democratic, and laissez-faire styles based on the specific operational situation, "
            "urgency, and employee capability is the definitive application of Situational Leadership Theory."
        ),
        hints=[
            "Notice how the leader shifts styles depending on the situation and team.",
            "Different styles for different conditions = Situational Leadership Theory.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["theory_identification_error", "situational_adaptation_recognition"],
        difficulty="medium",
    )


def build_42_scenario_identification_transformational_theory(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Charismatic")

    prompt = (
        f"Scenario Analysis: 'During a radical shift from fossil fuels to renewable energy at {sc['name']}, {sc['executive']} "
        f"held workshops to articulate a 10-year sustainable vision, inspired employees to retrain in green technologies, "
        f"and transformed the organizational culture.' Which leadership theory is represented?"
    )
    options = [
        "Transformational (transitional) leadership theory; the leader guides the organization through radical change by inspiring vision, building trust, and transforming mindsets.",
        "Transactional leadership theory; the leader docked workers' salaries for asking questions about solar power.",
        "Autocratic leadership theory; the leader instructed workers to ignore all environmental laws.",
        "Laissez-faire theory; the leader delegated the energy transition to junior interns.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="42_scenario_identification_transformational_theory",
        title="Scenario Diagnosis: Transformational (Transitional) Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Guiding an entire organization through systemic, radical change by articulating a shared future vision, "
            "inspiring retraining, and transforming corporate culture demonstrates Transformational (Transitional) Leadership Theory."
        ),
        hints=[
            "Radical organizational change + shared vision + cultural transformation.",
            "This is transformational / transitional leadership theory in action.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["theory_identification_error", "transformational_evidence_recognition"],
        difficulty="medium",
    )


def build_43_comparative_matrix_democratic_vs_autocratic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_leadership_styles_spectrum_svg(seed)

    prompt = (
        f"In a comparative essay question, candidates must contrast the democratic leadership style with the autocratic "
        f"leadership style. Which statement provides an accurate tabular distinction under standard South African principles criteria?"
    )
    options = [
        "Democratic: Invites employees to participate in decision-making and is people-oriented; Autocratic: Takes decisions unilaterally and is task-oriented.",
        "Democratic: Completely eliminates the role of the manager; Autocratic: Requires all decisions to be voted on by shop stewards.",
        "Democratic: Is solely effective during factory fire evacuations; Autocratic: Is only used in luxury boutique hotels.",
        "Democratic: Guarantees immediate decision-making; Autocratic: Causes endless consensus meetings and delays.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="43_comparative_matrix_democratic_vs_autocratic",
        title="Comparative Contrast: Democratic vs Autocratic Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A standard CAPS distinction: Democratic leaders invite employee participation, foster open communication, "
            "and are people-oriented; Autocratic leaders make decisions alone, give direct instructions, and are task-oriented."
        ),
        hints=[
            "Democratic = participative, people-oriented, collaborative.",
            "Autocratic = unilateral, task-oriented, directive.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["comparative_contrast_confusion", "democratic_vs_autocratic_matrix"],
        difficulty="hard",
    )


def build_44_comparative_matrix_laissez_faire_vs_transactional(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_leadership_styles_spectrum_svg(seed)

    prompt = (
        f"How does the laissez-faire leadership style differ fundamentally from the transactional leadership style "
        f"in terms of managerial intervention and employee motivation?"
    )
    options = [
        "Laissez-faire delegates authority and relies on internal specialist competence; Transactional maintains active control through external performance incentives and penalties.",
        "Laissez-faire micro-manages every single minute of work; Transactional offers workers complete freedom without any goals.",
        "Laissez-faire is only applied in military combat; Transactional is only applied in preschool kindergartens.",
        "Laissez-faire forces workers to sign disciplinary confessions; Transactional abolishes all money payments.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="44_comparative_matrix_laissez_faire_vs_transactional",
        title="Comparative Contrast: Laissez-Faire vs Transactional Leadership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Laissez-faire minimizes managerial intervention by trusting qualified employees with decision-making autonomy. "
            "In contrast, transactional leadership actively intervenes to monitor performance metrics and administers contingent rewards and punishments."
        ),
        hints=[
            "Laissez-faire is hands-off delegation.",
            "Transactional is hands-on contract monitoring with bonuses and penalties.",
            "Identify the option contrasting delegated autonomy with active incentive/penalty control.",
        ],
        diagram_svg=svg,
        misconception_tags=["comparative_contrast_confusion", "autonomy_vs_incentive_control"],
        difficulty="hard",
    )


def build_45_comparative_matrix_charismatic_vs_transformational(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Charismatic")

    prompt = (
        f"Business analysts often distinguish between a charismatic leader and a transformational leader. "
        f"What is the key difference between these two leadership concepts in CAPS Business Studies?"
    )
    options = [
        "Charismatic leadership is a style relying on personal magnetism and charm to inspire; Transformational leadership is a broader theory focused on guiding systemic organizational change and empowering followers.",
        "Charismatic leadership is exclusively for political parties; Transformational leadership is exclusively for sports clubs.",
        "Charismatic leaders never speak to employees; Transformational leaders rely solely on financial bribes.",
        "Charismatic leaders are always autocratic; Transformational leaders are always laissez-faire.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="45_comparative_matrix_charismatic_vs_transformational",
        title="Comparative Contrast: Charismatic Style vs Transformational Theory",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "While both inspire employees, charismatic leadership is a style that centers on the leader's personal charm "
            "and emotional appeal. Transformational leadership is a strategic theory focused on systemic change, organizational restructuring, "
            "and empowering followers to lead future initiatives."
        ),
        hints=[
            "Charisma is personal magnetism and charm (a style).",
            "Transformational is institutional change, empowerment, and strategic transition (a theory).",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["charismatic_vs_transformational_confusion", "style_vs_theory_distinction"],
        difficulty="hard",
    )


def build_46_crisis_management_leadership_selection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Autocratic")

    prompt = (
        f"A major crisis strikes {sc['name']}: {sc['autocratic_trigger']}. As the senior consultant, which leadership "
        f"style must you recommend that {sc['executive']} deploy immediately, and what is the justification?"
    )
    options = [
        "Autocratic leadership style; justified because immediate, non-negotiable directive commands prevent confusion and protect life and property without fatal meeting delays.",
        "Democratic leadership style; justified because taking an employee vote ensures equal democratic representation during a fire.",
        "Laissez-faire leadership style; justified because each worker should individually choose their preferred exit route.",
        "Transactional leadership style; justified because offering cash bonuses to the fastest evacuees encourages competition.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="46_crisis_management_leadership_selection",
        title="Selecting and Justifying Leadership During Crisis Situations",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "In emergencies, life and property are at stake. The autocratic style is universally prescribed by CAPS "
            "because the leader must make rapid, authoritative decisions that brook no hesitation or discussion."
        ),
        hints=[
            "When danger is imminent, consensus debates can be fatal.",
            "Decisive, top-down commands are essential to save lives.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["crisis_selection_mismatch", "emergency_protocol_justification"],
        difficulty="medium",
    )


def build_47_innovation_rd_leadership_selection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Democratic")

    prompt = (
        f"The executive board of {sc['name']} allocates capital to launch an advanced new product research laboratory "
        f"staffed by leading industrial scientists. Which leadership style should be adopted to maximize innovation and scientific breakthrough?"
    )
    options = [
        "Laissez-faire or democratic leadership; justified because trusted, highly qualified experts thrive when granted autonomy and collaborative input to explore creative solutions.",
        "Strict autocratic leadership; justified because the managing director should personally dictate every laboratory test tube measurement.",
        "Paternalistic dictatorship; justified because scientists should not be allowed to form opinions.",
        "Transactional piece-rate leadership; justified because scientists should be penalized financially for every failed experiment.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="47_innovation_rd_leadership_selection",
        title="Selecting and Justifying Leadership for Innovation and R&D",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Scientific and creative experts need autonomy and intellectual freedom. Laissez-faire or participative (democratic) "
            "leadership provides the environment for deep experimentation without stifling micromanagement."
        ),
        hints=[
            "High-skill R&D specialists perform best with trust and autonomy.",
            "Micromanagement destroys scientific creativity.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["rd_leadership_selection_error", "expert_autonomy_matching"],
        difficulty="medium",
    )


def build_48_routine_operations_leadership_selection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_leadership_styles_spectrum_svg(seed, highlight_style="Transactional")

    prompt = (
        f"At {sc['name']}, the logistics center needs to pack and dispatch {sc['transactional_trigger']}. "
        f"The operational processes are standardized and targets are quantitative. Which leadership approach is most effective?"
    )
    options = [
        "Transactional leadership; justified because clear short-term performance targets combined with tangible completion incentives motivate workers to maximize output under pressure.",
        "Laissez-faire leadership; justified because workers should decide whether or not to dispatch the orders next month.",
        "Charismatic speeches without any financial bonuses; justified because workers prefer verbal compliments over earned income.",
        "Democratic consensus forums; justified because discussing the history of transport will help trucks load themselves.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="48_routine_operations_leadership_selection",
        title="Selecting Leadership for Deadline-Driven Routine Operations",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "When targets are measurable, tasks are standardized, and short-term deadlines must be achieved under pressure, "
            "transactional leadership effectively aligns worker effort with business goals through structured incentives."
        ),
        hints=[
            "Quantitative deadlines + standardized processes + pressure.",
            "Transactional leadership provides clear targets linked to performance rewards.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["operations_leadership_selection_error", "transactional_fit_justification"],
        difficulty="medium",
    )


def build_49_leadership_evaluation_multi_style_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_situational_leadership_grid_svg(seed)

    prompt = (
        f"A 360-degree performance evaluation of {sc['executive']} at {sc['name']} reveals that the leader uses autocratic "
        f"commands during factory fire drills, transactional bonuses for sales staff, and democratic workshops for strategic roadmaps. "
        f"What is the most professional curriculum assessment of this executive's leadership capability?"
    )
    options = [
        "The executive demonstrates exemplary situational leadership agility, correctly matching leadership styles to task urgency, operational stability, and employee competence.",
        "The executive is incompetent because leaders are legally required to apply only one style throughout their entire corporate career.",
        "The executive should be dismissed for violating the Basic Conditions of Employment Act regarding managerial consistency.",
        "The executive is suffering from leadership fatigue and should delegate all executive duties to the shop stewards.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="49_leadership_evaluation_multi_style_synthesis",
        title="Evaluating Situational Leadership Agility and Synthesis",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Exemplary modern executives do not rely on a single rigid style. By applying Situational Leadership Theory, "
            "they evaluate environmental urgency, operational risk, and team readiness to deploy the most effective style for each context."
        ),
        hints=[
            "Flexibility across different operational contexts is the hallmark of effective leadership.",
            "Matching the style to the situation is the core of Situational Leadership Theory.",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["leadership_synthesis_evaluation", "situational_agility_recognition"],
        difficulty="hard",
    )


def build_50_master_management_leadership_capstone(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(LEADERSHIP_SCENARIOS)
    svg = build_management_vs_leadership_balance_svg(seed)

    prompt = (
        f"In preparing a Grade 12 Section C business essay on 'Management and Leadership' for {sc['name']}, "
        f"a candidate must synthesize management vs leadership, the five leadership styles, situational/transformational theories, "
        f"and personal attitude. Which comprehensive thesis statement best encapsulates South African National Curriculum Standards doctrine?"
    )
    options = [
        "Management provides structural order and task control, while leadership inspires human potential and strategic vision; successful enterprise sustainability requires situational style agility grounded in an ethical, positive personal attitude.",
        "Management is entirely obsolete in modern business, and enterprises should replace all managers with social media influencers.",
        "The autocratic leadership style is the only style permitted by South African law in industrial factories.",
        "Personal attitude has zero bearing on business success as long as automated machines are installed.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="50_master_management_leadership_capstone",
        title="Capstone Synthesis: Management, Leadership Styles, Theories, and Attitude",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The overarching doctrine of CAPS Grade 12 Business Studies is that management and leadership are complementary pillars. "
            "Management secures operational order and task achievement; leadership inspires people toward the vision. "
            "Achieving high performance demands situational style flexibility supported by an exemplary personal attitude."
        ),
        hints=[
            "Recall the Section C essay requirements (LASO layout, introduction, body, conclusion).",
            "Synthesize both complementary pillars: management (order/tasks) and leadership (vision/people).",
            "Contrast autocratic, democratic, laissez-faire, transactional, and transformational styles across situational contexts.",
        ],
        diagram_svg=svg,
        misconception_tags=["capstone_synthesis_error", "comprehensive_doctrine_integration"],
        difficulty="hard",
    )


# ---------------------------------------------------------------------------
# Registry Map for Subskills 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_situational_leadership_theory_principles": build_26_situational_leadership_theory_principles,
    "27_situational_leadership_theory_impact": build_27_situational_leadership_theory_impact,
    "28_transformational_leadership_theory_principles": build_28_transformational_leadership_theory_principles,
    "29_transformational_leadership_theory_impact": build_29_transformational_leadership_theory_impact,
    "30_leaders_and_followers_theory_dynamics": build_30_leaders_and_followers_theory_dynamics,
    "31_leaders_and_followers_theory_impact": build_31_leaders_and_followers_theory_impact,
    "32_personal_attitude_leadership_potential": build_32_personal_attitude_leadership_potential,
    "33_personal_attitude_modelling_behaviour": build_33_personal_attitude_modelling_behaviour,
    "34_personal_attitude_adversity_resilience": build_34_personal_attitude_adversity_resilience,
    "35_personal_attitude_team_dynamics_climate": build_35_personal_attitude_team_dynamics_climate,
    "36_scenario_identification_democratic_style": build_36_scenario_identification_democratic_style,
    "37_scenario_identification_autocratic_style": build_37_scenario_identification_autocratic_style,
    "38_scenario_identification_laissez_faire_style": build_38_scenario_identification_laissez_faire_style,
    "39_scenario_identification_charismatic_style": build_39_scenario_identification_charismatic_style,
    "40_scenario_identification_transactional_style": build_40_scenario_identification_transactional_style,
    "41_scenario_identification_situational_theory": build_41_scenario_identification_situational_theory,
    "42_scenario_identification_transformational_theory": build_42_scenario_identification_transformational_theory,
    "43_comparative_matrix_democratic_vs_autocratic": build_43_comparative_matrix_democratic_vs_autocratic,
    "44_comparative_matrix_laissez_faire_vs_transactional": build_44_comparative_matrix_laissez_faire_vs_transactional,
    "45_comparative_matrix_charismatic_vs_transformational": build_45_comparative_matrix_charismatic_vs_transformational,
    "46_crisis_management_leadership_selection": build_46_crisis_management_leadership_selection,
    "47_innovation_rd_leadership_selection": build_47_innovation_rd_leadership_selection,
    "48_routine_operations_leadership_selection": build_48_routine_operations_leadership_selection,
    "49_leadership_evaluation_multi_style_synthesis": build_49_leadership_evaluation_multi_style_synthesis,
    "50_master_management_leadership_capstone": build_50_master_management_leadership_capstone,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

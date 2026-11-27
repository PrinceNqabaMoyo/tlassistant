"""Grade 11 Business Studies Term 2 Topic 9: Stress, crisis and change management.
Archetypes 26 to 50: Crisis Recovery, Change Drivers, Globalisation, Kotter's 8 Steps, and Change Resistance.

Complies strictly with:
- 6-Pillar Generator Contract
- Strict deterministic seed logic (seed-varied questions & vector SVGs)
- Pure deterministic Python
- Zero meta-curriculum phrasing
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .stress_crisis_change_common import (
    ENTERPRISE_CRISIS_BANK,
    build_crisis_management_lifecycle_funnel_svg,
    build_kotters_8_steps_change_ladder_svg,
    build_stress_performance_yerkes_dodson_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Subskills 26 - 50
# ---------------------------------------------------------------------------

def q26_crisis_management_emergency_spokesperson_and_media(seed: int) -> Dict[str, Any]:
    """26: Evaluates the protocol of appointing a single media spokesperson to control communications during a crisis."""
    rng = random.Random(seed)
    subskill_id = "26_crisis_management_emergency_spokesperson_and_media"
    scenario = rng.choice(ENTERPRISE_CRISIS_BANK)

    correct = "Appointing a single authorized executive spokesperson to deliver verified, consistent updates to the press, preventing contradictory speculation."
    distractors = [
        "Encouraging all factory labourers to post unverified personal opinions and mobile videos on social media.",
        "Refusing all media contact permanently and unplugging all corporate telephone lines for six months.",
        "Issuing fictional statements denying that any emergency occurred despite visible smoke and emergency sirens.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"During the crisis at {scenario['company']}, why is it critical for executive {scenario['executive']} "
        f"to appoint a single designated spokesperson for all media briefings?"
    )
    explanation = (
        "In a crisis, fragmented communication fuels damaging rumours and panic. Designating a single trained corporate "
        "spokesperson ensures that only verified, accurate, and legally vetted information is released to journalists and "
        "the public, preserving corporate credibility and trust."
    )
    hints = [
        "What happens when five different employees give contradictory statements to reporters outside a burning factory?",
        "Why must public emergency statements come from a single verified, trained source?",
        "A single spokesperson delivers verified, unified information and stops contradictory rumours.",
    ]
    misconceptions = [
        "believing_allowing_any_employee_to_speak_to_journalists_enhances_corporate_transparency",
        "confusing_disciplined_crisis_communication_with_dishonest_cover_ups",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_crisis_management_lifecycle_funnel_svg(seed), "diagram_role": "context"},
    )


def q27_crisis_management_stakeholder_communication(seed: int) -> Dict[str, Any]:
    """27: Analyzes transparent communication with all key stakeholders: employees, customers, suppliers, and banks."""
    rng = random.Random(seed)
    subskill_id = "27_crisis_management_stakeholder_communication"
    scenario = ENTERPRISE_CRISIS_BANK[1]

    correct = "Providing prompt, honest briefings to affected clients, suppliers, financial institutions, and employees regarding operational impacts and recovery timelines."
    distractors = [
        "Concealing delivery delays from major freight customers until goods fail to arrive at destination ports.",
        "Instructing accounts payable staff to ignore all supplier telephone calls and emails during the crisis.",
        "Pretending that stranded refrigerated containers are moving normally while floodwaters continue to rise.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"When {scenario['crisis_event']} disrupts operations at {scenario['company']}, what stakeholder "
        f"communication strategy should management execute to retain commercial trust?"
    )
    explanation = (
        "Effective crisis governance demands transparency. Promptly briefing customers about shipment delays, reassuring "
        "suppliers and lenders about financial continuity, and informing employees about workplace safety demonstrates "
        "integrity, mitigates legal liability, and maintains crucial business relationships."
    )
    hints = [
        "How do major clients react when a supplier proactively warns them about emergency delivery delays?",
        "Does honest, timely communication with banks and suppliers preserve or destroy commercial trust?",
        "Proactive, honest briefings keep stakeholders informed of impacts and realistic recovery timelines.",
    ]
    misconceptions = [
        "assuming_concealing_bad_news_protects_business_reputation_better_than_honesty",
        "believing_only_shareholders_matter_during_an_emergency_crisis",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_crisis_management_lifecycle_funnel_svg(seed), "diagram_role": "context"},
    )


def q28_crisis_management_post_crisis_debriefing_and_evaluation(seed: int) -> Dict[str, Any]:
    """28: Evaluates post-crisis debriefing sessions, trauma counselling, and revising emergency protocols."""
    rng = random.Random(seed)
    subskill_id = "28_crisis_management_post_crisis_debriefing_and_evaluation"

    correct = "Conducting structured debriefing sessions with response teams, offering trauma counselling, evaluating emergency plan efficacy, and updating safety protocols."
    distractors = [
        "Immediately tearing up all safety files and pretending the emergency incident never took place.",
        "Penalizing traumatized employees who requested psychological support following the emergency.",
        "Dismissing all members of the health and safety committee to avoid discussing the root causes of the disaster.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Why is conducting post-crisis debriefing sessions and reviewing emergency procedures an indispensable "
        "final stage in crisis management?"
    )
    explanation = (
        "Post-crisis debriefing provides emotional closure and psychological trauma counselling for frontline staff. Crucially, "
        "it allows management to objectively assess what succeeded, what failed, identify unforeseen vulnerabilities, and "
        "amend emergency standard operating procedures (SOPs) to ensure the business is better prepared for future crises."
    )
    hints = [
        "What happens to staff who experienced traumatic danger if no debriefing or counselling is provided?",
        "How do organizations learn and improve their emergency plans after surviving a disaster?",
        "Debriefing provides psychological support, evaluates response performance, and improves safety protocols.",
    ]
    misconceptions = [
        "believing_a_crisis_ends_the_moment_the_fire_is_extinguished_without_need_for_review",
        "treating_debriefing_sessions_as_witch_hunts_to_assign_blame_rather_than_learning",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_crisis_management_lifecycle_funnel_svg(seed), "diagram_role": "context"},
    )


def q29_meaning_and_nature_of_organizational_change(seed: int) -> Dict[str, Any]:
    """29: Defines organizational change: transitioning people, processes, and culture from present to desired future state."""
    rng = random.Random(seed)
    subskill_id = "29_meaning_and_nature_of_organizational_change"

    correct = "A continuous process that transitions individuals, teams, and organizations from a current state to a desired future state to remain competitive."
    distractors = [
        "A rigid refusal to adopt new technology or update product lines over a fifty-year commercial lifespan.",
        "A temporary power surge that causes office air conditioners to turn off for five minutes.",
        "An informal employee rumor that has no bearing on actual business strategy or operations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which statement accurately defines the meaning and strategic nature of 'organizational change' in business?"
    )
    explanation = (
        "Organizational change is the structured process of shifting an enterprise, its workforce, technology, and operational "
        "methodologies from its present operational reality to an envisioned future state. Continuous adaptation is essential "
        "for businesses to meet shifting consumer expectations, technological disruption, and competitive market demands."
    )
    hints = [
        "What does change management move an organization from and towards?",
        "Is business change a one-off accident or an ongoing transition towards a desired future state?",
        "It is a structured transition from a current state to a desired future state to stay competitive.",
    ]
    misconceptions = [
        "believing_businesses_can_avoid_change_permanently_in_a_modern_economy",
        "confusing_spontaneous_chaos_with_managed_organizational_change",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q30_internal_causes_of_change_objectives_and_restructuring(seed: int) -> Dict[str, Any]:
    """30: Analyzes internal drivers of change: revised corporate objectives, restructuring, and new equipment."""
    rng = random.Random(seed)
    subskill_id = "30_internal_causes_of_change_objectives_and_restructuring"
    scenario = ENTERPRISE_CRISIS_BANK[2]

    correct = "Board revision of strategic objectives, departmental restructuring, and introducing automated equipment to improve operational efficiency."
    distractors = [
        "A sudden increase in the South African Reserve Bank repurchase (repo) interest rate.",
        "The promulgation of new national environmental waste disposal legislation by parliament.",
        "Global supply chain disruptions caused by geopolitical conflicts overseas.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"At {scenario['company']}, management embarks on {scenario['change_context']}. "
        f"Which factor represents an INTERNAL cause of organizational change in this scenario?"
    )
    explanation = (
        "Internal causes of change originate within the business under management control. Examples include altering core "
        "business objectives, restructuring departments, updating internal operational workflows, introducing new manufacturing "
        "equipment, and retraining staff."
    )
    hints = [
        "Look for factors that originate from INSIDE the business rather than outside from government or markets.",
        "Is revising corporate goals and restructuring departments internal or external?",
        "Internal drivers include board objectives, departmental restructuring, and new operational machinery.",
    ]
    misconceptions = [
        "confusing_internal_restructuring_with_external_macro_economic_shifts",
        "assuming_management_has_no_control_over_internal_strategic_goals",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q31_internal_causes_of_change_new_management_and_policies(seed: int) -> Dict[str, Any]:
    """31: Evaluates internal change caused by new executive leadership, management styles, and HR policies."""
    rng = random.Random(seed)
    subskill_id = "31_internal_causes_of_change_new_management_and_policies"

    correct = "The appointment of a new CEO or executive leadership team introducing revised performance cultures, reporting lines, and HR codes."
    distractors = [
        "Fluctuations in foreign currency exchange rates affecting imported packaging materials.",
        "The national unemployment rate rising due to macroeconomic recessionary pressures.",
        "A direct competitor opening a new discount retail branch across the street.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which event exemplifies an internal cause of change initiated by changes in corporate leadership?"
    )
    explanation = (
        "When an enterprise appoints a new Chief Executive Officer (CEO) or senior management team, leadership styles, "
        "strategic priorities, reporting hierarchies, and human resource policies undergo immediate transformation from within "
        "the micro-environment of the business."
    )
    hints = [
        "What changes inside a company when a new CEO is appointed by the board of directors?",
        "Does new leadership bring new operational rules and company culture from within?",
        "The appointment of a new CEO brings new reporting structures, culture, and internal policies.",
    ]
    misconceptions = [
        "confusing_competitor_retail_actions_with_internal_leadership_decisions",
        "believing_executive_appointments_have_zero_impact_on_daily_workplace_routines",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q32_external_causes_of_change_economic_and_legal_shifts(seed: int) -> Dict[str, Any]:
    """32: Analyzes external macro drivers: interest rates, tax laws, consumer inflation, and labour legislation."""
    rng = random.Random(seed)
    subskill_id = "32_external_causes_of_change_economic_and_legal_shifts"

    correct = "Shifts in external macroeconomic indicators (interest rates, fuel prices) and the enactment of new statutory labour or consumer protection laws."
    distractors = [
        "The internal decision by the warehouse supervisor to rearrange pallet shelving for faster forklift loading.",
        "A voluntary team-building braai organized by factory staff on a Friday afternoon.",
        "The introduction of a new brand logo designed by the in-house graphic artist.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which scenario represents an EXTERNAL cause of change that an enterprise must adapt to?"
    )
    explanation = (
        "External drivers of change originate in the macro-environment outside the direct control of the firm. Examples "
        "include interest rate hikes by the central bank, escalating inflation, amendments to the Labour Relations Act (LRA), "
        "or new corporate tax regulations that compel businesses to alter their cost structures."
    )
    hints = [
        "Identify changes coming from outside the business environment, such as legislation or interest rates.",
        "Can a business control the national repo rate or parliamentary laws?",
        "External causes stem from macroeconomic shifts, interest rates, and national legislation.",
    ]
    misconceptions = [
        "believing_businesses_can_dictate_national_interest_rates_or_statutes",
        "confusing_internal_warehouse_reorganization_with_macro_economic_pressures",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q33_external_causes_of_change_technological_and_market_forces(seed: int) -> Dict[str, Any]:
    """33: Evaluates market and technological forces: aggressive competitor pricing, disruptive tech, and changing consumer tastes."""
    rng = random.Random(seed)
    subskill_id = "33_external_causes_of_change_technological_and_market_forces"

    correct = "Disruptive industry technology (e-commerce, 4IR automation) and aggressive foreign competitors undercutting domestic market prices."
    distractors = [
        "An internal human resources directive mandating smart-casual dress code on Thursdays.",
        "A decision by the managing director to repaint administrative office walls from grey to blue.",
        "An internal employee sports committee scheduling Saturday morning netball fixtures.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How do market forces and global technological disruptions act as external drivers of corporate change?"
    )
    explanation = (
        "When market competitors introduce cheaper digital platforms or automated production, customer expectations shift. "
        "A business must either adapt its technologies and product offerings to match market innovations or face obsolescence "
        "and market share collapse."
    )
    hints = [
        "What happens to a traditional brick-and-mortar store when digital online competitors enter the market?",
        "Can a business survive if it ignores major technological advances introduced by competitors?",
        "Technological breakthroughs and competitive price pressures compel firms to modernize.",
    ]
    misconceptions = [
        "assuming_established_businesses_are_immune_to_digital_technological_disruption",
        "confusing_cosmetic_office_renovations_with_fundamental_market_driven_change",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q34_external_causes_of_change_social_and_political_factors(seed: int) -> Dict[str, Any]:
    """34: Analyzes socio-political drivers: community service delivery protests, urbanisation, and socio-economic shifts."""
    rng = random.Random(seed)
    subskill_id = "34_external_causes_of_change_social_and_political_factors"

    correct = "Shifting socio-economic demographics, community expectations regarding corporate social investment (CSI), and political policy reforms."
    distractors = [
        "The internal choice of coffee brand served in the executive boardroom kitchenette.",
        "An individual programmer upgrading their personal computer mouse at their own private expense.",
        "A routine fire alarm battery check conducted by the internal security guard.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which set of circumstances reflects socio-political factors driving external organizational change?"
    )
    explanation = (
        "Socio-political drivers include changing community demographics, urbanization, public pressure for equitable "
        "corporate employment practices, environmental stewardship, and shifts in government industrial development policies "
        "that demand responsive corporate citizenship."
    )
    hints = [
        "How do broader community needs, social movements, and political policies influence business operations?",
        "Are demographic shifts and community CSI expectations internal or external forces?",
        "Socio-political drivers encompass demographics, public expectations, and political policy shifts.",
    ]
    misconceptions = [
        "believing_businesses_can_operate_in_isolation_from_host_community_social_realities",
        "confusing_individual_worker_preferences_with_broad_societal_demographic_trends",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q35_major_change_retrenchment_mechanisms_and_impact(seed: int) -> Dict[str, Any]:
    """35: Evaluates retrenchment (LRA Section 189), operational reasons, severance packages, and survivor guilt."""
    rng = random.Random(seed)
    subskill_id = "35_major_change_retrenchment_mechanisms_and_impact"
    scenario = ENTERPRISE_CRISIS_BANK[4]

    correct = "Downsizing workforce due to operational or technological restructuring to cut payroll costs, requiring formal LRA Section 189 consultations."
    distractors = [
        "Dismissing a dishonest cashier on the spot for stealing cash without holding any disciplinary hearing.",
        "Promoting five senior sales representatives to regional directorships with double salaries.",
        "An employee deciding to resign voluntarily to travel the world for a gap year.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"At {scenario['company']}, management implements {scenario['change_context']}. "
        f"Under South African labour law, what defines the legal process and emotional impact of 'retrenchment'?"
    )
    explanation = (
        "Retrenchment is a 'no-fault' dismissal based on operational requirements (economic, technological, structural). "
        "Governed strictly by Section 189 of the Labour Relations Act, it requires prior consultation with trade unions, "
        "paying severance packages, and managing profound stress among both laid-off workers and remaining staff ('survivor guilt')."
    )
    hints = [
        "Is retrenchment due to employee misconduct or business operational/economic restructuring?",
        "What section of the Labour Relations Act governs lawful operational retrenchment consultations in South Africa?",
        "It is a no-fault operational downsizing under LRA Section 189 to reduce salary costs.",
    ]
    misconceptions = [
        "confusing_retrenchment_for_operational_reasons_with_dismissal_for_individual_misconduct",
        "believing_employers_can_retrench_staff_overnight_without_statutory_consultation",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q36_major_change_unemployment_socio_economic_impact(seed: int) -> Dict[str, Any]:
    """36: Analyzes the socio-economic impacts of unemployment on individuals, families, and consumer purchasing power."""
    rng = random.Random(seed)
    subskill_id = "36_major_change_unemployment_socio_economic_impact"

    correct = "Loss of personal income, heightened risk of depression and illness, eroding household living standards, and decreased national consumer demand."
    distractors = [
        "An immediate increase in luxury retail spending and a surge in residential property purchases.",
        "Elimination of all municipal crime rates and a permanent reduction in state social grant expenditures.",
        "A rapid rise in individual income tax contributions paid to the South African Revenue Service.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What are the profound socio-economic consequences when large-scale organizational changes trigger rising unemployment?"
    )
    explanation = (
        "Unemployment deprives individuals of income and dignity, leading to poverty, psychological depression, and "
        "deteriorating physical health. For the broader economy, it erodes disposable income, depresses retail consumer demand, "
        "and places heavier fiscal strain on national social security grant systems."
    )
    hints = [
        "How does losing a job affect an individual's mental health, family nutrition, and debt repayment ability?",
        "What happens to retail store sales when thousands of factory workers become unemployed?",
        "Unemployment causes loss of income, psychological depression, and shrinks consumer demand.",
    ]
    misconceptions = [
        "believing_unemployment_only_affects_the_individual_without_damaging_broader_business_sales",
        "assuming_unemployed_workers_can_instantly_find_equivalent_employment_in_a_sluggish_economy",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_stress_performance_yerkes_dodson_svg(seed), "diagram_role": "context"},
    )


def q37_major_change_globalisation_challenges(seed: int) -> Dict[str, Any]:
    """37: Evaluates globalisation challenges: intense foreign competition, currency volatility, and international standards."""
    rng = random.Random(seed)
    subskill_id = "37_major_change_globalisation_challenges"
    scenario = ENTERPRISE_CRISIS_BANK[3]

    correct = "Facing fierce competition from low-cost international manufacturers, volatile foreign exchange rates, and demanding global compliance standards."
    distractors = [
        "Complete insulation of domestic markets, preventing any foreign goods from entering South African borders.",
        "Guaranteed export subsidies from foreign governments that eliminate all shipping and logistics costs.",
        "An international treaty mandating that foreign competitors charge triple the price of South African goods.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['company']} experiences {scenario['change_context']}. "
        f"What operational challenge does 'globalisation' present to domestic South African manufacturers?"
    )
    explanation = (
        "Globalisation integrates world markets, exposing local producers to aggressive foreign competitors with cheaper "
        "labour or economies of scale. Local firms face currency volatility (ZAR exchange rate fluctuations), stricter "
        "international quality standards (ISO 9001), and pressure to innovate continuously."
    )
    hints = [
        "What happens when cheap imported goods enter South Africa and undercut local factory prices?",
        "What challenges arise when competing against multi-national corporations with massive capital scale?",
        "Firms face aggressive foreign price competition, currency volatility, and demanding global standards.",
    ]
    misconceptions = [
        "assuming_globalisation_only_benefits_large_multinationals_without_affecting_domestic_firms",
        "believing_local_tariffs_can_permanently_block_all_foreign_competition",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q38_major_change_affirmative_action_and_eea_compliance(seed: int) -> Dict[str, Any]:
    """38: Analyzes Affirmative Action under the Employment Equity Act (EEA): redressing inequality and managing transition."""
    rng = random.Random(seed)
    subskill_id = "38_major_change_affirmative_action_and_eea_compliance"
    scenario = ENTERPRISE_CRISIS_BANK[1]

    correct = "Statutory policy aimed at ensuring equitable demographic representation of designated groups (Black people, women, and persons with disabilities) in the workplace."
    distractors = [
        "A policy that automatically promotes the youngest employee in the firm regardless of qualifications or work performance.",
        "An agreement requiring all senior managers to surrender their private company shares to municipal mayors.",
        "A law mandating that all commercial companies dismiss 100% of their existing workforce every five years.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"At {scenario['company']}, {scenario['change_context']}. "
        f"What is the statutory objective of Affirmative Action in South African employment transformation?"
    )
    explanation = (
        "Affirmative Action is an interventionist measure mandated by the Employment Equity Act (EEA) No. 55 of 1998 "
        "to correct historical workplace imbalances. Its goal is to ensure equitable representation of designated groups "
        "(Africans, Coloureds, Indians, women, and persons with disabilities) across all occupational categories and levels."
    )
    hints = [
        "What groups are classified as 'designated groups' under the Employment Equity Act?",
        "Why was Affirmative Action introduced into South African labour legislation after 1994?",
        "It aims to ensure equitable workplace representation for designated groups to correct past inequalities.",
    ]
    misconceptions = [
        "believing_affirmative_action_means_appointing_unqualified_individuals_without_training",
        "confusing_affirmative_action_with_punitive_criminal_legislation",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q39_business_strategies_to_deal_with_globalisation(seed: int) -> Dict[str, Any]:
    """39: Formulates strategic interventions to capitalize on globalisation: digital upgrades, ISO standards, and export markets."""
    rng = random.Random(seed)
    subskill_id = "39_business_strategies_to_deal_with_globalisation"

    correct = "Upgrading digital IT infrastructure for e-commerce, adhering to international ISO quality standards, and exploring specialized niche export markets."
    distractors = [
        "Shutting down international internet connections and forbidding staff from answering overseas email inquiries.",
        "Reducing product quality to the lowest possible level to discourage foreign buyers from placing orders.",
        "Relying exclusively on obsolete manual filing cabinets to manage international shipping manifests.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which proactive business strategy enables a South African commercial enterprise to successfully navigate "
        "and compete under globalisation?"
    )
    explanation = (
        "To thrive globally, enterprises must invest in modern digital IT platforms for cross-border transactions, "
        "adopt internationally accredited quality benchmarks (such as ISO certifications), source cost-effective raw "
        "materials internationally, and target high-value overseas export markets."
    )
    hints = [
        "How can a South African firm convince European or Asian customers to purchase its products?",
        "What role do international ISO quality certifications and e-commerce platforms play in global trade?",
        "Digital upgrades, meeting international ISO standards, and targeting export niches ensure competitiveness.",
    ]
    misconceptions = [
        "believing_local_businesses_should_passively_wait_for_government_import_bans",
        "thinking_globalisation_only_threatens_businesses_without_offering_export_opportunities",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q40_business_strategies_to_deal_with_affirmative_action(seed: int) -> Dict[str, Any]:
    """40: Develops proactive strategies to implement Affirmative Action harmoniously: upskilling, mentorship, and transparent dialogue."""
    rng = random.Random(seed)
    subskill_id = "40_business_strategies_to_deal_with_affirmative_action"

    correct = "Investing in mentorship and skills development for designated employees, communicating equity goals transparently, and promoting diversity."
    distractors = [
        "Secretly appointing candidates without job descriptions and refusing to discuss employment equity with staff.",
        "Ignoring the Employment Equity Act entirely and paying heavy Department of Employment and Labour penalties.",
        "Firing all non-designated employees overnight to meet numerical targets without succession planning.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which management strategy should an enterprise adopt to implement Affirmative Action effectively while "
        "minimizing workplace resentment and division?"
    )
    explanation = (
        "Successful employment equity requires proactive capacity building: providing structured mentorship and skills "
        "development programmes for designated staff, communicating transformation goals transparently to all employees, "
        "and fostering an inclusive corporate culture that values diversity and recognizes merit."
    )
    hints = [
        "How does upskilling, mentorship, and transparent communication prevent resentment during equity appointments?",
        "Why is building the skills of designated employees better than superficial tokenism?",
        "Mentorship, transparent communication, and skills training build harmonious, compliant transformation.",
    ]
    misconceptions = [
        "assuming_affirmative_action_can_be_successful_without_investing_in_skills_training",
        "believing_keeping_employment_equity_plans_secret_prevents_workplace_friction",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q41_kotter_step_1_establish_sense_of_urgency(seed: int) -> Dict[str, Any]:
    """41: Evaluates Kotter's Step 1: Establishing a Sense of Urgency by presenting compelling operational and market realities."""
    rng = random.Random(seed)
    subskill_id = "41_kotter_step_1_establish_sense_of_urgency"

    correct = "Confronting complacency by demonstrating urgent commercial threats, falling market share, or technological realities that make the status quo untenable."
    distractors = [
        "Reassuring employees that business operations are flawless and that no modifications will ever be needed.",
        "Immediately firing half of the workforce without explaining the financial condition of the enterprise.",
        "Rewarding managers who maintain identical traditional operating practices from twenty years ago.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "According to John P. Kotter's 8-step change model, how should leadership execute Step 1: 'Establish a Sense of Urgency'?"
    )
    explanation = (
        "Kotter emphasizes that major change fails when complacency dominates. In Step 1, leaders must examine market "
        "and competitive realities, identify crises or major opportunities, and articulate a compelling case that staying "
        "the same is far more dangerous than embracing change."
    )
    hints = [
        "What is the first obstacle to change: complacency or lack of computers?",
        "How do leaders wake up a workforce that thinks everything is fine when disaster looms?",
        "Leaders shatter complacency by presenting urgent market realities and competitive threats.",
    ]
    misconceptions = [
        "thinking_a_sense_of_urgency_means_creating_unproductive_blind_panic",
        "assuming_change_initiatives_can_succeed_while_the_workforce_remains_complacent",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q42_kotter_step_2_form_powerful_guiding_coalition(seed: int) -> Dict[str, Any]:
    """42: Analyzes Kotter's Step 2: Assembling a Guiding Coalition with cross-functional credibility and power."""
    rng = random.Random(seed)
    subskill_id = "42_kotter_step_2_form_powerful_guiding_coalition"

    correct = "Assembling a cross-functional leadership team with sufficient authority, expertise, credibility, and leadership power to drive transformation."
    distractors = [
        "Appointing a single junior apprentice to carry out the entire corporate transformation alone.",
        "Hiring external actors who know nothing about the business to issue anonymous decrees to workers.",
        "Delegating the change process exclusively to passive employees who strongly oppose any new procedures.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "In Kotter's change methodology, what constitutes an effective 'Guiding Coalition' (Step 2)?"
    )
    explanation = (
        "No single leader can drive enterprise-wide transformation alone. Step 2 requires assembling a team of respected "
        "individuals across various departments who possess positional power, diverse expertise, high credibility, and "
        "interpersonal leadership skills to guide the reform effort collaboratively."
    )
    hints = [
        "Can a single individual implement change across a company of 1 000 employees without allies?",
        "What qualities must the members of a guiding change coalition possess?",
        "A guiding coalition requires a credible, influential team with authority and diverse expertise.",
    ]
    misconceptions = [
        "believing_the_ceo_must_micromanage_every_aspect_of_change_without_a_coalition",
        "assuming_a_coalition_should_only_consist_of_yes_men_with_identical_perspectives",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q43_kotter_step_3_create_vision_and_strategy(seed: int) -> Dict[str, Any]:
    """43: Evaluates Kotter's Step 3: Developing a clear, inspiring Vision and Strategy."""
    rng = random.Random(seed)
    subskill_id = "43_kotter_step_3_create_vision_and_strategy"

    correct = "Formulating a clear, understandable vision of the desired future state supported by realistic strategic initiatives to guide decision-making."
    distractors = [
        "Drafting a 500-page complex legal document filled with incomprehensible technical jargon that nobody can read.",
        "Deciding to proceed without any clear destination or strategic roadmap, hoping things improve spontaneously.",
        "Setting contradictory departmental targets that pit the sales team directly against the manufacturing division.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Why is creating a clear 'Vision and Strategy' (Kotter's Step 3) essential for steering organizational change?"
    )
    explanation = (
        "A clear vision clarifies the general direction for change, simplifies thousands of detailed operational decisions, "
        "and motivates people to take action in the right direction. Without an understandable vision, transformation dissolves "
        "into a confusing collection of conflicting projects."
    )
    hints = [
        "What happens when employees do not know where the company is trying to go?",
        "How does an inspiring, clear vision help align employee actions across multiple departments?",
        "A clear vision defines the desired future direction and simplifies thousands of individual decisions.",
    ]
    misconceptions = [
        "confusing_a_clear_vision_with_a_dense_500_page_operating_manual",
        "assuming_workers_will_naturally_guess_management_intentions_without_a_vision",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q44_kotter_step_4_communicate_vision(seed: int) -> Dict[str, Any]:
    """44: Analyzes Kotter's Step 4: Communicating the Vision broadly using every vehicle and leading by example."""
    rng = random.Random(seed)
    subskill_id = "44_kotter_step_4_communicate_vision"

    correct = "Broadcasting the change vision relentlessly across multiple channels, holding interactive dialogues, and having leaders visibly model the new behaviours."
    distractors = [
        "Sending a single obscure email memo on a Friday afternoon and never mentioning the vision again.",
        "Keeping the vision strictly confidential within the executive boardroom to avoid disturbing workers.",
        "Having senior executives behave in direct contradiction to the values preached in the vision statement.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How should leadership effectively execute Step 4: 'Communicate the Change Vision' in Kotter's model?"
    )
    explanation = (
        "Communicating the vision requires massive, consistent effort. Leaders must utilize town halls, emails, daily briefings, "
        "and informal conversations to share the message. Crucially, leadership must 'walk the talk' by embodying the new "
        "behaviours and values, as actions communicate far more powerfully than words."
    )
    hints = [
        "Is sending one single email enough to change the habits of hundreds of employees?",
        "Why must managers visibly demonstrate the behaviour they expect from their subordinates?",
        "The vision must be communicated frequently through multiple channels and modelled by leaders.",
    ]
    misconceptions = [
        "believing_a_single_announcement_is_sufficient_to_communicate_a_complex_change_vision",
        "ignoring_the_cynicism_generated_when_managers_fail_to_model_the_behaviours_they_preach",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q45_kotter_step_5_empower_broad_based_action(seed: int) -> Dict[str, Any]:
    """45: Evaluates Kotter's Step 5: Empowering Broad-Based Action by removing obstacles, systems, and structures."""
    rng = random.Random(seed)
    subskill_id = "45_kotter_step_5_empower_broad_based_action"

    correct = "Removing organizational obstacles, realigning misaligned compensation systems, and encouraging employees to take initiative and calculate risks."
    distractors = [
        "Punishing any employee who suggests an innovative idea with immediate salary deductions.",
        "Adding additional layers of red tape and requiring five executive signatures for every minor change.",
        "Maintaining reward systems that financially penalize employees who embrace the new technology.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What specific action must management take during Step 5: 'Empower Broad-Based Action' in Kotter's change process?"
    )
    explanation = (
        "Employees cannot act on the vision if structural barriers block them. Step 5 involves dismantling bureaucratic "
        "red tape, eliminating unsupportive supervisors, realigning compensation and performance appraisal systems to reward "
        "new behaviours, and providing necessary training so staff are empowered to act boldly."
    )
    hints = [
        "What happens when an employee wants to innovate but company rules or toxic supervisors block them?",
        "How do misaligned bonus systems prevent employees from adopting new operating procedures?",
        "Management must remove bureaucratic obstacles, align reward systems, and empower employee initiative.",
    ]
    misconceptions = [
        "assuming_employees_will_innovate_even_when_organizational_structures_penalize_them",
        "confusing_empowerment_with_total_absence_of_operational_accountability",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q46_kotter_step_6_generate_short_term_wins(seed: int) -> Dict[str, Any]:
    """46: Analyzes Kotter's Step 6: Generating Short-Term Wins to prove progress, silence cynics, and maintain momentum."""
    rng = random.Random(seed)
    subskill_id = "46_kotter_step_6_generate_short_term_wins"

    correct = "Planning for and achieving visible, unambiguous performance improvements within 6 to 12 months, publicly recognizing employees who deliver them."
    distractors = [
        "Postponing all celebration and recognition until the entire twenty-year master transformation is 100% complete.",
        "Fabricating fake performance metrics to trick employees into believing changes are working when they are failing.",
        "Ignoring early milestone achievements and criticizing teams for not completing everything overnight.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Why is 'Generating Short-Term Wins' (Step 6) vital for maintaining enthusiasm during long-term change initiatives?"
    )
    explanation = (
        "Major change takes years, and without early tangible proof of success, fatigue and cynicism take over. Achieving "
        "and celebrating visible, unambiguous milestones within 6-12 months validates the vision, silences critics, rewards "
        "hardworking change agents, and builds momentum for the next phases."
    )
    hints = [
        "What happens to employee motivation if they work hard on a transformation for two years without any visible results?",
        "How do early visible victories help silence sceptics and critics in the organization?",
        "Short-term wins provide visible proof that change works, boosting morale and disarming cynics.",
    ]
    misconceptions = [
        "thinking_short_term_wins_happen_spontaneously_without_deliberate_planning",
        "believing_celebrating_small_milestones_distracts_from_the_ultimate_goal",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q47_kotter_step_7_consolidate_gains_and_produce_more_change(seed: int) -> Dict[str, Any]:
    """47: Evaluates Kotter's Step 7: Consolidating Gains and Producing More Change: avoiding premature victory declarations."""
    rng = random.Random(seed)
    subskill_id = "47_kotter_step_7_consolidate_gains_and_produce_more_change"

    correct = "Using increased credibility from early wins to tackle deeper systemic problems, promoting change agents, and resisting premature victory declarations."
    distractors = [
        "Declaring total permanent victory after the first minor improvement and disbanding the guiding coalition.",
        "Reverting to obsolete legacy systems as soon as the first short-term milestone is achieved.",
        "Firing the change leadership team because one successful pilot project was completed.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What fatal trap does Kotter warn against during Step 7: 'Consolidate Gains and Produce More Change'?"
    )
    explanation = (
        "The most dangerous pitfall in Step 7 is declaring premature victory after early wins. Celebrating victory too soon "
        "kills urgency and allows traditional habits to resurface. Instead, leaders must leverage credibility from early "
        "victories to reform deeper structures, re-energize staff, and tackle tougher legacy obstacles."
    )
    hints = [
        "What happens if a soccer team stops playing and celebrates victory at halftime when leading 1-0?",
        "Why must leaders avoid declaring final victory prematurely in a multi-year organizational change?",
        "Leaders must avoid premature victory declarations and leverage momentum to tackle deeper systemic issues.",
    ]
    misconceptions = [
        "believing_an_early_milestone_win_means_the_entire_company_culture_has_permanently_transformed",
        "assuming_momentum_will_sustain_itself_without_continued_managerial_push",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q48_kotter_step_8_anchor_changes_in_corporate_culture(seed: int) -> Dict[str, Any]:
    """48: Analyzes Kotter's Step 8: Anchoring Changes in Corporate Culture and succession planning."""
    rng = random.Random(seed)
    subskill_id = "48_kotter_step_8_anchor_changes_in_corporate_culture"

    correct = "Embedding new behaviours into shared values, operational norms, and leadership succession planning so reforms survive executive departures."
    distractors = [
        "Ensuring that new methods are kept as unwritten informal secrets that disappear when the CEO retires.",
        "Promoting managers who openly despise the new corporate vision to top executive positions.",
        "Abolishing all corporate training and allowing new recruits to invent their own isolated procedures.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How is long-term sustainability achieved in the final step of Kotter's model (Step 8: 'Anchor New Approaches in Culture')?"
    )
    explanation = (
        "Change only sticks when it becomes 'the way we do things around here'. In Step 8, leaders articulate the direct connection "
        "between new behaviours and corporate success. They embed these values into onboarding, promotions, and succession planning "
        "so the reformed culture endures even when founding change champions move on."
    )
    hints = [
        "When does a new process become permanent: when written in a book or when embedded into company culture?",
        "What happens to reforms if the next generation of promoted leaders does not believe in them?",
        "Reforms are sustained by embedding new norms into corporate culture and leadership succession.",
    ]
    misconceptions = [
        "thinking_culture_changes_at_the_start_of_a_transformation_rather_than_at_the_end",
        "assuming_reforms_survive_automatically_without_aligning_leadership_succession",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q49_managing_employee_resistance_to_change(seed: int) -> Dict[str, Any]:
    """49: Formulates strategies to overcome resistance to change: participation, education, support, and negotiation."""
    rng = random.Random(seed)
    subskill_id = "49_managing_employee_resistance_to_change"

    correct = "Engaging employees through open dialogue, providing retraining, involving workers in planning, and offering empathetic emotional support."
    distractors = [
        "Issuing authoritarian ultimatums threatening immediate dismissal to anyone who asks a clarifying question.",
        "Ignoring employee fears completely and enforcing new procedures through armed security guards.",
        "Cancelling all staff meetings and cutting off email communications to suppress dissent.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which management approach effectively addresses and overcomes natural employee resistance to organizational change?"
    )
    explanation = (
        "Resistance stems from fear of the unknown, loss of competence, and perceived lack of control. Management should "
        "counter resistance through transparent communication, involving employees directly in planning transition steps, "
        "providing comprehensive retraining, and offering empathetic coaching to rebuild confidence."
    )
    hints = [
        "Why do employees resist change: is it stubbornness or fear of failure and losing control?",
        "How does involving employees in the planning process reduce their resistance to the final outcome?",
        "Open communication, comprehensive retraining, employee participation, and emotional support resolve resistance.",
    ]
    misconceptions = [
        "treating_all_employee_resistance_as_malicious_insubordination_to_be_punished",
        "believing_brute_force_mandates_create_lasting_workplace_commitment",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


def q50_master_stress_crisis_and_change_synthesis(seed: int) -> Dict[str, Any]:
    """50: Synthesizes stress mitigation, crisis emergency response, and Kotter's change leadership into unified enterprise resilience."""
    rng = random.Random(seed)
    subskill_id = "50_master_stress_crisis_and_change_synthesis"

    correct = "Cultivating organizational resilience by managing workplace stress proactively, executing structured contingency plans in crises, and leading systematic change via Kotter's framework."
    distractors = [
        "Assuming that modern businesses can avoid all stress, emergencies, and external market changes through good luck.",
        "Abandoning corporate planning altogether and reacting purely with spontaneous emotional panic to all events.",
        "Forbidding employees from communicating across departments and relying on government bailouts for survival.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which comprehensive statement synthesizes the interconnected relationship between workplace stress management, "
        "emergency crisis response, and strategic change leadership?"
    )
    explanation = (
        "Sustainable business success requires an integrated resilience triad: mitigating everyday workplace stress to sustain "
        "workforce productivity and mental health; maintaining proactive emergency contingency plans to contain sudden crises calmly; "
        "and utilizing structured change frameworks (like Kotter's 8 steps) to guide continuous transformation in a dynamic global economy."
    )
    hints = [
        "How do stress management, crisis response, and change management work together to keep a business resilient?",
        "Can a business survive without managing stress, handling emergencies, and adapting to change?",
        "Resilient enterprises manage stress proactively, contain crises calmly, and guide systematic change via structured models.",
    ]
    misconceptions = [
        "viewing_stress_crises_and_change_as_isolated_unrelated_phenomena",
        "believing_organizational_resilience_can_exist_without_investing_in_human_well_being",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_kotters_8_steps_change_ladder_svg(seed), "diagram_role": "context"},
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_crisis_management_emergency_spokesperson_and_media": q26_crisis_management_emergency_spokesperson_and_media,
    "27_crisis_management_stakeholder_communication": q27_crisis_management_stakeholder_communication,
    "28_crisis_management_post_crisis_debriefing_and_evaluation": q28_crisis_management_post_crisis_debriefing_and_evaluation,
    "29_meaning_and_nature_of_organizational_change": q29_meaning_and_nature_of_organizational_change,
    "30_internal_causes_of_change_objectives_and_restructuring": q30_internal_causes_of_change_objectives_and_restructuring,
    "31_internal_causes_of_change_new_management_and_policies": q31_internal_causes_of_change_new_management_and_policies,
    "32_external_causes_of_change_economic_and_legal_shifts": q32_external_causes_of_change_economic_and_legal_shifts,
    "33_external_causes_of_change_technological_and_market_forces": q33_external_causes_of_change_technological_and_market_forces,
    "34_external_causes_of_change_social_and_political_factors": q34_external_causes_of_change_social_and_political_factors,
    "35_major_change_retrenchment_mechanisms_and_impact": q35_major_change_retrenchment_mechanisms_and_impact,
    "36_major_change_unemployment_socio_economic_impact": q36_major_change_unemployment_socio_economic_impact,
    "37_major_change_globalisation_challenges": q37_major_change_globalisation_challenges,
    "38_major_change_affirmative_action_and_eea_compliance": q38_major_change_affirmative_action_and_eea_compliance,
    "39_business_strategies_to_deal_with_globalisation": q39_business_strategies_to_deal_with_globalisation,
    "40_business_strategies_to_deal_with_affirmative_action": q40_business_strategies_to_deal_with_affirmative_action,
    "41_kotter_step_1_establish_sense_of_urgency": q41_kotter_step_1_establish_sense_of_urgency,
    "42_kotter_step_2_form_powerful_guiding_coalition": q42_kotter_step_2_form_powerful_guiding_coalition,
    "43_kotter_step_3_create_vision_and_strategy": q43_kotter_step_3_create_vision_and_strategy,
    "44_kotter_step_4_communicate_vision": q44_kotter_step_4_communicate_vision,
    "45_kotter_step_5_empower_broad_based_action": q45_kotter_step_5_empower_broad_based_action,
    "46_kotter_step_6_generate_short_term_wins": q46_kotter_step_6_generate_short_term_wins,
    "47_kotter_step_7_consolidate_gains_and_produce_more_change": q47_kotter_step_7_consolidate_gains_and_produce_more_change,
    "48_kotter_step_8_anchor_changes_in_corporate_culture": q48_kotter_step_8_anchor_changes_in_corporate_culture,
    "49_managing_employee_resistance_to_change": q49_managing_employee_resistance_to_change,
    "50_master_stress_crisis_and_change_synthesis": q50_master_stress_crisis_and_change_synthesis,
}

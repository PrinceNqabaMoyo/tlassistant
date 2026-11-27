"""Grade 11 Business Studies Term 1 Topic 2: The challenges of the business environments.
Archetypes 01 to 25 (Micro & Market Environmental Challenges and Strategies to Overcome Competition).

Complies strictly with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_business_studies.term_1.the_challenges_of_the_business_environments_common import (
    ENTERPRISE_CHALLENGES_BANK,
    build_demographic_radial_chart_svg,
    build_environmental_challenges_hierarchy_svg,
    make_6pillar_question,
)


def build_01_micro_challenge_difficult_employees(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"In {enterprise['name']}'s operational department, several staff members constantly complain about established "
        f"work processes, demonstrate open insubordination, and refuse to collaborate. How does this 'difficult employees' "
        f"challenge specifically undermine the micro environment?"
    )
    correct = (
        "It disrupts team cohesion, poisons organizational culture, causes operational delays, and lowers general workplace productivity."
    )
    d1 = "It immediately prompts the South African Reserve Bank to adjust the national monetary exchange rate."
    d2 = "It legally dissolves the enterprise's registered corporate founding charter under the Companies Act."
    d3 = "It forces overseas maritime freight carriers to double their international container shipping tariffs."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="01_micro_challenge_difficult_employees",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Difficult employees resist leadership, spread negativity, and refuse to align with enterprise goals. "
            "This fractures team spirit, delays deadlines, and damages workplace productivity from within the micro environment."
        ),
        hints=[
            "Identify the internal operational impact of negative, uncooperative staff.",
            "Difficult staff fracture teamwork, undermine company culture, and delay productivity.",
            "This is an internal micro challenge resolved through conflict management, counseling, or disciplinary action.",
        ],
        misconception_tags=["externalizing_employee_conflict", "underestimating_toxic_workplace_culture"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_02_micro_challenge_skills_shortage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Due to rapid equipment modernization at {enterprise['name']}, existing shop-floor technicians lack the technical "
        f"competence to operate automated CNC machinery. What is the immediate operational risk of this skills shortage?"
    )
    correct = (
        "Substandard production quality, high material wastage, frequent machinery breakdowns, and poor customer service delivery."
    )
    d1 = "The automatic confiscation of the business's commercial banking overdraft facility by municipal authorities."
    d2 = "An immediate statutory audit by the Competition Commission into unfair pricing collusions."
    d3 = "A compulsory shutdown of all international telecommunications satellite links across southern Africa."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="02_micro_challenge_skills_shortage",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "When internal staff lack requisite skills, output fails to meet quality standards. Customers receive flawed goods "
            "or poor service, machine downtime increases, and the business loses its competitive edge."
        ),
        hints=[
            "What happens on a factory floor when machine operators are not trained on new equipment?",
            "Mistakes happen, product quality declines, and expensive machinery suffers avoidable damage.",
            "A skills shortage leads to substandard output, material waste, and customer dissatisfaction.",
        ],
        misconception_tags=["misidentifying_skills_shortage_consequences", "equipment_vs_competence_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_03_micro_challenge_lack_of_vision_mission(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Interviews with departmental supervisors at {enterprise['name']} reveal that employees are unaware of the firm's "
        f"long-term strategic objectives. What is the core danger of operating without a clear vision and mission?"
    )
    correct = (
        "Departments pull in conflicting directions, resources are allocated aimlessly, and staff lack unified motivation and purpose."
    )
    d1 = "The enterprise is disqualified from participating in municipal voter registration campaigns."
    d2 = "All commercial intellectual property and registered trademarks automatically expire after sixty days."
    d3 = "Suppliers are legally required to deliver raw materials to competitor factories without payment."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="03_micro_challenge_lack_of_vision_mission",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Without a shared vision and mission, managers and employees have no unified standard to guide daily decisions. "
            "Internal conflict emerges, resources are wasted on misaligned projects, and organizational momentum is lost."
        ),
        hints=[
            "What happens to a sports team or company when players have no common goal or strategy?",
            "Lack of clear vision leads to confusion, conflicting priorities, and wasted corporate resources.",
            "A clear vision and mission align internal efforts toward measurable corporate goals.",
        ],
        misconception_tags=["downplaying_strategic_vision", "aimless_resource_allocation_fallacy"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_04_micro_challenge_inadequate_management_skills(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"A newly promoted production manager at {enterprise['name']} struggles to delegate tasks, fails to schedule "
        f"shifts properly, and avoids performance feedback. What operational consequence highlights inadequate management skills?"
    )
    correct = (
        "Poor workflow coordination, inefficient utilization of departmental capital, employee frustration, and missed production targets."
    )
    d1 = "The immediate devaluation of the South African currency against the European Euro."
    d2 = "A nationwide postal workers strike affecting international diplomatic courier mail."
    d3 = "A statutory ruling by parliament mandating the enterprise to convert into a state-owned monopoly."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="04_micro_challenge_inadequate_management_skills",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Inadequate management skills prevent effective planning, organizing, leading, and controlling. "
            "Subordinates become frustrated, operational costs spiral, and departmental targets are missed."
        ),
        hints=[
            "What happens when a supervisor cannot organize tasks or communicate clearly?",
            "Resource wastage, chaotic scheduling, lower employee morale, and operational bottlenecks.",
            "Competent management is vital for resource coordination, leadership, and operational control.",
        ],
        misconception_tags=["confusing_leadership_with_macro_events", "supervisory_failure_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_05_micro_challenge_trade_union_tensions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Tensions arise at {enterprise['name']} as shop stewards demand a 20% wage increase that exceeds the enterprise's "
        f"annual profit margin. Why do trade union disputes present a complex challenge in the micro environment?"
    )
    correct = (
        "Unrealistic union demands strain management-labour relations, create adversarial workplace tension, and threaten business solvency."
    )
    d1 = "Trade unions have the constitutional power to dissolve the South African judicial court system."
    d2 = "Trade union registration legally transfers corporate boardroom ownership to overseas NGOs."
    d3 = "Trade unions eliminate the enterprise's statutory obligation to file corporate income tax returns."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="05_micro_challenge_trade_union_tensions",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "While unions defend worker rights, aggressive or unrealistic demands can paralyze negotiations, foster hostility, "
            "and threaten commercial viability if labour costs exceed the firm's financial capacity."
        ),
        hints=[
            "What happens when wage demands far exceed what the business earns in profit?",
            "Deadlocks emerge between management and worker representatives, threatening operational stability.",
            "Tense industrial relations can escalate into damaging disputes, strikes, or potential retrenchments.",
        ],
        misconception_tags=["union_omnipotence_myth", "collective_bargaining_deadlock_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_06_micro_challenge_strikes_industrial_action(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Following an unresolved wage deadlock at {enterprise['name']}, factory floor personnel embark on a full strike. "
        f"What defines a strike and its immediate impact on business operations?"
    )
    correct = (
        "A concerted refusal by employees to work until their demands are met, leading to completely halted production, "
        "lost revenue, and missed delivery contracts."
    )
    d1 = "A temporary municipal power failure caused by lightning striking an electric transformer."
    d2 = "A commercial legal settlement negotiated between competing wholesale suppliers."
    d3 = "A government decree compelling all private factories to double their physical manufacturing footprint."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="06_micro_challenge_strikes_industrial_action",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A strike is a collective work stoppage where employees refuse to work to enforce an employment demand. "
            "Production halts immediately, orders are delayed, client trust is damaged, and fixed operating costs continue to accumulate."
        ),
        hints=[
            "What is the definition of a labour strike under South African industrial relations?",
            "Workers completely withdraw their labour until complaints/demands are addressed.",
            "Strikes halt factory operations, cause severe revenue losses, and jeopardize customer supply contracts.",
        ],
        misconception_tags=["confusing_strike_with_external_outage", "industrial_action_definition_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_07_micro_challenge_go_slows_industrial_action(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Assembly line workers at {enterprise['name']} report for duty as normal but deliberately work at half their usual "
        f"speed. What is this form of industrial action called, and what operational challenge does it create?"
    )
    correct = (
        "A go-slow; employees report for work but deliberately reduce output speed, causing production backlogs and missed delivery deadlines."
    )
    d1 = "A lockout; management physically bars employees from entering the business premises."
    d2 = "A sympathy boycott; consumers refuse to purchase goods sold by retail supermarket chains."
    d3 = "A retrenchment; management permanently dismisses employees due to operational restructuring."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="07_micro_challenge_go_slows_industrial_action",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A go-slow occurs when workers report to their stations but deliberately work at a drastically reduced pace. "
            "It creates production bottlenecks, delays shipments, and frustrates customers while workers still draw wages."
        ),
        hints=[
            "Identify the term for deliberately working slowly while remaining at work.",
            "Workers are present, but output is intentionally slowed down.",
            "A go-slow reduces productivity and causes delivery backlogs without an outright walkout.",
        ],
        misconception_tags=["confusing_go_slow_with_lockout", "industrial_action_classification_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_08_micro_challenge_employee_absenteeism(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"At {enterprise['name']}, unnotified employee absenteeism spikes on Mondays and Fridays. Why is chronic absenteeism "
        f"a costly internal challenge for the micro environment?"
    )
    correct = (
        "It disrupts daily shift workflows, overburdens present staff with overtime fatigue, delays order completion, and inflates labour costs."
    )
    d1 = "It leads to the permanent confiscation of company delivery vehicles by provincial traffic authorities."
    d2 = "It automatically disqualifies the company from claiming standard business expense deductions from SARS."
    d3 = "It forces the South African Post Office to shut down regional parcel sorting depots."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="08_micro_challenge_employee_absenteeism",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Frequent unplanned absences disrupt production lines, force peers to work overtime (increasing burnout and wages), "
            "delay deliveries, and compromise product quality standards."
        ),
        hints=[
            "What happens to a shift schedule when 20% of workers do not show up without notice?",
            "Remaining workers are overloaded, schedules fall behind, and overtime expenses escalate.",
            "Absenteeism directly reduces productivity and inflates operational labour costs.",
        ],
        misconception_tags=["viewing_absenteeism_as_minor", "absenteeism_cost_underestimation"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_09_micro_challenge_high_employee_turnover(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"{enterprise['name']} experiences a 35% annual staff turnover rate among skilled machine operators. What "
        f"is the primary business disadvantage of high employee turnover in the micro environment?"
    )
    correct = (
        "Constant recruitment, advertising, and onboarding costs, combined with the loss of institutional memory and disrupted team productivity."
    )
    d1 = "The immediate revocation of all corporate bank accounts and credit cards by the central bank."
    d2 = "A mandatory legal requirement to surrender 50% of factory premises to the local municipality."
    d3 = "The elimination of consumer demand for all manufactured goods in the regional economy."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="09_micro_challenge_high_employee_turnover",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "High turnover drains company capital through repetitive recruitment, interviewing, and training expenses. "
            "Experienced knowledge leaves the business, morale drops, and new hires take time to reach full productivity."
        ),
        hints=[
            "What happens when experienced workers constantly quit and new workers must be hired?",
            "High recruitment and training costs, lost institutional experience, and reduced efficiency.",
            "Turnover drains resources and interrupts operational continuity.",
        ],
        misconception_tags=["underestimating_turnover_costs", "replaceable_worker_fallacy"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_10_micro_challenges_remediation_strategies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"To resolve internal operational challenges (skills shortages, low morale, and absenteeism), which strategic "
        f"management intervention within {enterprise['name']}'s FULL CONTROL is most appropriate?"
    )
    correct = (
        "Implementing structured skills development learnerships, competitive performance incentives, and clear internal grievance procedures."
    )
    d1 = "Petitioning the national government to pass emergency decrees outlawing commercial competition."
    d2 = "Filing a constitutional lawsuit against the Reserve Bank to force a reduction in national interest rates."
    d3 = "Demanding that municipal authorities ban consumers from visiting rival shopping centers."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="10_micro_challenges_remediation_strategies",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Because the business has full control over the micro environment, management must use internal solutions: "
            "training programmes, sound HR policies, fair grievance mechanisms, employee wellness, and clear communication."
        ),
        hints=[
            "Focus on solutions within the direct power of management inside the enterprise.",
            "Upskilling, incentive structures, and fair dispute procedures are internal micro interventions.",
            "Management has full control over internal HR policies, training, and operational workflows.",
        ],
        misconception_tags=["externalizing_internal_remedies", "micro_solution_jurisdiction_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_11_market_challenge_intense_competition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Three large retail chains launch rival outlets near {enterprise['name']} in {enterprise['city']}, triggering "
        f"aggressive price wars. How does intense competitor rivalry in the market environment threaten the business?"
    )
    correct = (
        "It forces price cuts, compresses profit margins, and risks customer defection unless the enterprise differentiates its value proposition."
    )
    d1 = "It gives the established enterprise the statutory right to freeze competitor bank accounts."
    d2 = "It requires the South African Revenue Service to subsidize all operating losses incurred by the business."
    d3 = "It enables the enterprise to confiscate rival inventory under common law property doctrines."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="11_market_challenge_intense_competition",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "High competition leads to price-cutting, marketing wars, and shrinking margins. Businesses that cannot match "
            "competitor value or differentiate their offerings face customer attrition and potential bankruptcy."
        ),
        hints=[
            "What happens to retail prices and profit margins when several rivals contest the same shoppers?",
            "Prices are driven down, profit margins shrink, and customers have many alternatives.",
            "Intense rivalry forces businesses to innovate or suffer margin compression and lost market share.",
        ],
        misconception_tags=["ignoring_competitive_threats", "margin_compression_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_12_market_challenge_shortage_of_suppliers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"A primary packaging supplier for {enterprise['name']} shuts down unexpectedly, leaving only one local vendor. "
        f"What commercial threat does a shortage of suppliers in the market environment present?"
    )
    correct = (
        "The remaining supplier gains monopoly bargaining power, inflating input prices, dictating rigid terms, and risking raw material stockouts."
    )
    d1 = "The enterprise is automatically awarded 100% tax exemption on all future corporate profits."
    d2 = "The local municipality assumes responsibility for paying all internal factory worker wages."
    d3 = "All customer contracts are declared legally void by the national ombudsman."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="12_market_challenge_shortage_of_suppliers",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "When few suppliers exist, supplier bargaining power surges. The sole supplier can raise prices, lower quality, "
            "or impose strict delivery terms. If they fail, the business cannot produce goods and loses customers."
        ),
        hints=[
            "What happens when a factory has only one vendor to buy vital raw materials from?",
            "The vendor holds monopoly power over price, delivery schedule, and material quality.",
            "Supplier scarcity threatens production continuity and drives up raw material costs.",
        ],
        misconception_tags=["underestimating_supplier_power", "single_source_procurement_risk"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_13_market_challenge_changes_in_consumer_behaviour(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"In {enterprise['city']}, consumers rapidly switch from traditional physical retail purchases to mobile e-commerce apps. "
        f"How does an abrupt change in consumer behaviour in the market environment challenge {enterprise['name']}?"
    )
    correct = (
        "Traditional store foot traffic plummets, resulting in unsold inventory stockpiling, obsolescence, and reduced cash flow."
    )
    d1 = "The South African Police Service is mandated to impound consumer smartphones."
    d2 = "The enterprise receives the automatic right to seize customer bank deposits without authorization."
    d3 = "All digital online transactions are banned under the national Consumer Protection Act."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="13_market_challenge_changes_in_consumer_behaviour",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "When consumer preferences, shopping habits, or fashion trends change rapidly, businesses that fail to adapt are left "
            "with obsolete, unsellable inventory. Cash flow freezes and profitability declines sharply."
        ),
        hints=[
            "What happens to retail inventory when consumers stop buying a certain product or shopping in-store?",
            "Unsold stock accumulates on shelves, ties up working capital, and risks becoming obsolete.",
            "Businesses must monitor consumer trends continuously and adapt their marketing and distribution.",
        ],
        misconception_tags=["consumer_complacency_mindset", "inventory_obsolescence_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_14_market_challenge_demographic_shifts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Census data for {enterprise['city']} indicates an aging population alongside the outward migration of young "
        f"professionals. How do demographic shifts in the market environment directly challenge business strategy?"
    )
    correct = (
        "They shrink the traditional target market, alter the demand profile for specific goods/services, and deplete local skilled labour."
    )
    d1 = "They legally require all commercial enterprises to convert into non-profit charitable trusts."
    d2 = "They eliminate all municipal property rates and electricity tariffs for industrial zones."
    d3 = "They mandate that retail stores open only two hours per week to accommodate elderly shoppers."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="14_market_challenge_demographic_shifts",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Demographics (age, gender, income, household size, migration) determine who buys goods and who is available to work. "
            "An aging population shifts demand toward healthcare and smaller portions while shrinking youth-oriented product sales."
        ),
        hints=[
            "How does a changing population profile alter consumer demand and workforce availability?",
            "An aging demographic requires different products and services than a young demographic.",
            "Demographic shifts force businesses to reformulate product lines and marketing strategies.",
        ],
        misconception_tags=["static_population_fallacy", "demographics_impact_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_demographic_radial_chart_svg(seed), "diagram_role": "context"},
    )


def build_15_market_challenge_psychographics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Marketing consultants advise {enterprise['name']} that local consumers increasingly prioritize eco-friendly, "
        f"sustainable lifestyles and animal cruelty-free standards. Which market concept does this represent, and why is it a challenge?"
    )
    correct = (
        "Psychographics (consumer attitudes, values, interests, and lifestyles); businesses must continuously adapt branding "
        "and product formulations to match shifting lifestyle expectations."
    )
    d1 = "Macro lending; businesses must issue loans directly to customers without requiring collateral."
    d2 = "Industrial action; trade unions mandate that products contain only plastic packaging."
    d3 = "Statutory zoning; municipal bylaws dictate the artistic color palette used in product logos."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="15_market_challenge_psychographics",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Psychographics analyzes consumer psychology: attitudes, values, opinions, interests, and lifestyle aspirations. "
            "Because consumer lifestyles evolve unpredictably, businesses face the ongoing challenge of aligning products to customer values."
        ),
        hints=[
            "Distinguish between demographics (statistics: age, gender) and psychographics (attitudes, lifestyle, values).",
            "Eco-friendly preferences and lifestyle ethics are psychographic traits.",
            "Businesses must align their product attributes with consumer values and lifestyles.",
        ],
        misconception_tags=["confusing_demographics_with_psychographics", "lifestyle_trend_dismissal"],
        diagram_spec={"kind": "inline_svg", "svg": build_demographic_radial_chart_svg(seed), "diagram_role": "context"},
    )


def build_16_market_challenge_socio_cultural_factors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"{enterprise['name']} launches an advertising billboard that inadvertently uses imagery and language offensive "
        f"to a prominent local cultural community. What socio-cultural lesson should management draw from this challenge?"
    )
    correct = (
        "Businesses must respect local cultural norms, traditions, language sensitivities, and religious beliefs to avoid "
        "public backlash, consumer boycotts, and brand damage."
    )
    d1 = "Advertising campaigns are legally exempt from respecting public cultural or religious sensitivities."
    d2 = "Cultural communities are legally required to accept all advertising messages without complaint."
    d3 = "The Advertising Standards Authority automatically compensates businesses for canceled marketing campaigns."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="16_market_challenge_socio_cultural_factors",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Socio-cultural factors include language, traditions, customs, religious practices, and dietary laws. "
            "Insensitive marketing alienates cultural communities, triggers boycotts, and permanently harms corporate reputation."
        ),
        hints=[
            "Why is cultural awareness critical when marketing in a diverse nation like South Africa?",
            "Insensitive branding offends consumer communities, leading to public outrage and lost sales.",
            "Marketers must understand and respect cultural traditions, dietary laws, and language nuances.",
        ],
        misconception_tags=["cultural_blindness_fallacy", "brand_reputation_vulnerability_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_17_overcoming_competition_product_differentiation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"To beat rival producers in {enterprise['city']}, {enterprise['name']} introduces unique eco-friendly packaging, "
        f"extended guarantees, and patented ergonomic designs. Which strategy to overcome competition does this exemplify?"
    )
    correct = (
        "Product differentiation; creating distinct features, superior quality, or unique branding that sets the product apart from rivals."
    )
    d1 = "Predatory underpricing; selling goods below marginal cost to bankrupt competitors illegally."
    d2 = "Market exit; shutting down manufacturing operations and liquidating all physical assets."
    d3 = "Corporate espionage; planting covert listening devices in rival executive offices."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="17_overcoming_competition_product_differentiation",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Product differentiation makes a product stand out through superior quality, unique design, innovative features, "
            "or distinct branding. This insulates the firm from direct price wars and builds customer loyalty."
        ),
        hints=[
            "How does making a product unique or distinctly superior help overcome market competition?",
            "Customers choose differentiated products based on unique value rather than just lowest price.",
            "Unique features, patents, and distinct design set the product apart from commoditized rivals.",
        ],
        misconception_tags=["confusing_differentiation_with_price_slashing", "competitive_strategy_misidentification"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_18_overcoming_competition_personalized_customer_service(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"{enterprise['name']} trains its sales representatives to remember customer preferences, provide tailored after-sales "
        f"support, and promptly resolve complaints within 24 hours. How does personalized customer service overcome competition?"
    )
    correct = (
        "It builds emotional connection, enhances customer satisfaction, fosters long-term loyalty, and discourages switching to rivals."
    )
    d1 = "It legally compels satisfied patrons to sign exclusive ten-year purchasing contracts."
    d2 = "It permits the business to charge double without providing accurate invoice receipts."
    d3 = "It exempts the enterprise from complying with the Consumer Protection Act."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="18_overcoming_competition_personalized_customer_service",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Exceptional customer service creates strong client relationships and positive word-of-mouth. Customers stay loyal "
            "even when competitors offer minor price discounts because they value reliable, personalized care."
        ),
        hints=[
            "Why do consumers return to a business where staff treat them with attentiveness and care?",
            "Personalized service creates trust, high satisfaction, and customer retention.",
            "Superior service creates switching barriers that protect the customer base from competitors.",
        ],
        misconception_tags=["service_as_secondary_factor", "customer_retention_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_19_overcoming_competition_cost_leadership_pricing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"By streamlining factory workflows, cutting waste, and securing bulk raw material discounts, {enterprise['name']} "
        f"lowers its unit manufacturing costs. How does this cost efficiency help overcome market competition?"
    )
    correct = (
        "It allows the enterprise to price products competitively below rivals while preserving healthy operating profit margins."
    )
    d1 = "It permits the business to stop paying corporate taxes and employee pension contributions."
    d2 = "It forces suppliers to deliver components free of charge under statutory barter provisions."
    d3 = "It eliminates the need to maintain quality control inspections across the assembly line."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="19_overcoming_competition_cost_leadership_pricing",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Cost leadership achieves the lowest production cost in the industry through efficiency and waste reduction. "
            "This enables competitive pricing that attracts price-conscious customers while maintaining profitable margins."
        ),
        hints=[
            "What advantage does a factory with lower unit costs have over high-cost rivals?",
            "It can offer lower selling prices to consumers while remaining profitable.",
            "Operational efficiency allows competitive pricing that outmaneuvers higher-cost rivals.",
        ],
        misconception_tags=["confusing_cost_efficiency_with_cheap_quality", "cost_leadership_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_20_overcoming_competition_quality_focus(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"To counter cheap imported goods, {enterprise['name']} attains SABS certification and ISO 9001 quality marks "
        f"for its product line. Why is focusing on superior quality an effective counter to low-cost competitors?"
    )
    correct = (
        "Discerning buyers willingly pay a premium for verified durability, safety, and reliability, reducing expensive returns and repairs."
    )
    d1 = "Quality marks legally outlaw all competing imports from entering the borders of South Africa."
    d2 = "SABS certification automatically grants the business ownership of provincial testing laboratories."
    d3 = "ISO 9001 certification exempts the business from all workplace safety inspections."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="20_overcoming_competition_quality_focus",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Focusing on high quality and certified standards builds consumer trust. Buyers recognize that cheap alternatives "
            "break quickly, whereas durable, certified products offer superior long-term value and peace of mind."
        ),
        hints=[
            "Why do consumers choose SABS-approved, certified products over unbranded cheap imports?",
            "Verified durability, safety, and consistent performance justify a higher price point.",
            "High quality reduces warranty claims, repairs, and protects brand reputation.",
        ],
        misconception_tags=["price_is_the_only_customer_metric", "quality_certification_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_21_overcoming_competition_loyalty_schemes_and_terms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"{enterprise['name']} introduces a digital customer loyalty rewards card and flexible 30-day interest-free trade "
        f"credit for commercial clients. How does offering loyalty schemes and credit terms counter competition?"
    )
    correct = (
        "It incentivizes repeat purchasing, raises the switching costs for buyers considering rivals, and enhances cash flow predictability."
    )
    d1 = "It permits the business to charge arbitrary hidden penalty fees without disclosing contract terms."
    d2 = "It legally prevents customers from ever purchasing goods from another vendor."
    d3 = "It enables the enterprise to print custom banknotes to settle municipal electricity accounts."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="21_overcoming_competition_loyalty_schemes_and_terms",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Loyalty programmes reward repeat purchases with discounts or points, creating switching barriers. "
            "Convenient, fair credit terms attract commercial buyers who need working capital flexibility."
        ),
        hints=[
            "Why do shoppers consistently return to a store where they earn reward points or cash-back?",
            "Accumulated rewards create switching costs that discourage defection to competitors.",
            "Flexible trade credit and loyalty perks build steady customer retention and repeat volume.",
        ],
        misconception_tags=["underestimating_loyalty_economics", "switching_cost_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_22_overcoming_competition_premises_and_system_upgrades(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"{enterprise['name']} renovates its customer showroom with modern lighting, air conditioning, and self-service "
        f"digital ordering kiosks. How does upgrading premises and operating systems overcome competition?"
    )
    correct = (
        "It projects a professional, modern corporate image, speeds up checkout transactions, and enhances customer shopping enjoyment."
    )
    d1 = "It allows the enterprise to reclaim all renovation expenditure as direct cash refunds from the municipality."
    d2 = "It permanently bans rival businesses from operating in the same shopping district."
    d3 = "It legally eliminates the requirement to adhere to the Occupational Health and Safety Act."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="22_overcoming_competition_premises_and_system_upgrades",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Modern, clean, and appealing premises create a positive customer experience. Fast digital systems reduce waiting times, "
            "making transactions effortless and positioning the business as progressive and customer-centric."
        ),
        hints=[
            "How does an attractive, well-lit store with fast digital checkouts attract shoppers?",
            "It enhances customer comfort, projects professionalism, and speeds up service delivery.",
            "Pleasant environments and seamless systems attract customers away from outdated, dingy competitors.",
        ],
        misconception_tags=["premises_as_mere_cosmetics", "customer_experience_dismissal"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_23_overcoming_competition_community_goodwill_csi(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"In competition with an impersonal national retail conglomerate, {enterprise['name']} sponsors youth sports "
        f"teams and equips a local school library in {enterprise['city']}. How does this community goodwill overcome competition?"
    )
    correct = (
        "Local residents develop deep emotional affinity and civic loyalty toward the business, actively choosing it over distant corporate rivals."
    )
    d1 = "It grants the enterprise the legal power to levy private municipal property taxes on local homeowners."
    d2 = "It requires the national government to grant the business exclusive monopoly commercial licensing."
    d3 = "It exempts the enterprise from paying statutory wages under the Basic Conditions of Employment Act."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="23_overcoming_competition_community_goodwill_csi",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Community goodwill creates authentic customer attachment. When consumers see a business investing in their children's "
            "schools and sports, they demonstrate community solidarity by patronizing the local enterprise over impersonal competitors."
        ),
        hints=[
            "Why do community members choose to support a local business that sponsors their schools and sports?",
            "Community loyalty and positive corporate citizenship create a strong competitive advantage.",
            "Goodwill and local reinvestment build customer brand preference that national chains struggle to match.",
        ],
        misconception_tags=["cynical_view_of_community_investment", "goodwill_competitive_advantage_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_24_overcoming_competition_staff_training_excellence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"{enterprise['name']} invests heavily in regular customer service, technical product knowledge, and conflict "
        f"resolution workshops for all frontline staff. How does staff training excellence create a competitive advantage?"
    )
    correct = (
        "Competent, knowledgeable staff answer complex queries instantly, resolve problems with empathy, and deliver a superior customer experience."
    )
    d1 = "Trained employees are legally bound to forfeit all annual leave entitlements under the BCEA."
    d2 = "Staff training grants employees the authority to issue formal municipal building occupancy certificates."
    d3 = "It eliminates the business's need to maintain financial ledgers or conduct stocktaking audits."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="24_overcoming_competition_staff_training_excellence",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Knowledgeable, dedicated employees are the frontline face of the business. When staff provide expert advice, "
            "demonstrate genuine courtesy, and resolve customer issues smoothly, customers prefer the firm over ill-trained competitors."
        ),
        hints=[
            "How does being served by a knowledgeable, polite, and helpful employee influence your loyalty?",
            "Expert staff inspire buyer confidence, solve problems quickly, and make the shopping experience delightful.",
            "Staff competence is a powerful differentiator that competitors cannot easily duplicate.",
        ],
        misconception_tags=["treating_staff_training_as_cost_only", "human_capital_differentiation_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_25_market_challenges_remediation_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Review the market scenario facing {enterprise['name']}:\n"
        f"• Competitors are undercutting retail prices by 10%.\n"
        f"• Local suppliers frequently miss delivery deadlines.\n"
        f"• Young consumers are demanding eco-friendly, organic packaging.\n"
        f"Which comprehensive market strategy addresses all three challenges effectively?"
    )
    correct = (
        "Differentiate on certified organic quality; sign multi-supplier service-level contracts with penalties for delays; "
        "and launch an eco-friendly loyalty rewards programme."
    )
    d1 = "Close all retail branches; file lawsuits against suppliers; and petition the police to arrest competing store owners."
    d2 = "Slash product quality; stop paying suppliers altogether; and ignore the youth consumer demographic completely."
    d3 = "Merge illegally with the primary competitor; hire private security to intimidate suppliers; and abandon all packaging."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="25_market_challenges_remediation_synthesis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Effective market strategy counters price rivalry through differentiation (organic quality), mitigates supplier risks "
            "through multi-sourcing contracts, and captures consumer trends with eco-friendly initiatives and loyalty incentives."
        ),
        hints=[
            "Match each market threat with its logical strategic counter-measure.",
            "Counter price rivalry with quality differentiation; fix supply with contracts; capture consumers with eco-packaging.",
            "A balanced market strategy tackles competitors, suppliers, and consumer demands simultaneously.",
        ],
        misconception_tags=["unbalanced_market_response", "illegal_collusion_fallacy"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


# ---------------------------------------------------------------------------
# Master Registry for Subskills 01 to 25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_micro_challenge_difficult_employees": build_01_micro_challenge_difficult_employees,
    "02_micro_challenge_skills_shortage": build_02_micro_challenge_skills_shortage,
    "03_micro_challenge_lack_of_vision_mission": build_03_micro_challenge_lack_of_vision_mission,
    "04_micro_challenge_inadequate_management_skills": build_04_micro_challenge_inadequate_management_skills,
    "05_micro_challenge_trade_union_tensions": build_05_micro_challenge_trade_union_tensions,
    "06_micro_challenge_strikes_industrial_action": build_06_micro_challenge_strikes_industrial_action,
    "07_micro_challenge_go_slows_industrial_action": build_07_micro_challenge_go_slows_industrial_action,
    "08_micro_challenge_employee_absenteeism": build_08_micro_challenge_employee_absenteeism,
    "09_micro_challenge_high_employee_turnover": build_09_micro_challenge_high_employee_turnover,
    "10_micro_challenges_remediation_strategies": build_10_micro_challenges_remediation_strategies,
    "11_market_challenge_intense_competition": build_11_market_challenge_intense_competition,
    "12_market_challenge_shortage_of_suppliers": build_12_market_challenge_shortage_of_suppliers,
    "13_market_challenge_changes_in_consumer_behaviour": build_13_market_challenge_changes_in_consumer_behaviour,
    "14_market_challenge_demographic_shifts": build_14_market_challenge_demographic_shifts,
    "15_market_challenge_psychographics": build_15_market_challenge_psychographics,
    "16_market_challenge_socio_cultural_factors": build_16_market_challenge_socio_cultural_factors,
    "17_overcoming_competition_product_differentiation": build_17_overcoming_competition_product_differentiation,
    "18_overcoming_competition_personalized_customer_service": build_18_overcoming_competition_personalized_customer_service,
    "19_overcoming_competition_cost_leadership_pricing": build_19_overcoming_competition_cost_leadership_pricing,
    "20_overcoming_competition_quality_focus": build_20_overcoming_competition_quality_focus,
    "21_overcoming_competition_loyalty_schemes_and_terms": build_21_overcoming_competition_loyalty_schemes_and_terms,
    "22_overcoming_competition_premises_and_system_upgrades": build_22_overcoming_competition_premises_and_system_upgrades,
    "23_overcoming_competition_community_goodwill_csi": build_23_overcoming_competition_community_goodwill_csi,
    "24_overcoming_competition_staff_training_excellence": build_24_overcoming_competition_staff_training_excellence,
    "25_market_challenges_remediation_synthesis": build_25_market_challenges_remediation_synthesis,
}

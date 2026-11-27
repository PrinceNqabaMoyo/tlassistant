"""Grade 10 Business Studies Term 2 Topic 6: Contemporary Socio-Economic Issues.
Archetype Builders 01 to 25.

Focus areas:
- Socio-Economic Issues Foundation & Definition
- Inequality, Poverty, and Market Impacts
- Inclusivity in the Workplace & Redress
- HIV/AIDS Impact on Human Capital and Wellness
- Gambling Types (Pyramid Schemes, Illegal Casinos, Money Laundering) and Business Impact

Compliant with:
- 6-pillar contract
- Zero diagram leaks
- Dynamic seed entropy
- File size < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_business_studies.term_2.socio_economic_issues_common import (
    SA_BUSINESS_ENTITIES,
    build_socio_economic_radar_svg,
    make_6pillar_question,
)


def _b01_def_socio_economic_issues(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    contexts = [
        ("broad macroeconomic and social conditions that negatively impact communities, individuals, and business performance", True),
        ("internal operational disputes between team supervisors and technical staff", False),
        ("statutory compliance audits performed exclusively by corporate tax regulators", False),
        ("short-term advertising campaigns deployed on social media platforms", False),
    ]
    correct = [c[0] for c in contexts if c[1]][0]
    distractors = [c[0] for c in contexts if not c[1]]
    opts = rng.sample([correct] + distractors, 4)

    prompt = (
        f"At {biz['name']} in {biz['location']}, management is reviewing environmental factors outside its control. "
        "Which of the following statements most accurately defines socio-economic issues in the South African business context?"
    )
    explanation = (
        "Socio-economic issues are societal and economic challenges originating in the macro environment that affect "
        "the wellbeing of communities, consumers, and employees, while simultaneously hindering business operations."
    )
    svg = build_socio_economic_radar_svg("Socio-Economic Issues Overview", seed=seed)
    hints = [
        "Consider which external macro environment factors originate outside direct firm control.",
        "Reflect on factors combining both social wellbeing and broader economic stability.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="01_def_socio_economic_issues",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["macro_environment_definition", "socio_economic_scope_confusion"],
    )


def _b02_reasons_socio_economic_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    reasons = [
        ("They originate in the macro environment beyond immediate managerial control and increase operational expenditure while dampening consumer demand", True),
        ("They can be resolved overnight by adjusting internal factory operating shifts", False),
        ("They only affect government departments and have zero impact on private enterprises", False),
        ("They eliminate the need for commercial insurance and security services", False),
    ]
    correct = [r[0] for r in reasons if r[1]][0]
    opts = rng.sample([r[0] for r in reasons], 4)

    prompt = (
        f"Strategic planners at {biz['name']} note that socio-economic issues persistently constrain long-term profitability. "
        "Why do contemporary socio-economic issues pose such severe operational challenges to commercial enterprises?"
    )
    explanation = (
        "Socio-economic issues pose challenges because businesses cannot control the macro environment; these issues "
        "erode consumer purchasing power, elevate operational security and healthcare costs, and disrupt supply lines."
    )
    svg = build_socio_economic_radar_svg("Operational Challenges", seed=seed)
    hints = [
        "Think about whether management can control macro-environmental trends directly.",
        "Consider how these external pressures impact overheads and consumer buying capacity.",
        "Identify the reason highlighting external uncontrollable origin and elevated business costs.",
    ]
    return make_6pillar_question(
        subskill_id="02_reasons_socio_economic_challenges",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["locus_of_control_macro", "business_cost_drivers"],
    )


def _b03_concept_inequality_income_gap(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    variants = [
        ("A disproportionate disparity in income distribution, wealth, and economic opportunities between different societal segments", True),
        ("A condition where every citizen receives identical monthly salaries across all professions", False),
        ("The natural fluctuation of consumer demand across different seasons of the year", False),
        ("An internal disagreement regarding the calculation of employee overtime rates", False),
    ]
    correct = [v[0] for v in variants if v[1]][0]
    opts = rng.sample([v[0] for v in variants], 4)

    prompt = (
        f"During a local economic forum in {biz['location']}, community delegates discuss high Gini coefficient measurements. "
        "Which description correctly captures the socio-economic concept of inequality?"
    )
    explanation = (
        "Inequality refers to the uneven distribution of income, wealth, resources, and access to opportunities "
        "between different groups and individuals within an economy."
    )
    svg = build_socio_economic_radar_svg("Poverty & Inequality", seed=seed)
    hints = [
        "Focus on disparity and gap in wealth and earnings distribution.",
        "Recall what metrics like the Gini coefficient measure across a population.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="03_concept_inequality_income_gap",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["inequality_vs_poverty", "income_distribution_disparity"],
    )


def _b04_concept_poverty_absolute_relative(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    definitions = [
        ("A severe socio-economic state where individuals or households lack adequate financial resources to secure basic survival necessities such as food, clean water, shelter, and clothing", True),
        ("A temporary shortage of cash flow experienced exclusively by corporate enterprises awaiting credit settlements", False),
        ("A consumer preference to save monthly disposable earnings in fixed commercial bank deposits", False),
        ("The legal process of registering a non-profit company with the government authority", False),
    ]
    correct = [d[0] for d in definitions if d[1]][0]
    opts = rng.sample([d[0] for d in definitions], 4)

    prompt = (
        f"In assessing market vulnerability near {biz['name']}, social researchers evaluate poverty thresholds. "
        "Which statement most accurately defines poverty in an economic and societal context?"
    )
    explanation = (
        "Poverty is the state of living without sufficient income or material possessions to satisfy basic human needs "
        "including nutritious food, adequate shelter, clean water, healthcare, and clothing."
    )
    svg = build_socio_economic_radar_svg("Poverty & Inequality", seed=seed)
    hints = [
        "Think of basic human biological and shelter needs.",
        "Distinguish between personal deprivation and corporate liquidity.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="04_concept_poverty_absolute_relative",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["basic_needs_deprivation", "poverty_definition_confusion"],
    )


def _b05_inequality_impact_consumer_spending(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    effects = [
        ("It shrinks aggregate disposable income among mass-market consumers, depressing retail sales volume for general goods", True),
        ("It guarantees rapid sales expansion across all premium luxury goods markets", False),
        ("It automatically lowers all corporate income tax rates for manufacturing firms", False),
        ("It ensures all households possess identical purchasing power for consumer durables", False),
    ]
    correct = [e[0] for e in effects if e[1]][0]
    opts = rng.sample([e[0] for e in effects], 4)

    prompt = (
        f"{biz['name']} operates in the {biz['sector']} sector. How does severe income inequality in the surrounding community "
        "directly impact commercial retail demand and sales performance?"
    )
    explanation = (
        "High inequality concentrates purchasing power among a small elite while leaving the majority with low disposable income, "
        "thereby constraining aggregate demand for mass consumer products and limiting business growth."
    )
    svg = build_socio_economic_radar_svg("Poverty & Inequality", seed=seed)
    hints = [
        "Consider what happens to consumer demand when most people have very little disposable money.",
        "Reflect on the difference between total wealth and widespread mass purchasing power.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="05_inequality_impact_consumer_spending",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["aggregate_demand_effects", "income_inequality_sales"],
    )


def _b06_poverty_cycle_business_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    chains = [
        ("Low family income leads to malnutrition and poor schooling, which creates an under-skilled workforce and reduces local consumer buying power", True),
        ("Low income directly forces local firms to export 100% of manufactured merchandise overseas", False),
        ("Poverty immediately eliminates all commercial competition between rival supermarket chains", False),
        ("High household poverty automatically provides free technological equipment to local startups", False),
    ]
    correct = [c[0] for c in chains if c[1]][0]
    opts = rng.sample([c[0] for c in chains], 4)

    prompt = (
        f"Community leaders collaborating with {biz['name']} examine the multi-generational cycle of poverty. "
        "How does the ongoing cycle of poverty restrict the long-term growth and talent supply of local businesses?"
    )
    explanation = (
        "The poverty cycle perpetuates low education and poor health, producing an under-skilled labour pool that limits business "
        "productivity while continuously depressing local consumer purchasing power."
    )
    svg = build_socio_economic_radar_svg("Poverty & Inequality", seed=seed)
    hints = [
        "Follow the causal link from low household income to education and health outcomes.",
        "Think about both the talent pool available to employers and consumer market size.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="06_poverty_cycle_business_impact",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["poverty_cycle_mechanisms", "human_capital_constraints"],
    )


def _b07_poverty_impact_crime_shrinkage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    outcomes = [
        ("Elevated levels of opportunistic shoplifting, inventory shrinkage, and high expenditures on perimeter security and insurance", True),
        ("Significant reduction in annual property insurance premiums and private guard costs", False),
        ("Total elimination of stock discrepancies across regional warehousing depots", False),
        ("A statutory exemption releasing local retailers from paying municipal property rates", False),
    ]
    correct = [o[0] for o in outcomes if o[1]][0]
    opts = rng.sample([o[0] for o in outcomes], 4)

    prompt = (
        f"The risk officer at {biz['name']} in {biz['location']} is assessing overhead costs driven by widespread local poverty. "
        "What direct operational cost burden does acute local deprivation commonly impose upon retail and warehousing firms?"
    )
    explanation = (
        "Acute poverty often drives desperate individuals toward petty theft, opportunistic shoplifting, and stock shrinkage, "
        "forcing enterprises to spend heavily on security personnel, surveillance equipment, and insurance premiums."
    )
    svg = build_socio_economic_radar_svg("Poverty & Inequality", seed=seed)
    hints = [
        "Consider security and shrinkage risks in economically distressed environments.",
        "Look at direct cost line items like guards, CCTV, and insurance deductibles.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="07_poverty_impact_crime_shrinkage",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["shrinkage_security_overhead", "poverty_crime_correlation"],
    )


def _b08_def_inclusivity_workplace(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    principles = [
        ("Giving everyone equal opportunity to participate and be respected regardless of race, gender, disability, age, or background", True),
        ("Exclusively recruiting candidates who share the same cultural background as executive directors", False),
        ("Promoting employees strictly based on family relationships with company shareholders", False),
        ("Segregating lunch and recreation facilities according to job grade and marital status", False),
    ]
    correct = [p[0] for p in principles if p[1]][0]
    opts = rng.sample([p[0] for p in principles], 4)

    prompt = (
        f"The human resources department at {biz['name']} is revising its employment equity charter. "
        "Which statement most accurately defines inclusivity within a contemporary South African workplace?"
    )
    explanation = (
        "Inclusivity means creating an organisational culture where all people are treated fairly and equitably, "
        "with equal access to opportunities and resources regardless of race, gender, disability, age, religion, or sexual orientation."
    )
    svg = build_socio_economic_radar_svg("Inclusivity in Workplace", seed=seed)
    hints = [
        "Focus on fairness, equal opportunity, and respect for all human differences.",
        "Consider South Africa's constitutional commitment to non-discrimination.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="08_def_inclusivity_workplace",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["inclusivity_principles", "non_discrimination_definition"],
    )


def _b09_purpose_inclusivity_redress(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    purposes = [
        ("To redress past historical economic imbalances and ensure fair demographic representation across all occupational levels", True),
        ("To ensure only expatriate executives occupy executive board appointments", False),
        ("To eliminate all formal written employment contracts and performance appraisals", False),
        ("To standardise employee remuneration irrespective of hours worked or job responsibilities", False),
    ]
    correct = [p[0] for p in purposes if p[1]][0]
    opts = rng.sample([p[0] for p in purposes], 4)

    prompt = (
        f"In drafting its transformation report, {biz['name']} highlights statutory compliance with affirmative action guidelines. "
        "What is the primary socio-economic purpose of enforcing workplace inclusivity and employment equity in South Africa?"
    )
    explanation = (
        "The purpose of workplace inclusivity is to redress historical inequalities resulting from apartheid-era policies, "
        "ensuring equitable opportunities for previously disadvantaged groups (Africans, Coloureds, Indians, women, and people with disabilities)."
    )
    svg = build_socio_economic_radar_svg("Inclusivity in Workplace", seed=seed)
    hints = [
        "Recall South African historical context and economic transformation goals.",
        "Think about why legislation like the Employment Equity Act was enacted.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="09_purpose_inclusivity_redress",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["redress_historical_imbalance", "employment_equity_goals"],
    )


def _b10_inclusivity_business_benefits(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    benefits = [
        ("Fosters diverse perspectives that enhance creative problem solving, strengthens team morale, and improves talent retention", True),
        ("Guarantees that an enterprise will never encounter raw material price increases", False),
        ("Eliminates all requirements for health, safety, and fire compliance drills", False),
        ("Allows an enterprise to operate without maintaining financial ledgers or tax records", False),
    ]
    correct = [b[0] for b in benefits if b[1]][0]
    opts = rng.sample([b[0] for b in benefits], 4)

    prompt = (
        f"Managing director {biz['owner']} at {biz['name']} explains the commercial advantages of their inclusive hiring policy. "
        "Which of the following is a proven strategic business benefit of cultivating an inclusive workplace culture?"
    )
    explanation = (
        "Inclusive businesses benefit from diverse viewpoints that stimulate innovation, foster broader market empathy, "
        "boost employee motivation, reduce costly staff turnover, and build a positive employer brand."
    )
    svg = build_socio_economic_radar_svg("Inclusivity in Workplace", seed=seed)
    hints = [
        "Think of how diversity influences creative ideas and employee motivation.",
        "Consider organizational retention and client empathy.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="10_inclusivity_business_benefits",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["diversity_dividend", "inclusive_workplace_retention"],
    )


def _b11_inclusivity_policy_implementation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    actions = [
        ("Installing wheelchair ramps, providing assistive technologies, and enforcing transparent anti-harassment disciplinary procedures", True),
        ("Dismissing any staff member who discloses a permanent physical disability", False),
        ("Conducting job interviews exclusively in private clubs inaccessible to the public", False),
        ("Banning women from applying for supervisory and managerial logistics roles", False),
    ]
    correct = [a[0] for a in actions if a[1]][0]
    opts = rng.sample([a[0] for a in actions], 4)

    prompt = (
        f"The workplace transformation committee at {biz['name']} is rolling out a practical inclusion charter. "
        "Which action reflects an authentic, constructive measure for implementing inclusivity within the workplace?"
    )
    explanation = (
        "Authentic implementation of inclusivity involves removing physical barriers (ramps, accessible restrooms), providing adaptive tools, "
        "and upholding transparent anti-discrimination and anti-harassment policies."
    )
    svg = build_socio_economic_radar_svg("Inclusivity in Workplace", seed=seed)
    hints = [
        "Look for tangible accessibility accommodations and clear protective policies.",
        "Think about making the physical and cultural work environment welcoming to all abilities.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="11_inclusivity_policy_implementation",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["practical_inclusivity_steps", "disability_accommodation"],
    )


def _b12_hiv_aids_workplace_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    statements = [
        ("A chronic communicable viral infection that weakens the immune system and significantly impacts workforce health, productivity, and life expectancy", True),
        ("A minor non-infectious seasonal allergy causing zero disruptions to business operations", False),
        ("An economic calculation measuring the rate of depreciation on motor vehicles", False),
        ("A computer virus that corrupts automated accounting software databases", False),
    ]
    correct = [s[0] for s in statements if s[1]][0]
    opts = rng.sample([s[0] for s in statements], 4)

    prompt = (
        f"During an occupational health briefing at {biz['name']} in {biz['location']}, staff discuss community wellness. "
        "Which statement most accurately defines HIV/AIDS and its significance within the South African business macro environment?"
    )
    explanation = (
        "HIV/AIDS is a serious viral disease affecting the immune system. In South Africa, high prevalence rates make it a major "
        "socio-economic challenge impacting workforce wellness, labour availability, productivity, and social stability."
    )
    svg = build_socio_economic_radar_svg("Health & HIV/AIDS", seed=seed)
    hints = [
        "Distinguish between biological human health conditions and technical IT issues.",
        "Consider its status as a chronic immune health condition impacting workforce vitality.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="12_hiv_aids_workplace_definition",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["health_macro_context", "hiv_workplace_scope"],
    )


def _b13_hiv_aids_impact_absenteeism(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    outcomes = [
        ("Frequent sick leave, clinic visits, and funeral attendances that disrupt production schedules and lower daily output", True),
        ("A dramatic rise in daily factory output due to increased overtime availability", False),
        ("Elimination of all staffing requirements across industrial production lines", False),
        ("Guaranteed reduction in operational manufacturing bottlenecks and delivery delays", False),
    ]
    correct = [o[0] for o in outcomes if o[1]][0]
    opts = rng.sample([o[0] for o in outcomes], 4)

    prompt = (
        f"Operations supervisors at {biz['name']} monitor daily attendance records across operational shifts. "
        "How does the burden of HIV/AIDS and related opportunistic infections directly impact business absenteeism and scheduling?"
    )
    explanation = (
        "Employees living with untreated HIV/AIDS experience recurring bouts of illness, requiring medical clinic visits, "
        "sick leave, and time off to care for sick relatives or attend funerals, leading to severe operational disruption and lowered output."
    )
    svg = build_socio_economic_radar_svg("Health & HIV/AIDS", seed=seed)
    hints = [
        "Think about the consequences of recurrent illness on shift presence.",
        "Consider clinic visits and family bereavement obligations.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="13_hiv_aids_impact_absenteeism",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["absenteeism_drivers", "productivity_loss_illness"],
    )


def _b14_hiv_aids_loss_skilled_labour(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    losses = [
        ("Premature loss of experienced technical personnel and institutional knowledge that is difficult and costly to replace", True),
        ("Immediate doubling of the firm's skilled artisan talent pool without additional training", False),
        ("Complete protection of all veteran staff from retirement and illness", False),
        ("Reduction in the time required to qualify as an experienced artisan or technician", False),
    ]
    correct = [l[0] for l in losses if l[1]][0]
    opts = rng.sample([l[0] for l in losses], 4)

    prompt = (
        f"In the {biz['sector']} operations of {biz['name']}, several key senior technicians have been lost to illness. "
        "What critical long-term human resource challenge does high morbidity from HIV/AIDS create for specialized businesses?"
    )
    explanation = (
        "When experienced workers succumb to illness, businesses lose vital institutional memory, specialized technical expertise, "
        "and supervisory capacity, which can take years and significant capital to replace."
    )
    svg = build_socio_economic_radar_svg("Health & HIV/AIDS", seed=seed)
    hints = [
        "Focus on veteran knowledge, experience, and specialized skills.",
        "Consider the difficulty of replacing years of accumulated on-the-job mastery.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="14_hiv_aids_loss_skilled_labour",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["institutional_memory_loss", "skilled_labour_attrition"],
    )


def _b15_hiv_aids_recruitment_training_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    costs = [
        ("Substantial advertising, agency vetting, onboarding, and training expenses required to bring novice recruits to operational competence", True),
        ("An outright refund of all past training expenses from the national government treasury", False),
        ("Automatic zero-cost replacement of skilled staff via instant artificial intelligence shims", False),
        ("Reduction in the company's overall human resource overhead budget to zero", False),
    ]
    correct = [c[0] for c in costs if c[1]][0]
    opts = rng.sample([c[0] for c in costs], 4)

    prompt = (
        f"The financial director at {biz['name']} reviews escalating recruitment invoices. "
        "Why does elevated employee turnover caused by chronic illness directly inflate an enterprise's training and recruitment overheads?"
    )
    explanation = (
        "Replacing departed workers requires advertising vacancies, agency screening fees, onboarding programs, and extensive training "
        "before new recruits can match the productivity of experienced personnel, severely straining operational budgets."
    )
    svg = build_socio_economic_radar_svg("Health & HIV/AIDS", seed=seed)
    hints = [
        "Trace the costs of hiring and training new replacements.",
        "Remember that new workers take time and investment to reach full efficiency.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="15_hiv_aids_recruitment_training_costs",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["replacement_cost_mechanics", "training_overhead_inflation"],
    )


def _b16_hiv_aids_workplace_morale_stress(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    impacts = [
        ("Grief, emotional anxiety, and burnout among surviving colleagues who must carry heavier workloads to cover for ill teammates", True),
        ("A sudden surge of enthusiasm and heightened joy across all factory floor departments", False),
        ("A complete elimination of workplace stress and interpersonal friction", False),
        ("An automatic reduction in statutory weekly working hours without pay deductions", False),
    ]
    correct = [i[0] for i in impacts if i[1]][0]
    opts = rng.sample([i[0] for i in impacts], 4)

    prompt = (
        f"Department managers at {biz['name']} observe mounting emotional exhaustion among shift workers. "
        "How does the sustained illness and loss of colleagues to HIV/AIDS psychologically impact overall workplace team dynamics?"
    )
    explanation = (
        "Witnessing the suffering and bereavement of teammates induces grief, fear, and depression, while surviving staff suffer "
        "burnout from having to perform extra duties to cover absent or weakened coworkers."
    )
    svg = build_socio_economic_radar_svg("Health & HIV/AIDS", seed=seed)
    hints = [
        "Reflect on how grief and overwork affect remaining coworkers.",
        "Think of emotional strain, anxiety, and task overload.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="16_hiv_aids_workplace_morale_stress",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["psychological_workplace_strain", "survivor_workload_burnout"],
    )


def _b17_hiv_aids_wellness_programmes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    programmes = [
        ("Facilitating confidential voluntary counselling and testing (VCT), providing free antiretroviral treatment support, and anti-stigma education", True),
        ("Mandatorily publishing the private medical diagnoses of all staff on central noticeboards", False),
        ("Immediately terminating the employment contract of any worker who tests positive for HIV", False),
        ("Prohibiting employees from consulting professional healthcare clinics during personal leave", False),
    ]
    correct = [p[0] for p in programmes if p[1]][0]
    opts = rng.sample([p[0] for p in programmes], 4)

    prompt = (
        f"Executive management at {biz['name']} decides to institute a comprehensive corporate wellness policy. "
        "Which initiative represents a constructive, lawful, and proactive business strategy to mitigate the impact of HIV/AIDS?"
    )
    explanation = (
        "Proactive businesses implement wellness programs offering confidential testing (VCT), education to eliminate stigma, "
        "provision of or access to ARV treatment, nutritional advice, and counseling to keep employees healthy and productive."
    )
    svg = build_socio_economic_radar_svg("Health & HIV/AIDS", seed=seed)
    hints = [
        "Look for ethical, confidential, and supportive health interventions.",
        "Recall South African labour laws safeguarding employee medical privacy.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="17_hiv_aids_wellness_programmes",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["corporate_wellness_best_practice", "medical_confidentiality_ethics"],
    )


def _b18_gambling_types_overview(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    classifications = [
        ("Differentiating between state-regulated lotteries/licensed casinos and illicit activities such as pyramid schemes and unlicensed betting dens", True),
        ("Treating all forms of gambling as strictly illegal with zero licensed casino venues permitted nationwide", False),
        ("Classifying everyday commercial bank savings accounts as speculative illegal gambling games", False),
        ("Mandating that all businesses invest 50% of monthly revenue into private poker clubs", False),
    ]
    correct = [c[0] for c in classifications if c[1]][0]
    opts = rng.sample([c[0] for c in classifications], 4)

    prompt = (
        f"During an ethics review at {biz['name']}, the compliance committee reviews South African gambling statutes. "
        "Which statement accurately classifies gambling activities within the South African legal and economic framework?"
    )
    explanation = (
        "In South Africa, gambling is split into legal, regulated activities (licensed casinos, National Lottery, licensed bookmakers) "
        "and illegal operations (pyramid schemes, unlicensed casinos, informal fahfee/iChina, unlicensed online platforms)."
    )
    svg = build_socio_economic_radar_svg("Gambling & Fraud", seed=seed)
    hints = [
        "Distinguish between licensed state-regulated gambling and unlawful informal betting.",
        "Recall that legal casinos and the National Lottery are regulated by statutory boards.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="18_gambling_types_overview",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["gambling_regulatory_framework", "licensing_vs_illicit_betting"],
    )


def _b19_gambling_pyramid_schemes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    features = [
        ("A fraudulent investment scheme where returns to earlier investors are paid solely from joining fees of newly recruited participants rather than genuine product sales", True),
        ("A legitimate agricultural cooperative delivering fresh produce directly from farms to township retailers", False),
        ("A licensed unit trust portfolio managed by certified financial advisors on the Johannesburg Stock Exchange", False),
        ("A formal commercial bank mortgage loan secured against registered commercial property", False),
    ]
    correct = [f[0] for f in features if f[1]][0]
    opts = rng.sample([f[0] for f in features], 4)

    prompt = (
        f"Several employees at {biz['name']} were lured into an unsustainable scheme promising 300% monthly returns. "
        "What defines a pyramid scheme and explains why it is legally prohibited under the Consumer Protection Act?"
    )
    explanation = (
        "A pyramid scheme is an unsustainable fraud where early promoters are paid using capital collected from newly recruited participants, "
        "with no underlying genuine commercial product or investment, inevitably collapsing when recruitment slows."
    )
    svg = build_socio_economic_radar_svg("Gambling & Fraud", seed=seed)
    hints = [
        "Focus on how payouts are financed: recruit fees vs genuine trading profit.",
        "Notice the structural reliance on an ever-expanding base of new victims.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="19_gambling_pyramid_schemes",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["pyramid_scheme_mechanics", "cpa_prohibited_practices"],
    )


def _b20_gambling_unlicensed_casinos_fahfee(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    drains = [
        ("Informal, unlicensed betting operations (such as fahfee/iChina and illegal card dens) that evade taxation and drain disposable cash from households", True),
        ("Registered commercial banking institutions providing verified low-interest student loans", False),
        ("Regulated equity brokerages operating on the registered South African stock exchange", False),
        ("Municipal utility departments issuing monthly metered water and electricity bills", False),
    ]
    correct = [d[0] for d in drains if d[1]][0]
    opts = rng.sample([d[0] for d in drains], 4)

    prompt = (
        f"Retailers near {biz['name']} in {biz['location']} express concern over underground betting syndicates. "
        "How are informal unlicensed gambling games (such as fahfee or backstreet dice operations) characterized in the economy?"
    )
    explanation = (
        "Informal gambling operations like fahfee/iChina operate without licenses or consumer protection, pay zero taxes, "
        "often involve organized crime, and drain disposable income that would otherwise sustain local retail commerce."
    )
    svg = build_socio_economic_radar_svg("Gambling & Fraud", seed=seed)
    hints = [
        "Think of unlicensed township gambling games that operate in the cash shadow economy.",
        "Consider tax evasion and the absence of consumer recourse.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="20_gambling_unlicensed_casinos_fahfee",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["informal_gambling_drain", "fahfee_tax_evasion"],
    )


def _b21_gambling_money_laundering(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    processes = [
        ("The illicit process of filtering 'dirty' money gained through criminal acts through gambling operations or businesses to make it appear legal", True),
        ("The physical washing and sanitising of paper banknotes to prevent bacteria transmission", False),
        ("The calculation of value added tax refunds submitted to the South African Revenue Service", False),
        ("The legal conversion of South African Rands into foreign currency for tourist travel", False),
    ]
    correct = [p[0] for p in processes if p[1]][0]
    opts = rng.sample([p[0] for p in processes], 4)

    prompt = (
        f"In compliance training conducted at {biz['name']}, the finance team reviews the Financial Intelligence Centre Act (FICA). "
        "Which statement most accurately defines the illicit practice of money laundering in connection with gambling and business?"
    )
    explanation = (
        "Money laundering is the illegal process of disguising the origin of money generated by illicit activities (drug trafficking, bribery, fraud) "
        "by passing it through complex financial channels or betting institutions to make it appear legitimately earned."
    )
    svg = build_socio_economic_radar_svg("Gambling & Fraud", seed=seed)
    hints = [
        "Focus on concealing the criminal source of illegally acquired wealth.",
        "Think of 'cleaning dirty money' through formal transactions.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="21_gambling_money_laundering",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["money_laundering_definition", "fica_anti_fraud_rules"],
    )


def _b22_gambling_impact_employee_theft(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    consequences = [
        ("Mounting personal gambling debts may drive indebted workers to commit till-skimming, procurement fraud, and asset theft", True),
        ("Gambling debts motivate employees to voluntarily donate 50% of their earnings to corporate charity", False),
        ("Gambling addiction eliminates all internal risks of cash register discrepancies and payroll fraud", False),
        ("Indebted employees are legally permitted to borrow company funds without managerial authorization", False),
    ]
    correct = [c[0] for c in consequences if c[1]][0]
    opts = rng.sample([c[0] for c in consequences], 4)

    prompt = (
        f"An internal audit at {biz['name']} discovered unauthorized invoice tampering by an employee facing massive debt. "
        "How can uncontrolled personal gambling addiction directly threaten an enterprise's internal financial security?"
    )
    explanation = (
        "Compulsive gamblers trapped in severe personal debt are often driven by desperation to commit white-collar crimes, "
        "such as petty cash embezzlement, invoice fraud, or outright inventory theft, directly endangering company solvency."
    )
    svg = build_socio_economic_radar_svg("Gambling & Fraud", seed=seed)
    hints = [
        "Connect severe personal debt with criminal desperation in the workplace.",
        "Think of risks to petty cash, inventory, and procurement ledgers.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="22_gambling_impact_employee_theft",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["gambling_induced_fraud", "internal_theft_drivers"],
    )


def _b23_gambling_impact_productivity_absenteeism(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    symptoms = [
        ("Sleep deprivation, daytime anxiety, constant preoccupation with odds, and frequent unauthorized absences from workstations", True),
        ("Exceptional focus, punctual morning arrivals, and flawless accuracy on the assembly line", False),
        ("Complete elimination of workplace accidents and equipment breakdown incidents", False),
        ("A surge in innovative ideas for technological manufacturing upgrades", False),
    ]
    correct = [s[0] for s in symptoms if s[1]][0]
    opts = rng.sample([s[0] for s in symptoms], 4)

    prompt = (
        f"Line supervisors at {biz['name']} observe declining work focus and sporadic absenteeism among several team members. "
        "In what manner does problem gambling typically manifest in worker productivity and daytime workplace performance?"
    )
    explanation = (
        "Problem gamblers suffer from mental fatigue, stress, depression, and loss of concentration; they frequently arrive late, "
        "take prolonged phone breaks to check bets, and exhibit high absenteeism, eroding team productivity."
    )
    svg = build_socio_economic_radar_svg("Gambling & Fraud", seed=seed)
    hints = [
        "Think of the mental and physical toll of gambling addiction.",
        "Notice distractions, phone betting during work hours, and fatigue.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="23_gambling_impact_productivity_absenteeism",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["gambling_productivity_drain", "workplace_distraction_stress"],
    )


def _b24_gambling_impact_reduced_household_spend(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    drains = [
        ("Money squandered on gambling diverts vital family funds away from groceries, clothing, and school fees, shrinking local retail commerce", True),
        ("Gambling losses immediately increase family spending on nutritious food and home furniture", False),
        ("Gambling guarantees that all local households maintain surplus emergency savings reserves", False),
        ("Gambling activities automatically pay municipal school fees on behalf of enrolled learners", False),
    ]
    correct = [d[0] for d in drains if d[1]][0]
    opts = rng.sample([d[0] for d in drains], 4)

    prompt = (
        f"A commercial association near {biz['name']} in {biz['location']} investigates why consumer basket sizes have dropped. "
        "How does widespread household gambling divert financial resources away from mainstream retail businesses?"
    )
    explanation = (
        "When breadwinners spend limited family earnings on gambling, funds needed for essential groceries, utilities, school uniforms, "
        "and consumer goods are depleted, starving legitimate retail merchants of vital consumer spending."
    )
    svg = build_socio_economic_radar_svg("Gambling & Fraud", seed=seed)
    hints = [
        "Think about where household money goes when diverted to gambling.",
        "Consider the displacement of essential spending on food, clothing, and utilities.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="24_gambling_impact_reduced_household_spend",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["spending_displacement_gambling", "household_budget_drain"],
    )


def _b25_gambling_workplace_assistance_policy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    solutions = [
        ("Offering Employee Assistance Programmes (EAP) with confidential debt counseling, addiction referrals, and financial literacy workshops", True),
        ("Installing slot machines in the company cafeteria to generate supplementary corporate revenue", False),
        ("Encouraging supervisors to lend personal money at usurious interest rates to indebted subordinates", False),
        ("Dismissing any employee immediately upon discovering they purchased a legal national lottery ticket", False),
    ]
    correct = [s[0] for s in solutions if s[1]][0]
    opts = rng.sample([s[0] for s in solutions], 4)

    prompt = (
        f"Human resources leadership at {biz['name']} is crafting an organizational intervention for financial wellness. "
        "Which corporate initiative represents an effective, supportive workplace response to gambling addiction among employees?"
    )
    explanation = (
        "Progressive employers provide Employee Assistance Programmes (EAPs) featuring professional financial advice, "
        "budgeting workshops, and referrals to certified addiction counselors, rehabilitating staff while protecting firm assets."
    )
    svg = build_socio_economic_radar_svg("Gambling & Fraud", seed=seed)
    hints = [
        "Look for constructive support, financial education, and counseling.",
        "Consider how Employee Assistance Programmes (EAP) assist struggling workers.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="25_gambling_workplace_assistance_policy",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["employee_assistance_programme", "financial_wellness_intervention"],
    )


# ---------------------------------------------------------------------------
# Registry of Builders 01 to 25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_def_socio_economic_issues": _b01_def_socio_economic_issues,
    "02_reasons_socio_economic_challenges": _b02_reasons_socio_economic_challenges,
    "03_concept_inequality_income_gap": _b03_concept_inequality_income_gap,
    "04_concept_poverty_absolute_relative": _b04_concept_poverty_absolute_relative,
    "05_inequality_impact_consumer_spending": _b05_inequality_impact_consumer_spending,
    "06_poverty_cycle_business_impact": _b06_poverty_cycle_business_impact,
    "07_poverty_impact_crime_shrinkage": _b07_poverty_impact_crime_shrinkage,
    "08_def_inclusivity_workplace": _b08_def_inclusivity_workplace,
    "09_purpose_inclusivity_redress": _b09_purpose_inclusivity_redress,
    "10_inclusivity_business_benefits": _b10_inclusivity_business_benefits,
    "11_inclusivity_policy_implementation": _b11_inclusivity_policy_implementation,
    "12_hiv_aids_workplace_definition": _b12_hiv_aids_workplace_definition,
    "13_hiv_aids_impact_absenteeism": _b13_hiv_aids_impact_absenteeism,
    "14_hiv_aids_loss_skilled_labour": _b14_hiv_aids_loss_skilled_labour,
    "15_hiv_aids_recruitment_training_costs": _b15_hiv_aids_recruitment_training_costs,
    "16_hiv_aids_workplace_morale_stress": _b16_hiv_aids_workplace_morale_stress,
    "17_hiv_aids_wellness_programmes": _b17_hiv_aids_wellness_programmes,
    "18_gambling_types_overview": _b18_gambling_types_overview,
    "19_gambling_pyramid_schemes": _b19_gambling_pyramid_schemes,
    "20_gambling_unlicensed_casinos_fahfee": _b20_gambling_unlicensed_casinos_fahfee,
    "21_gambling_money_laundering": _b21_gambling_money_laundering,
    "22_gambling_impact_employee_theft": _b22_gambling_impact_employee_theft,
    "23_gambling_impact_productivity_absenteeism": _b23_gambling_impact_productivity_absenteeism,
    "24_gambling_impact_reduced_household_spend": _b24_gambling_impact_reduced_household_spend,
    "25_gambling_workplace_assistance_policy": _b25_gambling_workplace_assistance_policy,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

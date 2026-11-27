"""Grade 11 Business Studies Term 1 Topic 2: The challenges of the business environments.
Archetypes 26 to 50 (Macro Environmental Challenges, Contemporary Legislation, and Case Classifications).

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
    build_contemporary_legislation_spectrum_svg,
    build_environmental_challenges_hierarchy_svg,
    make_6pillar_question,
)


def build_26_macro_challenge_changes_in_income_levels(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"A combination of rising income tax brackets and higher municipal utility rates erodes consumer net disposable income "
        f"across South Africa. How does this 'changes in income levels' macro challenge impact {enterprise['name']}?"
    )
    correct = (
        "Consumers cut back spending on non-essential goods, purchasing only basic survival necessities, resulting in reduced sales turnover."
    )
    d1 = "The enterprise is automatically awarded full sovereign control over national monetary policy."
    d2 = "Commercial banks are mandated by law to cancel all outstanding corporate overdraft facilities."
    d3 = "All retail customers are compelled by law to spend half their gross wages at the nearest factory outlet."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="26_macro_challenge_changes_in_income_levels",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Net income is gross income minus taxes and statutory deductions. When living costs and taxes rise, consumers have less "
            "disposable income. They restrict purchases to essentials, depressing demand and profitability across businesses."
        ),
        hints=[
            "What happens to retail purchases when households have less net income after tax and utility bills?",
            "Households cut discretionary spending and buy only essential food and healthcare.",
            "Falling net disposable income suppresses consumer demand and lowers enterprise sales revenue.",
        ],
        misconception_tags=["confusing_gross_with_net_income", "consumer_spending_elasticity_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_27_macro_challenge_unemployment_and_purchasing_power(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Persistently high national unemployment constrains aggregate demand in {enterprise['city']}. Why does macro-level "
        f"unemployment directly threaten commercial profitability for businesses?"
    )
    correct = (
        "Unemployed citizens lack disposable income, shrinking the overall consumer market size and forcing businesses to compete for fewer spending rands."
    )
    d1 = "It requires businesses to surrender fifty percent of their inventory to local municipal depots."
    d2 = "It automatically exempts the business from complying with the Basic Conditions of Employment Act."
    d3 = "It forces the central bank to print custom regional banknotes for each province."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="27_macro_challenge_unemployment_and_purchasing_power",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Unemployment deprives citizens of purchasing power. A smaller pool of spending consumers contracts the addressable "
            "market, intensifies rivalry among sellers, and increases social dependency on state grants."
        ),
        hints=[
            "How does widespread joblessness affect total retail spending in a local community?",
            "Fewer people earning wages means fewer people buying goods and services.",
            "High unemployment contracts the consumer base and depresses aggregate business revenue.",
        ],
        misconception_tags=["ignoring_aggregate_demand_effects", "unemployment_purchasing_power_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_28_macro_challenge_political_changes_and_instability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Following national elections, policy uncertainty regarding nationalization and property rights triggers sudden "
        f"investor hesitation. How does political instability in the macro environment affect business confidence?"
    )
    correct = (
        "Foreign and domestic investors withhold capital investment, the local currency weakens, and tourism and commercial trade contract."
    )
    d1 = "It gives private businesses the legal authority to enact provincial criminal statutes."
    d2 = "It forces all local trade unions to permanently disband without CCMA conciliation."
    d3 = "It eliminates the requirement for commercial enterprises to register for Value Added Tax."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="28_macro_challenge_political_changes_and_instability",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Political instability and policy shifts scare away foreign direct investment, depress the exchange rate, "
            "raise borrowing risk premiums, and cause businesses to freeze capital expansion plans."
        ),
        hints=[
            "How do global investors react when a country's political policies become unpredictable?",
            "Investors withdraw or withhold capital, and the national currency faces devaluation.",
            "Political instability creates policy risk, dampens investment, and contracts economic growth.",
        ],
        misconception_tags=["underestimating_political_risk", "policy_certainty_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_29_macro_challenge_contemporary_legislation_compliance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"{enterprise['name']} must comply with dozens of statutory labour, consumer, and credit statutes. Why does "
        f"contemporary legislation represent a significant operational challenge in the macro environment?"
    )
    correct = (
        "Compliance demands heavy administrative record-keeping, legal advisory costs, operational restrictions, and risks severe fines for violations."
    )
    d1 = "Contemporary legislation allows private businesses to unilaterally veto acts passed by parliament."
    d2 = "Complying with legislation exempts the enterprise from paying municipal electricity tariffs."
    d3 = "Statutory legislation only applies to businesses with fewer than three employees."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="29_macro_challenge_contemporary_legislation_compliance",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Modern business legislation protects employees and consumers but imposes substantial compliance burdens. "
            "Businesses must maintain detailed records, adjust operating procedures, pay levies, and face heavy legal penalties if non-compliant."
        ),
        hints=[
            "What costs and obligations does complying with laws like CPA, BCEA, and OHSA impose on a company?",
            "Legal consulting fees, administrative paperwork, strict operational rules, and potential statutory fines.",
            "Statutory compliance requires dedicated resources, administrative diligence, and legal adherence.",
        ],
        misconception_tags=["viewing_compliance_as_costless", "regulatory_burden_underestimation"],
        diagram_spec={"kind": "inline_svg", "svg": build_contemporary_legislation_spectrum_svg(seed), "diagram_role": "context"},
    )


def build_30_macro_legislation_labour_relations_act_lra(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"An unresolved wage dispute at {enterprise['name']} is referred to the Commission for Conciliation, Mediation "
        f"and Arbitration (CCMA). Which South African statute establishes and governs this dispute resolution process?"
    )
    correct = (
        "The Labour Relations Act (LRA) (No. 66 of 1995); regulates collective bargaining, dispute resolution, and fair dismissal standards."
    )
    d1 = "The Consumer Protection Act (CPA) (No. 68 of 2008); oversees retail product return policies."
    d2 = "The National Credit Act (NCA) (No. 34 of 2005); checks commercial loan over-indebtedness."
    d3 = "The Compensation for Occupational Injuries and Diseases Act (COIDA) (No. 61 of 1997); pays medical claims."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="30_macro_legislation_labour_relations_act_lra",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Labour Relations Act (LRA) regulates relations between employers, employees, and trade unions. "
            "It establishes statutory collective bargaining mechanisms, procedures for strikes/lockouts, and dispute resolution via the CCMA."
        ),
        hints=[
            "Which act governs workplace dispute resolution and CCMA proceedings in South Africa?",
            "LRA stands for the Labour Relations Act (No. 66 of 1995).",
            "The LRA governs trade union recognition, collective bargaining, and fair dispute procedures.",
        ],
        misconception_tags=["confusing_lra_with_bcea", "ccma_statutory_mandate_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_contemporary_legislation_spectrum_svg(seed), "diagram_role": "context"},
    )


def build_31_macro_legislation_basic_conditions_of_employment_bcea(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Department of Labour inspectors audit {enterprise['name']}'s employment contracts for working hours, "
        f"meal intervals, and annual leave minimums. Which legislation sets these foundational employment benchmarks?"
    )
    correct = (
        "The Basic Conditions of Employment Act (BCEA) (No. 75 of 1997); establishes mandatory minimum floors for working conditions."
    )
    d1 = "The Skills Development Act (SDA) (No. 97 of 1998); collects the 1% training payroll levy."
    d2 = "The Broad-Based Black Economic Empowerment Act (BBBEE) (No. 53 of 2003); sets preferential procurement codes."
    d3 = "The National Credit Act (NCA) (No. 34 of 2005); regulates micro-lending installment agreements."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="31_macro_legislation_basic_conditions_of_employment_bcea",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The BCEA sets minimum employment standards: maximum 45 hours per week, overtime pay (1.5x), 21 consecutive days "
            "annual leave, paid sick leave, family responsibility leave, and meal breaks. Employers cannot contract below these terms."
        ),
        hints=[
            "Which act guarantees minimum working hours, overtime rates, and mandatory paid leave days?",
            "BCEA stands for the Basic Conditions of Employment Act (No. 75 of 1997).",
            "The BCEA establishes the baseline legal minimums for daily employment contracts.",
        ],
        misconception_tags=["confusing_bcea_with_lra", "minimum_conditions_mandate_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_contemporary_legislation_spectrum_svg(seed), "diagram_role": "context"},
    )


def build_32_macro_legislation_employment_equity_act_eea(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"{enterprise['name']} submits its annual workforce demographic report to the Department of Employment and Labour, "
        f"demonstrating affirmative action representation for designated groups. Which statute mandates this report?"
    )
    correct = (
        "The Employment Equity Act (EEA) (No. 55 of 1998); eliminates unfair discrimination and promotes equitable representation."
    )
    d1 = "The Consumer Protection Act (CPA) (No. 68 of 2008); mandates transparent retail price labeling."
    d2 = "The Companies Act (No. 71 of 2008); registers public and private company memoranda of incorporation."
    d3 = "The National Road Traffic Act; regulates commercial heavy vehicle axle load weights."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="32_macro_legislation_employment_equity_act_eea",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Employment Equity Act (EEA) eliminates unfair workplace discrimination (race, gender, disability) and requires "
            "designated employers to implement affirmative action plans for designated groups (black people, women, people with disabilities)."
        ),
        hints=[
            "Which act eliminates unfair discrimination and enforces affirmative action employment plans?",
            "EEA stands for the Employment Equity Act (No. 55 of 1998).",
            "The EEA promotes demographic representation and fair opportunity across all workplace job levels.",
        ],
        misconception_tags=["confusing_eea_with_bbbee", "affirmative_action_statutory_basis_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_contemporary_legislation_spectrum_svg(seed), "diagram_role": "context"},
    )


def build_33_macro_legislation_consumer_protection_act_cpa(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"A customer returns a defective electronic appliance to {enterprise['name']}'s retail outlet within six months, "
        f"demanding a full refund, repair, or replacement. Which statute enshrines this six-month implied warranty right?"
    )
    correct = (
        "The Consumer Protection Act (CPA) (No. 68 of 2008); protects consumer economic welfare, fair value, and right to safe goods."
    )
    d1 = "The Labour Relations Act (LRA) (No. 66 of 1995); arbitrates workplace unfair dismissal disputes."
    d2 = "The Basic Conditions of Employment Act (BCEA) (No. 75 of 1997); calculates annual leave pay."
    d3 = "The Skills Development Act (SDA) (No. 97 of 1998); funds artisanal apprentice training."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="33_macro_legislation_consumer_protection_act_cpa",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Consumer Protection Act (CPA) guarantees fundamental consumer rights: right to fair marketing, transparent pricing, "
            "choice, safety, and a six-month statutory implied warranty of quality allowing refunds, repairs, or replacements for defective goods."
        ),
        hints=[
            "Which statute establishes the six-month implied warranty of quality for defective retail products?",
            "CPA stands for the Consumer Protection Act (No. 68 of 2008).",
            "The CPA shields consumers from deceptive marketing, unfair contracts, and substandard goods.",
        ],
        misconception_tags=["confusing_cpa_with_nca", "consumer_rights_statutory_basis_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_contemporary_legislation_spectrum_svg(seed), "diagram_role": "context"},
    )


def build_34_macro_legislation_national_credit_act_nca(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"{enterprise['name']} offers in-house monthly installment financing to shoppers. Before approving credit, "
        f"the business must conduct rigorous affordability checks to avoid 'reckless lending'. Which statute imposes this duty?"
    )
    correct = (
        "The National Credit Act (NCA) (No. 34 of 2005); protects consumers against reckless lending and systemic over-indebtedness."
    )
    d1 = "The Occupational Health and Safety Act (OHSA) (No. 85 of 1993); checks emergency fire exits."
    d2 = "The Broad-Based Black Economic Empowerment Act (BBBEE) (No. 53 of 2003); audits ownership equity."
    d3 = "The Compensation for Occupational Injuries and Diseases Act (COIDA) (No. 61 of 1997); manages disability pensions."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="34_macro_legislation_national_credit_act_nca",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The National Credit Act (NCA) promotes an accessible, transparent credit market. Credit providers must assess "
            "a consumer's financial capability before granting credit; failure to do so constitutes reckless lending and voids debt enforceability."
        ),
        hints=[
            "Which statute prohibits reckless credit granting and regulates interest and finance charges?",
            "NCA stands for the National Credit Act (No. 34 of 2005).",
            "The NCA protects consumers from debt spirals by requiring mandatory credit affordability assessments.",
        ],
        misconception_tags=["confusing_nca_with_cpa", "reckless_lending_statute_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_contemporary_legislation_spectrum_svg(seed), "diagram_role": "context"},
    )


def build_35_macro_legislation_coida_workplace_safety(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"A factory operator at {enterprise['name']} sustains a hand fracture during machinery maintenance. "
        f"Which South African statute provides compensation for medical expenses and temporary disability pensions?"
    )
    correct = (
        "The Compensation for Occupational Injuries and Diseases Act (COIDA) (No. 61 of 1997); protects workers injured on duty."
    )
    d1 = "The Labour Relations Act (LRA) (No. 66 of 1995); mediates wage deadlock negotiations."
    d2 = "The Consumer Protection Act (CPA) (No. 68 of 2008); handles product refund warranties."
    d3 = "The National Credit Act (NCA) (No. 34 of 2005); assesses household loan debt levels."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="35_macro_legislation_coida_workplace_safety",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "COIDA provides no-fault compensation for employees who sustain injuries or contract occupational diseases in the "
            "course of employment. Employers pay mandatory annual assessment contributions to the Compensation Fund."
        ),
        hints=[
            "Which act provides compensation for workers injured on duty in the workplace?",
            "COIDA stands for Compensation for Occupational Injuries and Diseases Act (No. 61 of 1997).",
            "COIDA covers medical costs and disability pensions for on-duty injuries.",
        ],
        misconception_tags=["confusing_coida_with_ohsa", "workplace_injury_compensation_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_contemporary_legislation_spectrum_svg(seed), "diagram_role": "context"},
    )


def build_36_macro_legislation_skills_development_act_sda(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Every month, {enterprise['name']} pays a mandatory 1% Skills Development Levy on its total payroll to SARS, "
        f"reclaiming portions by submitting a Workplace Skills Plan to its SETA. Which legislation governs this framework?"
    )
    correct = (
        "The Skills Development Act (SDA) (No. 97 of 1998); improves the skill levels and workplace competence of the national workforce."
    )
    d1 = "The Basic Conditions of Employment Act (BCEA) (No. 75 of 1997); regulates weekly meal break hours."
    d2 = "The Consumer Protection Act (CPA) (No. 68 of 2008); checks retail product expiry dates."
    d3 = "The National Credit Act (NCA) (No. 34 of 2005); caps commercial loan interest margins."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="36_macro_legislation_skills_development_act_sda",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The Skills Development Act (SDA) aims to enhance workforce competence and productivity. Employers contribute a 1% "
            "payroll levy (SDL), which funds Sector Education and Training Authorities (SETAs), learnerships, and skills grants."
        ),
        hints=[
            "Which legislation collects the 1% Skills Development Levy and funds Sector Training Authorities (SETAs)?",
            "SDA stands for the Skills Development Act (No. 97 of 1998).",
            "The SDA funds national learnerships and workforce upskilling through SETA grants.",
        ],
        misconception_tags=["confusing_sda_with_bcea", "skills_levy_statutory_basis_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_contemporary_legislation_spectrum_svg(seed), "diagram_role": "context"},
    )


def build_37_macro_legislation_bbbee_economic_inclusion(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"{enterprise['name']} seeks an accredited verification scorecard measuring ownership equity, management control, "
        f"enterprise development, and socio-economic investment. Which legislation establishes these five scorecard pillars?"
    )
    correct = (
        "The Broad-Based Black Economic Empowerment Act (BBBEE) (No. 53 of 2003, as amended); promotes inclusive economic transformation."
    )
    d1 = "The Labour Relations Act (LRA) (No. 66 of 1995); manages shop steward collective bargaining councils."
    d2 = "The Basic Conditions of Employment Act (BCEA) (No. 75 of 1997); mandates overtime wage multipliers."
    d3 = "The National Credit Act (NCA) (No. 34 of 2005); regulates micro-lender debt enforcement."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="37_macro_legislation_bbbee_economic_inclusion",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The BBBEE Act promotes socio-economic transformation by encouraging broader participation of black South Africans, "
            "women, youth, and rural communities in ownership, management, skills, enterprise development, and procurement."
        ),
        hints=[
            "Which act provides the 5-pillar scorecard evaluating ownership, enterprise development, and preferential procurement?",
            "BBBEE stands for Broad-Based Black Economic Empowerment (No. 53 of 2003, as amended).",
            "The BBBEE Act promotes equitable participation in the mainstream economy.",
        ],
        misconception_tags=["confusing_bbbee_with_eea", "empowerment_scorecard_statutory_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_contemporary_legislation_spectrum_svg(seed), "diagram_role": "context"},
    )


def build_38_macro_challenge_labour_restrictions_and_flexibility(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"South African labour legislation sets strict procedural requirements for fair dismissals, severance pay, "
        f"and retrenchment consultations (Section 189). Why do some employers view labour restrictions as a commercial challenge?"
    )
    correct = (
        "It limits operational flexibility to restructure staff quickly during economic downturns and increases procedural dismissal costs."
    )
    d1 = "It allows employees to confiscate corporate shareholder assets without CCMA arbitration."
    d2 = "It requires employers to pay three hundred percent of gross profits directly to municipal mayors."
    d3 = "It bans all private manufacturing enterprises from operating on weekends."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="38_macro_challenge_labour_restrictions_and_flexibility",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Labour laws protect employees from arbitrary exploitation, ensuring workplace democracy. However, strict dismissal "
            "procedures and mandatory severance consultations limit managerial flexibility to downsize rapidly in response to recessions."
        ),
        hints=[
            "Why do employers perceive strict labour laws as reducing flexibility?",
            "Rigid procedural dismissal rules and long retrenchment consultation periods slow down operational restructuring.",
            "Labour legislation balances employee protection against employer operational flexibility.",
        ],
        misconception_tags=["viewing_labour_law_as_purely_hostile", "procedural_fairness_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_39_macro_challenge_unregulated_micro_lending(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Several low-wage assembly operators at {enterprise['name']} borrow money from informal, unregulated loan sharks "
        f"(micro-lenders) charging 50% monthly interest. How does this macro micro-lending practice harm the business?"
    )
    correct = (
        "Employees face severe debt distress, debt-collectors harass staff at work, absenteeism surges, and productivity drops sharply."
    )
    d1 = "Unregulated micro-lenders automatically take control of the business's corporate board of directors."
    d2 = "The business is disqualified from claiming standard input tax credits from the South African Revenue Service."
    d3 = "The South African Reserve Bank immediately closes the enterprise's corporate bank accounts."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="39_macro_challenge_unregulated_micro_lending",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Unregulated micro-lenders charge exorbitant interest and use aggressive collection tactics. Trapped employees experience "
            "acute financial distress, distraction, stress-induced absenteeism, and may resort to workplace theft or fraud."
        ),
        hints=[
            "What happens to workers who are trapped in high-interest debt cycles with informal loan sharks?",
            "Extreme financial stress leads to distraction, low morale, absenteeism, and lost productivity.",
            "Indebted workers suffer acute anxiety that impairs operational safety and daily workplace performance.",
        ],
        misconception_tags=["micro_lending_as_harmless_employee_affair", "debt_distress_productivity_link_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_40_macro_challenge_globalisation_and_import_dumping(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Foreign competitors manufacture excess goods in low-wage countries and sell them in South Africa at prices "
        f"below local manufacturing cost. What is this international trade challenge called, and how does it harm local business?"
    )
    correct = (
        "Dumping; it undercuts domestic producers with artificially cheap surplus imports, threatening local factories with closure and job losses."
    )
    d1 = "Hedging; it protects local manufacturers against international currency exchange fluctuations."
    d2 = "Franchising; foreign multinationals license local entrepreneurs to open retail outlets."
    d3 = "Arbitrage; local manufacturers purchase raw materials from low-cost regional cooperatives."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="40_macro_challenge_globalisation_and_import_dumping",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Dumping occurs when foreign producers offload surplus products in another country at prices below cost of production. "
            "Local producers cannot compete against subsidized foreign prices, leading to factory closures and local deindustrialization."
        ),
        hints=[
            "What is the term for selling excess foreign manufactured goods in South Africa below production cost?",
            "Dumping threatens domestic industries with unfair low-priced competition.",
            "Dumping undercuts local producers, forcing South African factories out of business.",
        ],
        misconception_tags=["confusing_dumping_with_hedging", "import_dumping_definition_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_41_macro_challenge_globalisation_brain_drain_vs_skills(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Senior software architects and master technical engineers at {enterprise['name']} accept lucrative employment "
        f"offers in Europe and North America. What double-edged macro impact of globalisation does this reflect?"
    )
    correct = (
        "Brain drain deprives the domestic economy of scarce specialized technical talent, even while globalisation facilitates rapid international knowledge transfer."
    )
    d1 = "Globalisation legally eliminates all customs checkpoints along South African ocean borders."
    d2 = "Brain drain immediately forces foreign governments to reimburse South African training costs."
    d3 = "Globalisation bans all local workers from ever acquiring technical engineering qualifications."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="41_macro_challenge_globalisation_brain_drain_vs_skills",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Globalisation enables easy mobility of capital and skilled human labour. While it facilitates international knowledge "
            "sharing, it triggers brain drain—the outward migration of skilled professionals, worsening domestic skills deficits."
        ),
        hints=[
            "What is the term for the outward migration of highly skilled professionals to foreign countries?",
            "Brain drain depletes local technical expertise and managerial talent.",
            "Globalisation enables both rapid knowledge transfer and skilled human capital emigration.",
        ],
        misconception_tags=["ignoring_brain_drain_macro_cost", "global_mobility_consequences_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_42_macro_challenge_social_values_and_consumer_habits(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"A growing segment of South African consumers rejects single-use plastics and demands complete ethical transparency "
        f"regarding supply chain labour practices. Why do evolving social values present a macro challenge to businesses?"
    )
    correct = (
        "Businesses cannot control broader social values and must fundamentally re-engineer product packaging and sourcing to maintain consumer relevance."
    )
    d1 = "Social values are legally enforceable criminal statutes passed by municipal city councils."
    d2 = "Businesses have full sovereign authority to command consumers to abandon their personal ethical beliefs."
    d3 = "Shifts in consumer social values automatically exempt the business from paying corporate taxes."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="42_macro_challenge_social_values_and_consumer_habits",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Social values reflect the evolving beliefs, moral standards, and norms of society. Because businesses have no control "
            "over social values, they must adapt their operations, packaging, and sourcing to meet ethical consumer expectations."
        ),
        hints=[
            "Can a business force society to accept polluting practices or unethical sourcing?",
            "No, consumers vote with their wallets based on ethical values.",
            "Businesses must adapt their supply chains and branding to align with evolving societal values.",
        ],
        misconception_tags=["confusing_social_values_with_corporate_policy", "ethical_consumerism_dismissal"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_43_macro_challenge_socio_economic_crime_and_corruption(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"{enterprise['name']} must allocate 8% of its annual operating budget to armed security patrols, biometric access "
        f"gates, and anti-hijacking tracking. How do crime and corruption challenge business profitability in the macro environment?"
    )
    correct = (
        "They impose heavy security overheads, elevate insurance premiums, cause direct inventory losses, and deter commercial investment."
    )
    d1 = "They grant the enterprise the legal power to appoint provincial judges and magistrates."
    d2 = "They force the South African Police Service to pay monthly cash dividends to business owners."
    d3 = "They legally require local competitors to surrender their retail premises to the affected business."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="43_macro_challenge_socio_economic_crime_and_corruption",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Crime and corruption inflate the cost of doing business. Enterprises spend substantial funds on private security, "
            "surveillance, and insurance to protect assets, diverting capital away from expansion, R&D, and job creation."
        ),
        hints=[
            "How do burglary, commercial hijacking, and extortion directly increase business operating costs?",
            "Surging security expenses, high insurance premiums, and lost merchandise reduce net profits.",
            "Crime diverts productive corporate capital toward protective security measures.",
        ],
        misconception_tags=["treating_crime_as_non_financial_issue", "cost_of_crime_underestimation"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_44_macro_challenge_socio_economic_hiv_aids_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Chronic health epidemics such as HIV/AIDS impact the working-age population in South Africa. How does the HIV/AIDS "
        f"burden present a serious macro-economic challenge to business operations?"
    )
    correct = (
        "It leads to loss of skilled labour, frequent medical absenteeism, increased recruitment and funeral leave costs, and reduced worker productivity."
    )
    d1 = "It legally dissolves the enterprise's corporate registration with the CIPC."
    d2 = "It requires businesses to cease all manufacturing operations permanently."
    d3 = "It automatically grants the business full ownership of provincial healthcare facilities."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="44_macro_challenge_socio_economic_hiv_aids_impact",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Health challenges like HIV/AIDS and tuberculosis affect productive workforce cohorts. Businesses suffer increased "
            "absenteeism, lower productivity, lost skilled personnel, higher training expenses, and shrinking consumer markets."
        ),
        hints=[
            "What happens to factory floor productivity when experienced workers suffer chronic illness?",
            "High sick leave, lower daily output, loss of trained staff, and recruitment replacement expenses.",
            "Health challenges directly erode human capital productivity and raise operational healthcare costs.",
        ],
        misconception_tags=["viewing_health_crises_as_purely_private", "workforce_epidemiology_misunderstanding"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_45_macro_challenge_infrastructure_and_load_shedding(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Recurrent national electricity load shedding and municipal water rationing halt assembly operations at {enterprise['name']}. "
        f"Why is infrastructure decay a debilitating macro challenge for South African businesses?"
    )
    correct = (
        "It halts production lines, damages machinery, forces reliance on expensive backup diesel generators, and inflates unit operating costs."
    )
    d1 = "It allows private businesses to declare municipal boundaries as sovereign corporate territories."
    d2 = "It legally compels commercial banks to grant zero-interest unlimited loans to all affected factories."
    d3 = "It exempts the business from complying with the Occupational Health and Safety Act."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="45_macro_challenge_infrastructure_and_load_shedding",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Infrastructure (electricity, clean water, roads, rail, ports) provides the physical lifeblood of business operations. "
            "When power and water fail, production stops, stock spoils, delivery schedules collapse, and costly diesel generators erode profits."
        ),
        hints=[
            "What happens to a manufacturing plant when municipal electricity and water cut out unexpectedly?",
            "Machinery stops, production hours are lost, and costly generators must be operated.",
            "Infrastructure disruptions inflate production costs and compromise delivery commitments.",
        ],
        misconception_tags=["underestimating_infrastructure_dependency", "load_shedding_cost_misconception"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_46_scenario_identification_micro_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Read the following excerpt from {enterprise['name']}'s annual review:\n"
        f"'{enterprise['micro_issue']} Meanwhile, a new competitor launched price wars, and load shedding disrupted operations.'\n"
        f"Quote the specific challenge belonging strictly to the MICRO environment."
    )
    correct = enterprise['micro_issue']
    d1 = "A new competitor launched price wars in the local market."
    d2 = "Load shedding disrupted national electrical supply and factory operations."
    d3 = "Municipal water pressure dropped across the industrial district."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="46_scenario_identification_micro_challenges",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            f"The challenge '{enterprise['micro_issue']}' is strictly internal to the business (involving internal staff, absenteeism, "
            f"or management conduct) and therefore belongs to the micro environment."
        ),
        hints=[
            "Which challenge takes place entirely inside the company among its own personnel?",
            "Competitor rivalry is market environment; load shedding is macro environment.",
            "Identify the internal staff or operational challenge quoted from the scenario.",
        ],
        misconception_tags=["misidentifying_micro_in_case_study", "environmental_classification_scenario_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_47_scenario_identification_market_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Read the operational report for {enterprise['name']}:\n"
        f"'Staff demonstrated high absenteeism. Furthermore, {enterprise['market_issue']} Meanwhile, national inflation increased.'\n"
        f"Quote the specific challenge belonging strictly to the MARKET environment."
    )
    correct = enterprise['market_issue']
    d1 = "Staff demonstrated high absenteeism and lack of commitment."
    d2 = "National inflation increased, eroding consumer disposable income."
    d3 = "The chief executive officer revised internal reporting structures."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="47_scenario_identification_market_challenges",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            f"The challenge '{enterprise['market_issue']}' involves external market participants (such as competitors, consumers, "
            f"or suppliers) in the immediate industry environment and therefore belongs to the market environment."
        ),
        hints=[
            "Which challenge involves competitors, suppliers, or customer trends in the immediate industry?",
            "Staff absenteeism is micro; national inflation is macro.",
            "Identify the market interaction challenge quoted from the text.",
        ],
        misconception_tags=["misidentifying_market_in_case_study", "supplier_competitor_classification_error"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_48_scenario_identification_macro_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Read the risk briefing for {enterprise['name']}:\n"
        f"'Internal supervisors faced communication breakdowns. Competitors introduced discount loyalty schemes. "
        f"Additionally, {enterprise['macro_issue']}'\n"
        f"Quote the specific challenge belonging strictly to the MACRO environment."
    )
    correct = enterprise['macro_issue']
    d1 = "Internal supervisors faced communication breakdowns across shifts."
    d2 = "Competitors introduced discount loyalty schemes to lure shoppers away."
    d3 = "The purchasing department negotiated extended payment credit terms."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="48_scenario_identification_macro_challenges",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            f"The challenge '{enterprise['macro_issue']}' involves broad systemic conditions (currency depreciation, load shedding, "
            f"crime, or inflation) over which the business has zero direct control, placing it squarely in the macro environment."
        ),
        hints=[
            "Which challenge describes broad national economic, infrastructure, or socio-economic forces?",
            "Internal supervisor friction is micro; competitor discount schemes are market.",
            "Identify the broad macro-environmental condition quoted from the scenario.",
        ],
        misconception_tags=["misidentifying_macro_in_case_study", "macro_environmental_quote_confusion"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_49_cross_environmental_challenge_matrix_classification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Classify the three operational threats facing {enterprise['name']}:\n"
        f"Threat A: {enterprise['micro_issue']}\n"
        f"Threat B: {enterprise['market_issue']}\n"
        f"Threat C: {enterprise['macro_issue']}\n"
        f"Which environmental mapping and extent of control is correct?"
    )
    correct = (
        "Threat A = Micro (Full Control); Threat B = Market (Limited Control / Influence); Threat C = Macro (No Control / Must Adapt)."
    )
    d1 = "Threat A = Macro (No Control); Threat B = Micro (Full Control); Threat C = Market (Limited Control)."
    d2 = "Threat A = Market (Limited Control); Threat B = Macro (No Control); Threat C = Micro (Full Control)."
    d3 = "Threat A = Micro (Limited Control); Threat B = Market (Full Control); Threat C = Macro (Full Control)."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="49_cross_environmental_challenge_matrix_classification",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Threat A is internal personnel/absenteeism (Micro: full control). Threat B involves external market actors like "
            "competitors or suppliers (Market: limited control/influence). Threat C involves broad macro forces like infrastructure "
            "or currency shifts (Macro: no control/must adapt)."
        ),
        hints=[
            "Trace where each threat originates: inside the firm (micro), in the industry marketplace (market), or across the country (macro).",
            "Micro = internal (full control); Market = external competitors/suppliers (limited control); Macro = broad external (no control).",
            "Match Threat A, B, and C with their respective environmental tiers and control levels.",
        ],
        misconception_tags=["matrix_mapping_inversion", "control_level_misattribution"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


def build_50_master_enterprise_challenge_turnaround_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    enterprise = rng.choice(ENTERPRISE_CHALLENGES_BANK)
    prompt = (
        f"Management at {enterprise['name']} crafts a turnaround plan to address simultaneous crises:\n"
        f"1. Low employee morale and absenteeism on the assembly floor.\n"
        f"2. A rival launching low-cost imported alternatives.\n"
        f"3. National load shedding Stage 4 disrupting municipal power grids.\n"
        f"Which strategic action plan addresses all three environmental crises effectively?"
    )
    correct = (
        "Micro: Introduce employee wellness and productivity incentives; Market: Attain SABS certification and differentiate on superior quality; "
        "Macro: Invest in a rooftop solar photovoltaic micro-grid and battery storage."
    )
    d1 = "Micro: Dismiss all factory floor staff without severance; Market: Seduce competitor managers to defect; Macro: Sue Eskom."
    d2 = "Micro: Double executive bonuses; Market: Cease all advertising; Macro: Refuse to pay municipal utility bills."
    d3 = "Micro: Dissolve the human resources department; Market: Sell company assets to the rival; Macro: Relocate illegally."
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="50_master_enterprise_challenge_turnaround_synthesis",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "An integrated turnaround plan tackles internal micro issues with incentive structures, responds to market rivalry "
            "with quality differentiation and certification, and mitigates macro power failures with renewable solar backup systems."
        ),
        hints=[
            "Identify the constructive, legal, and operational solution for each environmental crisis.",
            "Incentivize staff internally, differentiate on quality against rivals, and install solar power to adapt to load shedding.",
            "A master turnaround strategy resolves micro friction, differentiates in the market, and adapts to macro disruptions.",
        ],
        misconception_tags=["destructive_crisis_response", "integrated_strategy_fallacy"],
        diagram_spec={"kind": "inline_svg", "svg": build_environmental_challenges_hierarchy_svg(seed), "diagram_role": "context"},
    )


# ---------------------------------------------------------------------------
# Master Registry for Subskills 26 to 50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_macro_challenge_changes_in_income_levels": build_26_macro_challenge_changes_in_income_levels,
    "27_macro_challenge_unemployment_and_purchasing_power": build_27_macro_challenge_unemployment_and_purchasing_power,
    "28_macro_challenge_political_changes_and_instability": build_28_macro_challenge_political_changes_and_instability,
    "29_macro_challenge_contemporary_legislation_compliance": build_29_macro_challenge_contemporary_legislation_compliance,
    "30_macro_legislation_labour_relations_act_lra": build_30_macro_legislation_labour_relations_act_lra,
    "31_macro_legislation_basic_conditions_of_employment_bcea": build_31_macro_legislation_basic_conditions_of_employment_bcea,
    "32_macro_legislation_employment_equity_act_eea": build_32_macro_legislation_employment_equity_act_eea,
    "33_macro_legislation_consumer_protection_act_cpa": build_33_macro_legislation_consumer_protection_act_cpa,
    "34_macro_legislation_national_credit_act_nca": build_34_macro_legislation_national_credit_act_nca,
    "35_macro_legislation_coida_workplace_safety": build_35_macro_legislation_coida_workplace_safety,
    "36_macro_legislation_skills_development_act_sda": build_36_macro_legislation_skills_development_act_sda,
    "37_macro_legislation_bbbee_economic_inclusion": build_37_macro_legislation_bbbee_economic_inclusion,
    "38_macro_challenge_labour_restrictions_and_flexibility": build_38_macro_challenge_labour_restrictions_and_flexibility,
    "39_macro_challenge_unregulated_micro_lending": build_39_macro_challenge_unregulated_micro_lending,
    "40_macro_challenge_globalisation_and_import_dumping": build_40_macro_challenge_globalisation_and_import_dumping,
    "41_macro_challenge_globalisation_brain_drain_vs_skills": build_41_macro_challenge_globalisation_brain_drain_vs_skills,
    "42_macro_challenge_social_values_and_consumer_habits": build_42_macro_challenge_social_values_and_consumer_habits,
    "43_macro_challenge_socio_economic_crime_and_corruption": build_43_macro_challenge_socio_economic_crime_and_corruption,
    "44_macro_challenge_socio_economic_hiv_aids_impact": build_44_macro_challenge_socio_economic_hiv_aids_impact,
    "45_macro_challenge_infrastructure_and_load_shedding": build_45_macro_challenge_infrastructure_and_load_shedding,
    "46_scenario_identification_micro_challenges": build_46_scenario_identification_micro_challenges,
    "47_scenario_identification_market_challenges": build_47_scenario_identification_market_challenges,
    "48_scenario_identification_macro_challenges": build_48_scenario_identification_macro_challenges,
    "49_cross_environmental_challenge_matrix_classification": build_49_cross_environmental_challenge_matrix_classification,
    "50_master_enterprise_challenge_turnaround_synthesis": build_50_master_enterprise_challenge_turnaround_synthesis,
}

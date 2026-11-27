"""Grade 12 Business Studies Term 1 Topic 1: Impact of recent legislation on businesses.
Archetypes 01–25: SDA, LRA, EEA, BCEA, and COIDA.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict

from .impact_of_legislation_common import (
    ENTERPRISE_LEGISLATION_BANK,
    build_dispute_resolution_lra_ccma_flow_svg,
    build_sa_legislative_compliance_radar_svg,
    make_6pillar_question,
)


def gen_01_sda_purpose_and_setas(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    setas = [
        ("MERSETA", "Manufacturing, Engineering and Related Services"),
        ("SERVICES SETA", "Commercial Services and Administration"),
        ("W&RSETA", "Wholesale and Retail Sector Education and Training"),
        ("TETA", "Transport Education and Training Authority"),
    ]
    seta_code, seta_desc = rng.choice(setas)

    prompt = (
        f"At {enterprise['company']} in the {enterprise['sector']} sector, human resource director "
        f"{enterprise['director']} is aligning corporate training programs with the Skills Development Act (SDA) (No. 97 of 1998).\n\n"
        f"Which statement most accurately outlines the primary purpose of the SDA and the core function of Sector Education and Training Authorities (SETAs) like {seta_code}?"
    )

    correct = (
        f"To develop the skills of the South African workforce, improve worker employment prospects, and mandate {seta_code} "
        f"to collect levies, disburse training grants, and approve Workplace Skills Plans (WSPs)."
    )
    distractors = [
        f"To eliminate unfair discrimination and enforce racial quotas across executive management boards via {seta_code} monitoring.",
        f"To establish statutory maximum 45-hour weekly working thresholds and arbitrate dismissal grievances under {seta_code} conciliation.",
        f"To provide no-fault financial compensation for workplace injuries and collect mandatory annual assessment fees for {seta_code} reserves.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        f"Under the Skills Development Act (SDA No. 97 of 1998), the overarching purpose is to improve workforce skills, "
        f"enhance productivity, and promote employability. SETAs (such as {seta_code}) are responsible for developing sector skills plans, "
        f"registering learnerships, approving Workplace Skills Plans (WSPs), and disbursing mandatory and discretionary training grants."
    )

    svg = build_sa_legislative_compliance_radar_svg(
        company_name=enterprise["company"],
        seed=rng.randint(1000, 9999),
    )

    return make_6pillar_question(
        title="SDA Purpose & SETA Functions",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="01_sda_purpose_and_setas",
        misconception_tag="confusing_sda_with_eea_or_bcea",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_02_sda_levy_and_wsp_atr(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    payroll = rng.choice([8500000, 12000000, 18500000, 24000000])
    levy_amount = int(payroll * 0.01)

    prompt = (
        f"{enterprise['company']} has an annual leviable payroll of R{payroll:,}. Under the Skills Development Levies Act, "
        f"the company contributes a statutory 1% monthly payroll levy totaling R{levy_amount:,} annually to SARS.\n\n"
        f"What mandatory statutory documentation must {enterprise['director']} submit annually to their designated SETA "
        f"in order to qualify for the recovery of mandatory training grant disbursements?"
    )

    correct = "A Workplace Skills Plan (WSP) outlining planned training and an Annual Training Report (ATR) reflecting executed training."
    distractors = [
        "An Employment Equity Plan (EEP) along with verified B-BBEE verification scorecards.",
        "A certified Department of Employment and Labour OHS incident logbook and hazardous substance register.",
        "An audited annual financial statement accompanied by a Bargaining Council wage compliance certificate.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "To reclaim mandatory skills grants (up to 20% of the paid levy), an employer must submit an approved Workplace Skills Plan (WSP) "
        "documenting upcoming staff training for the next year, together with an Annual Training Report (ATR) documenting training completed during the previous year."
    )

    svg = build_sa_legislative_compliance_radar_svg(
        company_name=enterprise["company"],
        seed=rng.randint(1000, 9999),
    )

    return make_6pillar_question(
        title="SDA Levy Mechanics & WSP/ATR Submission",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="02_sda_levy_and_wsp_atr",
        misconception_tag="confusing_wsp_with_eep",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_03_sda_impact_evaluation(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    eval_mode = rng.choice(["positive", "negative"])

    if eval_mode == "positive":
        prompt = (
            f"The board of {enterprise['company']} is reviewing the strategic value of workforce development. "
            f"Which statement best evaluates a primary positive impact (advantage) of the Skills Development Act (SDA) on business performance?"
        )
        correct = "Improves employee productivity and service quality, fostering a globally competitive workforce and addressing critical skill shortages."
        distractors = [
            "Grants absolute employer immunity against any statutory CCMA employee dismissal disputes.",
            "Automatically elevates the enterprise to a Level 1 B-BBEE status regardless of ownership structures.",
            "Exempts the enterprise from paying overtime wages under the Basic Conditions of Employment Act.",
        ]
    else:
        prompt = (
            f"The financial director at {enterprise['company']} notes ongoing operational expenditures tied to training administration. "
            f"Which statement accurately evaluates a negative impact (disadvantage/cost) of the Skills Development Act (SDA) on business operations?"
        )
        correct = "Creates significant administrative burdens and paperwork in compiling WSPs/ATRs, while small enterprises often struggle to reclaim paid levies."
        distractors = [
            "Prohibits businesses from hiring graduates who lack prior accredited SETA learnership experience.",
            "Requires mandatory 50% employee equity ownership dilution for all companies with payroll exceeding R500,000.",
            "Forces employers to grant employees 6 months of fully paid study leave each financial year.",
        ]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The SDA benefits businesses by enhancing skills, labour productivity, and talent retention, while its disadvantages include "
        "heavy administrative reporting requirements, time off work for trainees, and the financial barrier for firms that fail to navigate grant reclaiming."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="SDA Business Impact Evaluation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="03_sda_impact_evaluation",
        misconception_tag="misjudging_sda_burdens_and_benefits",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_04_sda_compliance_and_penalties(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"A newly appointed operational manager at {enterprise['company']} suggests omitting the annual skills levy "
        f"deductions and refusing to register with the relevant SETA to reduce short-term overheads.\n\n"
        f"Which consequence accurately reflects the statutory penalties for non-compliance with the Skills Development Act?"
    )

    correct = (
        "The South African Revenue Service (SARS) and Department of Employment and Labour may impose severe financial interest penalties, "
        "disallow grant recovery, and initiate Labour Court enforcement proceedings."
    )
    distractors = [
        "Immediate expropriation of company physical inventory and automatic deregistration of company CIPC trade registration.",
        "Compulsory imprisonment of all shop stewards and permanent revocation of the firm's private bank accounts.",
        "An immediate downgrade of consumer credit rating under the National Credit Regulator tribunal sanctions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Non-compliance with the Skills Development Act leads to SARS imposing statutory penalty interest on unpaid levies, "
        "total forfeiture of mandatory SETA training grant reimbursements, and potential referral to the Labour Court for non-compliance orders."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="SDA Compliance & Statutory Penalties",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="04_sda_compliance_and_penalties",
        misconception_tag="misunderstanding_statutory_penalties",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_05_lra_purpose_and_rights(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"Following an employee representation petition at {enterprise['company']}, management reviews the constitutional "
        f"mandate of the Labour Relations Act (LRA) (No. 66 of 1995).\n\n"
        f"Which statement best summarizes the core purpose of the LRA regarding workplace relations?"
    )

    correct = (
        "To promote economic development, social justice, and labour peace by regulating the right to organize, "
        "encouraging collective bargaining, and providing statutory mechanisms for resolving labour disputes."
    )
    distractors = [
        "To dictate mandatory selling prices for consumer commodities and prevent unfair commercial price fixing.",
        "To set minimum wage rates across all sectors and limit ordinary working time strictly to 35 hours per week.",
        "To require commercial businesses to allocate 51% equity shares to trade union investment trusts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The LRA gives effect to Section 23 of the South African Constitution. It aims to achieve industrial peace, "
        "advance economic development, promote collective bargaining at bargaining councils, and establish the CCMA for peaceful dispute resolution."
    )

    svg = build_dispute_resolution_lra_ccma_flow_svg(active_step=1, dispute_type="Collective Bargaining Protocol", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="LRA Purpose & Fundamental Rights",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="05_lra_purpose_and_rights",
        misconception_tag="confusing_lra_with_bcea",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_06_lra_bargaining_councils(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} operates within an industrial sector where registered trade unions and employer organizations "
        f"have established a statutory Bargaining Council.\n\n"
        f"What is the statutory role of a Bargaining Council under the Labour Relations Act?"
    )

    correct = (
        "To negotiate collective wage agreements, resolve labour disputes, administer pension/medical funds, "
        "and request the Minister of Employment and Labour to extend collective agreements to non-parties in the sector."
    )
    distractors = [
        "To adjudicate consumer reckless lending complaints and impose statutory interest rate caps on retail debt.",
        "To assess and disburse no-fault compensation for occupational injuries sustained during industrial operations.",
        "To audit and approve corporate annual income tax submissions on behalf of the South African Revenue Service.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Bargaining Councils are statutory bodies formed by registered employer organizations and trade unions. "
        "Their duties include collective bargaining on terms and conditions of employment, dispute prevention and resolution, "
        "and submitting agreements to the Minister for extension across the entire sector."
    )

    svg = build_dispute_resolution_lra_ccma_flow_svg(active_step=2, dispute_type="Bargaining Council Sector Negotiation", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="LRA Bargaining Council Functions",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="06_lra_bargaining_councils",
        misconception_tag="misunderstanding_bargaining_council_powers",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_07_lra_ccma_dispute_resolution(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    dispute = rng.choice(["unfair dismissal", "alleged unfair labour practice", "interpretation of a collective agreement"])

    prompt = (
        f"An employee at {enterprise['company']} has declared a dispute regarding an {dispute} and lodged a referral "
        f"with the Commission for Conciliation, Mediation and Arbitration (CCMA).\n\n"
        f"Which sequence correctly identifies the two primary statutory dispute resolution stages conducted by the CCMA?"
    )

    correct = (
        "Stage 1: Conciliation (facilitated informal meeting to seek mutual settlement); "
        "Stage 2: Arbitration (formal legal hearing resulting in a final, legally binding arbitration award if conciliation fails)."
    )
    distractors = [
        "Stage 1: Criminal prosecution in Magistrates Court; Stage 2: Compulsory Labour Court liquidated damages claim.",
        "Stage 1: Public media inquest; Stage 2: Statutory trade union takeover of company executive management.",
        "Stage 1: Internal board appraisal; Stage 2: Ministerial decree imposing mandatory employee reinstatement.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The CCMA first convenes conciliation, where an independent commissioner assists both parties in reaching a consensus. "
        "If conciliation fails and the dispute remains unresolved, the matter proceeds to arbitration, where the commissioner hears evidence and issues a legally binding award."
    )

    svg = build_dispute_resolution_lra_ccma_flow_svg(active_step=3, dispute_type=dispute.title(), seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="LRA CCMA Dispute Resolution Protocol",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="07_lra_ccma_dispute_resolution",
        misconception_tag="reversing_conciliation_and_arbitration",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_08_lra_strikes_and_lockouts(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"Employees at {enterprise['company']} are considering industrial strike action over a wage dispute. "
        f"Under the Labour Relations Act, what mandatory procedural conditions must be satisfied for a strike to be legally 'protected'?"
    )

    correct = (
        "The dispute must be referred to a Bargaining Council or the CCMA, a certificate of outcome stating the dispute remains unresolved "
        "must be issued (or 30 days must have elapsed), and at least 48 hours written notice of the strike must be given to the employer."
    )
    distractors = [
        "Workers must secure unanimous 100% written agreement from all company shareholders and publish notice in a national gazette 6 months prior.",
        "Workers may strike spontaneously without notice provided that company machinery and inventory remain undamaged.",
        "Trade unions must pay a financial bond to the Department of Labour covering all prospective enterprise operating losses.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under Section 64 of the LRA, a protected strike requires: referral of the dispute to the council/CCMA, issuance of a certificate "
        "of non-resolution (or lapse of 30 days), and giving at least 48 hours' written notice to the employer (or 7 days if the state is employer)."
    )

    svg = build_dispute_resolution_lra_ccma_flow_svg(active_step=4, dispute_type="Protected Industrial Action Notice", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="LRA Protected Strikes & Lockouts",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="08_lra_strikes_and_lockouts",
        misconception_tag="misunderstanding_strike_procedural_requirements",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_09_lra_workplace_forums(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} employs {enterprise['employees']} workers. The majority trade union requests the establishment "
        f"of a Workplace Forum under Chapter 5 of the Labour Relations Act.\n\n"
        f"Which condition and statutory function correctly describe Workplace Forums under the LRA?"
    )

    correct = (
        "Can only be initiated by a registered trade union representing the majority of workers in a workplace with more than 100 employees, "
        "focusing on consultation and joint decision-making rather than collective wage bargaining."
    )
    distractors = [
        "May be formed in any micro-enterprise with at least 5 workers to negotiate executive salary packages and dividend payouts.",
        "Operates as a replacement for trade unions, possessing statutory authority to seize control of enterprise board meetings.",
        "Focuses strictly on enforcing criminal penalties against workers who refuse overtime assignments.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Workplace Forums promote worker participation in operational decision-making. Under the LRA, they can only be applied for by "
        "a majority trade union in enterprises employing more than 100 employees. They deliberate on non-wage matters like restructuring, "
        "health and safety, and training via consultation and joint decision-making."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="LRA Workplace Forum Mandates",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="09_lra_workplace_forums",
        misconception_tag="confusing_workplace_forums_with_trade_unions",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_10_lra_impact_evaluation(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    angle = rng.choice(["positive", "negative"])

    if angle == "positive":
        prompt = (
            f"The executive committee of {enterprise['company']} is analyzing the impact of the Labour Relations Act (LRA). "
            f"Which statement best describes a positive impact (advantage) of the LRA on business operations?"
        )
        correct = (
            "Provides institutional framework for peaceful dispute resolution through the CCMA, reducing unprocedural wildcat strikes "
            "and establishing clear collective bargaining protocols."
        )
        distractors = [
            "Grants management unilateral authority to dismiss employees without disciplinary hearings during periods of economic contraction.",
            "Eliminates trade union membership contributions and bans employee picketing completely.",
            "Exempts companies from paying severance compensation during operational retrenchments.",
        ]
    else:
        prompt = (
            f"The operations director at {enterprise['company']} is discussing labor productivity constraints. "
            f"Which statement accurately evaluates a negative impact (disadvantage) of the LRA on employers?"
        )
        correct = (
            "Complex statutory dispute procedures and strike rules can lead to prolonged operational stoppages, "
            "while strict dismissal criteria restrict managerial flexibility and increase legal compliance costs."
        )
        distractors = [
            "Employers are forced to double employee salaries whenever a competitor opens in the same municipal district.",
            "Trade unions are granted automatic ownership of 50% of the company's patent and intellectual property portfolio.",
            "Employees are legally allowed to seize factory premises indefinitely without any procedural notification.",
        ]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The LRA benefits businesses by promoting industrial peace and structured dispute mechanisms, but can also pose challenges "
        "through costly, lengthy procedural dismissal processes and the operational vulnerability of protected strikes."
    )

    svg = build_dispute_resolution_lra_ccma_flow_svg(active_step=2, dispute_type="Strategic Impact Assessment", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="LRA Strategic Impact Evaluation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="10_lra_impact_evaluation",
        misconception_tag="ignoring_dual_nature_of_lra_impacts",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_11_eea_purpose_and_discrimination(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} is auditing its recruitment practices in accordance with the Employment Equity Act (EEA) (No. 55 of 1998).\n\n"
        f"Which statement best outlines the primary purpose of the EEA and its stance on workplace discrimination?"
    )

    correct = (
        "To promote equity in the workplace by eliminating unfair direct and indirect discrimination (e.g. race, gender, disability) "
        "and implementing affirmative action measures to redress historical imbalances."
    )
    distractors = [
        "To determine minimum overtime pay multipliers and statutory meal break durations across commercial enterprises.",
        "To establish a compulsory compensation insurance fund for industrial disease sufferers funded by state grants.",
        "To enforce price transparency on retail consumer credit agreements and prohibit misleading advertisements.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The Employment Equity Act aims to achieve equality in the workplace through two main pillars: eliminating unfair discrimination "
        "on grounds such as race, gender, pregnancy, marital status, and disability; and implementing affirmative action measures."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="EEA Purpose & Anti-Discrimination Principles",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="11_eea_purpose_and_discrimination",
        misconception_tag="confusing_eea_with_bcea",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_12_eea_designated_groups_and_affirmative_action(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"In drafting an affirmative action staffing policy for {enterprise['company']}, human resources manager "
        f"{enterprise['director']} must correctly identify the beneficiaries recognized under the Employment Equity Act.\n\n"
        f"Which category precisely defines the 'designated groups' entitled to affirmative action measures under the EEA?"
    )

    correct = "Black people (Africans, Coloureds, and Indians), women of all races, and persons with disabilities."
    distractors = [
        "Foreign migrant workers, contract casual laborers, and temporary agency personnel regardless of nationality.",
        "Only executive directors and majority shareholders possessing tertiary postgraduate degrees.",
        "Trade union shop stewards and bargaining council dispute commissioners exclusively.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under Section 1 of the Employment Equity Act, 'designated groups' are defined specifically as black people "
        "(a generic term referring to Africans, Coloureds, and Indians), women, and persons with disabilities who are South African citizens."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="EEA Designated Groups & Affirmative Action",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="12_eea_designated_groups_and_affirmative_action",
        misconception_tag="misidentifying_designated_groups",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_13_eea_designated_employers_and_plan(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} employs {enterprise['employees']} staff members. "
        f"Under Chapter 3 of the Employment Equity Act, what criteria classify an organization as a 'designated employer', "
        f"and what statutory plan must it prepare?"
    )

    correct = (
        "An employer employing 50 or more employees (or meeting statutory sectoral turnover thresholds); "
        "it must formulate, implement, and monitor an Employment Equity Plan (EEP) to achieve numerical demographic targets."
    )
    distractors = [
        "Any sole proprietorship with annual revenue under R500,000; it must compile a Workplace Skills Plan exclusively.",
        "Only state-owned enterprises and municipal departments; private firms are entirely exempt from EEP filings.",
        "Enterprises with more than 1,000 workers; they must submit monthly payroll registers to the CCMA registry.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A 'designated employer' under the EEA is an employer who employs 50 or more employees, or meets specific annual turnover thresholds "
        "stipulated by schedule 4 of the Act. Designated employers must consult employees, conduct a workplace analysis, and prepare an Employment Equity Plan (EEP)."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="EEA Designated Employer Criteria & EEP",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="13_eea_designated_employers_and_plan",
        misconception_tag="misunderstanding_designated_employer_thresholds",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_14_eea_compliance_and_penalties(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"A labour inspector visits {enterprise['company']} to review their Employment Equity compliance documentation. "
        f"What enforcement powers are held by the Department of Employment and Labour, and what are the penalties for non-compliance?"
    )

    correct = (
        "Inspectors may issue compliance orders; failure to comply can lead to referral to the Labour Court, which may impose substantial "
        "fines (ranging from R1.5 million or up to 2% to 10% of annual turnover for repeat violations)."
    )
    distractors = [
        "Inspectors may immediately arrest company shareholders and freeze all commercial operations without judicial hearing.",
        "Inspectors can force the business to convert into a non-profit company with immediate effect.",
        "Non-compliance results only in a formal verbal reprimand with no potential monetary liability.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under the EEA, labour inspectors can issue compliance orders. The Director-General may conduct reviews, and if an employer fails "
        "to comply, the Labour Court can levy heavy fines starting at R1.5 million or escalating to a percentage of annual turnover for repeat contraventions."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="EEA Enforcement Powers & Fines",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="14_eea_compliance_and_penalties",
        misconception_tag="underestimating_labour_court_eea_penalties",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_15_eea_impact_evaluation(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    aspect = rng.choice(["positive", "negative"])

    if aspect == "positive":
        prompt = (
            f"The human capital committee at {enterprise['company']} is assessing organizational diversity. "
            f"Which statement accurately highlights a primary positive impact (advantage) of the Employment Equity Act on business?"
        )
        correct = (
            "Encourages a diverse workforce that reflects national demographics, promoting varied perspectives, innovation, "
            "and broader consumer market empathy."
        )
        distractors = [
            "Grants the company automatic exemption from paying statutory skills development levies.",
            "Permits management to bypass formal disciplinary hearings when dismissing underperforming staff.",
            "Eliminates employee rights to join registered trade unions or engage in collective bargaining.",
        ]
    else:
        prompt = (
            f"During strategic HR planning at {enterprise['company']}, directors discuss recruitment challenges. "
            f"Which statement reflects a genuine negative impact (challenge/cost) associated with implementing the EEA?"
        )
        correct = (
            "May cause workplace friction if appointments are perceived as tokenism, and businesses can struggle with scarce specialized skills "
            "among designated groups in technical fields."
        )
        distractors = [
            "Prevents companies from generating positive operating profits or expanding retail outlets.",
            "Requires businesses to shut down operations on every municipal election day for 30 consecutive days.",
            "Mandates that 90% of all company sales revenue be paid directly to the Department of Employment and Labour.",
        ]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The EEA provides substantial advantages by mobilizing diverse talent and fostering workplace fairness. Challenges include "
        "heavy compliance documentation, potential resentment among non-designated workers, and intense competition for specialized skills."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="EEA Strategic Impact Assessment",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="15_eea_impact_evaluation",
        misconception_tag="overlooking_workplace_diversity_dynamics",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_16_bcea_purpose_and_working_hours(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} is revising its employment contracts to comply with the Basic Conditions of Employment Act (BCEA) (No. 75 of 1997).\n\n"
        f"What is the statutory maximum for ordinary working hours per week under the BCEA for an employee?"
    )

    correct = "45 hours per week (maximum 9 hours per day for a 5-day work week, or 8 hours per day for a 6-day work week)."
    distractors = [
        "35 hours per week (maximum 7 hours per day regardless of the number of working days).",
        "55 hours per week (maximum 11 hours per day with mandatory unpaid weekend shifts).",
        "60 hours per week (with total working hours determined at the sole discretion of the supervisor).",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under Chapter 2 (Section 9) of the BCEA, an employer may not require or permit an employee to work more than 45 ordinary hours in any week, "
        "which translates to 9 hours in any day if the employee works for 5 days or fewer in a week, or 8 hours in any day if working more than 5 days."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="BCEA Ordinary Working Hours",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="16_bcea_purpose_and_working_hours",
        misconception_tag="confusing_ordinary_hours_with_overtime_limits",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_17_bcea_overtime_and_meal_intervals(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    rate = rng.choice([120, 150, 180, 200])

    prompt = (
        f"A machine operator at {enterprise['company']} earns an ordinary wage of R{rate} per hour and is requested to work overtime on a normal weekday.\n\n"
        f"Under the BCEA, what is the statutory limit on weekly overtime hours, and what is the minimum statutory pay rate for normal overtime work?"
    )

    correct = f"Maximum 10 hours overtime per week, compensated at a minimum of 1.5 times the ordinary hourly rate (R{int(rate * 1.5)}/hour)."
    distractors = [
        f"Maximum 20 hours overtime per week, compensated at the normal flat wage rate of R{rate}/hour without additional pay.",
        f"Maximum 5 hours overtime per week, compensated at 3.0 times the ordinary rate (R{rate * 3}/hour).",
        f"Unlimited overtime hours, compensated only through time-off vouchers redeemable after five years of continuous service.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Section 10 of the BCEA mandates that overtime is voluntary (unless agreed in a contract), cannot exceed 10 hours per week, "
        "and must be remunerated at least at 1.5 times the employee's ordinary wage (or alternatively, granting paid time off)."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="BCEA Overtime Limits & Remuneration Multipliers",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="17_bcea_overtime_and_meal_intervals",
        misconception_tag="miscalculating_overtime_pay_rates",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_18_bcea_leave_provisions_annual_sick(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} is reviewing its leave policies. "
        f"What are the statutory entitlements for annual leave and sick leave under the Basic Conditions of Employment Act?"
    )

    correct = (
        "Annual Leave: At least 21 consecutive days (or 1 day for every 17 days worked); "
        "Sick Leave: 30 days (for 5-day workers) or 36 days (for 6-day workers) over a 3-year sick leave cycle."
    )
    distractors = [
        "Annual Leave: 10 working days; Sick Leave: Unlimited fully paid sick leave without requirement of a doctor's certificate.",
        "Annual Leave: 30 consecutive days; Sick Leave: 5 days per calendar year with unused days expiring every month.",
        "Annual Leave: Granted only after 5 continuous years of service; Sick Leave: Subsidized 100% by CCMA funds.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under the BCEA, employees are entitled to 21 consecutive days of paid annual leave per annual cycle. "
        "Sick leave entitlement equals the number of days an employee would ordinarily work in a 6-week period over each 3-year cycle (30 days for 5-day week workers)."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="BCEA Annual & Sick Leave Provisions",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="18_bcea_leave_provisions_annual_sick",
        misconception_tag="confusing_annual_and_sick_leave_cycles",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_19_bcea_leave_maternity_parental_family(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"An employee at {enterprise['company']} applies for maternity leave. "
        f"What are the statutory conditions governing maternity and parental leave under the BCEA?"
    )

    correct = (
        "An expectant mother is entitled to at least four consecutive months of maternity leave (unpaid by employer unless contracted, "
        "with benefits claimable from UIF), and fathers/partners are entitled to 10 consecutive days of parental leave upon birth of a child."
    )
    distractors = [
        "An employee is entitled to 12 months of fully paid maternity leave funded exclusively by municipal authorities.",
        "Maternity leave is strictly limited to 2 weeks, and the employee forfeits all employment seniority upon return.",
        "Parental leave is legally prohibited in private sector enterprises employing fewer than 500 staff.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Section 25 of the BCEA guarantees at least 4 consecutive months of maternity leave (which may begin 4 weeks before expected birth). "
        "The employer is not statutorily compelled to pay salary, though benefits can be claimed through the Unemployment Insurance Fund (UIF). "
        "Parental leave provides 10 consecutive days."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="BCEA Maternity, Parental & Family Leave",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="19_bcea_leave_maternity_parental_family",
        misconception_tag="assuming_maternity_leave_must_be_fully_paid_by_employer",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_20_bcea_termination_and_child_labour(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} is formalizing its human resource governance protocols regarding notice periods and employment eligibility.\n\n"
        f"Which statement correctly reflects the BCEA requirements regarding notice of termination and the prohibition of child labour?"
    )

    correct = (
        "Notice of termination: 1 week (employed <=6 months), 2 weeks (employed 6-12 months), and 4 weeks (employed >1 year); "
        "employment of children under the age of 15 is strictly prohibited by law."
    )
    distractors = [
        "Notice of termination is 6 months regardless of tenure; children aged 12 and above may work night shifts in heavy manufacturing.",
        "No written notice is required for termination; child labour is permissible provided parents give written consent.",
        "Notice must be 1 full year for all permanent staff; child labour restrictions apply only to state-owned enterprises.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Section 37 of the BCEA sets statutory minimum notice periods: 1 week (<=6 months), 2 weeks (6-12 months), and 4 weeks (>=1 year). "
        "Section 43 strictly bans child labour under the age of 15 (or under the minimum school-leaving age)."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="BCEA Termination Notice & Child Labour Prohibition",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="20_bcea_termination_and_child_labour",
        misconception_tag="misunderstanding_statutory_notice_periods",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_21_bcea_impact_evaluation(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    perspective = rng.choice(["positive", "negative"])

    if perspective == "positive":
        prompt = (
            f"The human resources executive at {enterprise['company']} is presenting a report on workplace standards. "
            f"Which statement reflects a major positive impact (advantage) of the Basic Conditions of Employment Act (BCEA)?"
        )
        correct = (
            "Establishes fair, standardized minimum floor of employment conditions, preventing exploitation, boosting employee loyalty, "
            "and reducing workplace disputes."
        )
        distractors = [
            "Grants employers complete discretion to alter shift rosters without prior consultation or overtime compensation.",
            "Eliminates mandatory pension deductions and payroll taxes for all retail enterprises.",
            "Allows companies to set working hours at 70 hours per week during peak holiday seasons.",
        ]
    else:
        prompt = (
            f"The plant operations manager at {enterprise['company']} expresses concern regarding operational flexibility. "
            f"Which statement highlights a notable negative impact (disadvantage) of the BCEA for businesses?"
        )
        correct = (
            "Increases operational payroll costs through overtime and Sunday premium pay rates, while strict working hour caps limit "
            "production agility during sudden demand spikes."
        )
        distractors = [
            "Prohibits businesses from hiring workers who have not completed tertiary university degrees.",
            "Forces commercial enterprises to close all business operations at noon on Fridays.",
            "Requires businesses to provide company cars to all employees regardless of role.",
        ]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The BCEA protects vulnerable workers and sets a stable operational foundation, but introduces rigidity in shift scheduling "
        "and inflates labour costs through mandatory premium overtime and leave obligations."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="BCEA Business Impact Evaluation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="21_bcea_impact_evaluation",
        misconception_tag="ignoring_cost_implications_of_bcea",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_22_coida_purpose_and_compensation_fund(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} operates heavy industrial machinery. "
        f"Under the Compensation for Occupational Injuries and Diseases Act (COIDA) (No. 61 of 1997), "
        f"how is the Compensation Fund financed, and what is its primary purpose?"
    )

    correct = (
        "Financed solely through annual assessment fees paid by employers based on annual payroll and industry risk categories; "
        "it provides compensation for medical expenses and loss of income resulting from workplace accidents or occupational diseases."
    )
    distractors = [
        "Financed through mandatory 5% monthly deductions from employee wages; it covers personal vehicle maintenance.",
        "Funded exclusively by donations from international trade federations; it pays bonuses for high production output.",
        "Financed by consumer credit levies; it settles unpaid customer debt defaults.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under COIDA, employers register with the Compensation Commissioner and pay annual assessment levies calculated from their leviable payroll "
        "and sector risk profile. Employees do not contribute to the fund. The fund compensates workers who suffer work-related injuries or contract occupational diseases."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="COIDA Purpose & Compensation Fund Financing",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="22_coida_purpose_and_compensation_fund",
        misconception_tag="believing_employees_pay_coida_levies",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_23_coida_claims_and_reporting_procedure(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"A factory technician at {enterprise['company']} suffers a severe hand fracture while repairing assembly equipment on site.\n\n"
        f"What is the statutory reporting procedure that {enterprise['director']} must follow under COIDA to lodge a valid claim?"
    )

    correct = (
        "The employee must report the accident immediately to the employer; the employer must formally report the injury "
        "to the Compensation Commissioner within 7 days (or 14 days for occupational disease) using the prescribed W.Cl.2 form."
    )
    distractors = [
        "The employer must notify the CCMA within 24 hours to schedule an immediate conciliation hearing.",
        "The employee must sue the employer in the High Court within 3 days for civil common law negligence damages.",
        "The employer reports the injury only if the employee requires medical leave exceeding 6 consecutive months.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "COIDA mandates that an injured employee must give verbal or written notice to the employer as soon as possible. "
        "The employer is statutorily required to submit an Employer's Report of Accident (form W.Cl.2) along with medical reports to the Commissioner within 7 days."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="COIDA Accident Reporting Procedure",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="23_coida_claims_and_reporting_procedure",
        misconception_tag="misunderstanding_coida_statutory_reporting_timelines",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_24_coida_employer_immunity_and_exclusions(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"An injured employee at {enterprise['company']} attempts to institute a common-law civil lawsuit against the company for pain and suffering.\n\n"
        f"Under Section 35 of COIDA, what legal protection (immunity) is granted to employers, and what is an exclusion from compensation?"
    )

    correct = (
        "Employers are indemnified against civil damages lawsuits by employees for occupational injuries (COIDA is the sole remedy); "
        "compensation is excluded if the injury was caused by the employee's deliberate and willful misconduct (unless resulting in serious disablement or death)."
    )
    distractors = [
        "Employers face automatic criminal imprisonment for all workplace accidents; no compensation is ever paid for fractures.",
        "Employees can sue for unlimited punitive damages in addition to receiving full Compensation Fund payouts.",
        "Employers receive zero legal protection and must cover 100% of claims from private retained profits.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under Section 35 of COIDA, no action for damages may be instituted by an employee against an employer for occupational injury. "
        "This 'no-fault immunity' protects businesses. Claims are disqualified if caused by willful misconduct (like drunkenness), unless serious disability or death occurs."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="COIDA Employer Immunity & Exclusions",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="24_coida_employer_immunity_and_exclusions",
        misconception_tag="believing_employees_can_freely_sue_employers_outside_coida",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_25_coida_impact_evaluation(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    angle = rng.choice(["positive", "negative"])

    if angle == "positive":
        prompt = (
            f"The legal advisor of {enterprise['company']} outlines the strategic advantages of COIDA. "
            f"Which statement best evaluates a primary positive impact (advantage) of COIDA on employers?"
        )
        correct = (
            "Protects businesses from catastrophic financial liability and expensive common-law litigation by replacing civil claims "
            "with a structured, predictable collective state compensation system."
        )
        distractors = [
            "Exempts the enterprise from having to maintain physical occupational safety standards or protective equipment.",
            "Grants employers complete control over medical treatment decisions for injured workers.",
            "Allows the enterprise to withhold wages from employees who lodge accident reports.",
        ]
    else:
        prompt = (
            f"The payroll manager at {enterprise['company']} reviews the operational complexities of COIDA. "
            f"Which statement accurately evaluates a negative impact (disadvantage) of COIDA for employers?"
        )
        correct = (
            "Imposes mandatory annual assessment levy costs that increase if the firm's accident track record deteriorates, "
            "along with tedious administrative paperwork and delays in commissioner claim processing."
        )
        distractors = [
            "Forces businesses to pay lifetime pensions to employees who suffer minor paper cuts.",
            "Requires employers to purchase commercial medical aid packages for all employees' extended families.",
            "Mandates that factory equipment be decommissioned for 12 months after any minor workplace mishap.",
        ]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "COIDA shields employers from costly lawsuits and provides guaranteed income and medical relief for injured workers. "
        "Disadvantages include the payment of annual assessment levies, administrative reporting burdens, and bureaucratic delays in fund adjudication."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="COIDA Strategic Impact Evaluation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="25_coida_impact_evaluation",
        misconception_tag="overlooking_administrative_delays_of_coida",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


SUBSKILLS_01_25 = [
    ("01_sda_purpose_and_setas", gen_01_sda_purpose_and_setas),
    ("02_sda_levy_and_wsp_atr", gen_02_sda_levy_and_wsp_atr),
    ("03_sda_impact_evaluation", gen_03_sda_impact_evaluation),
    ("04_sda_compliance_and_penalties", gen_04_sda_compliance_and_penalties),
    ("05_lra_purpose_and_rights", gen_05_lra_purpose_and_rights),
    ("06_lra_bargaining_councils", gen_06_lra_bargaining_councils),
    ("07_lra_ccma_dispute_resolution", gen_07_lra_ccma_dispute_resolution),
    ("08_lra_strikes_and_lockouts", gen_08_lra_strikes_and_lockouts),
    ("09_lra_workplace_forums", gen_09_lra_workplace_forums),
    ("10_lra_impact_evaluation", gen_10_lra_impact_evaluation),
    ("11_eea_purpose_and_discrimination", gen_11_eea_purpose_and_discrimination),
    ("12_eea_designated_groups_and_affirmative_action", gen_12_eea_designated_groups_and_affirmative_action),
    ("13_eea_designated_employers_and_plan", gen_13_eea_designated_employers_and_plan),
    ("14_eea_compliance_and_penalties", gen_14_eea_compliance_and_penalties),
    ("15_eea_impact_evaluation", gen_15_eea_impact_evaluation),
    ("16_bcea_purpose_and_working_hours", gen_16_bcea_purpose_and_working_hours),
    ("17_bcea_overtime_and_meal_intervals", gen_17_bcea_overtime_and_meal_intervals),
    ("18_bcea_leave_provisions_annual_sick", gen_18_bcea_leave_provisions_annual_sick),
    ("19_bcea_leave_maternity_parental_family", gen_19_bcea_leave_maternity_parental_family),
    ("20_bcea_termination_and_child_labour", gen_20_bcea_termination_and_child_labour),
    ("21_bcea_impact_evaluation", gen_21_bcea_impact_evaluation),
    ("22_coida_purpose_and_compensation_fund", gen_22_coida_purpose_and_compensation_fund),
    ("23_coida_claims_and_reporting_procedure", gen_23_coida_claims_and_reporting_procedure),
    ("24_coida_employer_immunity_and_exclusions", gen_24_coida_employer_immunity_and_exclusions),
    ("25_coida_impact_evaluation", gen_25_coida_impact_evaluation),
]

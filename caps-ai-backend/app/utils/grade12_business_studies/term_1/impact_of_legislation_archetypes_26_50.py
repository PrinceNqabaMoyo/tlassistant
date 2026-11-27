"""Grade 12 Business Studies Term 1 Topic 1: Impact of recent legislation on businesses.
Archetypes 26–50: B-BBEE, NCA, CPA, and Master Legislative Compliance Synthesis.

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
    build_bbbee_five_pillars_scorecard_svg,
    build_sa_legislative_compliance_radar_svg,
    make_6pillar_question,
)


def gen_26_bbbee_historical_context_and_aims(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"The board of {enterprise['company']} is reviewing its statutory alignment with the Broad-Based Black Economic "
        f"Empowerment (B-BBEE) Act (No. 53 of 2003, as amended in 2013).\n\n"
        f"Which statement best explains why South Africa transitioned from narrow BEE to Broad-Based Black Economic Empowerment (B-BBEE)?"
    )

    correct = (
        "Narrow BEE concentrated wealth and equity in the hands of a few politically connected individuals, whereas B-BBEE aims to distribute "
        "wealth broadly across all black South Africans through skills, employment equity, supplier development, and community investment."
    )
    distractors = [
        "Narrow BEE applied only to agricultural cooperatives, whereas B-BBEE mandates state ownership of all listed corporate equities.",
        "Narrow BEE focused entirely on export currency regulations, whereas B-BBEE establishes statutory retail price ceilings.",
        "Narrow BEE prohibited foreign direct investment, whereas B-BBEE completely abolishes corporate taxation for compliant firms.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Narrow BEE focused almost exclusively on equity transfer and direct ownership, which benefited only a small elite. "
        "The Broad-Based Black Economic Empowerment Act expanded transformation to include management control, skills training, "
        "preferential procurement, enterprise development, and socio-economic community initiatives."
    )

    svg = build_bbbee_five_pillars_scorecard_svg(active_pillar=None, level=1, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="B-BBEE Historical Rationale & Broad Transformation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="26_bbbee_historical_context_and_aims",
        misconception_tag="confusing_narrow_bee_with_broad_based_bee",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_27_bbbee_pillar_ownership(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"Under the Amended B-BBEE Codes of Good Practice, {enterprise['company']} is restructuring its capital equity.\n\n"
        f"What is the maximum weighting points allocated to the Ownership element on the generic scorecard, "
        f"and what core metrics are measured under this pillar?"
    )

    correct = (
        "25 points; measuring voting rights held by black people/black women, economic interest (share of dividends), "
        "and net value realization (unencumbered equity ownership)."
    )
    distractors = [
        "10 points; measuring the total number of trade union members employed on permanent contracts.",
        "40 points; measuring company contributions toward municipal infrastructure and public healthcare.",
        "5 points; measuring executive director attendance at parliamentary portfolio committee hearings.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The Ownership element carries 25 points on the generic B-BBEE scorecard. It measures voting rights of black individuals, "
        "economic interest (dividend entitlement), ownership by designated groups (such as youth and women), and net value debt amortization."
    )

    svg = build_bbbee_five_pillars_scorecard_svg(active_pillar="ownership", level=2, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="B-BBEE Pillar: Ownership",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="27_bbbee_pillar_ownership",
        misconception_tag="misattributing_scorecard_weightings",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_28_bbbee_pillar_management_control(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} is reviewing its executive committee and board composition under the Amended B-BBEE Codes.\n\n"
        f"What is the weighting and focus of the Management Control element on the generic B-BBEE scorecard?"
    )

    correct = (
        "19 points (plus bonus points); measuring black executive and non-executive board representation, "
        "executive management, senior management, and black female representation across executive tiers."
    )
    distractors = [
        "30 points; evaluating the company's financial liquidity ratio and debt-to-equity leverage.",
        "15 points; tracking the total number of foreign expatriates holding managerial work permits.",
        "50 points; measuring customer satisfaction ratings gathered through online retail surveys.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The Management Control pillar carries 19 points on the generic scorecard (combining the former board and employment equity management tiers). "
        "It evaluates board participation, executive directors, and senior/middle management representation of black persons and black women."
    )

    svg = build_bbbee_five_pillars_scorecard_svg(active_pillar="management", level=3, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="B-BBEE Pillar: Management Control",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="28_bbbee_pillar_management_control",
        misconception_tag="confusing_management_control_with_ownership",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_29_bbbee_pillar_skills_development(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    payroll = rng.choice([10000000, 15000000, 20000000])
    target_spend = int(payroll * 0.06)

    prompt = (
        f"{enterprise['company']} has an annual leviable payroll of R{payroll:,}. Under the Skills Development priority element "
        f"of the B-BBEE scorecard (carrying 20 points + 5 bonus points), what is the statutory expenditure target for training black employees?"
    )

    correct = f"6% of leviable payroll (R{target_spend:,}) invested into accredited training, learnerships, apprenticeships, and internships for black employees."
    distractors = [
        f"1% of leviable payroll (R{payroll//100:,}) invested into general recreational sports club facilities for all staff.",
        f"15% of total gross profit donated directly to foreign educational textbook publishers.",
        f"50% of operating cash flow allocated exclusively to executive management MBA tuition overseas.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under the Amended B-BBEE Codes, the Skills Development element carries 20 points (plus 5 bonus points) and requires a qualifying "
        "enterprise to spend 6% of its leviable payroll on accredited training for black people (including bursaries, learnerships, and technical apprenticeships)."
    )

    svg = build_bbbee_five_pillars_scorecard_svg(active_pillar="skills", level=2, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="B-BBEE Pillar: Skills Development",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="29_bbbee_pillar_skills_development",
        misconception_tag="misstating_bbbee_skills_spend_percentage",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_30_bbbee_pillar_enterprise_supplier_dev(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} seeks to maximize its scorecard rating. "
        f"What is the total point weighting and breakdown of the Enterprise and Supplier Development (ESD) pillar under the Amended B-BBEE Codes?"
    )

    correct = (
        "40 points (plus bonus points); comprising Preferential Procurement (25 points), Supplier Development contributions (10 points), "
        "and Enterprise Development contributions (5 points)."
    )
    distractors = [
        "20 points; comprising solely international export rebates and foreign trade credit subsidies.",
        "15 points; comprising donations to national political campaign funds and electoral advertising.",
        "60 points; measuring the total physical square meters of warehousing facilities owned by suppliers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Enterprise and Supplier Development (ESD) is the heaviest element on the generic scorecard, carrying 40 points total: "
        "Preferential Procurement from compliant/black-owned suppliers (25 points), Supplier Development (10 points), and Enterprise Development (5 points)."
    )

    svg = build_bbbee_five_pillars_scorecard_svg(active_pillar="esd", level=1, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="B-BBEE Pillar: Enterprise & Supplier Development",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="30_bbbee_pillar_enterprise_supplier_dev",
        misconception_tag="misunderstanding_esd_component_breakdown",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_31_bbbee_pillar_socio_economic_dev(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} is budgeting for community development programs. "
        f"What is the statutory compliance target and point weighting for the Socio-Economic Development (SED) element on the generic B-BBEE scorecard?"
    )

    correct = (
        "5 points; requiring an annual qualifying contribution equal to at least 1% of Net Profit After Tax (NPAT) "
        "directed at initiatives facilitating sustainable economic access for black beneficiaries."
    )
    distractors = [
        "25 points; requiring 10% of total turnover to be distributed in cash vouchers to local municipal councils.",
        "15 points; requiring the enterprise to build private toll roads in rural communities.",
        "2 points; requiring zero financial spend provided the company displays community posters in reception.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The Socio-Economic Development (SED) element carries 5 points on the generic scorecard. The compliance target is 1% of "
        "Net Profit After Tax (NPAT) invested in community development, education, and healthcare projects where at least 75% of beneficiaries are black."
    )

    svg = build_bbbee_five_pillars_scorecard_svg(active_pillar="sed", level=1, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="B-BBEE Pillar: Socio-Economic Development",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="31_bbbee_pillar_socio_economic_dev",
        misconception_tag="confusing_sed_with_esd",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_32_bbbee_scorecard_levels_and_recognition(rng: random.Random) -> Dict[str, Any]:
    levels_data = [
        (1, 100, 135, "Level 1 (>=100 points) gives 135% procurement recognition"),
        (2, 95, 125, "Level 2 (95–99 points) gives 125% procurement recognition"),
        (3, 90, 110, "Level 3 (90–94 points) gives 110% procurement recognition"),
        (4, 80, 100, "Level 4 (80–89 points) gives 100% procurement recognition"),
    ]
    lvl, min_pts, recog, desc = rng.choice(levels_data)
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} achieved a verified scorecard score of {min_pts + rng.randint(0, 3)} points on the generic scorecard.\n\n"
        f"Which B-BBEE Contributor Level and B-BBEE Procurement Recognition Level does this score correspond to?"
    )

    correct = f"Level {lvl} Contributor status, offering {recog}% B-BBEE procurement recognition to corporate clients."
    distractors = [
        f"Level {lvl + 2} Contributor status, offering 50% B-BBEE procurement recognition.",
        f"Non-compliant Contributor status, offering 0% procurement recognition until full audited re-assessment.",
        f"Level 8 Contributor status, offering 10% procurement recognition regardless of points.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        f"Under the Amended Codes: Level 1 (>=100 pts) = 135% recognition; Level 2 (95–99 pts) = 125%; "
        f"Level 3 (90–94 pts) = 110%; Level 4 (80–89 pts) = 100%; Level 5 (75–79 pts) = 80%; Level 6 (70–74 pts) = 60%; "
        f"Level 7 (55–69 pts) = 50%; Level 8 (40–54 pts) = 10%; Non-compliant (<40 pts) = 0%."
    )

    svg = build_bbbee_five_pillars_scorecard_svg(active_pillar=None, level=lvl, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="B-BBEE Scorecard Levels & Procurement Recognition",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="32_bbbee_scorecard_levels_and_recognition",
        misconception_tag="miscalculating_procurement_recognition_percentage",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_33_bbbee_discounting_principle_priority_elements(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} achieved 92 points on its overall B-BBEE scorecard (ordinarily qualifying for Level 3 status), "
        f"but failed to achieve the mandatory 40% sub-minimum threshold on the Skills Development priority element.\n\n"
        f"What is the statutory consequence of the 'discounting principle' under the Amended B-BBEE Codes?"
    )

    correct = (
        "The enterprise is penalized by being discounted by one full level, resulting in its verified status dropping from Level 3 to Level 4."
    )
    distractors = [
        "The enterprise is automatically classified as completely Non-Compliant (0% recognition) and disqualified from trading.",
        "The enterprise is fined R5,000,000 by the B-BBEE Commission, and its board of directors is dissolved.",
        "The enterprise is exempt from any penalty provided its Ownership element exceeds 50% black shareholding.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under the Amended B-BBEE Codes, there are three Priority Elements: Ownership, Skills Development, and Enterprise & Supplier Development (ESD). "
        "A large enterprise must achieve a 40% sub-minimum in all three; failing to achieve the sub-minimum in any priority element results "
        "in the enterprise being discounted by one level on its final score."
    )

    svg = build_bbbee_five_pillars_scorecard_svg(active_pillar="skills", level=4, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="B-BBEE Discounting Principle & Priority Elements",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="33_bbbee_discounting_principle_priority_elements",
        misconception_tag="misunderstanding_subminimum_discounting_rule",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_34_bbbee_impact_evaluation(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    angle = rng.choice(["positive", "negative"])

    if angle == "positive":
        prompt = (
            f"The marketing director at {enterprise['company']} explains the commercial advantages of their Level 1 B-BBEE rating. "
            f"Which statement best evaluates a primary positive impact (advantage) of B-BBEE compliance for a business?"
        )
        correct = (
            "Enables the enterprise to secure state tenders, enter public sector procurement chains, attract multinational corporate clients, "
            "and gain a decisive competitive advantage in local markets."
        )
        distractors = [
            "Exempts the enterprise from paying standard value-added tax (VAT) on imported machinery.",
            "Grants company directors lifetime immunity against civil consumer protection lawsuits.",
            "Guarantees that the company will receive zero competition from foreign imported products.",
        ]
    else:
        prompt = (
            f"The chief executive officer at {enterprise['company']} discusses the operational costs of B-BBEE verification. "
            f"Which statement accurately highlights a major negative impact (challenge/cost) of B-BBEE compliance?"
        )
        correct = (
            "Incurs substantial administrative expenses, annual verification audit fees, potential share dilution in ownership deals, "
            "and operational complexities in managing supplier verification chains."
        )
        distractors = [
            "Prohibits businesses from hiring local South African citizens in technical positions.",
            "Forces commercial enterprises to donate 100% of their net operating profits to government agencies.",
            "Compels businesses to relocate their head offices into foreign neighbouring states.",
        ]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "B-BBEE offers vital strategic advantages in winning public and private contracts and supporting national redress. "
        "However, compliance incurs verification audit fees, equity dilution costs, and rigorous ongoing administration."
    )

    svg = build_bbbee_five_pillars_scorecard_svg(active_pillar=None, level=1, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="B-BBEE Strategic Impact Evaluation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="34_bbbee_impact_evaluation",
        misconception_tag="ignoring_commercial_tradeoffs_of_bbbee",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_35_bbbee_fronting_practices_and_penalties(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"A competitor of {enterprise['company']} listed black employees as executive directors on paper to obtain state contracts, "
        f"while denying them decision-making authority and paying them standard administrative wages.\n\n"
        f"What is this illegal practice called under the B-BBEE Act, and what statutory penalties apply?"
    )

    correct = (
        "B-BBEE Fronting (misrepresentation of B-BBEE status); punishable by a fine of up to 10% of the company's annual turnover "
        "and/or imprisonment of culpable directors for up to 10 years, plus a 10-year ban on state contracts."
    )
    distractors = [
        "Constructive dismissal; punishable solely by a verbal warning issued by a municipal magistrate.",
        "Lawful affirmative action; completely permitted under South African commercial law with no penalties.",
        "Unfair labour practice; requiring only that the company refund 1% of its annual skills development levy.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Section 13O of the amended B-BBEE Act criminalizes 'fronting practices' (deceptive schemes to undermine transformation). "
        "Offenders face imprisonment of up to 10 years, corporate fines up to 10% of annual turnover, and a 10-year ban from doing business with the organ of state."
    )

    svg = build_bbbee_five_pillars_scorecard_svg(active_pillar="ownership", level=8, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="B-BBEE Fronting Practices & Statutory Penalties",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="35_bbbee_fronting_practices_and_penalties",
        misconception_tag="underestimating_criminal_consequences_of_fronting",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_36_nca_purpose_and_scope(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} provides credit facilities and installment sales to retail consumers. "
        f"Under the National Credit Act (NCA) (No. 34 of 2005), what is the overarching purpose of the legislation?"
    )

    correct = (
        "To promote a fair, transparent, and accessible credit market, prevent reckless credit granting, curb consumer over-indebtedness, "
        "and regulate credit providers through the National Credit Regulator (NCR)."
    )
    distractors = [
        "To guarantee that all South African citizens receive interest-free commercial loans funded by the Reserve Bank.",
        "To eliminate all commercial credit and enforce cash-only transactions across the economy.",
        "To mandate that commercial banks surrender 50% of customer savings deposits to municipal welfare programs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The National Credit Act (NCA No. 34 of 2005) aims to protect consumers by establishing rights, prohibiting unfair credit marketing, "
        "mandating affordability assessments to stop reckless lending, and establishing the National Credit Regulator (NCR) and National Consumer Tribunal."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="NCA Purpose & Regulatory Scope",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="36_nca_purpose_and_scope",
        misconception_tag="confusing_nca_with_cpa",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_37_nca_reckless_lending_and_affordability(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"A credit manager at {enterprise['company']} approves an R85,000 retail credit agreement without checking the applicant's "
        f"credit bureau record or evaluating their existing debt obligations and monthly income.\n\n"
        f"Under the National Credit Act, what is this practice classified as, and what legal remedy may a court order?"
    )

    correct = (
        "Reckless credit granting; a court or tribunal can set aside all or part of the consumer's obligations under the agreement, "
        "or suspend the force and effect of the credit agreement completely."
    )
    distractors = [
        "Standard commercial discretion; the consumer remains 100% liable for all capital and double interest charges.",
        "Constructive credit extension; the credit provider receives an immediate bonus grant from the NCR.",
        "Unfair labour practice; referred to the CCMA for immediate bilateral conciliation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under Section 80 of the NCA, credit is reckless if the credit provider failed to conduct a proper assessment of the consumer's "
        "financial means and debt obligations, or entered into the agreement despite the consumer being clearly over-indebted. "
        "Courts can declare the agreement reckless and suspend or write off the debt."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="NCA Reckless Lending & Affordability Assessments",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="37_nca_reckless_lending_and_affordability",
        misconception_tag="misunderstanding_reckless_credit_remedies",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_38_nca_pre_agreement_quotation(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    days = 5

    prompt = (
        f"A customer applies for credit financing at {enterprise['company']}. "
        f"What statutory document must {enterprise['company']} provide before concluding the credit agreement, "
        f"and for how long is this document legally binding on the credit provider under the NCA?"
    )

    correct = (
        f"A standardized pre-agreement statement and quotation disclosing the total cost of credit (capital, interest rate, fees, and insurance); "
        f"it is legally binding on the credit provider for {days} business days."
    )
    distractors = [
        "A verbal confirmation of approval; legally binding for 24 hours only.",
        "An irrevocable cession of the consumer's primary residential property; binding for 30 calendar days.",
        "A draft employment equity certificate; binding for 1 calendar year.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under Section 92 of the NCA, a credit provider must give the consumer a pre-agreement statement and quotation detailing the principal debt, "
        "interest rate, deposit, monthly repayments, and total cost of credit. The quotation is binding on the provider for 5 business days."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="NCA Pre-Agreement Quotation Mechanics",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="38_nca_pre_agreement_quotation",
        misconception_tag="confusing_quotation_binding_periods",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_39_nca_consumer_credit_rights(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"A consumer's loan application is declined by {enterprise['company']}. "
        f"Which fundamental consumer right is protected under the National Credit Act in this circumstance?"
    )

    correct = (
        "The right to receive written reasons for credit refusal upon request, the right to confidentiality of personal information, "
        "and the right to inspect and challenge credit bureau records for inaccuracies free of charge once a year."
    )
    distractors = [
        "The right to immediate court-ordered payment of compensation equal to the loan value requested.",
        "The right to demand executive shares in the credit institution without providing consideration.",
        "The right to compel the Minister of Finance to co-sign the refused loan agreement.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Consumers have statutory rights under the NCA: the right to apply for credit, the right not to be discriminated against, "
        "the right to be given reasons in writing if credit is declined, and the right to access credit records and challenge errors at credit bureaus."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="NCA Consumer Credit Rights",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="39_nca_consumer_credit_rights",
        misconception_tag="overlooking_credit_refusal_disclosure_rights",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_40_nca_debt_counselling_and_review(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"An over-indebted customer who owes money to {enterprise['company']} applies for debt review through a registered debt counsellor.\n\n"
        f"What is the statutory objective of debt counselling under the National Credit Act, and what protection does the consumer receive?"
    )

    correct = (
        "To restructure the consumer's debt repayment terms (e.g. extending repayment horizons and reducing monthly instalments) "
        "to ensure affordable debt settlement, while prohibiting credit providers from taking legal debt recovery action during the review."
    )
    distractors = [
        "To automatically cancel all principal debts permanently and order credit providers to pay damages to the consumer.",
        "To immediately seize all assets of the credit provider and transfer them into a state welfare trust.",
        "To incarcerate the debtor in a correctional facility until all outstanding arrears are paid in full.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under Section 86 of the NCA, debt counselling allows an over-indebted consumer to restructure debts through a negotiated plan "
        "endorsed by the Magistrates Court. While under debt review, credit providers are prohibited from enforcing legal action against the consumer."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="NCA Debt Counselling & Review Process",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="40_nca_debt_counselling_and_review",
        misconception_tag="misunderstanding_debt_review_protections",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_41_nca_impact_evaluation(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    angle = rng.choice(["positive", "negative"])

    if angle == "positive":
        prompt = (
            f"The credit director at {enterprise['company']} reviews the long-term impact of the National Credit Act. "
            f"Which statement best describes a positive impact (advantage) of the NCA on credit-granting businesses?"
        )
        correct = (
            "Lowers the incidence of bad debts and customer defaults by enforcing rigorous pre-lending affordability assessments, "
            "fostering a disciplined and solvent consumer market."
        )
        distractors = [
            "Allows credit providers to charge unlimited compounding interest rates without any statutory caps.",
            "Enables retailers to garnish consumer bank accounts immediately without requiring court orders.",
            "Eliminates the requirement for credit providers to maintain audited accounting records.",
        ]
    else:
        prompt = (
            f"The retail sales manager at {enterprise['company']} notes constraints on credit approvals. "
            f"Which statement reflects a negative impact (disadvantage) of the NCA on business sales volume?"
        )
        correct = (
            "Stringent affordability criteria and bureaucratic verification processes disqualify many prospective buyers, "
            "slowing down credit transaction turnaround times and curbing potential retail revenue."
        )
        distractors = [
            "Mandates that credit providers provide 100% cash refunds to any debtor who requests it.",
            "Requires businesses to shut down credit departments during the fourth quarter of each year.",
            "Bans all commercial installment sales transactions in South Africa permanently.",
        ]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The NCA creates financial stability and shields businesses from bad debts, but imposes substantial compliance overheads, "
        "slows transaction speed, and restricts credit access for borderline consumers."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="NCA Business Impact Evaluation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="41_nca_impact_evaluation",
        misconception_tag="ignoring_credit_filtering_effects_of_nca",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_42_cpa_purpose_and_consumer_rights_overview(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} is revising its retail terms and customer service policies in line with the Consumer Protection Act (CPA) (No. 68 of 2008).\n\n"
        f"What is the primary statutory purpose of the CPA, and how many fundamental consumer rights does it establish?"
    )

    correct = (
        "To promote a fair, accessible, and sustainable retail marketplace for consumer products and services, "
        "establishing 8 fundamental consumer rights enforced by the National Consumer Commission (NCC)."
    )
    distractors = [
        "To establish maximum 45-hour work week limits and protect trade union collective bargaining rights.",
        "To provide no-fault compensation for occupational injuries sustained during industrial factory operations.",
        "To enforce corporate racial demographic quotas across executive management boards.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The Consumer Protection Act (CPA No. 68 of 2008) promotes fair business practices and consumer welfare, protecting consumers "
        "from hazards and fraudulent conduct through 8 fundamental consumer rights enforced by the NCC and National Consumer Tribunal."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CPA Purpose & 8 Fundamental Consumer Rights",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="42_cpa_purpose_and_consumer_rights_overview",
        misconception_tag="confusing_cpa_with_bcea_or_eea",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_43_cpa_right_to_equality_and_privacy(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} conducts direct telemarketing campaigns to sell retail merchandise. "
        f"Under the CPA, what statutory protections govern the consumer's right to privacy and right to equality in the consumer market?"
    )

    correct = (
        "Consumers have the right to opt out of unsolicited direct marketing (including registering on an opt-out registry), "
        "marketing contact is prohibited during specified public hours/weekends, and suppliers cannot charge discriminatory prices on racial or demographic grounds."
    )
    distractors = [
        "Telemarketers may contact consumers 24 hours a day provided they pay an annual marketing license fee to the CCMA.",
        "Suppliers may charge double prices to foreign tourists and domestic customers who do not hold corporate loyalty cards.",
        "Consumers forfeit all privacy rights once they enter a commercial shopping mall.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under the CPA: Section 11 protects the right to privacy by allowing consumers to restrict unsolicited marketing; direct marketing "
        "is banned on Sundays and public holidays (and after hours on weekdays/Saturdays). Section 8 guarantees equality by banning discriminatory pricing."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CPA Rights to Equality & Privacy",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="43_cpa_right_to_equality_and_privacy",
        misconception_tag="misunderstanding_direct_marketing_restrictions",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_44_cpa_right_to_choose_and_cooling_off(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"A consumer purchases an R12,000 product from {enterprise['company']} as a direct result of an unsolicited telemarketing call.\n\n"
        f"Under Section 16 of the Consumer Protection Act, what is the 'cooling-off period', and what are the consumer's cancellation rights?"
    )

    correct = (
        "The consumer may cancel the transaction without reason or penalty within 5 business days after concluding the agreement "
        "or receiving delivery of the goods, and must receive a full refund within 15 business days."
    )
    distractors = [
        "The consumer has 6 months to cancel the transaction provided they forfeit 50% of the purchase price as administrative damages.",
        "No cooling-off period exists for direct marketing sales; all completed telemarketing agreements are completely final.",
        "The consumer must pay a cancellation fine equal to 20% of their annual personal income to the National Consumer Commission.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under Section 16 of the CPA, transactions resulting from direct marketing carry a 5 business day cooling-off period. "
        "The consumer can rescind the agreement without penalty or reason and is entitled to a full refund within 15 business days."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CPA Right to Choose & Cooling-Off Period",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="44_cpa_right_to_choose_and_cooling_off",
        misconception_tag="confusing_cooling_off_periods_and_ordinary_returns",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_45_cpa_right_to_disclosure_and_fair_marketing(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} is designing promotional adverts and packaging for consumer merchandise.\n\n"
        f"Under the CPA's provisions for the right to disclosure and fair marketing, which practice is strictly prohibited?"
    )

    correct = (
        "Bait marketing (advertising goods at a special price when the supplier has no reasonable intention of supplying them in reasonable quantities), "
        "and presenting contracts in incomprehensible technical jargon rather than plain and understandable language."
    )
    distractors = [
        "Providing itemized till receipts showing the enterprise's VAT registration number and contact details.",
        "Displaying prices inclusive of Value-Added Tax in bold, legible typography on retail shelf tags.",
        "Offering voluntary manufacturer promotional discounts during national holiday sales.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under Section 30 of the CPA, bait marketing is outlawed. Furthermore, Section 22 mandates that information and contracts must be provided "
        "in plain language that an ordinary consumer with average literacy can easily understand, and sales records must clearly display prices and VAT."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CPA Disclosure & Fair Marketing Standards",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="45_cpa_right_to_disclosure_and_fair_marketing",
        misconception_tag="misidentifying_prohibited_marketing_practices",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_46_cpa_right_to_fair_terms_and_honest_dealing(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"A supplier at {enterprise['company']} inserts a clause in a consumer agreement stating that the company bears "
        f"zero liability for consumer injury caused by the supplier's own gross negligence.\n\n"
        f"Under the CPA's right to fair, just and reasonable terms and conditions, what is the legal status of this clause?"
    )

    correct = (
        "The clause is completely void and unenforceable, as the CPA explicitly outlaws contract terms that exempt suppliers from liability "
        "for gross negligence or waive fundamental consumer statutory rights."
    )
    distractors = [
        "The clause is 100% legally enforceable provided the consumer signed the contract in ink.",
        "The clause is valid only if approved by a majority vote of trade union shop stewards.",
        "The clause is valid provided the company pays a 10% statutory waiver levy to the National Consumer Tribunal.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Section 51 of the CPA prohibits unconscionable or unfair terms. Any clause purporting to limit liability for gross negligence, "
        "waive statutory consumer protections, or impose one-sided forfeiture terms is void ab initio under South African law."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CPA Fair Terms & Prohibition of Unfair Clauses",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="46_cpa_right_to_fair_terms_and_honest_dealing",
        misconception_tag="assuming_signed_exclusion_clauses_always_bind_consumers",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_47_cpa_implied_warranty_and_defective_goods(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"A customer purchases an electrical appliance from {enterprise['company']}. Three months later, the appliance fails completely "
        f"due to a latent manufacturing defect.\n\n"
        f"Under Section 56 of the CPA (implied warranty of quality), what are the consumer's statutory remedies (the 3 R's)?"
    )

    correct = (
        "The consumer may return the goods within 6 months of delivery without penalty, and the supplier must, at the direction of the consumer, "
        "either Repair the goods, Replace the goods, or provide a full Refund of the purchase price."
    )
    distractors = [
        "The consumer must accept an in-store credit voucher for 50% of the purchase price and forfeit the remaining balance.",
        "The supplier has the unilateral authority to refuse any return if the original cardboard retail box has been discarded.",
        "The consumer must sue the overseas component factory in an international arbitration tribunal at their own personal expense.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Section 56 of the CPA establishes an implied warranty of quality: if goods are defective within 6 months of delivery, "
        "the consumer has the right to return them and choose between Repair, Replacement, or a full Refund (the 'three R's'). "
        "The supplier cannot force the consumer to accept a repair or credit voucher against their will."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CPA Implied Warranty & Defective Goods Remedies",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="47_cpa_implied_warranty_and_defective_goods",
        misconception_tag="believing_suppliers_can_refuse_refunds_on_defects",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_48_cpa_product_liability_and_penalties(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"A defective component distributed by {enterprise['company']} catches fire, causing R350,000 worth of property damage to a consumer's home.\n\n"
        f"What is the statutory basis of product liability under Section 61 of the CPA, and what penalties can the National Consumer Tribunal impose?"
    )

    correct = (
        "Strict (no-fault) liability applies to producers, distributors, and retailers for harm/damage caused by defective goods regardless of negligence; "
        "the Tribunal may impose administrative fines of up to 10% of annual turnover or R1,000,000 (whichever is greater)."
    )
    distractors = [
        "Fault-based liability only: the consumer must prove deliberate malice by the company's chief executive officer in criminal court.",
        "Suppliers bear zero liability provided they display a general 'Goods Used at Own Risk' sign at retail entrances.",
        "The Tribunal can only issue a non-binding advisory letter with no power to levy financial penalties or award damages.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under Section 61 of the CPA, strict liability applies to the entire supply chain (producer, importer, distributor, retailer) "
        "for death, injury, or physical property damage caused by unsafe or defective goods, without the consumer needing to prove negligence. "
        "Tribunal fines can reach 10% of annual turnover or R1 million."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CPA Strict Product Liability & Tribunal Sanctions",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="48_cpa_product_liability_and_penalties",
        misconception_tag="confusing_strict_liability_with_fault_based_negligence",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_49_cpa_impact_evaluation(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)
    angle = rng.choice(["positive", "negative"])

    if angle == "positive":
        prompt = (
            f"The quality assurance director at {enterprise['company']} evaluates the strategic implications of the CPA. "
            f"Which statement best outlines a primary positive impact (advantage) of the CPA for business operations?"
        )
        correct = (
            "Elevates product quality standards, builds strong consumer trust and brand loyalty, and protects ethical businesses "
            "from unfair competition by fly-by-night fraudulent operators."
        )
        distractors = [
            "Grants retail businesses the legal power to confiscate consumer goods without issuing formal invoices.",
            "Eliminates all warranty repair costs by shifting them entirely to municipal revenue authorities.",
            "Allows retailers to double customer prices without disclosing Value-Added Tax.",
        ]
    else:
        prompt = (
            f"The customer service manager at {enterprise['company']} discusses operational overheads. "
            f"Which statement highlights a significant negative impact (disadvantage/cost) of the CPA on businesses?"
        )
        correct = (
            "Substantially increases costs associated with handling customer returns, staff training, legal contract redrafting, "
            "and product liability insurance premiums."
        )
        distractors = [
            "Prohibits businesses from selling retail goods to corporate clients or government departments.",
            "Mandates that businesses grant 100% equity shares to customers who complete feedback surveys.",
            "Forces commercial enterprises to close all physical stores on the first day of every month.",
        ]

    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The CPA elevates market integrity and consumer confidence, but exposes businesses to increased warranty replacement costs, "
        "administrative expenses in redrafting contracts into plain language, and higher product liability insurance."
    )

    svg = build_sa_legislative_compliance_radar_svg(company_name=enterprise["company"], seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CPA Strategic Impact Evaluation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="49_cpa_impact_evaluation",
        misconception_tag="overlooking_operational_costs_of_cpa_compliance",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


def gen_50_master_sa_legislation_compliance_synthesis(rng: random.Random) -> Dict[str, Any]:
    enterprise = rng.choice(ENTERPRISE_LEGISLATION_BANK)

    prompt = (
        f"{enterprise['company']} ({enterprise['sector']}, {enterprise['employees']} employees) is conducting an integrated corporate governance "
        f"audit across the 8 key South African commercial Acts (SDA, LRA, EEA, BCEA, COIDA, B-BBEE, NCA, CPA).\n\n"
        f"Which strategic action plan correctly synthesizes multi-statute compliance across all operational divisions?"
    )

    correct = (
        "Submit annual WSPs/ATRs to SETA (SDA), maintain fair dispute protocols via CCMA (LRA), enforce demographic representation in senior posts (EEA), "
        "cap working hours at 45 hrs/week (BCEA), pay annual Compensation Fund levies (COIDA), optimize the 5-pillar scorecard (B-BBEE), "
        "conduct mandatory affordability stress tests (NCA), and honor the 6-month implied warranty with plain language contracts (CPA)."
    )
    distractors = [
        "Focus solely on paying B-BBEE verification fees and submitting annual equity affidavits while completely exempting the enterprise from BCEA maximum working hours, COIDA accident logging, and workplace safety inspections.",
        "Substitute all SDA accredited learnership programs with voluntary municipal donations, replace CCMA dispute referrals with unilateral managerial decrees, and bypass affordability checks required by the National Credit Act.",
        "Refuse all retail product return requests and implied warranty claims under the Consumer Protection Act provided the business has achieved Level 1 B-BBEE contributor status and pays monthly SETA skills levies.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Comprehensive corporate governance in South African business requires harmonic integration across all 8 Acts: ensuring labor standards (BCEA/LRA/EEA/SDA), "
        "workplace safety (COIDA), broad economic transformation (B-BBEE), transparent credit markets (NCA), and fair consumer dealing (CPA)."
    )

    svg = build_sa_legislative_compliance_radar_svg(
        company_name=enterprise["company"],
        scores={"SDA": 95, "LRA": 90, "EEA": 85, "BCEA": 95, "COIDA": 90, "BBBEE": 92, "NCA": 88, "CPA": 94},
        seed=rng.randint(1000, 9999),
    )

    return make_6pillar_question(
        title="Master SA Legislative Compliance Synthesis",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="50_master_sa_legislation_compliance_synthesis",
        misconception_tag="fragmented_or_siloed_statutory_compliance",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=1,
    )


SUBSKILLS_26_50 = [
    ("26_bbbee_historical_context_and_aims", gen_26_bbbee_historical_context_and_aims),
    ("27_bbbee_pillar_ownership", gen_27_bbbee_pillar_ownership),
    ("28_bbbee_pillar_management_control", gen_28_bbbee_pillar_management_control),
    ("29_bbbee_pillar_skills_development", gen_29_bbbee_pillar_skills_development),
    ("30_bbbee_pillar_enterprise_supplier_dev", gen_30_bbbee_pillar_enterprise_supplier_dev),
    ("31_bbbee_pillar_socio_economic_dev", gen_31_bbbee_pillar_socio_economic_dev),
    ("32_bbbee_scorecard_levels_and_recognition", gen_32_bbbee_scorecard_levels_and_recognition),
    ("33_bbbee_discounting_principle_priority_elements", gen_33_bbbee_discounting_principle_priority_elements),
    ("34_bbbee_impact_evaluation", gen_34_bbbee_impact_evaluation),
    ("35_bbbee_fronting_practices_and_penalties", gen_35_bbbee_fronting_practices_and_penalties),
    ("36_nca_purpose_and_scope", gen_36_nca_purpose_and_scope),
    ("37_nca_reckless_lending_and_affordability", gen_37_nca_reckless_lending_and_affordability),
    ("38_nca_pre_agreement_quotation", gen_38_nca_pre_agreement_quotation),
    ("39_nca_consumer_credit_rights", gen_39_nca_consumer_credit_rights),
    ("40_nca_debt_counselling_and_review", gen_40_nca_debt_counselling_and_review),
    ("41_nca_impact_evaluation", gen_41_nca_impact_evaluation),
    ("42_cpa_purpose_and_consumer_rights_overview", gen_42_cpa_purpose_and_consumer_rights_overview),
    ("43_cpa_right_to_equality_and_privacy", gen_43_cpa_right_to_equality_and_privacy),
    ("44_cpa_right_to_choose_and_cooling_off", gen_44_cpa_right_to_choose_and_cooling_off),
    ("45_cpa_right_to_disclosure_and_fair_marketing", gen_45_cpa_right_to_disclosure_and_fair_marketing),
    ("46_cpa_right_to_fair_terms_and_honest_dealing", gen_46_cpa_right_to_fair_terms_and_honest_dealing),
    ("47_cpa_implied_warranty_and_defective_goods", gen_47_cpa_implied_warranty_and_defective_goods),
    ("48_cpa_product_liability_and_penalties", gen_48_cpa_product_liability_and_penalties),
    ("49_cpa_impact_evaluation", gen_49_cpa_impact_evaluation),
    ("50_master_sa_legislation_compliance_synthesis", gen_50_master_sa_legislation_compliance_synthesis),
]

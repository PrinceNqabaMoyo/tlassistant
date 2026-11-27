"""Grade 12 Business Studies - Term 2 - Topic 11: Investments Insurance.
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

from app.utils.grade12_business_studies.term_2.investment_insurance_common import (
    INSURANCE_SCENARIOS,
    build_average_clause_calculation_gauge_svg,
    build_four_principles_of_insurance_quadrant_svg,
    build_insurance_vs_assurance_venn_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetypes 26 to 50 Builders
# ---------------------------------------------------------------------------

def build_26_insurable_risks_criteria(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"Why are commercial insurance companies willing to insure risks such as factory fire, storm damage, "
        f"and theft of goods in transit for {sc['business_name']}, but refuse to insure changes in consumer fashion?"
    )
    options = [
        "Insurable risks have actuarially calculable probabilities and quantifiable financial losses, allowing insurers to accurately determine affordable premiums and maintain commercial profitability.",
        "Insurable risks are legally backed by government gold reserves held at the South African Reserve Bank.",
        "Fashion changes are considered criminal offenses under the Consumer Protection Act.",
        "Insurance companies are only legally permitted to insure physical objects made of metal or concrete.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="26_insurable_risks_criteria",
        title="Criteria and Actuarial Basis for Insurable Risks",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Insurable risks are perils where historical data allows actuaries to calculate the mathematical probability "
            "of an event occurring and quantify the financial loss. This enables the insurer to pool risks and charge a viable premium. "
            "Risks that cannot be mathematically calculated or where losses are unpredictable are non-insurable."
        ),
        hints=[
            "Insurers need data to calculate the probability of loss.",
            "If the financial risk can be calculated, an accurate premium can be set.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["insurable_risks_criteria_error", "actuarial_probability_understanding"],
        difficulty="medium",
    )


def build_27_non_insurable_risks_criteria(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"{sc['owner']} of {sc['business_name']} requests an insurance policy to protect against losses resulting "
        f"from international warfare, technological obsolescence, and shifting consumer trends. Why will insurance underwriters "
        f"classify these perils as non-insurable risks?"
    )
    options = [
        "Non-insurable risks carry catastrophic or unquantifiable financial consequences where probability cannot be actuarially calculated, leaving the risk the sole responsibility of the business.",
        "Because South African insurers are only permitted to insure businesses operating within Gauteng province.",
        "Because the Companies Act forbids any business from experiencing technological changes.",
        "Because warfare and fashion are regulated exclusively by the Road Accident Fund.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="27_non_insurable_risks_criteria",
        title="Criteria Defining Non-Insurable Corporate Risks",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Non-insurable risks are perils that insurers refuse to cover because the cost of potential claims is catastrophic, "
            "losses cannot be reliably calculated, or the risk is an inherent operational business hazard (e.g. war, changing trends, "
            "technological obsolescence, or normal trade competition)."
        ),
        hints=[
            "Some risks are normal business operational hazards that cannot be calculated.",
            "War and shifting consumer trends carry unquantifiable losses.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["non_insurable_risks_criteria", "commercial_hazard_responsibility"],
        difficulty="medium",
    )


def build_28_distinguishing_insurable_vs_non_insurable(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"Which table correctly classifies common business perils into insurable risks and non-insurable risks "
        f"according to the South African Grade 12 curriculum?"
    )
    options = [
        "Insurable: Burglary, fire, cash in transit, storm damage; Non-Insurable: War, changes in fashion trends, price fluctuations, technological obsolescence.",
        "Insurable: War, economic depression, trade sanctions; Non-Insurable: Factory fire, vehicle collision, employee theft.",
        "Insurable: Normal trading losses, customer disloyalty; Non-Insurable: Natural disaster hail damage, public liability.",
        "Insurable: Illegal price fixing, tax fraud; Non-Insurable: Marine cargo damage, warehouse burglary.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="28_distinguishing_insurable_vs_non_insurable",
        title="Categorizing Insurable and Non-Insurable Business Risks",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "South African National Curriculum Standards specifically identifies insurable risks (theft, fire, burglary, fidelity, transit, natural disasters) "
            "versus non-insurable risks (war, fashion trend changes, technological obsolescence, price fluctuations, illegal activities)."
        ),
        hints=[
            "Insurable = fire, theft, storm, transit.",
            "Non-insurable = war, fashion, technology shifts, normal price drops.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["insurable_non_insurable_sorting", "curriculum_risk_classification"],
        difficulty="medium",
    )


def build_29_compulsory_vs_non_compulsory_insurance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"What is the fundamental difference between compulsory insurance and non-compulsory insurance in South Africa "
        f"regarding legal obligations and regulatory oversight?"
    )
    options = [
        "Compulsory insurance is legally mandated and regulated by the state through statutory levies; Non-compulsory insurance is voluntary commercial cover chosen at the discretion of the business.",
        "Compulsory insurance is free of charge for all corporations; Non-compulsory insurance requires paying 100% of company revenues.",
        "Compulsory insurance is only for foreign tourists; Non-compulsory insurance is only for municipal civil servants.",
        "Compulsory insurance covers fire and burglary; Non-compulsory insurance covers the Unemployment Insurance Fund.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="29_compulsory_vs_non_compulsory_insurance",
        title="Contrasting Compulsory and Non-Compulsory Insurance",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Compulsory insurance is mandated by government acts (UIF, RAF, COIDA). Businesses and individuals have no choice "
            "and must contribute statutory levies into centralized state funds. Non-compulsory insurance is completely optional, "
            "commercial cover negotiated with private insurance companies."
        ),
        hints=[
            "Compulsory = required by law (UIF, RAF, COIDA).",
            "Non-compulsory = voluntary commercial policies (fire, theft, vehicle).",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["compulsory_vs_non_compulsory_confusion", "statutory_mandate_definition"],
        difficulty="easy",
    )


def build_30_types_of_compulsory_insurance_overview(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"Which set of three institutions represents the three types of compulsory social insurance funds established "
        f"by South African legislation?"
    )
    options = [
        "Unemployment Insurance Fund (UIF), Road Accident Fund (RAF/RABS), and Compensation for Occupational Injuries and Diseases Act (COIDA / Compensation Fund).",
        "Johannesburg Stock Exchange (JSE), South African Revenue Service (SARS), and National Treasury.",
        "Commission for Conciliation, Mediation and Arbitration (CCMA), Nedbank, and Old Mutual Insurance.",
        "Basic Conditions of Employment Fund, Broad-Based Black Economic Empowerment Fund, and Labour Court.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="30_types_of_compulsory_insurance_overview",
        title="The Three Compulsory Insurance Funds in South Africa",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "South African law mandates three compulsory social insurance systems:\n"
            "1. Unemployment Insurance Fund (UIF)\n"
            "2. Road Accident Fund (RAF / RABS)\n"
            "3. Compensation for Occupational Injuries and Diseases Act (COIDA / Compensation Fund)."
        ),
        hints=[
            "Remember the three statutory funds covered in CAPS: UIF, RAF, and COIDA.",
            "They protect against unemployment, road accidents, and workplace injuries.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["compulsory_funds_misidentification", "tripartite_social_funds"],
        difficulty="easy",
    )


def build_31_uif_purpose_and_funding_model(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"How is the Unemployment Insurance Fund (UIF) funded each month for employees working at {sc['business_name']}, "
        f"and what are the respective contribution rates?"
    )
    options = [
        "A total levy of 2% of the employee's remuneration is paid to SARS monthly: 1% deducted from the employee's salary and 1% contributed by the employer.",
        "The employee pays 10% of their salary while the employer pays zero.",
        "The state pays 100% of the fund using municipal property rates and taxes.",
        "The South African Police Service collects 5% cash from workers on the first day of every month.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="31_uif_purpose_and_funding_model",
        title="UIF Purpose and 2% Shared Funding Contribution Model",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The UIF is funded by a joint 2% contribution based on the employee's remuneration. "
            "The employer deducts 1% from the worker's salary, contributes an equal 1% from company funds, "
            "and remits the full 2% to SARS on a monthly basis."
        ),
        hints=[
            "Total contribution is 2%.",
            "It is shared equally: 1% from employee and 1% from employer.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["uif_funding_rates_error", "shared_contribution_ratio"],
        difficulty="easy",
    )


def build_32_uif_qualification_criteria(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"Under which circumstance is an unemployed former worker disqualified from claiming standard unemployment "
        f"benefits from the UIF?"
    )
    options = [
        "If the employee resigned voluntarily from their job without constructive dismissal, absconded, or was dismissed for serious misconduct.",
        "If the worker was retrenched due to company restructuring or downsizing.",
        "If the employee worked more than 24 hours per month while employed.",
        "If the worker applies within six months of contract termination.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="32_uif_qualification_criteria",
        title="UIF Qualification Criteria and Disqualification Circumstances",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Employees are eligible for UIF benefits if their employment was terminated by the employer (e.g. retrenchment, expiry of contract). "
            "Workers who voluntarily resign (without constructive dismissal), abscond, or are dismissed for gross misconduct are "
            "explicitly disqualified from claiming unemployment benefits."
        ),
        hints=[
            "UIF protects workers against involuntary unemployment.",
            "Voluntary resignation does not qualify for UIF benefits.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["uif_disqualification_error", "voluntary_resignation_ineligibility"],
        difficulty="medium",
    )


def build_33_uif_unemployment_benefit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"A retrenched factory worker prepares to claim unemployment benefits from the UIF. "
        f"What legal step and timeline must the worker comply with according to the Unemployment Insurance Act?"
    )
    options = [
        "Register as an active work-seeker with the Department of Employment & Labour and submit the claim within six months of termination of employment.",
        "Pay an upfront administrative registration fee of R5,000 to the local municipal magistrate.",
        "Wait for at least five years before submitting any claim documents.",
        "Obtain written permission from the Chief Justice of the Constitutional Court.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="33_uif_unemployment_benefit",
        title="Claiming UIF Unemployment Benefits: Registration and Timelines",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "To qualify for unemployment benefits, the worker must register as a work-seeker with the Department of Employment & Labour "
            "and submit the application as soon as possible, but strictly within six months of employment termination."
        ),
        hints=[
            "The claimant must register as a work-seeker.",
            "The legal claim deadline is within six months of termination.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["uif_claim_procedure_error", "six_month_claim_window"],
        difficulty="medium",
    )


def build_34_uif_illness_disability_benefit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"An employee at {sc['business_name']} falls severely ill and is hospitalized. Under what conditions "
        f"can this contributing worker claim illness benefits from the UIF?"
    )
    options = [
        "If the employee is unable to work for more than 14 days and receives less than their normal wages from the employer, provided they do not refuse medical treatment.",
        "If the worker takes a single afternoon off for a routine dental checkup while receiving full salary.",
        "Only if the illness was caused by international airline travel during a vacation.",
        "If the employee permanently resigns and refuses to see any medical doctor.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="34_uif_illness_disability_benefit",
        title="UIF Illness and Disability Benefit Criteria",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "UIF illness benefits are payable to contributing workers who are unable to perform their duties for more than 14 days "
            "due to illness and who receive less than their normal wage from their employer during this sick leave. "
            "Benefits are withheld if the worker unreasonably refuses medical treatment."
        ),
        hints=[
            "Key timeline: unable to work for more than 14 days.",
            "The worker must be receiving reduced or zero salary from the employer.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["uif_illness_criteria_error", "fourteen_day_threshold"],
        difficulty="medium",
    )


def build_35_uif_maternity_parental_benefit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"A female employee contributing to the UIF takes four months of maternity leave. How does the UIF support "
        f"maternity and parental rights under current South African labour provisions?"
    )
    options = [
        "Female contributors receiving reduced wages can claim maternity benefits for up to four consecutive months; provisions also extend parental benefits to fathers/partners.",
        "Maternity benefits are only paid if the baby is immediately employed as a company director.",
        "The UIF pays 100% of the mother's salary for 18 continuous years.",
        "Maternity benefits are strictly prohibited under South African social security law.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="35_uif_maternity_parental_benefit",
        title="UIF Maternity and Parental Benefit Entitlements",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "An employed female contributor who receives less than her normal wage during maternity leave may claim UIF maternity benefits "
            "for up to four consecutive months (or six weeks in the event of a miscarriage). Recent amendments also provide parental "
            "benefits for fathers/partners in line with the BCEA."
        ),
        hints=[
            "Maternity cover lasts up to four consecutive months.",
            "Applies when the employer does not pay full maternity wages.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["uif_maternity_duration_error", "four_month_maternity_cap"],
        difficulty="medium",
    )


def build_36_uif_adoption_benefit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"An employee legally adopts a child and applies for UIF adoption benefits. What are the legal requirements "
        f"regarding the child's age and parental eligibility?"
    )
    options = [
        "The adopted child must be under the age of two, the parent must take leave to care for the child, and if both adoptive parents contribute, only one parent may claim.",
        "The child must be over the age of 21 and enrolled in medical school.",
        "Both parents may simultaneously claim double payouts from the fund indefinitely.",
        "Adoption benefits are only available if the child was adopted from a foreign country.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="36_uif_adoption_benefit",
        title="UIF Adoption Benefit Criteria and Single-Claimant Rule",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "UIF adoption benefits apply when a contributing worker takes leave to care for a legally adopted child younger than two years. "
            "The claimant must be receiving reduced wages. If both adoptive parents are contributing employees, only one parent qualifies to claim."
        ),
        hints=[
            "The child must be under two years of age.",
            "Only one adoptive parent can claim if both contribute.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["uif_adoption_rules_error", "under_two_age_limit"],
        difficulty="medium",
    )


def build_37_uif_dependants_benefit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"When an active contributor to the UIF unfortunately passes away, who qualifies to claim dependants' benefits, "
        f"and within what time frame must they apply?"
    )
    options = [
        "The surviving spouse, life partner, or dependent children under 21 years of age, who must apply within six months of the contributor's death.",
        "Any former school classmate of the deceased, applying within 20 years.",
        "The deceased contributor's commercial business competitors.",
        "The municipal mayor of the town where the contributor was born.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="37_uif_dependants_benefit",
        title="UIF Dependants' Benefits and Application Deadlines",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Dependants' benefits are paid to the surviving spouse or permanent life partner of a deceased contributor. "
            "If there is no surviving spouse/partner, dependent children under 21 years may claim. "
            "The application must be lodged within six months of the contributor's death."
        ),
        hints=[
            "Spouse, life partner, or dependent children under 21.",
            "Deadline: apply within six months of the death.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["uif_dependants_rules_error", "dependant_age_and_time_limits"],
        difficulty="medium",
    )


def build_38_uif_covid_ters_relief_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"What was the specific mandate of the COVID-19 Temporary Employer/Employee Relief Scheme (TERS) administered "
        f"through the Unemployment Insurance Fund during national lockdowns?"
    )
    options = [
        "To provide emergency wage subsidies directly to registered employers and workers who suffered temporary salary loss due to pandemic-related business closures.",
        "To permanently abolish all private medical aid schemes in South Africa.",
        "To purchase international shares on the New York Stock Exchange using taxpayer funds.",
        "To distribute free manufacturing machinery to all registered close corporations.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="38_uif_covid_ters_relief_mechanics",
        title="COVID-19 TERS Emergency Relief Scheme Through the UIF",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The COVID-19 TERS benefit was created under the UIF umbrella to provide emergency wage support to businesses "
            "and employees who could not operate and whose staff received reduced or no pay during lockdown periods."
        ),
        hints=[
            "TERS stands for Temporary Employer/Employee Relief Scheme.",
            "It provided wage support during pandemic closures.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["ters_relief_purpose_confusion", "emergency_wage_subsidy"],
        difficulty="easy",
    )


def build_39_raf_purpose_and_coverage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"What is the statutory purpose of the Road Accident Fund (RAF / RABS) within South African society?"
    )
    options = [
        "To provide a social security safety net by compensating third-party road users (drivers, passengers, pedestrians) for bodily injuries or loss of support caused by the wrongful driving of motor vehicles.",
        "To repair dented vehicle bumpers and finance luxury sports car purchases for teenage drivers.",
        "To build municipal toll roads and issue speeding fines across national highways.",
        "To provide free petrol vouchers to commercial long-distance freight companies.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="39_raf_purpose_and_coverage",
        title="Statutory Purpose and Third-Party Bodily Injury Protection of the RAF",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The Road Accident Fund (RAF) provides compulsory social insurance cover to all South African road users. "
            "It indemnifies the wrongdoer and compensates victims (or their dependants) for bodily injury, medical rehabilitation, "
            "loss of earnings, and funeral expenses arising from motor vehicle accidents."
        ),
        hints=[
            "RAF covers bodily injury and loss of support, NOT vehicle damage.",
            "It protects drivers, passengers, and pedestrians.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["raf_purpose_confusion", "bodily_injury_vs_vehicle_damage"],
        difficulty="easy",
    )


def build_40_raf_funding_fuel_levy_system(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"How is the Road Accident Fund (RAF) financially funded in South Africa?"
    )
    options = [
        "Through a mandatory statutory fuel levy included in the retail price of every litre of petrol and diesel sold nationwide.",
        "Through annual corporate income tax surcharges deducted by SARS from mining houses.",
        "Through monthly premium debits paid voluntarily by motorists to private banks.",
        "Through entrance admission tickets sold at South African National Parks.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="40_raf_funding_fuel_levy_system",
        title="Funding Model of the Road Accident Fund via Fuel Levies",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Unlike commercial insurance where policyholders pay premiums, the RAF is financed by a dedicated fuel levy "
            "automatically built into the retail pump price of every litre of petrol and diesel purchased in South Africa."
        ),
        hints=[
            "Motorists contribute to the RAF every time they buy fuel.",
            "The fund is financed via the statutory fuel levy.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["raf_funding_model_error", "fuel_levy_mechanism"],
        difficulty="easy",
    )


def build_41_raf_compensation_categories(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"A delivery driver was seriously injured when a negligent motorist skipped a red traffic light. "
        f"What categories of compensation can the victim or their family claim from the Road Accident Fund?"
    )
    options = [
        "Past and future medical expenses, loss of earnings / earning capacity, general damages for serious injury/disfigurement, and funeral costs in fatal incidents.",
        "The full replacement market cost of the delivery truck and stolen parcels.",
        "Payment of outstanding personal bank credit card debts and home mortgage bonds.",
        "A guaranteed lifelong position as a municipal traffic officer.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="41_raf_compensation_categories",
        title="Categories of Compensation Covered by the RAF",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The RAF pays for medical and hospital costs, rehabilitation expenses, loss of income / earning capacity, "
            "general damages for serious disfigurement/pain and suffering (subject to statutory assessment), and funeral expenses. "
            "It does NOT cover material damage to the motor vehicles."
        ),
        hints=[
            "The RAF compensates for bodily harm, medical expenses, loss of income, and funeral costs.",
            "It never pays for vehicle damage.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["raf_compensation_scope_error", "property_damage_exclusion"],
        difficulty="medium",
    )


def build_42_raf_negligence_exclusion(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"An intoxicated driver caused a head-on collision through reckless speeding and reckless overtaking. "
        f"How does South African law treat compensation claims submitted by this negligent driver to the RAF?"
    )
    options = [
        "The negligent driver who exclusively caused the accident cannot claim compensation for their own loss of income or general damages from the RAF.",
        "The negligent driver receives double compensation as an apology from the provincial government.",
        "The RAF pays for the negligent driver's vehicle repairs while refusing to treat the innocent victims.",
        "The driver is awarded a lifetime diplomatic passport.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="42_raf_negligence_exclusion",
        title="Negligence and Exclusion of the Guilty Driver in RAF Claims",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The RAF indemnifies the wrongdoer against third-party liability, but the negligent driver whose sole wrongdoing "
            "caused the accident cannot claim for their own general damages or loss of earnings from the Fund."
        ),
        hints=[
            "The person who exclusively caused the accident cannot claim for their own losses from the RAF.",
            "The fund protects innocent third parties (passengers, pedestrians, other victims).",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["raf_negligence_exclusion_error", "wrongdoer_claim_restriction"],
        difficulty="medium",
    )


def build_43_coida_purpose_and_scope(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"What is the core objective of the Compensation for Occupational Injuries and Diseases Act (COIDA / Compensation Fund) "
        f"for employers like {sc['business_name']}?"
    )
    options = [
        "To provide a system of no-fault compensation for employees who sustain injuries, contract diseases, or lose their lives during the course of their official employment duties.",
        "To finance overseas executive trade missions for public corporate directors.",
        "To provide unemployment payments to workers who voluntarily resign to pursue creative hobbies.",
        "To compensate road accident victims when driving on weekend family vacations.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="43_coida_purpose_and_scope",
        title="Statutory Purpose and Scope of COIDA / The Compensation Fund",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "COIDA establishes a system of compensation for work-related injuries and occupational diseases sustained by employees "
            "in the workplace. It provides medical treatment, disability compensation, and pensions for dependants without requiring "
            "the worker to prove employer negligence in court."
        ),
        hints=[
            "COIDA covers injuries and illnesses that occur AT WORK.",
            "Provides no-fault compensation for work-related harm.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["coida_purpose_confusion", "workplace_injury_protection"],
        difficulty="easy",
    )


def build_44_coida_employer_funding_liability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"A factory manager at {sc['business_name']} proposes deducting a 1% COIDA fee from workers' monthly pay-slips. "
        f"Why is this deduction illegal under South African law?"
    )
    options = [
        "Under COIDA, the entire assessment levy must be paid solely by the employer based on annual payroll and risk ratings; employers are strictly prohibited from deducting any contributions from employees.",
        "Because COIDA is funded exclusively by the South African Reserve Bank printing surplus banknotes.",
        "Because only employees who own company shares are required to pay COIDA levies.",
        "Because COIDA levies are collected through petrol station fuel prices.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="44_coida_employer_funding_liability",
        title="COIDA Employer Funding Obligation and Deduction Prohibition",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A fundamental curriculum principle: COIDA is 100% funded by annual assessments levied on employers based on their "
            "annual wage bill and industry risk category. The law explicitly forbids employers from deducting any portion of the "
            "COIDA contribution from employees' remuneration."
        ),
        hints=[
            "Unlike the UIF (which is shared 1% + 1%), COIDA is paid 100% by the employer.",
            "Employers may NEVER deduct COIDA contributions from workers' salaries.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["coida_funding_liability_error", "prohibition_of_employee_deduction"],
        difficulty="medium",
    )


def build_45_coida_accident_reporting_deadlines(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"A certified welder at {sc['business_name']} suffers severe burns in a machinery accident, while another worker "
        f"is diagnosed with occupational lead poisoning. What are the mandatory reporting deadlines to the Compensation Commissioner?"
    )
    options = [
        "Workplace accidents must be reported within 7 days, and occupational diseases must be reported within 14 days of diagnosis.",
        "Workplace accidents must be reported within 6 months, and occupational diseases within 3 years.",
        "Both incidents must be reported within 24 hours to the United Nations Security Council.",
        "No reporting is necessary unless the employee files a formal civil lawsuit in the High Court.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="45_coida_accident_reporting_deadlines",
        title="COIDA Mandatory Reporting Deadlines: Accidents and Diseases",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Under COIDA regulations, employers are legally compelled to report all occupational accidents within seven (7) days "
            "of occurrence, and all diagnosed occupational diseases within fourteen (14) days to the Compensation Commissioner."
        ),
        hints=[
            "Remember the specific numbers: 7 days for accidents, 14 days for diseases.",
            "Accidents = 7 days; Diseases = 14 days.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["coida_reporting_deadlines_error", "seven_and_fourteen_day_rules"],
        difficulty="medium",
    )


def build_46_coida_dependant_compensation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"Tragically, an artisan at {sc['business_name']} died following an industrial equipment collapse on duty. "
        f"What financial protection does COIDA provide to the deceased worker's surviving dependants?"
    )
    options = [
        "A pensions payout or lump-sum compensation to the surviving spouse/dependants and coverage of reasonable funeral expenses.",
        "The immediate transfer of the company's factory building into the surviving spouse's personal name.",
        "An automatic lifetime exemption from paying South African personal income tax.",
        "A guaranteed monthly salary paid by the Road Accident Fund.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="46_coida_dependant_compensation",
        title="COIDA Dependant Support and Funeral Expense Coverage",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "When a fatal occupational accident or disease claims an employee's life, COIDA provides financial support "
            "to surviving dependants through a monthly pension or lump-sum compensation, along with payment of reasonable funeral expenses."
        ),
        hints=[
            "COIDA supports families if a worker dies on duty.",
            "Provides pensions/lump-sums for dependants and funeral cost coverage.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["coida_fatal_accident_support", "dependant_pension_entitlement"],
        difficulty="medium",
    )


def build_47_scenario_diagnosis_compulsory_funds(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"Scenario Analysis: 'Case 1: A cashier is retrenched when the shop closes; Case 2: A truck driver breaks their arm "
        f"inside the factory while operating a crane; Case 3: A pedestrian is struck by an overtaking vehicle on the highway.' "
        f"Which compulsory funds apply respectively to Cases 1, 2, and 3?"
    )
    options = [
        "Case 1: Unemployment Insurance Fund (UIF); Case 2: Compensation for Occupational Injuries and Diseases Act (COIDA); Case 3: Road Accident Fund (RAF).",
        "Case 1: Road Accident Fund (RAF); Case 2: Unemployment Insurance Fund (UIF); Case 3: COIDA.",
        "Case 1: COIDA; Case 2: Road Accident Fund (RAF); Case 3: Unemployment Insurance Fund (UIF).",
        "Case 1: South African Reserve Bank; Case 2: Commercial Fire Insurance; Case 3: Life Assurance.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="47_scenario_diagnosis_compulsory_funds",
        title="Scenario Diagnosis: Mapping Workplace Incidents to Compulsory Funds",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Case 1: Retrenchment triggers the Unemployment Insurance Fund (UIF).\n"
            "Case 2: A workplace crane injury on duty triggers COIDA / Compensation Fund.\n"
            "Case 3: A pedestrian struck by a vehicle on a public road triggers the Road Accident Fund (RAF)."
        ),
        hints=[
            "Retrenchment = UIF.",
            "Workplace machinery injury = COIDA.",
            "Public road vehicle accident = RAF.",
        ],
        diagram_svg=svg,
        misconception_tags=["compulsory_fund_mapping_error", "uif_coida_raf_distinction"],
        difficulty="medium",
    )


def build_48_comprehensive_insurance_audit_claims(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)

    # Calculate complex claim: Under-insurance (Average Clause) then deduct Excess
    prop = float(rng.choice([2_000_000, 4_000_000, 6_000_000]))
    insured = prop * 0.75  # 75% coverage
    loss = float(rng.choice([400_000, 600_000, 800_000]))
    excess = float(rng.choice([10_000, 20_000, 30_000]))

    gross_payout = (insured / prop) * loss  # 75% of loss
    net_payout = gross_payout - excess

    svg = build_average_clause_calculation_gauge_svg(seed, prop, insured, loss)

    prompt = (
        f"{sc['business_name']} incurred damages of R{loss:,.0f} from a covered warehouse fire. "
        f"The property market value was R{prop:,.0f}, the insured amount was R{insured:,.0f}, and the policy "
        f"stipulates an excess deductible of R{excess:,.0f}. What net settlement check will the insurer issue?"
    )
    options = [
        f"R{net_payout:,.2f}  [Step 1: (R{insured:,.0f} ÷ R{prop:,.0f}) × R{loss:,.0f} = R{gross_payout:,.0f}; Step 2: Deduct R{excess:,.0f} excess = R{net_payout:,.0f}]",
        f"R{gross_payout:,.2f}  [Average clause payout without deducting the excess]",
        f"R{loss - excess:,.2f}  [Full loss minus excess without applying average clause]",
        f"R{loss:,.2f}  [The full loss amount without any deductions]",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="48_comprehensive_insurance_audit_claims",
        title="Comprehensive Audit: Applying Average Clause and Deducting Policy Excess",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"Step 1: Apply Average Clause: Payout = (R{insured:,.0f} ÷ R{prop:,.0f}) × R{loss:,.0f} = 0.75 × R{loss:,.0f} = R{gross_payout:,.2f}.\n"
            f"Step 2: Deduct Policy Excess: Net Settlement = R{gross_payout:,.2f} - R{excess:,.2f} = R{net_payout:,.2f}."
        ),
        hints=[
            "First apply the Average Clause to find the gross claim compensation.",
            f"75% of R{loss:,.0f} = R{gross_payout:,.0f}.",
            f"Then subtract the policy excess deductible of R{excess:,.0f}.",
        ],
        diagram_svg=svg,
        misconception_tags=["claims_audit_calculation_error", "excess_after_average_clause"],
        difficulty="hard",
    )


def build_49_insurance_risk_management_strategy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"The board of {sc['business_name']} commissions a strategic review of their insurance portfolio. "
        f"Which comprehensive strategy best mitigates enterprise risk and ensures total regulatory compliance in South Africa?"
    )
    options = [
        "Insure physical assets at verified annual market replacement values to avoid the Average Clause, carry Business Interruption and Public Liability policies, and strictly remit monthly UIF and annual COIDA levies.",
        "Under-insure assets by 90% to save premium cash flow, while paying zero levies to SARS for the UIF.",
        "Replace all commercial insurance policies with lotto tickets and hope that no fire ever strikes the premises.",
        "Force employees to personally purchase fire insurance on company factory machinery out of their own private wages.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="49_insurance_risk_management_strategy",
        title="Strategic Enterprise Risk Management and Insurance Portfolio Design",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "An optimal enterprise risk management strategy maintains asset valuations at true market replacement cost "
            "(preventing average clause penalties), secures operational continuity through business interruption cover, "
            "insures against third-party public liability, and remains 100% compliant with compulsory social funds (UIF and COIDA)."
        ),
        hints=[
            "Avoid under-insurance by regularly updating market asset valuations.",
            "Combine asset protection, business interruption, public liability, and compulsory funds.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["risk_management_strategy_error", "comprehensive_portfolio_design"],
        difficulty="hard",
    )


def build_50_master_investments_insurance_capstone(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_four_principles_of_insurance_quadrant_svg(seed)

    prompt = (
        f"In drafting an authoritative Grade 12 Section C Business Studies essay on 'Investments: Insurance' for {sc['business_name']}, "
        f"a candidate must synthesize insurance concepts, principles, insurable vs non-insurable risks, and compulsory funds. "
        f"Which thesis statement articulates South African National Curriculum Standards doctrine with complete accuracy?"
    )
    options = [
        "Insurance enables enterprise resilience through contractual risk transfer based on indemnity and utmost good faith; sustainable operation requires accurate market asset valuation to avert the average clause, alongside strict adherence to compulsory social safety nets (UIF, RAF, COIDA).",
        "Insurance is primarily a speculative gambling mechanism designed to generate double cash profits whenever a factory suffers fire damage.",
        "All commercial insurance contracts in South Africa have been superseded by the Road Accident Fund.",
        "Insurable risks and non-insurable risks are identical concepts with zero legal distinction.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="50_master_investments_insurance_capstone",
        title="Capstone Synthesis: Insurance Concepts, Principles, and Compulsory Social Funds",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The overarching doctrine of Grade 12 Business Studies Insurance is that insurance provides enterprise stability "
            "through contractual risk transfer governed by fundamental principles (indemnity, security, utmost good faith, insurable interest). "
            "Enterprises must maintain market valuations to avoid under-insurance penalties and participate fully in state social security nets."
        ),
        hints=[
            "Recall the Section C essay requirements (LASO layout, introduction, body, conclusion).",
            "Synthesize contractual risk transfer, foundational principles, average clause avoidance, and compulsory funds.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["capstone_synthesis_error", "comprehensive_insurance_doctrine"],
        difficulty="hard",
    )


# ---------------------------------------------------------------------------
# Registry Map for Subskills 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_insurable_risks_criteria": build_26_insurable_risks_criteria,
    "27_non_insurable_risks_criteria": build_27_non_insurable_risks_criteria,
    "28_distinguishing_insurable_vs_non_insurable": build_28_distinguishing_insurable_vs_non_insurable,
    "29_compulsory_vs_non_compulsory_insurance": build_29_compulsory_vs_non_compulsory_insurance,
    "30_types_of_compulsory_insurance_overview": build_30_types_of_compulsory_insurance_overview,
    "31_uif_purpose_and_funding_model": build_31_uif_purpose_and_funding_model,
    "32_uif_qualification_criteria": build_32_uif_qualification_criteria,
    "33_uif_unemployment_benefit": build_33_uif_unemployment_benefit,
    "34_uif_illness_disability_benefit": build_34_uif_illness_disability_benefit,
    "35_uif_maternity_parental_benefit": build_35_uif_maternity_parental_benefit,
    "36_uif_adoption_benefit": build_36_uif_adoption_benefit,
    "37_uif_dependants_benefit": build_37_uif_dependants_benefit,
    "38_uif_covid_ters_relief_mechanics": build_38_uif_covid_ters_relief_mechanics,
    "39_raf_purpose_and_coverage": build_39_raf_purpose_and_coverage,
    "40_raf_funding_fuel_levy_system": build_40_raf_funding_fuel_levy_system,
    "41_raf_compensation_categories": build_41_raf_compensation_categories,
    "42_raf_negligence_exclusion": build_42_raf_negligence_exclusion,
    "43_coida_purpose_and_scope": build_43_coida_purpose_and_scope,
    "44_coida_employer_funding_liability": build_44_coida_employer_funding_liability,
    "45_coida_accident_reporting_deadlines": build_45_coida_accident_reporting_deadlines,
    "46_coida_dependant_compensation": build_46_coida_dependant_compensation,
    "47_scenario_diagnosis_compulsory_funds": build_47_scenario_diagnosis_compulsory_funds,
    "48_comprehensive_insurance_audit_claims": build_48_comprehensive_insurance_audit_claims,
    "49_insurance_risk_management_strategy": build_49_insurance_risk_management_strategy,
    "50_master_investments_insurance_capstone": build_50_master_investments_insurance_capstone,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

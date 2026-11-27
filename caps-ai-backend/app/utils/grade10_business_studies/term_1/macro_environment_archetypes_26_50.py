"""Grade 10 Business Studies - Term 1 - Topic 3: The macro environment.
Archetypes 26 through 50.

Strictly adhering to:
- 6-Pillar Generator Contract
- Subskills 26–50: Demographics, Technology, Legal Acts, Physical & Global environments, and Comprehensive PESTLE Audit
- Dynamic seed-varied vector 2D SVGs
- Zero diagram description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict

from app.utils.grade10_business_studies.term_1.macro_environment_common import (
    build_economic_indicators_trend_svg,
    build_macro_factors_wheel_svg,
    build_pestle_radar_matrix_svg,
    make_macro_question,
    pick_business,
)


# ---------------------------------------------------------------------------
# Archetypes 26–50
# ---------------------------------------------------------------------------

def build_subskill_26(seed: int) -> Dict[str, Any]:
    """26_demographic_environment_age_gender_profile: Demographics, age distribution, urbanization trends."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "26_demographic_environment_age_gender_profile"

    prompt = (
        f"{biz['owner']} reviews census data showing a youthful demographic shift and rapid urbanization in Gauteng. "
        "Referring to the macro factors wheel, how does the DEMOGRAPHIC environment influence product strategies for business?"
    )

    options = [
        "It provides vital data on population age, gender, and geographic distribution, enabling businesses to align product features and marketing with target consumer segments.",
        "It establishes statutory company taxation rates and customs import duties on foreign industrial equipment.",
        "It dictates commercial bank prime lending interest rates across South African metropolitan centres.",
        "It automatically dissolves private company contracts whenever employees reach the age of sixty.",
    ]
    correct_index = 0

    explanation = (
        "The demographic environment refers to socio-economic characteristics of a population (age, gender, income, geographic location). "
        "Businesses study demographics to identify emerging consumer preferences, target market sizes, and purchasing habits."
    )
    marking_points = [
        "Defines demographic environment as population age, gender, income, and geographic characteristics (1 mark).",
        "Explains how demographic analysis informs targeted product development and marketing (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Demographic")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="demographics_marketing_link",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_27(seed: int) -> Dict[str, Any]:
    """27_demographic_education_literacy_challenges: Literacy levels and unskilled labour challenges."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "27_demographic_education_literacy_challenges"

    prompt = (
        f"A substantial proportion of the local adult population near {biz['city']} has low formal education levels. "
        f"What dual challenge does low literacy pose to commercial businesses like {biz['name']}?"
    )

    options = [
        "It limits the available pool of skilled technical workers for hire while suppressing consumer disposable income and product comprehension.",
        "It leads to an immediate decrease in employee workplace accidents and eliminates workplace safety training requirements.",
        "It causes commercial banks to offer 0% interest unsecured credit cards to all local residents.",
        "It forces municipal councils to exempt local commercial enterprises from paying monthly water and sanitation bills.",
    ]
    correct_index = 0

    explanation = (
        "Low literacy and education levels limit household earning power (reducing consumer spending) and create severe shortages "
        "of qualified technical and managerial staff, forcing employers to invest heavily in foundational workplace training."
    )
    marking_points = [
        "Identifies shortage of skilled labour as an operational productivity constraint (1 mark).",
        "Connects low education levels to reduced consumer earning power and market demand (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="SOCIAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="literacy_business_impact",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_28(seed: int) -> Dict[str, Any]:
    """28_social_linguistic_diversity_sa_languages: Navigating linguistic diversity and official languages."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "28_social_linguistic_diversity_sa_languages"

    prompt = (
        f"South Africa recognises eleven official languages. When {biz['name']} markets its {biz['product']} "
        "across multiple provinces, what operational challenge does linguistic diversity present in the social environment?"
    )

    options = [
        "Businesses risk miscommunication and customer alienation if packaging, instructions, and marketing fail to cater for local regional languages.",
        "Businesses are legally prohibited from advertising in any language other than Latin and ancient Greek.",
        "Linguistic diversity requires businesses to pay a separate foreign exchange conversion fee on every domestic transaction.",
        "Municipal councils require businesses to submit daily translated copies of internal staff attendance registers.",
    ]
    correct_index = 0

    explanation = (
        "South Africa's diverse language landscape means businesses must communicate effectively in local regional languages. "
        "Failure to do so can alienate customers, lead to product misuse, and result in lost sales opportunities."
    )
    marking_points = [
        "Recognises linguistic diversity as a communication and marketing challenge (1 mark).",
        "Explains the commercial necessity of multi-lingual packaging, marketing, and customer service (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Social")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="language_diversity_challenge",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_29(seed: int) -> Dict[str, Any]:
    """29_technological_environment_meaning_scope: Scope of technology, 4IR, and innovation."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "29_technological_environment_meaning_scope"

    prompt = (
        f"Referring to the macro factors wheel, how does CAPS define the TECHNOLOGICAL environment "
        f"surrounding South African enterprises like {biz['name']}?"
    )

    options = [
        "External developments in technology, scientific inventions, digital techniques, and 4IR innovations that affect how goods and services are produced and traded.",
        "The internal personnel policies regarding annual staff bonuses and employee disciplinary hearing protocols.",
        "The statutory minimum wage guidelines promulgated annually by the Minister of Employment and Labour.",
        "The municipal trading bylaws governing parking bays outside commercial retail shopping centres.",
    ]
    correct_index = 0

    explanation = (
        "The technological environment refers to external scientific developments, innovative techniques, new digital machinery, "
        "and 4IR advances that create both commercial opportunities and obsolescence threats for businesses."
    )
    marking_points = [
        "Defines technological environment as external inventions, digital techniques, and innovation (1 mark).",
        "Explains that technology exhibits the fastest rate of change in the macro environment (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Technological")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="technological_scope_definition",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_30(seed: int) -> Dict[str, Any]:
    """30_technological_opportunities_automation_ecommerce: Opportunities in automation and digital trade."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "30_technological_opportunities_automation_ecommerce"

    prompt = (
        f"{biz['name']} implements an automated online ordering portal and instant digital payment gateway. "
        "Refer to the macro framework and identify the primary commercial opportunity enabled by this technological adoption."
    )

    options = [
        "Expanded customer market reach, faster 24/7 transaction processing, and reduced physical retail overhead expenses.",
        "Complete exemption from South African statutory consumer protection laws and quality standards.",
        "An automatic reduction of the company's statutory corporate tax rate to 0% per annum.",
        "Guaranteed elimination of all physical distribution and courier freight costs.",
    ]
    correct_index = 0

    explanation = (
        "Technological innovations like e-commerce and automated digital payments enable businesses to operate 24/7, "
        "access customers beyond their local geographic area, streamline transactions, and reduce physical store overheads."
    )
    marking_points = [
        "Identifies 24/7 trading and expanded geographical market reach as key e-commerce benefits (1 mark).",
        "Explains operational cost efficiency and transaction speed improvements (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="TECHNOLOGICAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="technology_opportunity_misconception",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_31(seed: int) -> Dict[str, Any]:
    """31_technological_challenges_high_capital_costs: High capital costs and rapid technological obsolescence."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "31_technological_challenges_high_capital_costs"

    prompt = (
        f"Upgrading to state-of-the-art automated equipment requires {biz['name']} to invest R1,8 million. "
        "Why do high capital costs and rapid technological obsolescence pose a major challenge in the macro environment?"
    )

    options = [
        "Acquiring and maintaining cutting-edge technology requires heavy capital outlay, with machines quickly becoming outdated as newer innovations emerge.",
        "New machinery automatically forces municipal councils to shut down local electricity grids.",
        "Purchasing new technology immediately invalidates all commercial business insurance policies.",
        "Modern digital machinery reduces enterprise production speed to zero units per hour.",
    ]
    correct_index = 0

    explanation = (
        "Modern technology carries heavy acquisition, licensing, and ongoing maintenance costs. Furthermore, rapid innovation "
        "cycles mean expensive machinery can become technologically obsolete within a few years, squeezing capital reserves."
    )
    marking_points = [
        "Identifies heavy initial capital and maintenance expenditure as a financial hurdle (1 mark).",
        "Explains the threat of rapid technological obsolescence rendering machinery outdated (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="TECHNOLOGICAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="tech_capital_obsolescence",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_32(seed: int) -> Dict[str, Any]:
    """32_technological_challenges_skills_shortage_training: Shortage of specialized technical skills."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "32_technological_challenges_skills_shortage_training"

    prompt = (
        f"When {biz['name']} installs computerized CNC machinery, existing factory operators struggle to program the equipment. "
        "What challenge does this highlight regarding the technological environment in South Africa?"
    )

    options = [
        "Technological advancements require a highly skilled technical workforce, forcing businesses to fund extensive and costly employee retraining.",
        "Factory operators are legally prohibited by the Constitution from learning how to operate computer equipment.",
        "Computerized machinery can only be legally operated by registered municipal councillors.",
        "Computerized systems automatically eliminate the need for quality control inspections.",
    ]
    correct_index = 0

    explanation = (
        "New technological tools demand specialized technical competencies. A shortage of qualified technical workers forces "
        "enterprises to invest substantial time and money into employee retraining programmes to prevent productivity losses."
    )
    marking_points = [
        "Identifies technical skill deficits as a barrier to successful technology adoption (1 mark).",
        "Explains the financial and time burden of retraining existing staff (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Technological")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="tech_skills_deficit",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_33(seed: int) -> Dict[str, Any]:
    """33_technological_challenges_cybersecurity_cryptography: Cybersecurity risks, hacking, data theft, and POPIA."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "33_technological_challenges_cybersecurity_cryptography"

    prompt = (
        f"A cyberattack infiltrates the database server of {biz['name']}, attempting to steal confidential customer credit "
        "records. Under CAPS, why is cybersecurity risk a critical challenge in the technological macro environment?"
    )

    options = [
        "Cyberattacks can lead to data breaches, catastrophic financial extortion, severe brand reputational damage, and heavy statutory fines under privacy laws.",
        "Cyberattacks immediately cause commercial banks to forgive all outstanding company loan balances.",
        "Cyberattacks increase the company's customer database size by generating millions of real new retail orders.",
        "Cybersecurity threats are strictly an internal human resources disciplinary matter with zero external impact.",
    ]
    correct_index = 0

    explanation = (
        "Cyber threats (hacking, ransomware, data theft) pose severe existential risks: operational paralysis, financial loss, "
        "reputational destruction, and severe legal liability under data privacy statutes such as POPIA."
    )
    marking_points = [
        "Identifies hacking, data theft, and ransomware as severe external risks (1 mark).",
        "Explains financial, reputational, and legal consequences of cybersecurity breaches (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="TECHNOLOGICAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="cybersecurity_risk_scope",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_34(seed: int) -> Dict[str, Any]:
    """34_technological_system_breakdown_downtime: System failures, IT paralysis, and load shedding disruptions."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "34_technological_system_breakdown_downtime"

    prompt = (
        f"A major telecommunications fibre cable cut and rolling load shedding paralyse point-of-sale servers at {biz['name']}. "
        "What does this incident demonstrate regarding technological dependence in modern business?"
    )

    options = [
        "High technological dependence renders operations vulnerable to complete paralysis and revenue loss whenever external infrastructure fails.",
        "Technological dependence guarantees that businesses can operate indefinitely without electricity or internet connectivity.",
        "System downtime automatically increases walk-in customer satisfaction and cash turnover.",
        "Fibre outages allow businesses to legally confiscate competitor inventory stock.",
    ]
    correct_index = 0

    explanation = (
        "Heavy reliance on electronic systems means that network outages, power cuts, or hardware failures can bring business "
        "operations to a complete standstill, causing immediate sales losses and customer frustration."
    )
    marking_points = [
        "Explains vulnerability arising from high operational dependence on technological systems (1 mark).",
        "Identifies direct revenue loss and customer dissatisfaction resulting from downtime (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Technological")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="technological_dependence_risk",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_35(seed: int) -> Dict[str, Any]:
    """35_legal_environment_meaning_regulatory_framework: Purpose of the legal environment."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "35_legal_environment_meaning_regulatory_framework"

    prompt = (
        f"Referring to the macro framework, what is the fundamental purpose of the statutory LEGAL environment "
        f"within which South African commercial businesses like {biz['name']} operate?"
    )

    options = [
        "To establish a mandatory regulatory framework of laws and acts ensuring fair business practices, worker safety, and consumer rights.",
        "To grant established commercial enterprises exclusive monopolies over regional retail supply chains.",
        "To eliminate all forms of competition and guarantee fixed annual profits for private shareholders.",
        "To allow employers to set daily working hours and overtime rates without statutory limits.",
    ]
    correct_index = 0

    explanation = (
        "The legal environment comprises all laws and regulations passed by government. It establishes an enforceable framework "
        "ensuring fair trade, ethical employee treatment, consumer protection, and healthy market competition."
    )
    marking_points = [
        "Defines legal environment as statutory acts and regulatory frameworks (1 mark).",
        "Explains purpose: ensuring fair commercial trading, worker protection, and consumer safety (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="LEGAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="legal_purpose_misconception",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_36(seed: int) -> Dict[str, Any]:
    """36_legal_labour_legislation_lra_bcea: Labour Relations Act (LRA) and Basic Conditions of Employment Act (BCEA)."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "36_legal_labour_legislation_lra_bcea"

    prompt = (
        f"{biz['owner']} reviews employment contracts at {biz['name']}. Which pair of statutory labour Acts "
        "governs maximum allowable working hours, leave entitlements, and workplace dispute resolution procedures?"
    )

    options = [
        "Basic Conditions of Employment Act (BCEA) and Labour Relations Act (LRA).",
        "National Credit Act (NCA) and Consumer Protection Act (CPA).",
        "Companies Act and Copyright Infringement Act.",
        "Broad-Based Black Economic Empowerment Act (B-BBEE) and Municipal Systems Act.",
    ]
    correct_index = 0

    explanation = (
        "The BCEA sets minimum standards for employment (working hours, overtime, annual/sick leave, meal breaks), "
        "while the LRA regulates collective bargaining, trade union rights, fair dismissal procedures, and the CCMA dispute mechanism."
    )
    marking_points = [
        "Identifies BCEA as governing basic conditions of employment (hours, leave) (1 mark).",
        "Identifies LRA as governing labour relations, collective bargaining, and dispute resolution (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Legal")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="labour_acts_distinction",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_37(seed: int) -> Dict[str, Any]:
    """37_legal_workplace_safety_coida_ohsa: Workplace safety and injury compensation (COIDA & OHSA)."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "37_legal_workplace_safety_coida_ohsa"

    prompt = (
        f"An employee at {biz['name']} suffers a physical injury while operating machinery in the workshop. "
        "Which statutory Act protects employees against financial loss resulting from work-related injuries or occupational diseases?"
    )

    options = [
        "Compensation for Occupational Injuries and Diseases Act (COIDA).",
        "National Credit Act (NCA).",
        "Consumer Protection Act (CPA).",
        "Skills Development Act (SDA).",
    ]
    correct_index = 0

    explanation = (
        "COIDA provides a system of no-fault compensation for employees who are injured or contract diseases in the course "
        "of their employment, funded by mandatory employer contributions to the Compensation Fund."
    )
    marking_points = [
        "Identifies COIDA as the statutory compensation mechanism for workplace injuries and diseases (1 mark).",
        "Explains employer legal liability and obligation to report occupational accidents (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="LEGAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="coida_purpose_identification",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_38(seed: int) -> Dict[str, Any]:
    """38_legal_transformation_bbbee_employment_equity: B-BBEE and Employment Equity Act compliance."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "38_legal_transformation_bbbee_employment_equity"

    prompt = (
        f"To tender for public sector contracts in South Africa, {biz['name']} must verify its B-BBEE contributor score. "
        "What is the statutory objective of the Employment Equity Act (EEA) and B-BBEE legislation in the macro environment?"
    )

    options = [
        "To redress historic economic inequalities, promote workplace demographic diversity, and facilitate black economic participation in enterprise ownership and management.",
        "To ban all foreign international corporations from selling products in the South African market.",
        "To fix the retail prices of consumer groceries across all domestic supermarket chains.",
        "To force private enterprises to merge into a single state-owned national corporation.",
    ]
    correct_index = 0

    explanation = (
        "B-BBEE and the Employment Equity Act aim to transform South Africa's economic landscape by redressing past discriminatory "
        "practices, promoting fair representation in the workplace, and broadening participation in ownership, management, and skills."
    )
    marking_points = [
        "Identifies transformation and redressing of historical economic imbalances (1 mark).",
        "Explains promotion of demographic representation and economic inclusion in enterprise management (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Legal")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="transformation_legislation_objective",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_39(seed: int) -> Dict[str, Any]:
    """39_legal_skills_development_act_sda_levy: Skills Development Act and 1% SDL payroll levy."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "39_legal_skills_development_act_sda_levy"

    prompt = (
        f"{biz['name']} pays a monthly 1% Skills Development Levy (SDL) on its total employee payroll to SARS. "
        "What is the statutory purpose of this levy under the Skills Development Act (SDA)?"
    )

    options = [
        "To fund Sector Education and Training Authorities (SETAs) and national learnership programmes to upgrade the skills of the South African workforce.",
        "To fund municipal road repairs and municipal council staff luxury motor vehicle allowances.",
        "To cover the commercial interest charges on private company bank overdraft facilities.",
        "To pay annual dividends directly to private corporate shareholders.",
    ]
    correct_index = 0

    explanation = (
        "The Skills Development Act establishes the SDL (1% of payroll) to fund SETA sector training initiatives, apprenticeships, "
        "and learnerships, encouraging employers to train workers and reclaim training grant rebates."
    )
    marking_points = [
        "Identifies SDA and the 1% SDL payroll contribution mechanism (1 mark).",
        "Explains funding of SETAs, learnerships, and workforce upskilling (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="LEGAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="sda_levy_purpose",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_40(seed: int) -> Dict[str, Any]:
    """40_legal_consumer_protection_cpa_rights: Consumer Protection Act (CPA) mandates and consumer rights."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "40_legal_consumer_protection_cpa_rights"

    prompt = (
        f"A customer returns a defective batch of {biz['product']} purchased from {biz['name']} within six months. "
        "Under the Consumer Protection Act (CPA), what statutory right does the consumer have?"
    )

    options = [
        "The right to choose between a full refund of the purchase price, a free repair, or a direct replacement of the defective product.",
        "No rights whatsoever if the business displayed an informal 'No Refunds or Exchanges' sign at the cashier desk.",
        "The consumer is legally required to pay a mandatory 50% handling fee before receiving store credit.",
        "The consumer must personally locate and sue the original raw material manufacturer overseas.",
    ]
    correct_index = 0

    explanation = (
        "Under Section 56 of the CPA, consumers have an implied warranty of quality allowing them to return defective goods within "
        "six months for their choice of a full refund, replacement, or repair. Blanket 'No Refund' signs are unlawful under the Act."
    )
    marking_points = [
        "Identifies consumer right to refund, replacement, or repair under CPA implied warranty (1 mark).",
        "Explains that informal disclaimer signs cannot override statutory consumer protections (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Legal")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="cpa_consumer_rights_override",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_41(seed: int) -> Dict[str, Any]:
    """41_legal_credit_regulation_nca_reckless_lending: National Credit Act (NCA) restrictions against reckless lending."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "41_legal_credit_regulation_nca_reckless_lending"

    prompt = (
        f"If {biz['name']} offers store credit accounts to retail clients, what legal obligation does the "
        "National Credit Act (NCA) impose before granting credit?"
    )

    options = [
        "The credit provider must conduct a rigorous affordability assessment to ensure the client is not subjected to reckless over-indebtedness.",
        "The credit provider can grant unlimited instant loans without verifying client income or existing debt obligations.",
        "The business is legally obligated to charge an interest rate 20% higher than the maximum statutory cap.",
        "The credit provider can instantly repossess consumer household furniture without obtaining a court judgement.",
    ]
    correct_index = 0

    explanation = (
        "The NCA aims to prevent reckless lending and consumer over-indebtedness. Credit providers must conduct comprehensive "
        "affordability assessments and credit checks before entering into any credit agreement."
    )
    marking_points = [
        "Identifies NCA mandate to prevent reckless lending and consumer over-indebtedness (1 mark).",
        "Explains mandatory requirement for affordability checks and credit bureau verification (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="LEGAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="nca_reckless_lending_obligation",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_42(seed: int) -> Dict[str, Any]:
    """42_legal_municipal_bylaws_licensing_zoning: Municipal by-laws, zoning ordinances, and trading permits."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "42_legal_municipal_bylaws_licensing_zoning"

    prompt = (
        f"{biz['name']} plans to expand its production workshop in {biz['city']}. How do local municipal by-laws "
        "and zoning ordinances regulate commercial business operations in the macro environment?"
    )

    options = [
        "They regulate land use zones (residential vs industrial), trading hours, health and fire safety certificates, and business operational permits.",
        "They set the corporate income tax rates payable to the South African Revenue Service.",
        "They determine the international foreign exchange rate of the South African Rand against the US Dollar.",
        "They dictate the statutory minimum age for company directors across the African continent.",
    ]
    correct_index = 0

    explanation = (
        "Municipal by-laws are local government regulations. They establish legal zoning parameters (where industrial/commercial "
        "activities may occur), trading hours, environmental noise limits, and licensing permits necessary to trade lawfully."
    )
    marking_points = [
        "Identifies municipal by-laws as local government regulations governing zoning and permits (1 mark).",
        "Explains constraints on business location, building compliance, and trading licences (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Legal")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="municipal_bylaw_scope",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_43(seed: int) -> Dict[str, Any]:
    """43_physical_natural_environment_meaning_scope: Scope of the physical/natural environment."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "43_physical_natural_environment_meaning_scope"

    prompt = (
        f"Referring to the macro factors wheel, how does CAPS define the PHYSICAL or natural environment "
        f"affecting South African commercial enterprises like {biz['name']}?"
    )

    options = [
        "Natural and man-made physical variables surrounding businesses, including natural resource availability, weather patterns, and physical infrastructure.",
        "The statutory parliamentary laws regulating trade union collective bargaining rights.",
        "The demographic age distribution and religious traditions of local retail shoppers.",
        "The financial equity ratios and debenture balances recorded on the corporate balance sheet.",
    ]
    correct_index = 0

    explanation = (
        "The physical environment comprises all natural and physical variables surrounding a business: the availability and "
        "sustainability of raw natural resources (water, coal, timber), geographical location, climate, and physical transport infrastructure."
    )
    marking_points = [
        "Defines physical environment as natural and man-made physical variables (1 mark).",
        "Lists components: natural resources, climate, physical space, and sustainability (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Physical")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="physical_environment_definition",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_44(seed: int) -> Dict[str, Any]:
    """44_physical_resource_scarcity_non_renewable: Scarcity of non-renewable resources and sustainability."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "44_physical_resource_scarcity_non_renewable"

    prompt = (
        f"Rising prices and national shortages of non-renewable fossil fuels and clean water impact production at {biz['name']}. "
        "Why is resource scarcity in the physical environment a major commercial challenge?"
    )

    options = [
        "Depletion of non-renewable resources escalates raw material input costs and threatens long-term business operational sustainability.",
        "Resource depletion automatically causes all retail commodity prices to drop to zero Rands.",
        "Scarce natural resources can be instantaneously created in unlimited quantities by municipal governments.",
        "Depletion of mineral reserves eliminates the need for environmental impact assessments.",
    ]
    correct_index = 0

    explanation = (
        "Non-renewable resources (fossil fuels, minerals) are finite. As supplies deplete, extraction costs and market prices rise sharply, "
        "threatening operational continuity and compelling businesses to transition toward sustainable renewable alternatives."
    )
    marking_points = [
        "Identifies depletion of non-renewable resources as a cost driver and operational risk (1 mark).",
        "Explains the business imperative for sustainable environmental resource stewardship (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="ENVIRONMENTAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="resource_scarcity_impact",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_45(seed: int) -> Dict[str, Any]:
    """45_physical_pollution_waste_management_costs: Industrial pollution liabilities and waste disposal compliance."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "45_physical_pollution_waste_management_costs"

    prompt = (
        f"Environmental protection inspectors audit emissions and chemical effluent disposal at {biz['name']}. "
        "How do environmental pollution regulations in the macro environment impact business operations?"
    )

    options = [
        "Enterprises must invest in certified waste disposal facilities, anti-pollution filtration, and eco-friendly packaging, or face severe statutory fines.",
        "Pollution laws exempt industrial factories from paying municipal commercial property taxes.",
        "Enterprises are legally permitted to discharge untreated hazardous waste into municipal rivers without permits.",
        "Pollution compliance automatically eliminates all corporate income tax liabilities.",
    ]
    correct_index = 0

    explanation = (
        "Stricter environmental regulations require enterprises to implement sustainable waste management practices, install emission "
        "filters, and invest in recyclable packaging. Non-compliance results in heavy financial penalties, lawsuits, and brand damage."
    )
    marking_points = [
        "Identifies compliance expenditure on eco-friendly waste disposal and filtration (1 mark).",
        "Explains legal fines and reputational consequences of environmental pollution (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="ENVIRONMENTAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="pollution_compliance_burden",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_46(seed: int) -> Dict[str, Any]:
    """46_physical_weather_climate_change_disruptions: Unpredictable weather, droughts, floods, and logistics disruptions."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "46_physical_weather_climate_change_disruptions"

    prompt = (
        f"Severe droughts followed by flash floods in KwaZulu-Natal wash away key freight bridges and damage agricultural crops. "
        f"For {biz['name']}, how do extreme weather events in the physical environment disrupt commerce?"
    )

    options = [
        "They cause immediate raw material crop shortages, damage physical transport infrastructure, delay supply deliveries, and escalate insurance premiums.",
        "They automatically lower national fuel pump prices and increase inter-provincial trucking speed.",
        "They eliminate all agricultural commodity price fluctuations on national produce markets.",
        "They enable retail enterprises to operate without property storm damage insurance coverage.",
    ]
    correct_index = 0

    explanation = (
        "Unpredictable weather and climate disasters (droughts, floods, hail) destroy agricultural yields, wash away physical road "
        "and rail infrastructure, sever supply chains, delay deliveries, and inflate commercial property insurance premiums."
    )
    marking_points = [
        "Identifies infrastructure damage, supply destruction, and transport delays from severe weather (1 mark).",
        "Explains financial knock-on effects including raw material shortages and higher insurance costs (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Physical")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="weather_disruption_impact",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_47(seed: int) -> Dict[str, Any]:
    """47_global_environment_meaning_globalisation: Global trade, multinational competition, and international markets."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "47_global_environment_meaning_globalisation"

    prompt = (
        f"Referring to the macro framework, what is the impact of GLOBALISATION and the international environment "
        f"on domestic South African commercial enterprises like {biz['name']}?"
    )

    options = [
        "It opens foreign export opportunities for local goods while intensifying domestic competition from multinational corporations and cheap imports.",
        "It isolates South African domestic markets from all foreign currency exchange fluctuations.",
        "It allows local businesses to trade internationally without complying with international trade treaties or customs documentation.",
        "It eliminates all maritime shipping transport costs across international shipping lanes.",
    ]
    correct_index = 0

    explanation = (
        "Globalisation refers to international economic integration. It presents export market opportunities for domestic businesses "
        "while exposing local manufacturers to intense competition from large multinational corporations and low-cost foreign imports."
    )
    marking_points = [
        "Defines globalisation as international market integration and global competition (1 mark).",
        "Identifies dual nature: new export market access versus intense domestic import competition (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Global")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="globalisation_dual_impact",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_48(seed: int) -> Dict[str, Any]:
    """48_global_challenges_geopolitical_instability: International geopolitical wars and global shipping disruptions."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "48_global_challenges_geopolitical_instability"

    prompt = (
        f"Geopolitical conflict along international maritime trade corridors forces container cargo ships to bypass key canals. "
        f"How does international geo-political instability in the macro environment impact {biz['name']}?"
    )

    options = [
        "It leads to lengthy maritime shipping delays, surging international container freight rates, and supply chain stockouts.",
        "It forces domestic commercial banks to eliminate all import documentary credit transaction fees.",
        "It immediately reduces international crude oil prices and lowers domestic courier transport tariffs.",
        "It allows South African importers to receive international sea freight cargo within two hours of ordering.",
    ]
    correct_index = 0

    explanation = (
        "International wars and geopolitical crises disrupt global maritime transit corridors, dramatically increasing shipping transit "
        "times and bunker fuel surcharges, which drives up landed costs for imported goods and creates severe supply stockouts."
    )
    marking_points = [
        "Identifies maritime transit disruptions and surging shipping freight tariffs (1 mark).",
        "Explains domestic supply chain bottlenecks and cost-push inflation for importers (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="ENVIRONMENTAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="geopolitical_supply_disruption",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_49(seed: int) -> Dict[str, Any]:
    """49_global_health_crises_pandemics_trade_barriers: International health lockdowns, border closures, and trade bans."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "49_global_health_crises_pandemics_trade_barriers"

    prompt = (
        f"An international viral pandemic leads foreign trade partners to enforce strict border quarantine controls and export bans. "
        f"What major challenge does an international health crisis pose to South African enterprises like {biz['name']}?"
    )

    options = [
        "Border closures halt international freight movement, blocking raw material imports and freezing export revenue, risking enterprise liquidity.",
        "Health lockdowns automatically increase physical retail foot traffic and store sales volume.",
        "Foreign governments provide 100% cash subsidies to cover all operating losses of South African private companies.",
        "International airlines transport commercial manufacturing freight free of charge during global health lockdowns.",
    ]
    correct_index = 0

    explanation = (
        "Global pandemics (such as COVID-19) trigger border closures, travel restrictions, and quarantine protocols that freeze "
        "import/export operations, paralyse international supply chains, and threaten business solvency."
    )
    marking_points = [
        "Identifies international border closures and import/export bans during health crises (1 mark).",
        "Explains operational paralysis and enterprise liquidity risk from severed global trade (1 mark).",
    ]

    diag = build_macro_factors_wheel_svg(seed, focus_factor="Global")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="pandemic_global_trade_freeze",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_50(seed: int) -> Dict[str, Any]:
    """50_macro_environment_comprehensive_pestle_audit: Comprehensive multi-factor PESTLE synthesis audit."""
    rng = random.Random(seed)
    biz = pick_business(rng)
    subskill_id = "50_macro_environment_comprehensive_pestle_audit"

    prompt = (
        f"{biz['name']} faces concurrent challenges: rising SARB repo interest rates (Economic), new POPIA compliance "
        f"mandates (Legal), severe municipal water shedding (Physical), and high load shedding disruptions (Technological). "
        "Refer to the PESTLE framework and identify the most effective strategic adaptation response for executive management."
    )

    options = [
        "Conduct a comprehensive PESTLE audit to formulate risk mitigation strategies: install backup solar/boreholes, budget for legal compliance, and reduce debt leverage.",
        "Ignore the external environment entirely because individual businesses cannot influence national economic or municipal variables.",
        "Instruct internal factory supervisors to alter the statutory repo interest rate set by the South African Reserve Bank.",
        "Dissolve the company immediately since businesses cannot survive when more than two external macro forces change simultaneously.",
    ]
    correct_index = 0

    explanation = (
        "While businesses have zero control over macro forces, strategic management conducts systematic PESTLE scanning to proactively "
        "anticipate external threats, adapt operational models (e.g. solar backup, legal compliance protocols, conservative debt levels), "
        "and capitalise on emerging opportunities."
    )
    marking_points = [
        "Recommends proactive PESTLE scanning and structured risk mitigation strategies (1 mark).",
        "Explains operational adaptation (renewable backup, statutory compliance, debt reduction) to survive external shocks (1 mark).",
    ]

    diag = build_pestle_radar_matrix_svg(seed, highlight="POLITICAL, ECONOMIC, LEGAL, TECHNOLOGICAL")
    return make_macro_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="strategic_adaptation_vs_fatalism",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Evaluating",
    )


# Master registry mapping for Archetypes 26–50
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_demographic_environment_age_gender_profile": build_subskill_26,
    "27_demographic_education_literacy_challenges": build_subskill_27,
    "28_social_linguistic_diversity_sa_languages": build_subskill_28,
    "29_technological_environment_meaning_scope": build_subskill_29,
    "30_technological_opportunities_automation_ecommerce": build_subskill_30,
    "31_technological_challenges_high_capital_costs": build_subskill_31,
    "32_technological_challenges_skills_shortage_training": build_subskill_32,
    "33_technological_challenges_cybersecurity_cryptography": build_subskill_33,
    "34_technological_system_breakdown_downtime": build_subskill_34,
    "35_legal_environment_meaning_regulatory_framework": build_subskill_35,
    "36_legal_labour_legislation_lra_bcea": build_subskill_36,
    "37_legal_workplace_safety_coida_ohsa": build_subskill_37,
    "38_legal_transformation_bbbee_employment_equity": build_subskill_38,
    "39_legal_skills_development_act_sda_levy": build_subskill_39,
    "40_legal_consumer_protection_cpa_rights": build_subskill_40,
    "41_legal_credit_regulation_nca_reckless_lending": build_subskill_41,
    "42_legal_municipal_bylaws_licensing_zoning": build_subskill_42,
    "43_physical_natural_environment_meaning_scope": build_subskill_43,
    "44_physical_resource_scarcity_non_renewable": build_subskill_44,
    "45_physical_pollution_waste_management_costs": build_subskill_45,
    "46_physical_weather_climate_change_disruptions": build_subskill_46,
    "47_global_environment_meaning_globalisation": build_subskill_47,
    "48_global_challenges_geopolitical_instability": build_subskill_48,
    "49_global_health_crises_pandemics_trade_barriers": build_subskill_49,
    "50_macro_environment_comprehensive_pestle_audit": build_subskill_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

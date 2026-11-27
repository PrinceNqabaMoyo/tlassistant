"""Grade 12 Business Studies Term 3 Topic 2: Social responsibility & corporate citizenship CSR & CSI.
Archetypes 01–25: Concepts of Social Responsibility, Triple Bottom Line, CSR vs CSI, and Socio-Economic Challenges.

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

from .social_responsibility_csr_csi_common import (
    ENTERPRISE_CSR_BANK,
    build_csr_vs_csi_comparison_matrix_svg,
    build_triple_bottom_line_venn_svg,
    make_6pillar_question,
)


def gen_01_meaning_of_social_responsibility(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"At {ent['company']} in the {ent['sector']} sector, managing director {ent['director']} is presenting "
        f"the company's annual governance charter to stakeholders.\n\n"
        f"Which statement best explains the meaning of social responsibility in the context of South African business?"
    )

    correct = (
        "An ethical obligation of a business to act in ways that benefit society as a whole, balancing profit-making activities "
        "with active contributions to social equity and environmental preservation."
    )
    distractors = [
        "A mandatory statutory tax collected by SARS requiring companies to surrender 50% of annual net income to municipal councils.",
        "An exclusive commercial marketing technique used to inflate selling prices without enhancing product quality.",
        "A legal exemption permitting businesses to disregard labor regulations during periods of domestic economic contraction.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Social responsibility is the obligation of decision-makers to take actions that protect and improve the welfare of society "
        "along with their own business interests, ensuring sustainable and ethical commercial operations."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment="people", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Meaning of Social Responsibility",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="01_meaning_of_social_responsibility",
        misconception_tag="confusing_social_responsibility_with_pure_charity",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_02_meaning_of_corporate_citizenship(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} has adopted the King IV principles on governance. "
        f"Which statement most accurately defines the concept of 'corporate citizenship'?"
    )

    correct = (
        "Recognizing that a company is an integral juristic person and member of society, carrying constitutional responsibilities, "
        "ethical duties, and accountability toward the broader community and natural environment."
    )
    distractors = [
        "Registering all corporate employees on the national voter roll for parliamentary elections.",
        "Relocating all physical company assets to offshore tax havens to protect investor dividends.",
        "Restricting product sales exclusively to customers who hold certified citizenship passports.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Corporate citizenship views the business as an ethical member of society with rights, duties, and social obligations. "
        "It mandates that companies conduct business transparently, respect human rights, and actively contribute to the well-being of the nation."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csr", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Concept of Corporate Citizenship",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="02_meaning_of_corporate_citizenship",
        misconception_tag="misinterpreting_corporate_citizenship_as_voting_rights",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_03_relationship_social_responsibility_citizenship(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"The executive board at {ent['company']} debates how their social initiatives align with broader governance goals.\n\n"
        f"What is the direct relationship between social responsibility and corporate citizenship?"
    )

    correct = (
        "Corporate citizenship is the overarching identity and commitment of the business as a responsible social entity, "
        "while social responsibility represents the specific operational ethics and community actions that fulfill that citizenship."
    )
    distractors = [
        "Social responsibility applies only to state-owned enterprises, whereas corporate citizenship applies strictly to foreign multinationals.",
        "Corporate citizenship replaces the need for any environmental conservation or fair labor practices.",
        "There is no relationship; social responsibility is an accounting liability whereas corporate citizenship is a marketing brand.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Good corporate citizenship is the foundation: it establishes the firm's role in society. Social responsibility is the practical manifestation "
        "of that role through ethical business practices, sustainable resource use, and community upliftment."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csr", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Interrelationship: Social Responsibility & Citizenship",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="03_relationship_social_responsibility_citizenship",
        misconception_tag="treating_citizenship_and_responsibility_as_disconnected",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_04_triple_bottom_line_overview(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"In its annual integrated report, {ent['company']} presents performance indicators across the Triple Bottom Line (TBL).\n\n"
        f"Which trio correctly identifies the three pillars of Triple Bottom Line accounting, and what is its strategic purpose?"
    )

    correct = (
        "People (Social), Planet (Environmental), and Profit (Economic); aiming to measure enterprise sustainability and long-term "
        "stakeholder value beyond mere financial returns."
    )
    distractors = [
        "Production, Promotion, and Price; aiming to maximize short-term retail product turnover.",
        "Patents, Property, and Payroll; aiming to minimize corporate capital taxation liabilities.",
        "Procurement, Packaging, and Placement; aiming to accelerate supply chain logistics velocity.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The Triple Bottom Line framework, developed by John Elkington, measures an enterprise's total performance across three dimensions: "
        "People (social impact and equity), Planet (ecological integrity), and Profit (economic viability and financial prosperity)."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Triple Bottom Line Framework Overview",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="04_triple_bottom_line_overview",
        misconception_tag="confusing_the_3ps_with_marketing_mix_4ps",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_05_tbl_people_dimension(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} is auditing its compliance under the 'People' dimension of Triple Bottom Line accounting.\n\n"
        f"Which corporate practices best reflect commitment to the 'People' (Social) pillar?"
    )

    correct = (
        "Paying fair living wages, ensuring rigorous workplace occupational health and safety, promoting employee training, "
        "and funding community social development programs."
    )
    distractors = [
        "Transitioning all industrial machinery to diesel generators to reduce municipal electricity bills.",
        "Reinvesting 100% of corporate dividends into foreign speculative cryptocurrency assets.",
        "Introducing automated artificial intelligence chatbots to reduce call-center operating costs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The People dimension of TBL focuses on human capital and social equity: fair compensation, safe working conditions, healthcare, "
        "work-life balance, diversity, and active socio-economic investment in local communities."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment="people", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Triple Bottom Line: People Pillar",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="05_tbl_people_dimension",
        misconception_tag="misattributing_environmental_actions_to_people_pillar",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_06_tbl_planet_dimension(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} is establishing measurable sustainability targets under the 'Planet' dimension of the TBL.\n\n"
        f"Which initiative directly reflects the 'Planet' (Environmental) pillar of sustainability?"
    )

    correct = (
        "Reducing carbon emissions, adopting renewable solar energy, minimizing industrial toxic effluents, "
        "and implementing closed-loop water recycling systems."
    )
    distractors = [
        "Increasing shareholder dividend payouts by 15% through aggressive debt financing.",
        "Conducting employee team-building retreats at five-star luxury golf estates.",
        "Negotiating bulk trade discounts with foreign raw material suppliers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The Planet dimension assesses an enterprise's environmental footprint: resource consumption, greenhouse gas emissions, waste disposal, "
        "energy efficiency, biodiversity preservation, and adoption of eco-friendly green production technologies."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment="planet", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Triple Bottom Line: Planet Pillar",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="06_tbl_planet_dimension",
        misconception_tag="overlooking_ecological_dimensions_of_planet_pillar",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_07_tbl_profit_dimension(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"During board discussions at {ent['company']}, the chief financial officer explains the role of 'Profit' within Triple Bottom Line accounting.\n\n"
        f"How does the TBL framework interpret the 'Profit' (Economic) pillar differently from traditional neoclassical accounting?"
    )

    correct = (
        "It treats profit as the sustainable economic value generated for all stakeholders (including taxes paid, job creation, and reinvestment), "
        "rather than maximizing short-term shareholder wealth at the expense of society or the environment."
    )
    distractors = [
        "It demands that enterprises eliminate all profit margins and operate as charitable trusts.",
        "It requires businesses to hide operating revenues from tax authorities to preserve cash flow.",
        "It defines profit strictly as the physical volume of raw material inventory stored in warehouses.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under TBL, profit remains essential for business survival and growth, but is viewed holistically: economic sustainability, "
        "ethical wealth creation, providing employment, paying statutory taxes, and fueling sustainable innovation."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment="profit", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Triple Bottom Line: Profit Pillar",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="07_tbl_profit_dimension",
        misconception_tag="assuming_tbl_opposes_commercial_profitability",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_08_tbl_intersecting_zones_sustainability(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)
    zone_data = [
        ("Equitable", "People + Profit", "Commercial operations that generate economic wealth while treating workers and community partners fairly."),
        ("Bearable", "People + Planet", "Ecological stewardship and human wellness that protect living conditions without necessarily ensuring commercial viability."),
        ("Viable", "Planet + Profit", "Profitable commercial enterprise operating within ecological boundaries, though potentially neglecting social equity."),
    ]
    zone_name, formula, desc = rng.choice(zone_data)

    prompt = (
        f"In analyzing {ent['company']}'s sustainability Venn diagram, analysts observe the overlapping intersection between {formula}.\n\n"
        f"What is this specific intersecting zone termed, and what does it represent?"
    )

    correct = f"The '{zone_name}' zone; representing {desc}"
    distractors = [
        "The 'Exploitative' zone; where natural resources are depleted with zero financial returns.",
        "The 'Insolvent' zone; where employee salaries exceed total company annual revenue.",
        "The 'Exclusive' zone; where commercial patents are withheld from domestic consumers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        f"In TBL theory, overlapping two pillars produces intermediate states: People + Profit = Equitable; People + Planet = Bearable; "
        f"Planet + Profit = Viable. Only when all three intersect simultaneously at the center does true Sustainability exist."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment=zone_name.lower(), seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="TBL Intersecting Zones & Sustainability Nexus",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="08_tbl_intersecting_zones_sustainability",
        misconception_tag="confusing_equitable_bearable_and_viable_zones",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_09_distinguishing_csr_and_csi(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"Management consultants at {ent['company']} are training newly appointed executives on corporate social strategy.\n\n"
        f"Which statement best distinguishes Corporate Social Responsibility (CSR) from Corporate Social Investment (CSI)?"
    )

    correct = (
        "CSR is the comprehensive, ongoing business philosophy governing how the entire enterprise operates ethically (internally and externally), "
        "whereas CSI consists of specific external projects funded by corporate resources aimed at uplifting disadvantaged communities."
    )
    distractors = [
        "CSR applies only to retail shopping centers, whereas CSI applies exclusively to commercial banking institutions.",
        "CSR is illegal under South African common law, whereas CSI is a compulsory tax paid to the Department of Labour.",
        "CSR refers strictly to shareholder dividend payouts, whereas CSI refers to employee pension deductions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "CSR is the holistic approach of running a business ethically across its daily operations (treatment of staff, sourcing, environmental impact). "
        "CSI is the practical philanthropic arm of CSR—allocating money, assets, or employee time to standalone community development projects."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Distinguishing CSR vs CSI",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="09_distinguishing_csr_and_csi",
        misconception_tag="treating_csr_and_csi_as_identical_synonyms",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_10_csr_internal_business_focus(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} is implementing an internal Corporate Social Responsibility (CSR) charter.\n\n"
        f"Which operational policy directly illustrates an internal CSR initiative?"
    )

    correct = (
        "Providing an Employee Assistance Programme (EAP) with free mental health counseling, ensuring fair workplace equality, "
        "and subsidizing tertiary education bursaries for staff members' career development."
    )
    distractors = [
        "Sponsoring a national televised premier soccer league tournament.",
        "Donating surplus packaged food parcels to a rural community orphanage.",
        "Renovating a municipal public library situated 200 kilometers from company offices.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Internal CSR focuses on the well-being of internal stakeholders (employees): occupational safety, skills training, health and wellness, "
        "fair compensation, anti-discrimination policies, and work-life balance."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csr", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Internal CSR Operational Focus",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="10_csr_internal_business_focus",
        misconception_tag="confusing_internal_csr_with_external_community_csi",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_11_csi_external_community_focus(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} allocates {ent['annual_csi_budget']} for its Corporate Social Investment (CSI) portfolio.\n\n"
        f"Which project represents a genuine external CSI intervention?"
    )

    correct = (
        f"Funding {ent['csi_project']}, providing infrastructure and direct capacity-building support to surrounding disadvantaged communities."
    )
    distractors = [
        "Upgrading executive boardroom video conferencing furniture at company headquarters.",
        "Paying mandatory annual assessment levies to the Compensation Commissioner under COIDA.",
        "Refinancing corporate bank overdraft facilities through long-term commercial debentures.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "CSI projects focus externally on host communities and society. They encompass tangible upliftment projects such as building clinics, "
        "equipping schools, establishing community boreholes, and supporting local enterprise development outside daily business operations."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="External CSI Community Focus",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="11_csi_external_community_focus",
        misconception_tag="classifying_operational_expenses_as_csi",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_12_csi_focus_area_education_training(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} prioritizes Education and Training as its primary CSI focus area.\n\n"
        f"Why is investment in public education considered a high-impact, strategic CSI focus area in South Africa?"
    )

    correct = (
        "It directly addresses critical national skills shortages, improves youth employability, breaks generational cycles of poverty, "
        "and builds a future pipeline of skilled talent for the broader economy."
    )
    distractors = [
        "It guarantees that all beneficiary students will work for the company at 50% below statutory minimum wage.",
        "It grants the company permanent ownership over public school real estate and land titles.",
        "It exempts the company completely from paying all local municipal rates and utility charges.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Education and training CSI initiatives (bursaries, STEM laboratories, literacy drives, teacher training) generate long-term socio-economic returns "
        "by expanding human capital, enhancing productivity, and fostering economic inclusion."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Focus Area: Education & Training",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="12_csi_focus_area_education_training",
        misconception_tag="underestimating_strategic_multiplier_of_education_csi",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_13_csi_focus_area_healthcare_wellness(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} operates in {ent['province']}, where local clinics face high patient loads for chronic ailments.\n\n"
        f"Which CSI initiative best demonstrates a strategic corporate healthcare and wellness intervention?"
    )

    correct = (
        "Operating a mobile primary healthcare clinic offering free tuberculosis (TB) screening, antiretroviral (ARV) support, "
        "and maternal health education in under-resourced informal settlements."
    )
    distractors = [
        "Subsidizing executive private health spa memberships at coastal holiday resorts.",
        "Constructing a private helipad on company premises for emergency executive travel.",
        "Increasing retail pharmaceutical markups by 40% during seasonal influenza outbreaks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Healthcare CSI targets community wellness by providing screening, preventative care, mobile clinics, and nutritional support, "
        "alleviating pressure on public healthcare and fostering a healthier, more productive local community."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Focus Area: Healthcare & Wellness",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="13_csi_focus_area_healthcare_wellness",
        misconception_tag="confusing_employee_medical_aid_with_community_healthcare_csi",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_14_csi_focus_area_community_infrastructure(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"In its host mining/manufacturing town, {ent['company']} is planning a community infrastructure CSI project.\n\n"
        f"Which project exemplifies sustainable community infrastructure investment?"
    )

    correct = (
        "Constructing a multi-purpose community hall equipped with solar-powered borehole water purification systems "
        "and high-speed public internet access for local learners."
    )
    distractors = [
        "Building a private security perimeter wall around the chief executive officer's personal suburban residence.",
        "Paving the internal logistics driveway connecting company factory warehouses to the loading dock.",
        "Purchasing luxury import vehicles for senior managerial site supervisors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Community infrastructure CSI delivers durable public goods: roads, boreholes, electrification, community centers, "
        "and sports facilities that directly improve living standards in underdeveloped host communities."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Focus Area: Community Infrastructure",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="14_csi_focus_area_community_infrastructure",
        misconception_tag="confusing_commercial_property_upgrades_with_csi",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_15_csi_focus_area_environmental_conservation(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} launches an environmental conservation CSI campaign in {ent['province']}.\n\n"
        f"Which action represents a community-aligned environmental CSI initiative?"
    )

    correct = (
        "Establishing community-run waste recycling buy-back depots and rehabilitating degraded municipal wetlands "
        "through indigenous tree planting and erosion control."
    )
    distractors = [
        "Installing acoustic noise dampeners inside the company's executive private dining room.",
        "Dumping industrial chemical waste into a remote provincial river late at night.",
        "Replacing paper invoice slips with electronic bills to cut internal printing stationery costs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Environmental CSI goes beyond internal operational compliance to restore external ecosystems: community recycling depots, "
        "reforesting degraded catchment areas, cleaning rivers, and educating communities on conservation."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment="planet", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Focus Area: Environmental Conservation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="15_csi_focus_area_environmental_conservation",
        misconception_tag="confusing_cost_cutting_measures_with_environmental_csi",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_16_csi_focus_area_smme_development(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} establishes an enterprise development incubator for emerging township businesses.\n\n"
        f"What is the strategic objective of SMME development as a CSI focus area?"
    )

    correct = (
        "To foster grassroots entrepreneurship, provide seed capital and business mentorship, create sustainable local employment, "
        "and integrate small local enterprises into mainstream economic supply chains."
    )
    distractors = [
        "To force emerging businesses to sign exclusive non-compete clauses that prevent them from competing in the open market.",
        "To take over 100% equity ownership of local small businesses without paying compensation.",
        "To replace internal company employees with unpaid freelance contract laborers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "SMME incubation and development builds economic resilience in townships and rural communities by mentoring small business owners, "
        "transferring skills, providing seed funding, and stimulating local job creation."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Focus Area: SMME Development",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="16_csi_focus_area_smme_development",
        misconception_tag="misinterpreting_smme_development_as_hostile_takeovers",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_17_socio_economic_issue_hiv_aids_tb(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"The human capital director at {ent['company']} reports declining labour productivity linked to chronic health conditions.\n\n"
        f"How does the socio-economic challenge of HIV/AIDS and TB negatively impact businesses, and what is an effective CSI response?"
    )

    correct = (
        "Impact: High absenteeism, loss of trained workers, increased recruitment/retraining costs, and reduced morale; "
        "Response: Establishing community voluntary counseling/testing clinics and sponsoring nutritional feeding programs."
    )
    distractors = [
        "Impact: Automatic forfeiture of the company's B-BBEE verification scorecard level; Response: Terminating affected workers immediately without notice.",
        "Impact: Compulsory shutdown of all corporate operations by the CCMA; Response: Suing public hospitals for damages.",
        "Impact: Zero operational consequences on commercial firms; Response: Distributing promotional branded merchandise at shopping malls.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "HIV/AIDS and TB increase absenteeism, staff turnover, and healthcare costs, while reducing productivity. "
        "Proactive businesses respond via comprehensive wellness programs, peer education, and community antiretroviral treatment support."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Socio-Economic Issue: HIV/AIDS & TB",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="17_socio_economic_issue_hiv_aids_tb",
        misconception_tag="underestimating_business_productivity_losses_from_chronic_illness",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_18_socio_economic_issue_unemployment(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"South Africa faces high youth unemployment rates exceeding 45%.\n\n"
        f"How does widespread youth unemployment affect businesses like {ent['company']}, and what CSI strategy directly mitigates this crisis?"
    )

    correct = (
        "Impact: Shrinks consumer disposable income and market purchasing power while increasing crime and social unrest; "
        "Response: Sponsoring technical learnerships, coding bootcamps, and entrepreneurial incubator hubs for unemployed youth."
    )
    distractors = [
        "Impact: Automatically lowers company corporate income tax rates to 0%; Response: Closing corporate offices in South Africa.",
        "Impact: Eliminates all competition from imported foreign consumer goods; Response: Increasing retail prices by 50%.",
        "Impact: Forces commercial banks to forgive all corporate debt obligations; Response: Stopping all workforce training.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "High unemployment erodes the customer base, diminishes buying power, and fuels social instability. "
        "CSI initiatives focused on artisanal skills, digital literacy, and youth entrepreneurship provide sustainable economic pathways."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Socio-Economic Issue: Unemployment",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="18_socio_economic_issue_unemployment",
        misconception_tag="failing_to_link_unemployment_to_depressed_consumer_demand",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_19_socio_economic_issue_poverty(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} operates near informal settlements where communities experience severe poverty and food insecurity.\n\n"
        f"Which statement best explains the dual impact of poverty on business and outlines an effective sustainable CSI initiative?"
    )

    correct = (
        "Impact: Depresses consumer demand, limits access to education, and fuels malnutrition; "
        "Response: Establishing sustainable community vegetable gardens, agricultural training, and micro-franchising models."
    )
    distractors = [
        "Impact: Guarantees 100% profit margins for all retail businesses; Response: Distributing luxury designer watches to informal settlements.",
        "Impact: Prevents companies from exporting products overseas; Response: Paying municipal councillors cash stipends.",
        "Impact: Eliminates the requirement to comply with the Basic Conditions of Employment Act; Response: No action needed.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Poverty limits market growth and entrenches vulnerability. While emergency food relief is necessary in crises, sustainable CSI "
        "empowers communities through communal agriculture, nutrition education, and self-sustaining economic activities."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment="people", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Socio-Economic Issue: Poverty & Food Security",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="19_socio_economic_issue_poverty",
        misconception_tag="confusing_temporary_food_relief_with_sustainable_poverty_alleviation",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_20_socio_economic_issue_crime_violence(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"High levels of crime and violence in industrial corridors impose severe costs on {ent['company']}.\n\n"
        f"What are the direct business consequences of high crime rates, and how can targeted CSI programs help counteract crime?"
    )

    correct = (
        "Consequences: Escalating expenditure on armed security/insurance, inventory shrinkage from theft, and difficulty attracting skilled staff; "
        "CSI Counteraction: Investing in youth sports facilities, after-school creative arts centers, and drug rehabilitation programs."
    )
    distractors = [
        "Consequences: Complete exemption from company tax audits by SARS; CSI Counteraction: Arming company employees with automatic weapons.",
        "Consequences: Substantial increases in customer sales volumes; CSI Counteraction: Refusing to trade with local residents.",
        "Consequences: Zero impact on commercial operations; CSI Counteraction: Relocating corporate headquarters overseas.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Crime drives up operating costs (security, insurance, loss of stock) and discourages investment. CSI addresses the root causes of crime "
        "by engaging at-risk youth in constructive recreational, vocational, and educational programs."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Socio-Economic Issue: Crime & Violence",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="20_socio_economic_issue_crime_violence",
        misconception_tag="overlooking_root_causes_of_crime_in_csi_design",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_21_socio_economic_issue_illiteracy(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"Adult illiteracy in rural operating zones creates communication and training hurdles for {ent['company']}.\n\n"
        f"How does adult illiteracy impact commercial enterprises, and what CSI response effectively addresses this challenge?"
    )

    correct = (
        "Impact: Difficulty training workers on technical safety protocols, higher accident rates, and poor worker advancement; "
        "Response: Establishing Adult Basic Education and Training (ABET) centers in host communities offering numeracy and literacy classes."
    )
    distractors = [
        "Impact: Guarantees that employees will never request wage increases; Response: Banning all books and newspapers from company property.",
        "Impact: Automatically elevates company B-BBEE scorecard points; Response: Terminating all illiterate staff members immediately.",
        "Impact: Zero operational effect on modern manufacturing; Response: Sponsoring foreign luxury fashion expos.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Illiteracy impedes communication, safety compliance, and technological adaptation. Investing in Adult Basic Education and Training (ABET) "
        "improves workforce trainability, empowers community members, and enhances community self-reliance."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Socio-Economic Issue: Illiteracy & ABET",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="21_socio_economic_issue_illiteracy",
        misconception_tag="underestimating_safety_and_productivity_risks_of_illiteracy",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_22_csi_advantages_business_reputation(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"The chief executive of {ent['company']} argues before shareholders that CSI expenditure is a strategic investment rather than a charity expense.\n\n"
        f"Which statement best explains the reputational advantage of an impactful CSI programme for a commercial enterprise?"
    )

    correct = (
        "Builds positive brand equity, generates community goodwill ('social license to operate'), fosters customer loyalty, "
        "and distinguishes the business from competitors in consumer markets."
    )
    distractors = [
        "Eliminates the legal requirement to submit annual corporate tax returns to SARS.",
        "Grants the enterprise executive control over municipal town planning and zoning decisions.",
        "Guarantees that the company's shares will never decline on the Johannesburg Stock Exchange.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Consumers and investors increasingly favour ethical brands. Impactful CSI projects generate positive public relations, build customer trust, "
        "and secure the 'social license to operate' in local communities."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Advantages: Brand Reputation & Goodwill",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="22_csi_advantages_business_reputation",
        misconception_tag="viewing_csi_purely_as_a_sunk_cost_without_reputational_returns",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_23_csi_advantages_tax_and_bbbee(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} is optimizing its fiscal and regulatory benefits from corporate social investments.\n\n"
        f"What statutory advantages do South African enterprises gain from compliant CSI donations under tax law and B-BBEE legislation?"
    )

    correct = (
        "Tax deductions of up to 10% of taxable income under Section 18A of the Income Tax Act for donations to registered Public Benefit Organisations (PBOs), "
        "and earning up to 5 points under the Socio-Economic Development (SED) element of the B-BBEE scorecard."
    )
    distractors = [
        "100% tax exemption on all company profits and automatic award of Level 1 B-BBEE status regardless of other pillars.",
        "Total reimbursement of all employee wages by the Department of Employment and Labour.",
        "Complete immunity from consumer product liability lawsuits under the Consumer Protection Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Donations to approved Section 18A PBOs allow companies to claim tax deductions up to 10% of taxable income. "
        "Simultaneously, qualifying socio-economic development spend (1% of NPAT) earns the full 5 points on the generic B-BBEE scorecard."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Advantages: Section 18A Tax Deductions & B-BBEE SED",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="23_csi_advantages_tax_and_bbbee",
        misconception_tag="misunderstanding_section_18a_tax_deductibility_caps",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_24_csi_advantages_staff_morale(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} encourages employees to participate in company-sponsored community upliftment projects during work hours.\n\n"
        f"Which internal human resource advantage directly results from employee involvement in corporate CSI initiatives?"
    )

    correct = (
        "Fosters organizational pride, boosts job satisfaction and workplace morale, strengthens cross-departmental teamwork, "
        "and aids in attracting and retaining top-tier talent who seek purpose-driven employers."
    )
    distractors = [
        "Allows employers to reduce base employee salaries by 25% to offset volunteer hours.",
        "Exempts the enterprise from having to comply with statutory BCEA working hour limits.",
        "Eliminates the requirement for holding formal disciplinary hearings under the Labour Relations Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Employee volunteerism and CSI involvement enhance organizational commitment. Workers take pride in their employer's positive social impact, "
        "improving teamwork, employee engagement, and talent attraction."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Advantages: Staff Morale & Talent Retention",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="24_csi_advantages_staff_morale",
        misconception_tag="ignoring_internal_hr_benefits_of_employee_volunteerism",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_25_csi_disadvantages_financial_distraction(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"During an annual general meeting, a group of minority shareholders questions {ent['company']}'s large CSI budget.\n\n"
        f"Which statement accurately evaluates a major disadvantage (cost/challenge) of CSI for a commercial business?"
    )

    correct = (
        "Diverts financial capital and management attention away from core profit-generating operations, which can reduce short-term "
        "investor returns and strain cash liquidity if not prudently managed."
    )
    distractors = [
        "Causes automatic suspension of the enterprise's corporate bank accounts by the Reserve Bank.",
        "Forces the enterprise to convert all full-time employees into temporary unpaid interns.",
        "Mandates that the enterprise share confidential trade secrets with competitor firms.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A recognized disadvantage of CSI is the opportunity cost: financial resources invested in community projects are unavailable "
        "for capital expansion, product R&D, or shareholder dividends, potentially straining cash reserves during downturns."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Disadvantages: Capital Diversion & Opportunity Cost",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="25_csi_disadvantages_financial_distraction",
        misconception_tag="assuming_csi_carries_zero_financial_opportunity_cost",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


SUBSKILLS_01_25 = [
    ("01_meaning_of_social_responsibility", gen_01_meaning_of_social_responsibility),
    ("02_meaning_of_corporate_citizenship", gen_02_meaning_of_corporate_citizenship),
    ("03_relationship_social_responsibility_citizenship", gen_03_relationship_social_responsibility_citizenship),
    ("04_triple_bottom_line_overview", gen_04_triple_bottom_line_overview),
    ("05_tbl_people_dimension", gen_05_tbl_people_dimension),
    ("06_tbl_planet_dimension", gen_06_tbl_planet_dimension),
    ("07_tbl_profit_dimension", gen_07_tbl_profit_dimension),
    ("08_tbl_intersecting_zones_sustainability", gen_08_tbl_intersecting_zones_sustainability),
    ("09_distinguishing_csr_and_csi", gen_09_distinguishing_csr_and_csi),
    ("10_csr_internal_business_focus", gen_10_csr_internal_business_focus),
    ("11_csi_external_community_focus", gen_11_csi_external_community_focus),
    ("12_csi_focus_area_education_training", gen_12_csi_focus_area_education_training),
    ("13_csi_focus_area_healthcare_wellness", gen_13_csi_focus_area_healthcare_wellness),
    ("14_csi_focus_area_community_infrastructure", gen_14_csi_focus_area_community_infrastructure),
    ("15_csi_focus_area_environmental_conservation", gen_15_csi_focus_area_environmental_conservation),
    ("16_csi_focus_area_smme_development", gen_16_csi_focus_area_smme_development),
    ("17_socio_economic_issue_hiv_aids_tb", gen_17_socio_economic_issue_hiv_aids_tb),
    ("18_socio_economic_issue_unemployment", gen_18_socio_economic_issue_unemployment),
    ("19_socio_economic_issue_poverty", gen_19_socio_economic_issue_poverty),
    ("20_socio_economic_issue_crime_violence", gen_20_socio_economic_issue_crime_violence),
    ("21_socio_economic_issue_illiteracy", gen_21_socio_economic_issue_illiteracy),
    ("22_csi_advantages_business_reputation", gen_22_csi_advantages_business_reputation),
    ("23_csi_advantages_tax_and_bbbee", gen_23_csi_advantages_tax_and_bbbee),
    ("24_csi_advantages_staff_morale", gen_24_csi_advantages_staff_morale),
    ("25_csi_disadvantages_financial_distraction", gen_25_csi_disadvantages_financial_distraction),
]

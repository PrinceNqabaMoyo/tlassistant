"""Grade 12 Business Studies Term 3 Topic 2: Social responsibility & corporate citizenship CSR & CSI.
Archetypes 26–50: CSI Project Management Lifecycle, King IV Governance, Ethical Supply Chains, and Master CSR/CSI Synthesis.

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
    build_csi_project_lifecycle_funnel_svg,
    build_csr_vs_csi_comparison_matrix_svg,
    build_triple_bottom_line_venn_svg,
    make_6pillar_question,
)


def gen_26_csi_disadvantages_measuring_roi(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"The financial audit committee at {ent['company']} evaluates the effectiveness of their annual {ent['annual_csi_budget']} CSI budget.\n\n"
        f"Why is measuring the exact financial return on investment (ROI) of CSI programs notoriously challenging for corporate managers?"
    )

    correct = (
        "Social benefits (e.g. improved community literacy, goodwill, health resilience) are qualitative and long-term in nature, "
        "making it difficult to isolate and quantify direct causal increases in company net revenue."
    )
    distractors = [
        "South African accounting standards strictly prohibit recording any community donations in annual financial statements.",
        "The South African Revenue Service automatically reclassifies all CSI expenditures as criminal corporate tax evasion.",
        "The National Credit Regulator bans commercial enterprises from tracking social upliftment indicators.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Unlike commercial capital investments, CSI projects generate non-financial, intangible benefits (improved brand trust, community health, social cohesion) "
        "that take years to materialize, complicating direct financial return calculations."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=5, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Disadvantages: Quantifying Social ROI",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="26_csi_disadvantages_measuring_roi",
        misconception_tag="assuming_social_impact_is_directly_convertible_to_quarterly_profit",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_27_csi_disadvantages_community_dependency(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"After five consecutive years of funding local municipal services, {ent['company']} notes that local community structures "
        f"refuse to maintain public infrastructure without corporate donations.\n\n"
        f"Which major disadvantage or unintended consequence of poorly designed CSI does this scenario illustrate?"
    )

    correct = (
        "Creating a culture of community dependency and welfare reliance, disempowering local initiative and leaving the community vulnerable "
        "if the corporate donor ever downsizes or withdraws funding."
    )
    distractors = [
        "Violating the South African Basic Conditions of Employment Act regarding overtime limitations.",
        "Triggering mandatory disciplinary inquests by the CCMA against corporate executive directors.",
        "Automatically dissolving the company's private shareholder equity agreements.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A critical pitfall of philanthropic hand-outs is community dependency. Sustainable CSI avoids hand-outs by partnering with communities, "
        "transferring skills, building local ownership, and planning an eventual self-sustaining exit strategy."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=6, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Disadvantages: Risk of Community Dependency",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="27_csi_disadvantages_community_dependency",
        misconception_tag="confusing_charitable_handouts_with_sustainable_empowerment",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_28_csi_disadvantages_negative_publicity(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} announced a high-profile borehole water project, but poor contractor oversight left boreholes dry "
        f"within three months, leading to hostile community protests and viral social media criticism.\n\n"
        f"What risk does this scenario demonstrate regarding Corporate Social Investment?"
    )

    correct = (
        "The risk of severe reputational damage, public cynicism, and accusations of superficial PR or greenwashing "
        "when CSI initiatives are poorly planned, culturally insensitive, or inadequately executed."
    )
    distractors = [
        "The legal requirement to surrender 100% of corporate shares to the Department of Water and Sanitation.",
        "An immediate revocation of the company's patent and intellectual property portfolio by the High Court.",
        "The automatic classification of the business as a non-compliant credit provider under the NCA.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Incompetent or insincere CSI projects can backfire catastrophically, eroding stakeholder trust, drawing media scrutiny, "
        "and triggering community anger if promises are broken or delivery fails."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=4, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Disadvantages: Reputational Backlash & Incompetent Execution",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="28_csi_disadvantages_negative_publicity",
        misconception_tag="believing_any_charitable_gesture_automatically_yields_positive_pr",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_29_csi_project_stage_needs_audit(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} is initiating a new CSI program in an underdeveloped rural district.\n\n"
        f"What is the critical first stage of the CSI project management lifecycle, and why is it essential?"
    )

    correct = (
        "Stage 1: Community Needs Audit; conducting participatory research and consultative forums with local community members "
        "to identify their authentic, self-expressed priorities rather than imposing external assumptions."
    )
    distractors = [
        "Stage 1: Issuing television advertising campaigns announcing corporate generosity to national consumers.",
        "Stage 1: Registering commercial trade trademarks at the Companies and Intellectual Property Commission (CIPC).",
        "Stage 1: Dismissing internal company employees who do not belong to local community tribes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The first step of effective CSI is a thorough community needs assessment. Engaging local leaders and beneficiaries ensures "
        "that the project addresses genuine priorities, avoids duplication, and gains community buy-in from the outset."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=1, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Lifecycle: Community Needs Audit",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="29_csi_project_stage_needs_audit",
        misconception_tag="assuming_companies_should_impose_solutions_without_consultation",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_30_csi_project_stage_planning_design(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"Following consultation, {ent['company']} enters the planning and design phase of its CSI project.\n\n"
        f"What key management activities must be finalized during this project design stage?"
    )

    correct = (
        "Formulating SMART objectives, establishing measurable Key Performance Indicators (KPIs), structuring an itemized budget, "
        "and selecting credible non-profit (NGO) delivery partners."
    )
    distractors = [
        "Negotiating exclusive price-fixing cartels with competitor firms in the commercial retail sector.",
        "Purchasing commercial real estate in offshore European banking jurisdictions.",
        "Filing for liquidation protection under the Companies Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Stage 2 entails detailed project design: establishing specific objectives, timelines, milestone deliverables, budgets, risk management plans, "
        "and formal Memorandums of Understanding (MOUs) with implementation partners."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=2, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Lifecycle: Planning & Design",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="30_csi_project_stage_planning_design",
        misconception_tag="omitting_measurable_kpis_in_csi_project_planning",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_31_csi_project_stage_resource_allocation(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"During project budgeting, the board of {ent['company']} authorizes resource mobilization for their CSI initiative.\n\n"
        f"Which combination of resources should a well-structured CSI program allocate?"
    )

    correct = (
        "Financial capital (dedicated grant funds), physical assets (materials, computers, tools), human expertise (staff volunteer hours), "
        "and corporate managerial oversight."
    )
    distractors = [
        "Only discarded scrap inventory and obsolete, broken office equipment with zero financial backing.",
        "Unpaid overtime extracted forcibly from factory employees without union consent.",
        "State government treasury bonds diverted illegally from municipal welfare budgets.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Effective CSI harnesses diverse enterprise capabilities: direct funding, relevant products/equipment, employee skills through volunteering, "
        "and specialized professional management (legal, logistics, accounting) to ensure project success."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=3, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Lifecycle: Resource Allocation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="31_csi_project_stage_resource_allocation",
        misconception_tag="limiting_csi_resources_strictly_to_unwanted_surplus_scrap",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_32_csi_project_stage_execution(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} commences the on-the-ground implementation of its community skills center.\n\n"
        f"Which governance mechanism ensures transparent and effective project execution during this operational rollout phase?"
    )

    correct = (
        "Establishing a joint steering committee comprising company representatives, community leaders, and local authorities "
        "to manage transparent procurement, monitor contractor milestones, and resolve local disputes."
    )
    distractors = [
        "Deploying armed private military contractors to lock out local residents from the construction site.",
        "Handing over 100% of the project funds in untracked cash to individual political party operatives.",
        "Keeping all expenditure records completely secret from community beneficiaries and internal auditors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "During execution, transparent governance is vital: joint steering committees, local procurement of labor/materials, regular progress meetings, "
        "and open communication prevent corruption, project delays, and community discord."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=4, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Lifecycle: Project Execution & Governance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="32_csi_project_stage_execution",
        misconception_tag="neglecting_community_representation_during_execution",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_33_csi_project_stage_monitoring_evaluation(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"Six months post-launch, {ent['company']} conducts a formal Monitoring and Evaluation (M&E) audit of its CSI project.\n\n"
        f"What is the primary purpose of Monitoring and Evaluation in the CSI project lifecycle?"
    )

    correct = (
        "To measure actual outcomes against initial baseline targets, assess social impact on beneficiaries, verify financial integrity, "
        "and extract lessons to improve future project phases."
    )
    distractors = [
        "To find grounds to sue beneficiary community members for breach of commercial contract.",
        "To inflate corporate financial assets artificially before approaching commercial banks for loans.",
        "To verify that all community members purchase products exclusively from the donor company.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Monitoring tracks ongoing activities and expenditure, while evaluation determines whether the intervention achieved its intended social impact "
        "(e.g. improved pass rates, reduced clinic waiting times). M&E ensures accountability and continuous strategic refinement."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=5, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Lifecycle: Monitoring & Evaluation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="33_csi_project_stage_monitoring_evaluation",
        misconception_tag="treating_monitoring_as_punitive_rather_than_impact_verification",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_34_csi_project_stage_sustainability_handover(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"After three years of mentoring a community agricultural cooperative, {ent['company']} plans its project handover.\n\n"
        f"What strategy ensures the sustainable exit and long-term autonomy of the project after corporate funding ends?"
    )

    correct = (
        "Empowering local community leaders through financial and operational training, establishing a legal community trust, "
        "and connecting the cooperative to commercial buyers to ensure ongoing self-reliance."
    )
    distractors = [
        "Abruptly halting all communication overnight and repossessing all donated tools and water tanks.",
        "Converting the community cooperative into a wholly owned private subsidiary of the corporation.",
        "Forbidding the community from ever earning revenue from the agricultural produce.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The ultimate goal of sustainable CSI is self-sufficiency. A responsible handover equips local stakeholders with skills, legal structures, "
        "and market connections so the initiative flourishes independently of ongoing donor subsidies."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=6, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="CSI Lifecycle: Sustainable Community Handover",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="34_csi_project_stage_sustainability_handover",
        misconception_tag="overlooking_exit_strategy_and_community_capacity_building",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_35_king_iv_ethical_leadership(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']}'s board of directors is aligning corporate social practices with the King IV Code on Corporate Governance.\n\n"
        f"Under Principle 1 of King IV, what defines 'ethical and effective leadership' regarding corporate social responsibility?"
    )

    correct = (
        "Directors must lead with integrity, competence, responsibility, accountability, fairness, and transparency, ensuring that "
        "the company's social impact aligns with the values of the South African Constitution."
    )
    distractors = [
        "Directors must prioritize personal shareholder dividend bonuses ahead of statutory tax payments.",
        "Directors must operate corporate transactions in absolute secrecy to avoid scrutiny from labour unions.",
        "Directors are legally prohibited from communicating with any community stakeholders or civil organizations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "King IV Principle 1 requires the governing body to lead ethically and effectively. Ethical leadership is defined by the ICRAFT principles: "
        "Integrity, Competence, Responsibility, Accountability, Fairness, and Transparency."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csr", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="King IV: Ethical & Effective Leadership",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="35_king_iv_ethical_leadership",
        misconception_tag="treating_king_iv_ethics_as_optional_window_dressing",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_36_king_iv_responsible_corporate_citizen(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"Under Principle 3 of the King IV Code, the governing body is mandated to govern the enterprise in a way that "
        f"supports its status as a responsible corporate citizen.\n\n"
        f"What core oversight responsibilities does King IV assign to the board in fulfilling this duty?"
    )

    correct = (
        "Overseeing the company's core values, approving social and environmental policies, monitoring compliance with human rights and the Constitution, "
        "and evaluating the company's impacts on the workplace, economy, society, and the environment."
    )
    distractors = [
        "Conducting personal surveillance on employee political affiliations outside working hours.",
        "Ensuring the business maintains 100% price monopolies across all Southern African retail sectors.",
        "Instructing company accountants to conceal hazardous industrial emissions data from public regulators.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "King IV Principle 3 requires the board to ensure the organization is a responsible corporate citizen by monitoring the consequences "
        "of its outputs across employment equity, fair remuneration, workplace safety, community upliftment, and environmental conservation."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csr", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="King IV: Governing as a Responsible Corporate Citizen",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="36_king_iv_responsible_corporate_citizen",
        misconception_tag="limiting_board_oversight_strictly_to_financial_auditing",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_37_king_iv_stakeholder_inclusivity(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} is revising its stakeholder engagement strategy in line with King IV Principle 16.\n\n"
        f"What is the 'stakeholder-inclusive approach' advocated by King IV, and how does it contrast with pure shareholder primacy?"
    )

    correct = (
        "The board balances the legitimate needs, interests, and expectations of all material stakeholders (shareholders, employees, "
        "customers, suppliers, regulators, and communities) in the best long-term interests of the company, rather than prioritizing shareholders alone."
    )
    distractors = [
        "The board gives absolute veto power to foreign hedge funds on all company community decisions.",
        "The board eliminates shareholder voting rights completely and transfers all governance authority to municipal mayors.",
        "The board ignores all external community feedback and acts exclusively on the instructions of trade union officials.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "King IV adopts a stakeholder-inclusive model: it recognizes that shareholder value depends on healthy relationships with employees, "
        "customers, suppliers, and the society in which the enterprise operates, rejecting narrow short-term shareholder primacy."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csr", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="King IV: Stakeholder-Inclusive Approach",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="37_king_iv_stakeholder_inclusivity",
        misconception_tag="confusing_stakeholder_inclusivity_with_shareholder_primacy",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_38_king_iv_integrated_reporting(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} publishes its annual Integrated Report in accordance with King IV governance standards.\n\n"
        f"What is the core function of integrated reporting, and what multiple capitals does it interconnect?"
    )

    correct = (
        "To provide a holistic view of how the organization creates sustainable value over time by showing the interconnectedness "
        "between financial, manufactured, intellectual, human, social and relationship, and natural capitals."
    )
    distractors = [
        "To hide company operating losses by combining them into one single confidential figure.",
        "To list every physical item of stationery purchased by the enterprise during the previous five years.",
        "To file a legal claim for emergency state bailouts with the National Treasury.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Integrated Reporting (championed by King IV and the IIRC) communicates value creation across the 'Six Capitals': Financial, "
        "Manufactured, Intellectual, Human, Social & Relationship, and Natural, demonstrating that financial health is inseparable from social and environmental stewardship."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="King IV: Integrated Reporting & the Six Capitals",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="38_king_iv_integrated_reporting",
        misconception_tag="confusing_integrated_reports_with_simple_financial_statements",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_39_sdgs_business_alignment(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)
    sdg_data = [
        ("SDG 3: Good Health and Well-being", "funding mobile primary clinics, HIV/TB testing, and maternal health programs in host settlements."),
        ("SDG 4: Quality Education", "sponsoring bursaries, STEM coding academies, and upgrading rural public school infrastructure."),
        ("SDG 6: Clean Water and Sanitation", "drilling solar-powered boreholes and installing community water purification systems."),
        ("SDG 8: Decent Work and Economic Growth", "mentoring emerging township SMMEs and funding accredited youth technical apprenticeships."),
    ]
    sdg_title, sdg_desc = rng.choice(sdg_data)

    prompt = (
        f"{ent['company']} is mapping its Corporate Social Investment initiatives to the United Nations Sustainable Development Goals (SDGs).\n\n"
        f"Which corporate initiative directly supports {sdg_title}?"
    )

    correct = f"Directly supports this goal by {sdg_desc}"
    distractors = [
        "Purchasing luxury executive corporate jets for international managerial travel.",
        "Increasing retail prices by 30% during local economic recessions.",
        "Withholding annual bonus payments from non-managerial operational workers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Aligning corporate CSI with the UN Sustainable Development Goals (SDGs) ensures local initiatives contribute to recognized global "
        "priorities such as ending poverty (SDG 1), quality education (SDG 4), decent work (SDG 8), and climate action (SDG 13)."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="SDGs & Enterprise CSI Alignment",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="39_sdgs_business_alignment",
        misconception_tag="misattributing_sdg_targets_to_unrelated_commercial_actions",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_40_environmental_sustainability_greenwashing(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"A commercial competitor of {ent['company']} spends R10 million on glossy environmental advertising campaigns "
        f"highlighting a minor tree-planting drive, while continuing to dump untreated chemical waste into local municipal dams.\n\n"
        f"What unethical corporate practice does this scenario illustrate, and what is its danger?"
    )

    correct = (
        "Greenwashing; misleading stakeholders regarding environmental practices to create a false impression of ecological responsibility, "
        "which risks severe consumer backlash, legal sanctions, and total loss of corporate credibility."
    )
    distractors = [
        "Lawful affirmative action under the Employment Equity Act; fully permitted under South African law.",
        "Statutory compliance under the National Credit Act; completely protected by NCR tribunal regulations.",
        "Collective bargaining under the Labour Relations Act; requiring mandatory CCMA mediation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Greenwashing is the deceptive practice of presenting an environmentally responsible public image while hiding destructive ecological practices. "
        "Genuine environmental sustainability requires authentic, verifiable reductions in emissions, effluents, and resource waste."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment="planet", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Environmental Sustainability vs Greenwashing",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="40_environmental_sustainability_greenwashing",
        misconception_tag="confusing_greenwashing_with_substantive_ecological_stewardship",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_41_sustainable_business_supply_chain_ethics(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} discovers that one of its primary overseas textile suppliers uses underage child labour and pays below living wages.\n\n"
        f"Under sustainable corporate social responsibility (CSR), what action should {ent['company']} take regarding supply chain ethics?"
    )

    correct = (
        "Enforce a mandatory Supplier Code of Conduct, conduct independent ethical audits, demand immediate remediation of labor violations, "
        "and terminate contracts if the supplier refuses to comply with international human rights standards."
    )
    distractors = [
        "Ignore the foreign labor abuses completely because the supplier operates outside South African territorial borders.",
        "Demand a 20% price discount from the supplier to compensate for the bad publicity.",
        "Conceal all supplier audit reports from South African consumers and regulatory bodies.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Modern CSR extends beyond company walls to encompass the entire supply chain. Ethical businesses enforce supplier codes of conduct, "
        "vet vendor labor practices, and avoid complicity in human rights violations regardless of geographical location."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csr", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Supply Chain Ethics & Vendor Auditing",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="41_sustainable_business_supply_chain_ethics",
        misconception_tag="assuming_supply_chain_abuses_abroad_carry_zero_domestic_csr_liability",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_42_employee_volunteerism_programs(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} implements an Employee Volunteerism Programme (EVP) granting staff two paid working days annually for community service.\n\n"
        f"What is the operational benefit of an EVP, and how does it enhance corporate social investment?"
    )

    correct = (
        "Mobilizes valuable professional employee skills (accounting, engineering, legal) for community benefit at minimal cash cost, "
        "while simultaneously enriching staff morale, empathy, and organizational cohesion."
    )
    distractors = [
        "Allows the company to deduct 100% of employee annual salaries from corporate income tax liabilities.",
        "Replaces the need for paying skills development levies to SETAs under the Skills Development Act.",
        "Eliminates the company's obligation to maintain occupational safety equipment in factory operations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Employee Volunteerism Programmes (EVPs) connect corporate human talent with community needs. Skills-based volunteering provides high-value "
        "technical support to non-profits, fosters employee fulfillment, and grounds corporate culture in active social empathy."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Employee Volunteerism Programmes (EVPs)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="42_employee_volunteerism_programs",
        misconception_tag="misinterpreting_volunteer_leave_as_mere_unproductive_absenteeism",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_43_cause_related_marketing_ethics(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} advertises that 'R1 from every product sold during October will be donated to breast cancer health clinics'.\n\n"
        f"What marketing strategy does this campaign represent, and what ethical principle must the enterprise uphold?"
    )

    correct = (
        "Cause-Related Marketing (CRM); the company must maintain absolute financial transparency by disclosing donation caps, "
        "auditing sales volumes, and ensuring funds are fully transferred to the designated charitable cause."
    )
    distractors = [
        "Bait marketing; completely outlawed under all circumstances by the Consumer Protection Act.",
        "Reckless credit granting; subject to automatic debt cancellation by the National Credit Regulator.",
        "Unfair labor practice; subject to statutory conciliation at the CCMA.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Cause-Related Marketing (CRM) links product sales directly to social donations, creating shared value. "
        "Ethical CRM demands transparent accounting, clear disclosure of terms/caps, and legitimate transfer of funds to avoid misleading consumers."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Cause-Related Marketing & Ethical Transparency",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="43_cause_related_marketing_ethics",
        misconception_tag="confusing_cause_related_marketing_with_pure_unconditional_philanthropy",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_44_disaster_relief_and_humanitarian_aid(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"Following severe flash floods in KwaZulu-Natal, {ent['company']} dispatches emergency food parcels and temporary shelters.\n\n"
        f"How does emergency disaster relief differ from strategic, sustainable Corporate Social Investment (CSI)?"
    )

    correct = (
        "Disaster relief provides immediate, short-term humanitarian stabilization to save lives during sudden crises, "
        "whereas strategic CSI focuses on long-term developmental empowerment, sustainable infrastructure, and self-reliance."
    )
    distractors = [
        "Disaster relief is prohibited by South African tax law, whereas strategic CSI is compulsory for all small businesses.",
        "Disaster relief applies only to foreign nations, whereas strategic CSI applies only to corporate shareholders.",
        "There is no difference; all corporate philanthropy consists entirely of emergency food parcels.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Emergency relief is essential during unforeseen crises (floods, pandemics, civil unrest) to provide rapid humanitarian aid. "
        "However, strategic CSI goes beyond crisis response to build lasting resilience, human capital, and sustainable local capacity."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=1, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Emergency Disaster Relief vs Strategic CSI",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="44_disaster_relief_and_humanitarian_aid",
        misconception_tag="conflating_short_term_crisis_aid_with_long_term_developmental_csi",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_45_rural_and_township_economic_revitalization(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} is directing a significant portion of its CSI portfolio toward township and rural economic revitalization.\n\n"
        f"Which project design best exemplifies sustainable economic revitalization in an under-resourced township economy?"
    )

    correct = (
        "Establishing a community business hub offering shared solar power, secure commercial storage, digital point-of-sale terminals, "
        "and bookkeeping training for local informal spaza shop owners."
    )
    distractors = [
        "Demolishing local informal businesses to build an executive golf driving range for corporate directors.",
        "Banning township residents from selling competing grocery items within a 20-kilometer radius.",
        "Paying cash incentives to local youth to boycott public municipal schools.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Township revitalization CSI targets the informal and micro-business economy: shared infrastructure, cold storage, digital payment tools, "
        "and business skills training that empower local traders to scale, formalize, and circulate capital within their communities."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Township & Rural Economic Revitalization",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="45_rural_and_township_economic_revitalization",
        misconception_tag="treating_township_economies_as_passive_recipients_rather_than_viable_markets",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_46_public_private_partnerships_in_csi(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} partners with the provincial Department of Education to roll out science laboratories in 25 rural schools.\n\n"
        f"What is the strategic value of entering into a Public-Private Partnership (PPP) for corporate social investments?"
    )

    correct = (
        "Combines corporate financial capital and operational agility with government reach, regulatory authority, and public infrastructure, "
        "achieving greater scale, eliminating duplication, and ensuring long-term institutional sustainability."
    )
    distractors = [
        "Enables the corporation to bypass all South African labour laws and fire employees without procedural hearings.",
        "Allows the private company to seize complete ownership of all provincial public hospitals and schools.",
        "Exempts company shareholders from paying personal income taxes in perpetuity.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Public-Private Partnerships (PPPs) in CSI pool public and private resources. The state provides policy alignment and public facilities, "
        "while private partners contribute innovation, efficiency, and funding, delivering far greater developmental impact than isolated efforts."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=2, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Public-Private Partnerships (PPPs) in CSI",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="46_public_private_partnerships_in_csi",
        misconception_tag="underestimating_collaborative_synergy_between_state_and_private_csi",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_47_evaluating_enterprise_csi_case_studies(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"Case Study: {ent['company']} invested R5 million in a state-of-the-art computer lab for a rural secondary school. "
        f"A year later, an audit revealed the lab was locked and unused because the school had no electricity connection and no trained computer teacher.\n\n"
        f"What critical planning failure does this case study illustrate regarding CSI project evaluation?"
    )

    correct = (
        "Failing to conduct a comprehensive baseline infrastructure and human resource audit, resulting in a 'white elephant' project "
        "where hardware was delivered without the necessary operating ecosystem or skills to support it."
    )
    distractors = [
        "Violating the South African Consumer Protection Act's 5-day direct marketing cooling-off period.",
        "Exceeding statutory weekly overtime limitations under the Basic Conditions of Employment Act.",
        "Failing to register the secondary school as a public listed corporation on the JSE.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Donating sophisticated equipment without verifying basic infrastructure (electricity, connectivity, security) and operational capacity "
        "(teacher training) creates useless 'white elephants'. Effective CSI evaluates the complete operational ecosystem."
    )

    svg = build_csi_project_lifecycle_funnel_svg(active_stage=1, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Evaluating CSI Failures & 'White Elephant' Projects",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="47_evaluating_enterprise_csi_case_studies",
        misconception_tag="assuming_equipment_donations_succeed_without_operational_support",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_48_social_auditing_and_reporting_standards(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} is preparing its sustainability disclosure for international institutional investors.\n\n"
        f"Which global framework provides recognized standardized metrics and guidelines for social and environmental reporting?"
    )

    correct = (
        "The Global Reporting Initiative (GRI) Standards; providing universal guidelines for measuring and disclosing social impact, "
        "human rights, community relations, and ecological footprint."
    )
    distractors = [
        "The South African Police Service criminal record database used exclusively for verifying employee background clearances during annual recruitment.",
        "The National Consumer Tribunal retail debt repayment register used to monitor household credit defaults and micro-lending interest caps.",
        "The CCMA trade union membership verification roll submitted quarterly by workplace forums to resolve collective bargaining wage disputes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The Global Reporting Initiative (GRI) is the world's most widely adopted framework for sustainability reporting. "
        "It provides rigorous, comparable benchmarks for corporate transparency across social, economic, and environmental impacts."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Social Auditing & GRI Reporting Standards",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="48_social_auditing_and_reporting_standards",
        misconception_tag="confusing_sustainability_reporting_frameworks_with_labor_court_filings",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_49_strategic_integration_csi_with_core_business(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} seeks to transition from ad-hoc charity to 'Strategic CSI' (creating Shared Value).\n\n"
        f"Which approach best illustrates strategic integration of CSI with the company's core commercial business model?"
    )

    correct = (
        f"Aligning community projects directly with {ent['company']}'s industry expertise in the {ent['sector']} sector "
        f"(e.g. leveraging core logistics/engineering capabilities to solve community bottlenecks while opening future commercial opportunities)."
    )
    distractors = [
        "Donating random cash gifts to unrelated international celebrities for promotional social media endorsements without measurable local community upliftment.",
        "Eliminating all internal research and development budgets to fund non-functional community monuments that have zero link to core operations.",
        "Operating retail business outlets without issuing itemized receipts or paying value-added tax while claiming informal community charity status.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Strategic CSI (creating shared value) connects community development directly with the firm's core competencies and industry context. "
        "By applying specialized corporate knowledge, the company achieves higher social impact while building long-term commercial competitiveness."
    )

    svg = build_csr_vs_csi_comparison_matrix_svg(active_column="csi", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Strategic CSI & Shared Value Creation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="49_strategic_integration_csi_with_core_business",
        misconception_tag="treating_csi_as_necessarily_disconnected_from_core_competencies",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_50_master_csr_csi_corporate_citizenship_synthesis(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_CSR_BANK)

    prompt = (
        f"{ent['company']} ({ent['sector']}, {ent['employees']} staff) is drafting its comprehensive 5-year corporate citizenship master plan.\n\n"
        f"Which strategic blueprint successfully synthesizes CSR, CSI, Triple Bottom Line accounting, and King IV governance?"
    )

    correct = (
        "Embed ethical labor practices and decarbonization into daily operations (CSR/Planet), balance People/Planet/Profit (TBL), "
        "execute high-impact community education and health projects via participatory needs audits (CSI), and institutionalize board oversight "
        "with integrated stakeholder reporting (King IV)."
    )
    distractors = [
        "Focus exclusively on short-term quarterly cash dividends while deferring all occupational safety and environmental waste audits.",
        "Limit social initiatives to emergency flood food parcel distribution while ignoring workplace discrimination and labor standards.",
        "Transfer all corporate management authority to municipal councils in exchange for total exemption from South African company taxation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A master corporate citizenship strategy harmonizes all elements: internal operational ethics and employee welfare (CSR), "
        "balanced accountability across People, Planet, Profit (TBL), sustainable community investment based on local needs (CSI), "
        "and ethical board leadership with integrated stakeholder transparency (King IV)."
    )

    svg = build_triple_bottom_line_venn_svg(active_segment=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Master CSR, CSI & Corporate Citizenship Synthesis",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="50_master_csr_csi_corporate_citizenship_synthesis",
        misconception_tag="fragmented_or_siloed_approach_to_corporate_citizenship",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


SUBSKILLS_26_50 = [
    ("26_csi_disadvantages_measuring_roi", gen_26_csi_disadvantages_measuring_roi),
    ("27_csi_disadvantages_community_dependency", gen_27_csi_disadvantages_community_dependency),
    ("28_csi_disadvantages_negative_publicity", gen_28_csi_disadvantages_negative_publicity),
    ("29_csi_project_stage_needs_audit", gen_29_csi_project_stage_needs_audit),
    ("30_csi_project_stage_planning_design", gen_30_csi_project_stage_planning_design),
    ("31_csi_project_stage_resource_allocation", gen_31_csi_project_stage_resource_allocation),
    ("32_csi_project_stage_execution", gen_32_csi_project_stage_execution),
    ("33_csi_project_stage_monitoring_evaluation", gen_33_csi_project_stage_monitoring_evaluation),
    ("34_csi_project_stage_sustainability_handover", gen_34_csi_project_stage_sustainability_handover),
    ("35_king_iv_ethical_leadership", gen_35_king_iv_ethical_leadership),
    ("36_king_iv_responsible_corporate_citizen", gen_36_king_iv_responsible_corporate_citizen),
    ("37_king_iv_stakeholder_inclusivity", gen_37_king_iv_stakeholder_inclusivity),
    ("38_king_iv_integrated_reporting", gen_38_king_iv_integrated_reporting),
    ("39_sdgs_business_alignment", gen_39_sdgs_business_alignment),
    ("40_environmental_sustainability_greenwashing", gen_40_environmental_sustainability_greenwashing),
    ("41_sustainable_business_supply_chain_ethics", gen_41_sustainable_business_supply_chain_ethics),
    ("42_employee_volunteerism_programs", gen_42_employee_volunteerism_programs),
    ("43_cause_related_marketing_ethics", gen_43_cause_related_marketing_ethics),
    ("44_disaster_relief_and_humanitarian_aid", gen_44_disaster_relief_and_humanitarian_aid),
    ("45_rural_and_township_economic_revitalization", gen_45_rural_and_township_economic_revitalization),
    ("46_public_private_partnerships_in_csi", gen_46_public_private_partnerships_in_csi),
    ("47_evaluating_enterprise_csi_case_studies", gen_47_evaluating_enterprise_csi_case_studies),
    ("48_social_auditing_and_reporting_standards", gen_48_social_auditing_and_reporting_standards),
    ("49_strategic_integration_csi_with_core_business", gen_49_strategic_integration_csi_with_core_business),
    ("50_master_csr_csi_corporate_citizenship_synthesis", gen_50_master_csr_csi_corporate_citizenship_synthesis),
]

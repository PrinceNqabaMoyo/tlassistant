"""Grade 12 Business Studies Term 3 Topic 9: Forms of ownership Success & failure in business.
Archetypes 26 to 50: Specialized Entities (Inc, SOC Ltd, NPC, Cooperatives), Comparative Criteria,
Scenario Conversions, Risk Governance, and Master Synthesis.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict, List

from .forms_of_ownership_success_common import (
    ENTERPRISE_OWNERSHIP_BANK,
    build_company_conversion_pathway_svg,
    build_forms_of_ownership_spectrum_svg,
    build_success_vs_failure_criteria_radar_svg,
    make_6pillar_question,
)


def gen_26_personal_liability_company_inc_characteristics_for_professionals(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"A group of chartered accountants and attorneys in {ent['city']} incorporates as an 'Incorporated' / 'Inc.' company.\n\n"
        f"Under Section 19(3) of the Companies Act 71 of 2008, what distinctive liability rule governs a Personal Liability Company?"
    )

    correct = (
        "The company has a separate legal personality, but current and past directors are jointly and severally liable together with the company "
        "for contractual debts and professional liabilities incurred during their term of office."
    )
    distractors = [
        "Directors have zero personal liability under all circumstances, even in cases of gross negligence or commercial fraud.",
        "The company is owned exclusively by the national Ministry of Public Enterprises.",
        "The company is prohibited from charging clients professional consultation fees.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Personal Liability Companies (suffix 'Inc.') are tailored for regulated professions (attorneys, doctors, auditors). "
        "While the company is an independent legal entity, directors surrender limited liability for corporate debts, assuring clients of professional accountability."
    )

    svg = build_forms_of_ownership_spectrum_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Personal Liability Company (Inc.) Governance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="26_personal_liability_company_inc_characteristics_for_professionals",
        misconception_tag="assuming_an_inc_provides_complete_limited_liability_like_a_pty_ltd",
        blooms_level="Remembering",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_27_state_owned_company_soc_ltd_mandate_and_governance(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Trans-Kalahari Logistics SOC Ltd operates national railway corridors across South Africa.\n\n"
        f"What dual mandate and governance tension characterizes a State-Owned Company (SOC Ltd)?"
    )

    correct = (
        "Balancing socio-economic developmental mandates (providing subsidized essential public infrastructure and employment) with financial "
        "solvency and strict compliance under both the Companies Act and the Public Finance Management Act (PFMA)."
    )
    distractors = [
        "Operating as a private secret family syndicate that pays zero salaries to operational rail workers.",
        "Distributing 100% of its daily fare receipts directly to private offshore hedge fund managers.",
        "Operating without any oversight from Parliament, the Auditor-General, or the Department of Public Enterprises.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "State-Owned Companies (suffix 'SOC Ltd') are owned by the state (e.g., Eskom, Transnet). They face the dual challenge of fulfilling public service "
        "mandates while maintaining commercial viability under rigorous PFMA procurement and Treasury oversight."
    )

    svg = build_forms_of_ownership_spectrum_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="State-Owned Company (SOC Ltd) Dual Mandate",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="27_state_owned_company_soc_ltd_mandate_and_governance",
        misconception_tag="treating_soc_ltd_enterprises_as_purely_private_profit_maximizing_firms",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_28_non_profit_company_npc_mandate_and_tax_exemptions(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Cape Hope Youth Education Foundation NPC registers with CIPC as a Non-Profit Company.\n\n"
        f"What core legal restriction and financial benefit governs an NPC under Schedule 1 of the Companies Act?"
    )

    correct = (
        "It must apply all assets and income solely to promote its public-benefit cultural or social objectives, is prohibited from distributing "
        "dividends to members or directors, and may qualify for Section 18A tax-deductible donor status under SARS."
    )
    distractors = [
        "It must distribute 80% of all public donations to its directors as personal year-end performance bonuses.",
        "It cannot employ full-time staff, enter contracts, or maintain a corporate bank account in South Africa.",
        "It is legally compelled to list its member units on the JSE within twelve months of founding.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A Non-Profit Company (suffix 'NPC') is formed for public benefit, cultural, or educational purposes. Income cannot be distributed as profits to incorporators; "
        "all surpluses must be reinvested into its social mission, unlocking valuable SARS PBO (Public Benefit Organisation) tax exemptions."
    )

    svg = build_forms_of_ownership_spectrum_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Non-Profit Company (NPC) Governance and Assets",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="28_non_profit_company_npc_mandate_and_tax_exemptions",
        misconception_tag="assuming_npc_directors_can_distribute_charitable_donations_as_private_dividends",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_29_cooperatives_characteristics_and_one_member_one_vote(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"One hundred and twenty smallholder wool farmers in the Karoo unite to form an agricultural cooperative.\n\n"
        f"Under the Co-operatives Act 14 of 2005, which democratic governance principle defines voting power in a cooperative?"
    )

    correct = (
        "Each member has exactly one vote regardless of the volume of produce delivered or capital invested ('one member, one vote'), "
        "ensuring democratic control and collective bargaining power for all participating producers."
    )
    distractors = [
        "Voting power is dictated strictly by the number of sheep owned, with the wealthiest farmer holding 99% of all votes.",
        "Only non-farmers and urban bank executives are permitted to vote on cooperative agricultural policies.",
        "Voting is prohibited; all pricing decisions must be decreed by the Minister of Agriculture without consultation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Cooperatives embody the universal cooperative principle of democratic member control: one member, one vote. "
        "Profits (patronage dividends) are shared proportionally based on business conducted with the cooperative rather than capital invested."
    )

    svg = build_forms_of_ownership_spectrum_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Cooperative Democratic Governance Principle",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="29_cooperatives_characteristics_and_one_member_one_vote",
        misconception_tag="confusing_cooperative_one_member_one_vote_with_corporate_share_weighted_voting",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_30_comparative_criteria_capital_across_all_forms(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Comparing the criterion of 'Capital' across all South African forms of ownership:\n\n"
        f"Which ranking correctly arranges forms of ownership from the lowest capital raising capacity to the highest?"
    )

    correct = (
        "Sole Trader (limited to personal savings/overdrafts) -> Partnership (pooled partner assets) -> "
        "Private Company (private equity & venture capital) -> Public Company (unlimited public shares on the JSE)."
    )
    distractors = [
        "Public Company (unlimited JSE shares) -> Private Company (private equity) -> Partnership (pooled partner assets) -> Sole Trader (personal savings).",
        "Sole Trader (personal savings) -> Public Company (JSE public shares) -> Partnership (pooled partner assets) -> Private Company (private equity).",
        "Partnership (pooled partner assets) -> Sole Trader (personal savings) -> Public Company (JSE public shares) -> Private Company (private equity).",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Capital capacity expands systematically along the corporate continuum: from individual personal savings (Sole Trader), "
        "to pooled partner resources (Partnership), to institutional private equity (Pty Ltd), culminating in massive public stock markets (Ltd)."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="capital", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Comparative Capital Raising Capacity",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="30_comparative_criteria_capital_across_all_forms",
        misconception_tag="misranking_capital_capacity_along_the_forms_of_ownership_spectrum",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_31_comparative_criteria_management_across_all_forms(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"In contrasting the criterion of 'Management' across business structures:\n\n"
        f"Which comparison accurately highlights how decision-making speed and specialized expertise vary between a Sole Trader and a Public Company?"
    )

    correct = (
        "A Sole Trader enjoys immediate decision-making speed but suffers from limited personal expertise, whereas a Public Company "
        "employs specialized executive directors and professional managers but experiences slower, formal bureaucratic governance."
    )
    distractors = [
        "A Sole Trader must consult a 20-member board before buying inventory, while a Public Company allows any shareholder to order equipment alone.",
        "Both Sole Traders and Public Companies are governed by identical statutory AGM procedures under the JSE rules.",
        "A Public Company makes decisions instantly within seconds, while a Sole Trader requires six months of parliamentary debate.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Management involves a trade-off between speed and depth: single owners act instantly without bureaucracy but risk blind spots; "
        "public corporations deploy deep specialized executive teams governed by board oversight, trading speed for thorough strategic scrutiny."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="management", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Comparative Management: Autonomy vs. Specialization",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="31_comparative_criteria_management_across_all_forms",
        misconception_tag="overlooking_the_governance_trade_off_between_decision_speed_and_expert_scrutiny",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_32_comparative_criteria_taxation_progressive_vs_flat_corporate(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Evaluating the criterion of 'Taxation' in South Africa:\n\n"
        f"When does it become financially advantageous for a high-earning partnership or sole trader to convert into a Private Company ((Pty) Ltd)?"
    )

    correct = (
        "When business net profits push the owners into the highest personal income tax brackets (up to 45%), making the company's flat "
        "corporate tax rate of 27% significantly more efficient for retaining earnings and funding internal capital reinvestment."
    )
    distractors = [
        "When the business incurs net losses and wants the government to repay 100% of all lost capital automatically.",
        "When the owners want to stop keeping accounting records and eliminate value-added tax payments entirely.",
        "When the owners decide to evade SARS inspections by transferring all profits into personal gambling chips.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Sole traders and partners pay individual tax according to progressive tax tables topping out at 45%. Companies pay a flat 27% on net taxable profits. "
        "Retaining earnings within a company structure allows growing firms to reinvest at a much lower effective tax rate."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="tax", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Comparative Taxation: Personal Progressive vs. Flat Corporate",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="32_comparative_criteria_taxation_progressive_vs_flat_corporate",
        misconception_tag="failing_to_recognize_the_tax_sheltering_efficiency_of_flat_corporate_rates",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_33_comparative_criteria_division_of_profits_across_all_forms(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"In assessing how the criterion of 'Division of Profits' affects founder motivation and enterprise stability:\n\n"
        f"How does the division of profits differ between a Sole Trader and a Public Company ((Ltd))?"
    )

    correct = (
        "A Sole Trader retains 100% of all net profits directly, providing powerful personal work motivation; a Public Company divides profits "
        "amongst thousands of shareholders as dividends per share, after executive directors decide how much to retain in reserves."
    )
    distractors = [
        "A Sole Trader must divide all profits equally among municipal residents, while a Public Company CEO takes 100% of total revenue.",
        "A Public Company is forbidden by law from ever distributing profits to ordinary shareholders.",
        "Both entities are legally required to burn 50% of annual net profits in public ceremonies.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Profit division directly drives motivation. In sole proprietorships, 100% profit retention incentivizes relentless entrepreneurial effort. "
        "In public companies, profits are distributed as dividends across vast shareholder bases, balancing dividend yields with retained capital growth."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="profits", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Comparative Division of Profits",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="33_comparative_criteria_division_of_profits_across_all_forms",
        misconception_tag="confusing_direct_proprietor_drawings_with_corporate_dividend_declarations",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_34_comparative_criteria_legislation_and_compliance_burden(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Contrasting the criterion of 'Legislation / Legal Requirements' across enterprise structures:\n\n"
        f"Why does a Sole Trader face minimal legal formation hurdles, while a Public Company faces rigorous statutory compliance?"
    )

    correct = (
        "A Sole Trader risks only personal wealth and requires no formal MOI or statutory filing, whereas a Public Company solicits capital "
        "from the general public, necessitating strict Companies Act, JSE Listings, and audited disclosure requirements to protect investors against fraud."
    )
    distractors = [
        "Sole Traders are governed by the International Maritime Court, while Public Companies have zero legal duties in South Africa.",
        "Public Companies are exempted from all laws, whereas Sole Traders must submit daily parliamentary petitions to trade.",
        "The Companies Act was written solely to prevent Sole Traders from buying commercial vans.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Legal compliance intensity correlates directly with public exposure. Because public companies invite life savings from ordinary citizens, "
        "statutory protection (prospectuses, independent audits, King IV governance) is legally mandated to preserve market integrity."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="legislation", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Comparative Legislative and Compliance Burden",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="34_comparative_criteria_legislation_and_compliance_burden",
        misconception_tag="underestimating_the_investor_protection_rationale_behind_corporate_legislation",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_35_scenario_analysis_sole_trader_overcoming_capital_scarcity(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Bandile runs Soweto Organic Fresh Grocers as a sole trader. His retail orders have quadrupled, but commercial banks refuse "
        f"to grant a R2,000,000 logistics loan without putting his family home at risk of repossession.\n\n"
        f"Which strategic corporate restructuring should Bandile pursue to overcome capital scarcity while protecting his personal home?"
    )

    correct = (
        "Convert the sole proprietorship into a Private Company ((Pty) Ltd), establish a separate legal entity, and issue equity shares "
        "to an angel investor or venture capital fund to raise expansion capital without pledging personal residential assets."
    )
    distractors = [
        "Take out high-interest informal cash loans from unregistered loan sharks secured against his children's school fees.",
        "Refuse all new customer orders and reduce trading hours to two days per week to eliminate operational growth.",
        "Transfer ownership of the business to the local municipality in exchange for a free bus pass.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Converting to a (Pty) Ltd creates a corporate entity with limited liability. The company can issue shares to outside equity investors, "
        "infusing expansion capital while creating a legal boundary that insulates the founder's residential home from business creditor claims."
    )

    svg = build_company_conversion_pathway_svg(stage="Private Co", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario: Sole Trader Capital Restructuring",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="35_scenario_analysis_sole_trader_overcoming_capital_scarcity",
        misconception_tag="believing_a_sole_trader_must_surrender_their_personal_home_to_fund_business_growth",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_36_scenario_analysis_partnership_dissolution_risk_and_continuity(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"In Khumalo & Naidoo Consultants (a 2-person partnership), senior partner Zanele unexpectedly suffers a permanent stroke.\n\n"
        f"Under common law governing partnerships lacking specific continuation clauses, what immediate legal consequence threatens the firm?"
    )

    correct = (
        "The partnership is automatically dissolved by operation of law upon the permanent incapacity or death of a partner, "
        "requiring commercial liquidation, closing of bank accounts, and settling of accounts with the partner's estate."
    )
    distractors = [
        "The remaining partner automatically receives all assets tax-free, and the incapacitated partner's family receives zero compensation.",
        "The partnership is converted into a JSE-listed public company by municipal decree within 24 hours.",
        "The South African Revenue Service takes over daily operations and appoints an army major to manage clients.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A partnership lacks perpetual continuity. The death, insolvency, or severe incapacity of any partner dissolves the partnership automatically. "
        "Without buy-and-sell agreements backed by life assurance, dissolution can force disruptive asset liquidation."
    )

    svg = build_forms_of_ownership_spectrum_svg(active_form="Partnership", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario: Partnership Dissolution and Lack of Continuity",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="36_scenario_analysis_partnership_dissolution_risk_and_continuity",
        misconception_tag="assuming_partnerships_have_perpetual_continuity_like_incorporated_companies",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_37_scenario_analysis_converting_sole_trader_to_pty_ltd(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"A sole proprietor generating R4,500,000 annual profit in {ent['city']} decides to convert to a Private Company ((Pty) Ltd).\n\n"
        f"Which sequence of statutory steps must the founder complete under CIPC and the Companies Act 71 of 2008?"
    )

    correct = (
        "1. Reserve a unique company name with CIPC -> 2. Adopt and file a Memorandum of Incorporation (MOI) -> "
        "3. Register directors and issue share certificates -> 4. Transfer operational assets/contracts to the new legal entity and register with SARS for corporate tax."
    )
    distractors = [
        "1. Publish a notice in a local sports newsletter -> 2. Discard all bank accounts -> 3. Declare bankruptcy -> 4. Begin trading.",
        "1. Sell all tools on an informal auction -> 2. Apply for a personal passport -> 3. Claim state pension -> 4. Appoint a magistrate.",
        "1. Issue public shares on the JSE main board -> 2. Hire 1,000 staff -> 3. Register with CIPC -> 4. Dissolve business.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Incorporating as a (Pty) Ltd requires formal registration with CIPC: reserving an approved name (CoR 9.4), filing the Notice of Incorporation (CoR 14.1) "
        "and MOI (CoR 15.1), issuing shares, transferring business contracts, and opening dedicated corporate bank accounts."
    )

    svg = build_company_conversion_pathway_svg(stage="Private Co", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario: Step-by-Step Conversion to (Pty) Ltd",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="37_scenario_analysis_converting_sole_trader_to_pty_ltd",
        misconception_tag="trivializing_the_formal_statutory_steps_required_to_incorporate_under_cipc",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_38_scenario_analysis_converting_pty_ltd_to_jse_public_company(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Ubuntu Bio-Pharma Therapeutics (Pty) Ltd reaches a valuation of R600,000,000 and requires R200,000,000 for clinical trials.\n\n"
        f"What major legal and structural transformation occurs when converting from a (Pty) Ltd to a Public Listed Company ((Ltd))?"
    )

    correct = (
        "Amending the MOI to remove pre-emptive share transfer restrictions, changing the name suffix from (Pty) Ltd to Ltd, appointing an independent "
        "audit committee and at least three directors, issuing an audited prospectus, and listing on the JSE for public trading."
    )
    distractors = [
        "Liquidating all laboratory assets and distributing cash to the founders before closing all operations permanently.",
        "Surrendering 100% of the voting shares to the local municipal traffic department without payment.",
        "Reverting to an informal sole proprietorship operated by the chief scientist from a home garage.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Converting to a public company (Ltd) removes share transfer restrictions, introduces a minimum of three directors, requires audited financial reporting, "
        "and complies with JSE Listings Requirements, unlocking access to public institutional capital markets."
    )

    svg = build_company_conversion_pathway_svg(stage="Public Co", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Scenario: Converting (Pty) Ltd to JSE-Listed Public Company",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="38_scenario_analysis_converting_pty_ltd_to_jse_public_company",
        misconception_tag="assuming_private_companies_can_list_on_the_jse_without_converting_to_ltd_status",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_39_impact_of_memorandum_of_incorporation_moi_on_companies(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Under the Companies Act 71 of 2008, what is the role and legal significance of the Memorandum of Incorporation (MOI)?"
    )

    correct = (
        "It is the founding constitutional document of a company that sets out the rights, duties, and responsibilities of shareholders and directors, "
        "governing share classes, voting thresholds, and corporate powers; any provision conflicting with the Act is void."
    )
    distractors = [
        "It is an optional promotional marketing pamphlet distributed to retail customers at trade exhibitions to advertise seasonal discounts and store hours.",
        "It is a short-term commercial lease agreement signed between the company's facilities manager and its external office cleaning contractor.",
        "It is a criminal charge sheet issued by the South African Revenue Service whenever a company submits provisional corporate tax returns late.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The MOI replaced the old Memorandum and Articles of Association. It is the supreme internal constitution of a company, "
        "defining governance rules, director authority limits, shareholder voting rights, and internal dispute procedures."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="legislation", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Memorandum of Incorporation (MOI) Legal Significance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="39_impact_of_memorandum_of_incorporation_moi_on_companies",
        misconception_tag="treating_the_moi_as_an_informal_non_binding_corporate_guideline",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_40_evaluating_failure_risk_under_capitalization_in_startups(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"A startup enterprise in {ent['city']} collapses twelve months after launch despite possessing a highly rated product.\n\n"
        f"How does 'under-capitalization' contribute directly to the catastrophic failure of newly formed business entities?"
    )

    correct = (
        "Insufficient working capital reserves prevent the enterprise from surviving early cash flow deficits, inventory delays, "
        "and customer payment lags, forcing technical insolvency before operational break-even can be reached."
    )
    distractors = [
        "Having too much capital forces commercial banks to repossess factory buildings without warning.",
        "Excessive capital reserves trigger mandatory corporate dissolution by the South African Reserve Bank.",
        "Under-capitalization guarantees that the company will be forcibly nationalized by the national postal service.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under-capitalization is a leading cause of startup mortality. Even profitable concepts fail if cash reserves are exhausted "
        "before customer receivables are collected. Adequate initial equity capital cushions the business during the initial gestation period."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="capital", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Evaluating Failure Risk: Under-Capitalization",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="40_evaluating_failure_risk_under_capitalization_in_startups",
        misconception_tag="believing_a_great_product_alone_prevents_insolvency_without_adequate_cash_flow",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_41_evaluating_failure_risk_management_succession_vacuum(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"In analyzing business failure across family-owned private companies and sole proprietorships:\n\n"
        f"Why does a lack of 'Management Succession Planning' pose an existential threat to enterprise survival?"
    )

    correct = (
        "If the visionary founder suddenly retires, falls ill, or passes away without trained successor leadership or codified processes, "
        "operations descend into leadership vacuums, creditor panic, internal family disputes, and rapid commercial collapse."
    )
    distractors = [
        "Formal management succession planning is prohibited under Section 4 of the Basic Conditions of Employment Act to prevent nepotism in private firms.",
        "Commercial banks automatically write off and cancel all outstanding company loans and overdrafts whenever a founding shareholder retires.",
        "A management succession vacuum automatically converts a private company or sole trader into a registered state-owned enterprise under the PFMA.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Enterprises dependent on a single charismatic leader face high key-person risk. Without formal succession grooming, operational documentation, "
        "and clear governance transition protocols, the sudden loss of the leader precipitates organizational collapse."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="management", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Evaluating Failure Risk: Management Succession Vacuum",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="41_evaluating_failure_risk_management_succession_vacuum",
        misconception_tag="neglecting_succession_planning_as_an_essential_risk_management_discipline",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_42_evaluating_failure_risk_hostile_takeover_and_dilution_in_public_ltd(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Founders of a high-growth tech enterprise listed their company on the JSE, issuing 70% of equity to public institutional shareholders.\n\n"
        f"Which strategic vulnerability arises from this public ownership structure that could lead to original founders losing control?"
    )

    correct = (
        "Shareholder dilution and risk of hostile takeover: outside activist investors can accumulate a controlling voting block on the open market, "
        "call a shareholder meeting, and vote to replace the founders from the Board of Directors."
    )
    distractors = [
        "The founders are legally prohibited from entering their own office building from the day of public listing.",
        "All shares held by founders are automatically confiscated by the national Treasury after 30 days.",
        "Public listing requires founders to surrender their South African citizenship.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Public listing democratizes ownership on the open stock exchange. If founders dilute their equity below a blocking majority (e.g., <50% or <25%), "
        "outside institutional shareholders can orchestrate hostile takeovers or board coups to unseat founding leadership."
    )

    svg = build_forms_of_ownership_spectrum_svg(active_form="Public Co", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Public Company Risk: Dilution and Hostile Takeover",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="42_evaluating_failure_risk_hostile_takeover_and_dilution_in_public_ltd",
        misconception_tag="assuming_founding_entrepreneurs_can_never_be_voted_out_of_a_public_company",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_43_shareholders_rights_agm_voting_and_dividend_entitlement(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Under South African corporate law and the Companies Act 71 of 2008:\n\n"
        f"What fundamental rights are vested in ordinary shareholders of a Public Company ((Ltd))?"
    )

    correct = (
        "The right to attend and vote at the Annual General Meeting (AGM), vote on director appointments and auditor selection, inspect annual financial statements, "
        "and receive declared dividends proportional to their shareholding."
    )
    distractors = [
        "The right to walk into company warehouses and take physical products off shelves for private personal use without paying.",
        "The right to personally override technical engineering decisions on factory assembly lines during work hours.",
        "The right to veto South African criminal law within the company's registered head office precinct.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Shareholders are the legal owners of the company. Their primary rights include voting at AGMs, electing the Board of Directors, "
        "approving major fundamental transactions under Section 112, and sharing in distributed profits via dividends."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="profits", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Shareholder Rights and AGM Governance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="43_shareholders_rights_agm_voting_and_dividend_entitlement",
        misconception_tag="confusing_shareholder_ownership_with_direct_operational_day_to_day_interference",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_44_fiduciary_duties_of_directors_under_companies_act_71_of_2008(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Section 76 and 77 of the Companies Act 71 of 2008 codify the statutory duties of company directors in South Africa.\n\n"
        f"Under what circumstances can directors of a (Pty) Ltd or Ltd be held personally liable for company financial losses?"
    )

    correct = (
        "If they act with gross negligence, trade recklessly while knowing the company is insolvent, breach their fiduciary duty of good faith, "
        "or divert corporate business opportunities for personal illicit enrichment."
    )
    distractors = [
        "Whenever a company makes an ordinary commercial trading loss despite prudent, honest business management.",
        "Whenever the South African inflation rate exceeds 6% as measured by Stats SA.",
        "Whenever a competitor company opens a retail shop across the street in the same municipal ward.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "While limited liability shields shareholders, Section 77 imposes personal liability on directors who engage in reckless trading, "
        "fraud, or gross breach of fiduciary duties. The 'business judgment rule' protects honest, informed decisions, but penalizes reckless malfeasance."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="legislation", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Directors' Fiduciary Duties and Personal Liability",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="44_fiduciary_duties_of_directors_under_companies_act_71_of_2008",
        misconception_tag="believing_the_corporate_veil_protects_directors_who_trade_recklessly_or_fraudulently",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_45_choosing_appropriate_form_of_ownership_for_tech_startup(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Three software developers in {ent['city']} invent an AI-driven agricultural water conservation algorithm. "
        f"They require seed funding from international venture capitalists who demand equity shares, while the founders want to protect their private savings.\n\n"
        f"Which form of ownership is most appropriate for this venture, and why?"
    )

    correct = (
        "Private Company ((Pty) Ltd), because it provides limited liability to shield personal savings, has a separate legal entity, "
        "and allows issuance of equity share classes to venture capitalists while restricting unauthorized public share transfers."
    )
    distractors = [
        "Sole Proprietorship, because all three developers can be sole owners simultaneously without keeping accounting books.",
        "State-Owned Company (SOC Ltd), because all computer software must be owned by the national post office.",
        "General Partnership, because it automatically gives venture capitalists unlimited personal liability for developer debts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A (Pty) Ltd is the standard vehicle for high-growth tech ventures. It accommodates equity investors through customized share classes in the MOI, "
        "insulates founders with limited liability, and establishes an institutional legal entity capable of holding valuable intellectual property."
    )

    svg = build_company_conversion_pathway_svg(stage="Private Co", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Optimal Ownership Selection: High-Growth Tech Startup",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="45_choosing_appropriate_form_of_ownership_for_tech_startup",
        misconception_tag="selecting_unincorporated_structures_for_high_equity_tech_ventures",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_46_choosing_appropriate_form_of_ownership_for_rural_farming_coop(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Eighty emerging macadamia nut farmers in rural Mpumalanga struggle to afford individual commercial de-husking machinery "
        f"and negotiate fair export prices with international shipping cartels.\n\n"
        f"Which form of ownership should these smallholders establish, and what primary economic benefit will it deliver?"
    )

    correct = (
        "An Agricultural Cooperative, because it pools their collective crop volumes to buy shared processing machinery, secures bulk shipping "
        "discounts, enhances export bargaining power, and operates democratically under the one-member-one-vote rule."
    )
    distractors = [
        "A JSE-listed Public Company with mandatory R500,000,000 public share capital issuance.",
        "A Personal Liability Company (Inc.) where every farmer surrenders personal liability for global commodity price drops.",
        "An informal sole trader run by the largest farmer who retains all crop export revenue as personal profit.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "An Agricultural Cooperative enables smallholders to achieve economies of scale that no single farmer could afford alone. "
        "It provides shared processing infrastructure, bulk input purchasing, and collective price negotiation while preserving member autonomy."
    )

    svg = build_forms_of_ownership_spectrum_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Optimal Ownership Selection: Agricultural Producers",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="46_choosing_appropriate_form_of_ownership_for_rural_farming_coop",
        misconception_tag="overlooking_the_collective_bargaining_power_of_producer_cooperatives",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_47_choosing_appropriate_form_of_ownership_for_legal_medical_practice(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Five specialist cardiothoracic surgeons in Gauteng plan to open a joint surgical hospital unit.\n\n"
        f"Why do statutory professional councils (such as the HPCSA or Legal Practice Council) frequently require such professionals "
        f"to incorporate as a Personal Liability Company ('Inc.') rather than a standard '(Pty) Ltd'?"
    )

    correct = (
        "To ensure that practitioners cannot hide behind the corporate veil to evade personal accountability for clinical malpractice, negligence, "
        "or professional debt, ensuring public and patient protection under joint and several director liability."
    )
    distractors = [
        "Because doctors are forbidden by SARS from ever opening corporate bank accounts.",
        "To force the surgeons to donate 100% of their operational equipment to pharmaceutical multinational firms.",
        "Because an Inc. is the only entity that can purchase surgical scalpels under municipal bylaws.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Professional licensing bodies mandate Personal Liability Companies (Inc.) to uphold ethical standards. While the company enjoys perpetual succession "
        "and entity contracting, the surgeons remain personally liable for malpractice and professional obligations, safeguarding the public."
    )

    svg = build_forms_of_ownership_spectrum_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Optimal Ownership Selection: Professional Medical/Legal Inc.",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="47_choosing_appropriate_form_of_ownership_for_legal_medical_practice",
        misconception_tag="assuming_medical_specialists_can_use_standard_limited_liability_to_escape_malpractice_claims",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_48_choosing_appropriate_form_of_ownership_for_community_foundation(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"A philanthropic initiative in {ent['city']} receives R15,000,000 from corporate social investment funds to build digital literacy "
        f"coding centers in township schools across the province.\n\n"
        f"Which form of ownership ensures legal protection, separate entity status, and tax-deductible donor certification?"
    )

    correct = (
        "Non-Profit Company (NPC) registered with CIPC and approved by SARS as a Public Benefit Organisation (PBO) under Section 18A, "
        "legally binding all assets to educational advancement and prohibiting profit distributions to private directors."
    )
    distractors = [
        "Public Company (Ltd) trading shares on the JSE to pay high speculative dividends to school principals.",
        "Sole Proprietorship owned by the local school sports coach in their personal bank account.",
        "Close Corporation where four community members divide donor cash as personal profit drawings.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "An NPC is the statutory vehicle for public benefit initiatives. Combined with SARS PBO and Section 18A status, donors receive tax deduction certificates, "
        "and legal governance guarantees that all funds are dedicated perpetually to the social educational mission."
    )

    svg = build_forms_of_ownership_spectrum_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Optimal Ownership Selection: Community Educational NPC",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="48_choosing_appropriate_form_of_ownership_for_community_foundation",
        misconception_tag="confusing_for_profit_commercial_companies_with_dedicated_charitable_npcs",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_49_strategic_restructuring_and_corporate_governance_king_iv(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"As an expanding enterprise transitions from an informal family business into a major incorporated company:\n\n"
        f"How does applying the King IV Code of Corporate Governance protect shareholders against management failure?"
    )

    correct = (
        "By enforcing ethical leadership, establishing independent non-executive board oversight, mandating transparent audit and risk committees, "
        "and aligning executive remuneration with sustainable stakeholder value creation rather than short-term reckless greed."
    )
    distractors = [
        "By eliminating all accounting records and replacing the board with an automated lottery algorithm.",
        "By allowing the CEO to divert company revenues into private offshore trust accounts without board approval.",
        "By making it illegal for shareholders to question financial statements at the Annual General Meeting.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "King IV instills ethical culture, good performance, effective control, and legitimacy. Independent board committees (audit, remuneration, ethics) "
        "neutralize executive dominance and ensure directors act transparently in the best interests of the company and wider stakeholders."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="management", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Corporate Governance (King IV) and Restructuring",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="49_strategic_restructuring_and_corporate_governance_king_iv",
        misconception_tag="treating_corporate_governance_as_optional_administrative_red_tape",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_50_master_forms_of_ownership_success_and_failure_synthesis(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Synthesizing the five core criteria (Capital, Management, Profit Division, Taxation, and Legislation) across the entire "
        f"spectrum of South African forms of ownership:\n\n"
        f"Which overarching conclusion correctly articulates how entrepreneurs must evaluate and match business structure to lifecycle growth?"
    )

    correct = (
        "Entrepreneurs should start with simple structures (Sole Trader/Partnership) when capital needs are modest and operational agility is vital, "
        "but systematically transition to incorporated companies ((Pty) Ltd or Ltd) as operations expand to shield personal wealth via limited liability, "
        "mobilize institutional equity capital, achieve tax efficiency via flat corporate rates, and institute professional governance."
    )
    distractors = [
        "Every entrepreneur must incorporate as a JSE-listed public company on day one regardless of product readiness, governance capacity, or initial capital availability.",
        "Successful businesses always remain sole traders indefinitely because incorporating as a private company leads to automatic personal liability and criminal prosecution.",
        "Forms of ownership have zero impact on capital-raising scale, corporate tax liability, or owner bankruptcy protection; choosing a legal form is purely a decorative naming choice.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Mastering forms of ownership requires aligning structure with strategic growth: balancing liability protection, capital raising scale, "
        "tax efficiency, managerial specialization, and compliance complexity across the enterprise lifecycle."
    )

    svg = build_company_conversion_pathway_svg(stage="Public Co", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Master Forms of Ownership Success & Failure Synthesis",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="50_master_forms_of_ownership_success_and_failure_synthesis",
        misconception_tag="believing_a_single_form_of_ownership_is_universally_optimal_for_all_business_stages",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


SUBSKILLS_26_50 = [
    ("26_personal_liability_company_inc_characteristics_for_professionals", gen_26_personal_liability_company_inc_characteristics_for_professionals),
    ("27_state_owned_company_soc_ltd_mandate_and_governance", gen_27_state_owned_company_soc_ltd_mandate_and_governance),
    ("28_non_profit_company_npc_mandate_and_tax_exemptions", gen_28_non_profit_company_npc_mandate_and_tax_exemptions),
    ("29_cooperatives_characteristics_and_one_member_one_vote", gen_29_cooperatives_characteristics_and_one_member_one_vote),
    ("30_comparative_criteria_capital_across_all_forms", gen_30_comparative_criteria_capital_across_all_forms),
    ("31_comparative_criteria_management_across_all_forms", gen_31_comparative_criteria_management_across_all_forms),
    ("32_comparative_criteria_taxation_progressive_vs_flat_corporate", gen_32_comparative_criteria_taxation_progressive_vs_flat_corporate),
    ("33_comparative_criteria_division_of_profits_across_all_forms", gen_33_comparative_criteria_division_of_profits_across_all_forms),
    ("34_comparative_criteria_legislation_and_compliance_burden", gen_34_comparative_criteria_legislation_and_compliance_burden),
    ("35_scenario_analysis_sole_trader_overcoming_capital_scarcity", gen_35_scenario_analysis_sole_trader_overcoming_capital_scarcity),
    ("36_scenario_analysis_partnership_dissolution_risk_and_continuity", gen_36_scenario_analysis_partnership_dissolution_risk_and_continuity),
    ("37_scenario_analysis_converting_sole_trader_to_pty_ltd", gen_37_scenario_analysis_converting_sole_trader_to_pty_ltd),
    ("38_scenario_analysis_converting_pty_ltd_to_jse_public_company", gen_38_scenario_analysis_converting_pty_ltd_to_jse_public_company),
    ("39_impact_of_memorandum_of_incorporation_moi_on_companies", gen_39_impact_of_memorandum_of_incorporation_moi_on_companies),
    ("40_evaluating_failure_risk_under_capitalization_in_startups", gen_40_evaluating_failure_risk_under_capitalization_in_startups),
    ("41_evaluating_failure_risk_management_succession_vacuum", gen_41_evaluating_failure_risk_management_succession_vacuum),
    ("42_evaluating_failure_risk_hostile_takeover_and_dilution_in_public_ltd", gen_42_evaluating_failure_risk_hostile_takeover_and_dilution_in_public_ltd),
    ("43_shareholders_rights_agm_voting_and_dividend_entitlement", gen_43_shareholders_rights_agm_voting_and_dividend_entitlement),
    ("44_fiduciary_duties_of_directors_under_companies_act_71_of_2008", gen_44_fiduciary_duties_of_directors_under_companies_act_71_of_2008),
    ("45_choosing_appropriate_form_of_ownership_for_tech_startup", gen_45_choosing_appropriate_form_of_ownership_for_tech_startup),
    ("46_choosing_appropriate_form_of_ownership_for_rural_farming_coop", gen_46_choosing_appropriate_form_of_ownership_for_rural_farming_coop),
    ("47_choosing_appropriate_form_of_ownership_for_legal_medical_practice", gen_47_choosing_appropriate_form_of_ownership_for_legal_medical_practice),
    ("48_choosing_appropriate_form_of_ownership_for_community_foundation", gen_48_choosing_appropriate_form_of_ownership_for_community_foundation),
    ("49_strategic_restructuring_and_corporate_governance_king_iv", gen_49_strategic_restructuring_and_corporate_governance_king_iv),
    ("50_master_forms_of_ownership_success_and_failure_synthesis", gen_50_master_forms_of_ownership_success_and_failure_synthesis),
]

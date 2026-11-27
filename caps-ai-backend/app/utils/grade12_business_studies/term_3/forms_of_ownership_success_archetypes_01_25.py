"""Grade 12 Business Studies Term 3 Topic 9: Forms of ownership Success & failure in business.
Archetypes 01 to 25: Foundational Concepts, Sole Trader, Partnership, Close Corporation,
Private Company (Pty Ltd), and Public Company (Ltd) core dynamics.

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


def gen_01_meaning_and_concept_of_forms_of_ownership(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"At {ent['company']} in {ent['city']}, founder {ent['owner']} is reviewing the enterprise's legal architecture.\n\n"
        f"Which statement best outlines the concept of a 'form of ownership' in South African commercial law?"
    )

    correct = (
        "The legal structure and regulatory identity under which a business operates, determining who owns the venture, "
        "who bears liability for its debts, how profits and taxes are handled, and how decisions are governed."
    )
    distractors = [
        "The physical architecture and municipal zoning classification where factory machinery is housed.",
        "The temporary labor hire agreement signed between floor supervisors and external casual workers.",
        "The arbitrary branding slogan registered on social media channels without Companies Act registration.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Form of ownership defines the legal status and governance framework of an enterprise, establishing the relationship between owners, "
        "the business entity, creditors, and the state regarding capital, liability, management, taxation, and profit distribution."
    )

    svg = build_forms_of_ownership_spectrum_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Concept of Form of Ownership",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="01_meaning_and_concept_of_forms_of_ownership",
        misconception_tag="confusing_form_of_ownership_with_physical_location_or_marketing_brand",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_02_limited_vs_unlimited_liability(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"During an advisory consultation with {ent['owner']}, an accountant explains the distinction between limited and unlimited liability.\n\n"
        f"Which scenario correctly illustrates the legal reality of 'unlimited liability' for an entrepreneur?"
    )

    correct = (
        "If the business becomes insolvent and cannot pay its commercial creditors, the owner's personal assets (such as their private house, "
        "personal car, and private savings) may be legally attached and liquidated to settle outstanding business debts."
    )
    distractors = [
        "The business owner can only lose the exact cash amount they originally invested in shares, with personal property legally protected.",
        "The South African Revenue Service (SARS) automatically pays all commercial debts of the business using national tax reserves.",
        "Creditors are legally prohibited from claiming any money if the business bank account drops below zero.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Unlimited liability means the owner and business are legally identical; debts of the business are personal debts of the owner. "
        "In contrast, limited liability protects personal assets because the company is a separate legal entity."
    )

    svg = build_forms_of_ownership_spectrum_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Limited vs. Unlimited Liability",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="02_limited_vs_unlimited_liability",
        misconception_tag="believing_unlimited_liability_grants_owners_unlimited_wealth_or_credit",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_03_legal_personality_and_perpetual_continuity(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"{ent['company']} is evaluating whether to register as an incorporated company under the Companies Act 71 of 2008.\n\n"
        f"What is the principal commercial advantage of establishing a business entity with 'separate legal personality' and 'perpetual continuity'?"
    )

    correct = (
        "The enterprise exists as an independent legal person that can enter contracts, own property, and sue or be sued in its own name, "
        "continuing uninterrupted even if shareholders or directors resign, sell their shares, or pass away."
    )
    distractors = [
        "The enterprise is permanently exempt from paying value-added tax (VAT) and corporate income tax to SARS.",
        "The enterprise is excused from adhering to the Basic Conditions of Employment Act and minimum wage standards.",
        "The enterprise no longer requires accounting records or bank statements to be maintained.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Separate legal personality creates a corporate veil between the entity and its owners. Perpetual continuity guarantees the company's "
        "unbroken existence independent of individual owner mortality or share transfers."
    )

    svg = build_forms_of_ownership_spectrum_svg(seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Legal Personality and Perpetual Continuity",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="03_legal_personality_and_perpetual_continuity",
        misconception_tag="assuming_unincorporated_businesses_automatically_survive_the_death_of_the_owner",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_04_sole_trader_characteristics_and_legal_standing(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Consider a sole trader enterprise operating in {ent['city']}.\n\n"
        f"Which set of characteristics accurately defines the legal standing and structure of a Sole Trader (Sole Proprietorship)?"
    )

    correct = (
        "Owned and financed by one natural person, possesses no separate legal personality, requires minimal formal legal registration, "
        "and exposes the single proprietor to unlimited liability for all business obligations."
    )
    distractors = [
        "Owned by a minimum of 7 shareholders, governed by a compulsory board of 12 directors, and listed on the JSE main board.",
        "Registered with CIPC as a public trust that cannot distribute profits or trade commercially with members of the public.",
        "Owned by up to 50 members whose liability is strictly limited to their proportional member interest percentages.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A sole trader is the simplest form of business ownership. It has no independent legal persona, requires no complex incorporation documents, "
        "and places total managerial authority and unlimited liability solely upon the individual entrepreneur."
    )

    svg = build_forms_of_ownership_spectrum_svg(active_form="Sole Trader", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Sole Trader Characteristics and Legal Standing",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="04_sole_trader_characteristics_and_legal_standing",
        misconception_tag="confusing_sole_trader_simplicity_with_formal_corporate_incorporation",
        blooms_level="Remembering",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_05_sole_trader_capital_success_and_failure_factors(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Bandile runs an expanding sole trader retail store in Soweto. He seeks R1,500,000 to construct a cold storage warehouse.\n\n"
        f"How does the criterion of 'Capital' contribute to the potential failure or severe growth bottleneck of a sole trader?"
    )

    correct = (
        "Capital is limited to the owner's personal savings, retained profits, and small personal bank loans; lenders often refuse substantial "
        "credit without personal asset collateral, leading to under-capitalization and inability to exploit bulk economies of scale."
    )
    distractors = [
        "Sole traders are legally compelled to issue 100,000 public debentures on the JSE whenever capital exceeds R50,000.",
        "Commercial banks are prohibited by the National Credit Act from ever issuing any credit facility to sole proprietors.",
        "The sole trader automatically receives unlimited equity funding directly from the National Treasury without interest.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Capital scarcity is the most significant structural constraint on sole proprietorships. Because a sole trader cannot issue shares "
        "and relies on one individual's creditworthiness, expansion is often choked by under-capitalization."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="capital", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Sole Trader: Capital Criteria for Success and Failure",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="05_sole_trader_capital_success_and_failure_factors",
        misconception_tag="assuming_sole_traders_can_raise_capital_by_selling_public_shares",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_06_sole_trader_management_and_decision_speed(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"In assessing how the criterion of 'Management' impacts the operational viability of a sole trader:\n\n"
        f"Which dual dynamic captures both a key managerial contribution to success and a vulnerability to failure?"
    )

    correct = (
        "Success stems from complete autonomy and rapid, agile decision-making without bureaucratic delays; failure stems from the owner "
        "lacking specialized expertise across all functions (e.g., finance, marketing, legal) and suffering from managerial burnout."
    )
    distractors = [
        "Success requires consulting a 20-member board of directors daily; failure occurs when shareholders vote to dissolve the business.",
        "Success arises from mandatory public AGM voting; failure occurs when trade unions seize ownership of the sole trader's tools.",
        "Success is guaranteed by external CIPC inspectors; failure is caused exclusively by changes in the JSE All-Share Index.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Sole traders make quick decisions without consulting partners or boards (speed and flexibility). However, a single person rarely possesses "
        "world-class competence in accounting, law, marketing, and operations simultaneously, creating significant managerial exposure."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="management", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Sole Trader: Management Autonomy vs. Vulnerability",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="06_sole_trader_management_and_decision_speed",
        misconception_tag="overlooking_the_severe_risks_of_managerial_overload_in_single_owner_firms",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_07_sole_trader_taxation_and_profit_retention(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"A sole proprietor in {ent['city']} generated a taxable net profit of R1,850,000 during the fiscal tax year.\n\n"
        f"How does the criterion of 'Taxation' impact the financial success or cash flow retention of this sole trader?"
    )

    correct = (
        "The business profits are taxed in the owner's personal capacity according to progressive individual income tax tables (up to 45%), "
        "which can erode cash reserves more heavily at high profit levels compared to the flat 27% corporate income tax rate."
    )
    distractors = [
        "The business pays zero tax because sole proprietorships are permanently exempt from all South African tax legislation.",
        "The business is taxed at an international treaty flat rate of 10% regardless of the profit volume earned.",
        "The sole trader pays dividend withholding tax of 50% directly to the local municipality before drawing any funds.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Sole traders do not pay corporate tax; all net profits are treated as personal taxable income of the owner, subject to progressive tax brackets up to 45%. "
        "When net profits rise substantially, converting to a company taxed at the flat corporate rate (27%) often becomes financially prudent."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="tax", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Sole Trader: Taxation Implications on Retained Profits",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="07_sole_trader_taxation_and_profit_retention",
        misconception_tag="believing_sole_traders_pay_flat_corporate_income_tax_like_companies",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_08_partnership_characteristics_and_partnership_agreement(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Two entrepreneurs in {ent['city']} decide to form a partnership to deliver specialized logistics services.\n\n"
        f"Why is formalizing a comprehensive written 'Partnership Agreement' (Deed of Partnership) essential for mitigating failure?"
    )

    correct = (
        "It defines each partner's capital contribution, profit/loss sharing ratios, managerial responsibilities, decision-making protocols, "
        "and dispute resolution procedures, preventing ambiguous verbal misunderstandings and costly litigation upon dissolution."
    )
    distractors = [
        "It grants the partnership automatic registration on the JSE without needing to file financial statements.",
        "It legally transfers all partnership commercial tax liabilities to the South African Police Service.",
        "It eliminates the requirement for any partner to ever contribute working hours or physical capital to the firm.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "While a verbal partnership is legally binding, a written partnership agreement is vital. It articulates explicit expectations regarding capital, "
        "profit distribution, division of workload, and terms for admitting new partners or dissolving the firm upon retirement or death."
    )

    svg = build_forms_of_ownership_spectrum_svg(active_form="Partnership", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Partnership Agreement Essentials",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="08_partnership_characteristics_and_partnership_agreement",
        misconception_tag="assuming_partnerships_must_always_share_profits_equally_regardless_of_agreement",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_09_partnership_joint_and_several_unlimited_liability(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"In Khumalo & Naidoo Consultants, partner Zanele signs an unauthorized R2,000,000 vehicle lease that defaults.\n\n"
        f"Under South African common law governing partnerships, what does 'joint and several unlimited liability' mean for partner Devashni?"
    )

    correct = (
        "Creditors can legally demand full repayment of the entire R2,000,000 debt from Devashni personally, attaching her private home "
        "and personal assets, even though Zanele signed the contract without her prior knowledge or consent."
    )
    distractors = [
        "Devashni is completely immune because each partner is only liable for debts they personally signed for in ink.",
        "Creditors can only claim up to Devashni's initial cash capital investment, leaving her private assets fully untouched.",
        "The debt is automatically declared null and void by CIPC because two signatures were not witnessed by an auditor.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Joint and several liability is a critical risk of partnerships. Each partner acts as an agent of the partnership; contracts signed by one partner "
        "bind all partners. Creditors may sue any one partner or all partners collectively for 100% of outstanding partnership debts."
    )

    svg = build_forms_of_ownership_spectrum_svg(active_form="Partnership", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Joint and Several Liability in Partnerships",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="09_partnership_joint_and_several_unlimited_liability",
        misconception_tag="believing_innocent_partners_are_shielded_from_debts_incurred_by_their_co_partners",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_10_partnership_capital_pooling_and_borrowing_capacity(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Comparing the criterion of 'Capital' between a sole trader and a partnership:\n\n"
        f"How does forming a partnership contribute positively to the financial success and borrowing capacity of the business?"
    )

    correct = (
        "Multiple partners pool their combined financial capital, diverse assets, and collective credit ratings, enabling the firm to secure "
        "larger commercial bank loans and finance operational expansions that exceed the capacity of a single individual."
    )
    distractors = [
        "Partnerships are legally authorized to sell publicly tradable preference shares on the open market.",
        "The South African Reserve Bank guarantees to match every rand contributed by partners with a non-repayable cash grant.",
        "Partnerships are legally exempt from maintaining debt-to-equity ratios when seeking commercial overdrafts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A partnership leverages the combined capital contributions and personal creditworthiness of all partners. This pooled financial strength "
        "improves borrowing leverage with banks, funding larger inventory purchases and equipment upgrades."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="capital", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Partnership: Capital Pooling and Borrowing Strength",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="10_partnership_capital_pooling_and_borrowing_capacity",
        misconception_tag="confusing_partnership_capital_pooling_with_limited_company_equity_shares",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_11_partnership_management_specialization_vs_conflict(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"In assessing how the criterion of 'Management' influences partnership outcomes:\n\n"
        f"Which dynamic represents a prime driver of managerial success versus a severe risk of enterprise failure?"
    )

    correct = (
        "Success is driven by specialization of labor (e.g., one partner oversees technical operations while another manages financial sales); "
        "failure arises from interpersonal conflict, mismatched work ethics, or indecision resulting from divided authority."
    )
    distractors = [
        "Success requires hiring an outside CEO on a 10-year contract; failure occurs if partners attend weekly planning meetings.",
        "Success is achieved by voting via secret ballot at an annual AGM; failure occurs if partners talk to frontline workers.",
        "Success stems from mandatory CIPC arbitration; failure occurs whenever partners purchase professional indemnity insurance.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Partnerships benefit from complementary skills—combining marketing acumen with technical execution. However, personality clashes, "
        "differing visions, and perceived workload imbalances can paralyze decision-making and lead to bitter partnership breakdowns."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="management", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Partnership: Management Specialization vs. Internal Friction",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="11_partnership_management_specialization_vs_conflict",
        misconception_tag="underestimating_interpersonal_disputes_as_a_primary_cause_of_partnership_dissolution",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_12_partnership_profit_division_and_taxation_implications(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"A commercial partnership in {ent['city']} yields a net annual profit of R3,000,000 to be shared between three equal partners.\n\n"
        f"How are profits divided and taxed under South African fiscal legislation?"
    )

    correct = (
        "Profits are distributed according to the ratio agreed in the partnership deed (e.g., 1:1:1), and each partner is taxed individually "
        "on their personal share of profits as part of their personal income under SARS individual tax tables."
    )
    distractors = [
        "The partnership pays a flat 27% corporate tax on the entire R3,000,000 and the partners receive tax-free drawings.",
        "The eldest partner takes 100% of the profits and pays tax on behalf of the younger partners as a legal guardian.",
        "All profits must be retained permanently within the partnership bank account; withdrawing cash is a criminal offense.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A partnership is not a separate taxable legal entity. The business files an information return, but the distributed net profit is added "
        "to each partner's personal taxable income, taxed according to individual progressive income tax rates."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="profits", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Partnership: Profit Division and Taxation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="12_partnership_profit_division_and_taxation_implications",
        misconception_tag="assuming_partnerships_pay_corporate_income_tax_as_an_entity",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_13_close_corporation_characteristics_and_historical_status(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Under South African commercial law following the implementation of the Companies Act 71 of 2008:\n\n"
        f"What is the current legal and regulatory status of a Close Corporation (CC) in South Africa?"
    )

    correct = (
        "No new Close Corporations may be registered since 1 May 2011; however, existing Close Corporations may continue to operate indefinitely "
        "or convert voluntarily into Private Companies ((Pty) Ltd) under the new Companies Act."
    )
    distractors = [
        "All existing Close Corporations were declared illegal on 1 May 2011 and their bank accounts were frozen by CIPC.",
        "Entrepreneurs can freely register new Close Corporations today at any municipal licensing office for a nominal fee.",
        "Close Corporations are now required to list their member interest units on the JSE main board.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The Companies Act 71 of 2008 phased out new CC registrations from 1 May 2011. Pre-existing CCs remain fully legal and operational under the Close Corporations Act 69 of 1984, "
        "possessing separate legal personality and limited liability for 1 to 10 natural persons."
    )

    svg = build_forms_of_ownership_spectrum_svg(active_form="Close Corp", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Close Corporation Status under Companies Act 2008",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="13_close_corporation_characteristics_and_historical_status",
        misconception_tag="believing_new_close_corporations_can_still_be_incorporated_in_south_africa",
        blooms_level="Remembering",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_14_close_corporation_internal_management_and_member_interest(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"In an existing Close Corporation consisting of four members in {ent['city']}:\n\n"
        f"How is ownership represented, and how does internal management contribute to operational efficiency?"
    )

    correct = (
        "Ownership is held as a percentage 'member's interest' (totaling 100%), and all members have equal rights to participate in management "
        "without a complex board of directors, ensuring direct operational oversight and simple internal governance."
    )
    distractors = [
        "Ownership is divided into public ordinary shares sold through newspaper advertisements to unknown passive investors.",
        "Management must be outsourced to a licensed statutory receiver appointed by the Master of the High Court.",
        "Only the member with the lowest member interest is legally permitted to make executive purchasing decisions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A CC has no shares or board of directors; ownership is expressed as a percentage member interest (1% to 100%). "
        "Members manage the business directly, reducing administrative overhead while enjoying separate legal entity status and limited liability."
    )

    svg = build_forms_of_ownership_spectrum_svg(active_form="Close Corp", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Close Corporation Member Interest and Governance",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="14_close_corporation_internal_management_and_member_interest",
        misconception_tag="confusing_cc_member_interest_percentages_with_company_share_capital",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_15_private_company_pty_ltd_characteristics_and_name_suffix(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Under the Companies Act 71 of 2008, what statutory name suffix and core characteristic identify a South African Private Company?"
    )

    correct = (
        "It ends with '(Proprietary) Limited' or '(Pty) Ltd', restricts the transferability of its shares in its Memorandum of Incorporation (MOI), "
        "and is prohibited from offering securities to the general public."
    )
    distractors = [
        "It ends with 'Limited' or 'Ltd', and is compelled to invite the general public to purchase shares through a prospectus.",
        "It ends with 'SOC Ltd', and must be 100% owned by the national state government.",
        "It ends with 'Inc.', and requires all directors to surrender limited liability for commercial obligations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A private company carries the mandatory suffix '(Pty) Ltd'. Its MOI restricts share transfers, limits public offering of securities, "
        "and protects founder control while affording full limited liability and separate legal personality."
    )

    svg = build_forms_of_ownership_spectrum_svg(active_form="Private Co", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Private Company: (Pty) Ltd Statutory Characteristics",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="15_private_company_pty_ltd_characteristics_and_name_suffix",
        misconception_tag="confusing_the_suffix_and_public_offering_restrictions_of_pty_ltd_and_ltd",
        blooms_level="Remembering",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_16_private_company_limited_liability_and_separate_entity(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Ubuntu Bio-Pharma Therapeutics (Pty) Ltd incurs an unexpected commercial loss of R12,000,000 following an equipment fire.\n\n"
        f"How does the principle of 'separate legal entity' and 'limited liability' safeguard the company's private shareholders?"
    )

    correct = (
        "The company itself is liable for its debts; shareholders cannot lose more than the capital amount they invested in buying company shares, "
        "shielding their personal estates from corporate creditor claims."
    )
    distractors = [
        "Shareholders' private bank accounts are immediately debited by the commercial court to pay supplier invoices.",
        "The directors are sent to prison automatically unless they liquidate their private residential homes.",
        "The company's debts are transferred to the South African Police Service for state settlement.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The 'corporate veil' legally separates a (Pty) Ltd from its shareholders. In the absence of reckless trading or fraud (Section 77/218 of the Companies Act), "
        "shareholders risk only their invested equity, leaving private wealth protected."
    )

    svg = build_forms_of_ownership_spectrum_svg(active_form="Private Co", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Private Company: Limited Liability Shield",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="16_private_company_limited_liability_and_separate_entity",
        misconception_tag="believing_shareholders_can_be_personally_sued_for_ordinary_company_trading_debts",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_17_private_company_capital_raising_via_private_equity(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Ubuntu Bio-Pharma Therapeutics (Pty) Ltd requires R25,000,000 to construct a new cleanroom facility.\n\n"
        f"How does a Private Company ((Pty) Ltd) raise substantial equity capital without listing on the JSE?"
    )

    correct = (
        "By issuing new private shares to venture capital funds, private equity firms, angel investors, or existing shareholders, "
        "as authorized by its Memorandum of Incorporation (MOI), without public prospectus registration."
    )
    distractors = [
        "By running radio advertisements inviting ordinary retail consumers to deposit R500 into the CEO's personal account.",
        "By setting up street donation tins at major municipal traffic intersections across Gauteng.",
        "By issuing compulsory lottery tickets to employees under the National Lotteries Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A private company cannot solicit capital from the general public. Instead, it raises equity by issuing shares privately to institutional "
        "venture capital, development finance institutions (e.g., IDC), or private high-net-worth investors."
    )

    svg = build_company_conversion_pathway_svg(stage="Private Co", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Private Company: Raising Private Equity Capital",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="17_private_company_capital_raising_via_private_equity",
        misconception_tag="assuming_private_companies_can_advertise_shares_directly_to_the_general_public",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_18_private_company_board_of_directors_and_specialized_management(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"In assessing how the criterion of 'Management' contributes to success in a Private Company ((Pty) Ltd):\n\n"
        f"What governance structure allows a (Pty) Ltd to achieve managerial excellence?"
    )

    correct = (
        "The appointment of a professional Board of Directors (at least one director required by law) who possess specialized executive skills "
        "(finance, operations, marketing) and steer strategy on behalf of shareholders while retaining operational agility."
    )
    distractors = [
        "Requiring all 50 shareholders to vote unanimously before ordering office stationary or paying water bills.",
        "Delegating all executive decisions to external municipal councilors who have no commercial background.",
        "Mandating that only the youngest apprentice employee may sign international supply contracts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Under the Companies Act, a private company must have at least one director. The board manages the company's affairs professionally, "
        "allowing specialized division of managerial labor while maintaining confidentiality and strategic focus."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="management", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Private Company: Board Governance and Management",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="18_private_company_board_of_directors_and_specialized_management",
        misconception_tag="confusing_the_roles_of_shareholders_owners_and_directors_managers",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_19_private_company_corporate_taxation_and_dividends_tax(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"A private company in South Africa records a taxable net profit of R5,000,000 and declares R2,000,000 as dividends to shareholders.\n\n"
        f"Which statement correctly reflects the dual tax obligations under SARS corporate tax regulations?"
    )

    correct = (
        "The company pays flat corporate income tax (27%) on its taxable profit, and withholds Dividends Tax (20%) on behalf of shareholders "
        "when paying dividends, allowing remaining profits to be reinvested into reserves without double personal income taxation."
    )
    distractors = [
        "The company pays progressive individual tax up to 45% on gross revenue, and dividends are completely tax-free forever.",
        "The company pays zero corporate tax, but each shareholder must surrender 80% of their private savings to SARS.",
        "The company is taxed exclusively by the local municipal chamber of commerce at a flat rate of 5%.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Companies are taxed as separate entities at the flat company income tax rate (currently 27%). When profits are distributed to shareholders "
        "as dividends, a 20% Dividends Withholding Tax applies, providing predictability and tax efficiency for growth reinvestment."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="tax", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Private Company: Corporate Tax and Dividends Withholding Tax",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="19_private_company_corporate_taxation_and_dividends_tax",
        misconception_tag="confusing_company_income_tax_with_individual_progressive_income_tax",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_20_private_company_legal_requirements_and_audit_exemption(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"How does the Companies Act 71 of 2008 regulate financial statement auditing for most small-to-medium Private Companies ((Pty) Ltd)?"
    )

    correct = (
        "Unless required by its MOI or meeting a high Public Interest Score (PIS), a (Pty) Ltd is generally exempt from compulsory "
        "annual independent audits, significantly reducing professional compliance costs and financial disclosure burdens."
    )
    distractors = [
        "Every (Pty) Ltd must publish its audited financial statements in three national Sunday newspapers every month.",
        "No (Pty) Ltd is permitted to hire an accountant or maintain financial books under South African criminal law.",
        "All private companies must undergo weekly on-site forensic inspections by the Auditor-General of South Africa.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The Companies Act introduced the Public Interest Score (PIS) framework. Most standard (Pty) Ltd firms qualify for independent reviews "
        "rather than full statutory audits, avoiding exorbitant auditing fees and maintaining financial privacy from competitors."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="legislation", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Private Company: Audit Exemptions and PIS Framework",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="20_private_company_legal_requirements_and_audit_exemption",
        misconception_tag="assuming_all_companies_must_undergo_expensive_mandatory_external_audits",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_21_public_company_ltd_characteristics_and_jse_listing(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Which statutory suffix and core characteristics define a South African Public Company under the Companies Act 71 of 2008?"
    )

    correct = (
        "It ends with 'Limited' or 'Ltd', has no legal limit on the maximum number of shareholders, is permitted to invite the general public "
        "to subscribe for shares, and may apply for public listing on the Johannesburg Stock Exchange (JSE)."
    )
    distractors = [
        "It ends with '(Pty) Ltd', cannot have more than 10 shareholders, and is barred from listing on any exchange.",
        "It ends with 'CC', requires members to hold equal voting percentages, and cannot exceed R100,000 in capital.",
        "It ends with 'Inc.', and restricts ownership exclusively to registered medical doctors and advocates.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "A public company carries the suffix 'Ltd'. It can raise equity capital from thousands of public retail and institutional investors. "
        "Listing on the JSE provides high liquidity, public pricing, and massive capital mobilization."
    )

    svg = build_forms_of_ownership_spectrum_svg(active_form="Public Co", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Public Company: (Ltd) Statutory Characteristics",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="21_public_company_ltd_characteristics_and_jse_listing",
        misconception_tag="confusing_the_name_suffix_and_listing_powers_of_public_and_private_companies",
        blooms_level="Remembering",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_22_public_company_raising_large_scale_public_capital(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Bafokeng Platinum Ore Logistics Ltd requires R1,200,000,000 to construct a 120km electrified heavy-haul freight rail corridor.\n\n"
        f"How does the criterion of 'Capital' represent the paramount competitive advantage contributing to the success of a Public Company?"
    )

    correct = (
        "It can mobilize massive pools of capital by issuing ordinary shares, preference shares, and debentures to thousands of public investors "
        "and pension funds, enabling the funding of mega-infrastructure projects beyond the reach of any private entity."
    )
    distractors = [
        "It receives automatic zero-interest state subsidies that replace all private capital contributions.",
        "It can seize the personal savings accounts of all municipal residents without issuing shares.",
        "It is legally forbidden from issuing debt or equity, relying exclusively on cash register takings.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Public companies command unmatched capital-raising power. By issuing shares to institutional pension funds, unit trusts, and retail investors, "
        "they finance multi-billion-rand infrastructure, research, and corporate acquisitions."
    )

    svg = build_company_conversion_pathway_svg(stage="Public Co", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Public Company: Massive Public Capital Mobilization",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="22_public_company_raising_large_scale_public_capital",
        misconception_tag="underestimating_the_unmatched_capital_scale_of_public_share_issuances",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_23_public_company_separation_of_ownership_and_control(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"In a major JSE-listed public company with 25,000 shareholders, executive management operates separately from ownership.\n\n"
        f"What governance risk ('agency dilemma') arises from this separation of ownership and management, and how can it contribute to failure?"
    )

    correct = (
        "Executive directors may prioritize their own short-term bonuses, excessive salaries, and personal prestige over the long-term sustainable "
        "wealth and dividend growth of the shareholders who actually own the company."
    )
    distractors = [
        "Shareholders are forced to clean the company offices on weekends without receiving compensation.",
        "The directors lose all voting rights and must surrender their private passports to the JSE ombudsman.",
        "The company is automatically dissolved if any single shareholder sells ten shares on the stock exchange.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The separation of ownership (shareholders) and control (directors) creates the classic principal-agent conflict. Without strong board oversight "
        "(King IV) and transparent alignment, self-serving management decisions can destroy shareholder value."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="management", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Public Company: Separation of Ownership and Management",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="23_public_company_separation_of_ownership_and_control",
        misconception_tag="assuming_directors_and_shareholders_always_have_identical_financial_incentives",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_24_public_company_prospectus_and_legal_compliance_costs(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Before offering shares to the public on the JSE, a public company must register and publish an official 'Prospectus'.\n\n"
        f"How does the criterion of 'Legislation / Legal Requirements' impose significant cost burdens that could contribute to business strain?"
    )

    correct = (
        "Drafting a prospectus requires extensive legal, auditing, underwriting, and merchant banking verification fees, coupled with rigorous JSE "
        "listing fees and continuing compliance disclosures that divert substantial financial and managerial resources."
    )
    distractors = [
        "A prospectus requires the company to surrender 50% of its physical assets to the World Bank.",
        "The Companies Act requires the CEO to personally hand-deliver a printed copy to every South African citizen.",
        "Listing on the JSE permanently prohibits the company from opening a corporate bank account in South Africa.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Public offerings demand full disclosure via an approved prospectus to protect investors against fraud. Legal drafting, accounting due diligence, "
        "sponsorship, and regulatory filings cost millions of rands, posing severe strain if the public share offer is undersubscribed."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="legislation", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Public Company: Prospectus and Compliance Costs",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="24_public_company_prospectus_and_legal_compliance_costs",
        misconception_tag="overlooking_the_multi_million_rand_compliance_and_listing_costs_of_public_companies",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


def gen_25_public_company_financial_disclosure_and_annual_audits(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_OWNERSHIP_BANK)

    prompt = (
        f"Under South African corporate governance and the Companies Act 71 of 2008:\n\n"
        f"What mandatory annual financial disclosure requirement is imposed on Public Companies ((Ltd)), and how does it affect competitive secrecy?"
    )

    correct = (
        "They must undergo an independent external audit and publish comprehensive audited annual financial statements publicly, "
        "which eliminates financial secrecy and allows competitors to scrutinize their profit margins, cost structures, and strategic investments."
    )
    distractors = [
        "They are permitted to keep all accounting books strictly secret from the public, tax authorities, and shareholders.",
        "They only need to report their finances once every twenty-five years directly to the United Nations.",
        "They must burn all transaction receipts at the end of each financial year to protect customer identities.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Public companies must file and publish audited annual financial statements and present them at the AGM. While this transparency protects "
        "investors and promotes market trust, it exposes sensitive operational margins and strategy to aggressive competitors."
    )

    svg = build_success_vs_failure_criteria_radar_svg(active_criteria="legislation", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Public Company: Mandatory Audits and Loss of Secrecy",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="25_public_company_financial_disclosure_and_annual_audits",
        misconception_tag="believing_public_companies_can_maintain_the_same_financial_secrecy_as_sole_traders",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=3,
    )


SUBSKILLS_01_25 = [
    ("01_meaning_and_concept_of_forms_of_ownership", gen_01_meaning_and_concept_of_forms_of_ownership),
    ("02_limited_vs_unlimited_liability", gen_02_limited_vs_unlimited_liability),
    ("03_legal_personality_and_perpetual_continuity", gen_03_legal_personality_and_perpetual_continuity),
    ("04_sole_trader_characteristics_and_legal_standing", gen_04_sole_trader_characteristics_and_legal_standing),
    ("05_sole_trader_capital_success_and_failure_factors", gen_05_sole_trader_capital_success_and_failure_factors),
    ("06_sole_trader_management_and_decision_speed", gen_06_sole_trader_management_and_decision_speed),
    ("07_sole_trader_taxation_and_profit_retention", gen_07_sole_trader_taxation_and_profit_retention),
    ("08_partnership_characteristics_and_partnership_agreement", gen_08_partnership_characteristics_and_partnership_agreement),
    ("09_partnership_joint_and_several_unlimited_liability", gen_09_partnership_joint_and_several_unlimited_liability),
    ("10_partnership_capital_pooling_and_borrowing_capacity", gen_10_partnership_capital_pooling_and_borrowing_capacity),
    ("11_partnership_management_specialization_vs_conflict", gen_11_partnership_management_specialization_vs_conflict),
    ("12_partnership_profit_division_and_taxation_implications", gen_12_partnership_profit_division_and_taxation_implications),
    ("13_close_corporation_characteristics_and_historical_status", gen_13_close_corporation_characteristics_and_historical_status),
    ("14_close_corporation_internal_management_and_member_interest", gen_14_close_corporation_internal_management_and_member_interest),
    ("15_private_company_pty_ltd_characteristics_and_name_suffix", gen_15_private_company_pty_ltd_characteristics_and_name_suffix),
    ("16_private_company_limited_liability_and_separate_entity", gen_16_private_company_limited_liability_and_separate_entity),
    ("17_private_company_capital_raising_via_private_equity", gen_17_private_company_capital_raising_via_private_equity),
    ("18_private_company_board_of_directors_and_specialized_management", gen_18_private_company_board_of_directors_and_specialized_management),
    ("19_private_company_corporate_taxation_and_dividends_tax", gen_19_private_company_corporate_taxation_and_dividends_tax),
    ("20_private_company_legal_requirements_and_audit_exemption", gen_20_private_company_legal_requirements_and_audit_exemption),
    ("21_public_company_ltd_characteristics_and_jse_listing", gen_21_public_company_ltd_characteristics_and_jse_listing),
    ("22_public_company_raising_large_scale_public_capital", gen_22_public_company_raising_large_scale_public_capital),
    ("23_public_company_separation_of_ownership_and_control", gen_23_public_company_separation_of_ownership_and_control),
    ("24_public_company_prospectus_and_legal_compliance_costs", gen_24_public_company_prospectus_and_legal_compliance_costs),
    ("25_public_company_financial_disclosure_and_annual_audits", gen_25_public_company_financial_disclosure_and_annual_audits),
]

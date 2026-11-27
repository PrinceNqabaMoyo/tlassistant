"""Grade 11 Business Studies Term 1 Topic 6: Benefits of a company over other forms of ownership.
Archetypes 01 to 25: Forms of Ownership Characteristics, Company Superiority Benefits, Formation Formalities, and MOI.

Complies strictly with:
- 6-Pillar Generator Contract
- Strict deterministic seed logic (seed-varied questions & vector SVGs)
- Pure deterministic Python
- Zero meta-curriculum phrasing
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .benefits_of_a_company_common import (
    ENTERPRISE_COMPANIES_BANK,
    build_capital_raising_hierarchy_svg,
    build_company_formation_workflow_svg,
    build_forms_of_ownership_comparison_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Subskills 01 - 25
# ---------------------------------------------------------------------------

def q01_forms_of_ownership_sole_proprietor_characteristics(seed: int) -> Dict[str, Any]:
    """01: Identifies and explains core characteristics of a sole proprietorship."""
    rng = random.Random(seed)
    subskill_id = "01_forms_of_ownership_sole_proprietor_characteristics"
    scenario = rng.choice(ENTERPRISE_COMPANIES_BANK)

    correct = "The business has no separate legal entity, and the sole owner carries unlimited personal liability for all commercial debts."
    distractors = [
        "The business is registered as an independent juristic person whose shares can be freely traded among immediate family members.",
        "The business requires a board of at least three executive directors and compulsory annual financial statement audits.",
        "The business maintains perpetual succession, continuing uninterrupted upon the founder's retirement or death.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['founder']} operates {scenario['current_name']} as a sole proprietorship in {scenario['city']}. "
        f"Which statement correctly defines the legal and operational characteristics of this sole proprietorship?"
    )
    explanation = (
        f"Under South African commercial law, a sole proprietorship lacks independent legal personality. "
        f"{scenario['founder']} and the enterprise are legally identical; thus, private personal assets remain "
        f"fully exposed to creditor attachments under unlimited personal liability."
    )
    hints = [
        "Consider whether a sole proprietorship has an independent legal personality separate from its owner.",
        "Think about who pays if the business defaults on debts—does the owner's personal estate get protected?",
        "A sole proprietorship cannot be sued separately from its owner; the owner is personally responsible for all debts.",
    ]
    misconceptions = [
        "confusing_sole_proprietor_with_juristic_company",
        "assuming_sole_owners_have_limited_liability",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q02_forms_of_ownership_partnership_characteristics(seed: int) -> Dict[str, Any]:
    """02: Identifies core legal and financial characteristics of a partnership."""
    rng = random.Random(seed)
    subskill_id = "02_forms_of_ownership_partnership_characteristics"
    scenario = rng.choice(ENTERPRISE_COMPANIES_BANK)

    correct = "Partners are jointly and severally liable for all contractual debts and obligations incurred by any partner in the course of business."
    distractors = [
        "A partnership is registered with the CIPC as a distinct corporate juristic person with perpetual succession.",
        "Partners enjoy limited liability, shielding their personal estates against wrongful acts or negligence of co-partners.",
        "A partnership can issue debentures and raise public equity capital through a published prospectus.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"In a professional partnership operating in South Africa, which legal principle governs the financial "
        f"responsibility of the partners for contractual business debts?"
    )
    explanation = (
        "Partnerships lack separate legal personality. South African partnership law dictates joint and several "
        "liability: each partner can be held liable for the entire debt of the partnership, and personal estates "
        "can be attached if business assets prove insufficient."
    )
    hints = [
        "Recall what 'jointly and severally liable' means in commercial law.",
        "Does a partnership exist as a separate legal entity from the individuals who signed the agreement?",
        "Creditors can claim the full business debt from any single partner's personal estate.",
    ]
    misconceptions = [
        "confusing_partnership_with_limited_liability_entities",
        "believing_partners_are_only_liable_for_their_own_ratio",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q03_forms_of_ownership_close_corporation_status(seed: int) -> Dict[str, Any]:
    """03: Analyzes legal status, membership limits, and post-2008 Companies Act rules for Close Corporations."""
    rng = random.Random(seed)
    subskill_id = "03_forms_of_ownership_close_corporation_status"

    correct = "New Close Corporations can no longer be formed under the Companies Act 71 of 2008, but existing CCs may continue trading with 1 to 10 natural persons."
    distractors = [
        "Close Corporations may have up to 50 members and can offer public membership interests on the JSE AltX exchange.",
        "The Companies Act 71 of 2008 automatically converted all existing CCs into public companies on 1 May 2011.",
        "Close Corporations lack independent legal personality and require a board of at least three executive directors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which statement correctly reflects the current legal standing of Close Corporations (CCs) under the "
        "Companies Act No. 71 of 2008 in South Africa?"
    )
    explanation = (
        "Since the commencement of the Companies Act 71 of 2008 on 1 May 2011, no new Close Corporations can be "
        "incorporated. However, existing CCs are legally permitted to continue trading under Act 69 of 1984, "
        "maintaining separate legal personality with a maximum limit of 10 natural members, or convert to a private company."
    )
    hints = [
        "Can an entrepreneur register a brand new CC at CIPC today?",
        "What is the maximum statutory member limit for an existing CC (under Close Corporations Act 69 of 1984)?",
        "No new CCs can be registered, but pre-existing ones can still operate with between 1 and 10 members.",
    ]
    misconceptions = [
        "believing_new_close_corporations_can_still_be_registered",
        "confusing_cc_membership_limit_with_private_company_rules",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q04_private_company_pty_ltd_characteristics(seed: int) -> Dict[str, Any]:
    """04: Evaluates characteristics, share restrictions, and governance of Private Companies (Pty Ltd)."""
    rng = random.Random(seed)
    subskill_id = "04_private_company_pty_ltd_characteristics"
    scenario = rng.choice(ENTERPRISE_COMPANIES_BANK)

    correct = "Restricts the transferability of its shares in its MOI, is prohibited from offering shares to the general public, and requires at least one director."
    distractors = [
        "Must offer its shares to the general public via a published prospectus and seat at least three independent directors.",
        "Exposes all shareholders to joint and several personal liability for operational liabilities and debt default.",
        "Has a statutory ceiling of 50 shareholders beyond which it must immediately convert to a partnership.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"If {scenario['founder']} incorporates {scenario['target_name']} as a private company, which statutory "
        f"characteristics will legally govern this form of ownership under the Companies Act?"
    )
    explanation = (
        "A private company (Pty Ltd) requires at least one director and one shareholder, with no statutory cap on "
        "shareholder numbers. Its Memorandum of Incorporation (MOI) must restrict the transfer of shares and "
        "strictly prohibit any offering of securities to the general public."
    )
    hints = [
        "Think about whether a (Pty) Ltd can sell shares openly on the Johannesburg Stock Exchange.",
        "How many directors does the Companies Act require at minimum for a private company?",
        "A private company restricts share transfers and cannot invite the public to buy shares.",
    ]
    misconceptions = [
        "thinking_private_companies_can_issue_shares_to_the_public",
        "believing_there_is_still_a_50_shareholder_limit_under_act_71_of_2008",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q05_public_company_ltd_characteristics(seed: int) -> Dict[str, Any]:
    """05: Analyzes public companies (Ltd), stock exchange listing, prospectus, and director minimums."""
    rng = random.Random(seed)
    subskill_id = "05_public_company_ltd_characteristics"

    correct = "May invite the general public to subscribe for shares via a registered prospectus, requires at least three directors, and ends with the suffix 'Ltd'."
    distractors = [
        "Restricts share transferability strictly to registered founding family members and ends with the suffix 'Inc'.",
        "Is exempted from appointing an auditor or audit committee, regardless of public interest score.",
        "Requires only one director and is legally prohibited from raising capital through debentures.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which set of characteristics distinguishes a Public Company (Ltd) from a Private Company under the "
        "Companies Act No. 71 of 2008?"
    )
    explanation = (
        "A public company uses the suffix 'Ltd', must have at least three directors, must appoint an independent auditor "
        "and audit committee, and is authorized to offer shares and debentures to the public through a registered prospectus."
    )
    hints = [
        "What suffix must appear at the end of a public company's name?",
        "How many directors are required at minimum for a public company?",
        "Public companies can raise capital from the public and must have at least three directors.",
    ]
    misconceptions = [
        "confusing_public_company_ltd_with_state_owned_soc",
        "believing_public_companies_can_restrict_share_transfers",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q06_personal_liability_company_inc_characteristics(seed: int) -> Dict[str, Any]:
    """06: Examines Personal Liability Companies (Inc.) used by chartered professionals."""
    rng = random.Random(seed)
    subskill_id = "06_personal_liability_company_inc_characteristics"
    scenario = ENTERPRISE_COMPANIES_BANK[1]  # Law firm scenario

    correct = "Directors and past directors are jointly and severally liable with the company for all debts contracted during their periods of office, using the suffix 'Inc.'."
    distractors = [
        "Shareholders and directors enjoy absolute limited liability shielding them from all claims of professional negligence.",
        "The company is owned directly by municipal government entities and trades under the suffix 'SOC Ltd'.",
        "The company can issue a public prospectus and trade securities on the JSE main board.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['founder']} practice law under {scenario['target_name']}. Under the Companies Act, what is the "
        f"defining legal liability rule that distinguishes a Personal Liability Company (Inc.) from a standard Private Company?"
    )
    explanation = (
        "In a Personal Liability Company (suffix 'Inc.' or 'Incorporated'), the company has separate legal personality "
        "and perpetual continuity, but current and former directors remain jointly and severally liable together with the "
        "company for debts contracted during their tenure. This structure accommodates professional regulatory standards."
    )
    hints = [
        "Notice the term 'Personal Liability' in the company classification.",
        "Why do professions like attorneys and auditors use an Inc. rather than a standard (Pty) Ltd?",
        "Directors of an Inc. are personally liable for company debts contracted during their term of office.",
    ]
    misconceptions = [
        "assuming_inc_directors_have_limited_liability_like_pty_ltd",
        "confusing_personal_liability_companies_with_unregistered_partnerships",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q07_state_owned_company_soc_ltd_characteristics(seed: int) -> Dict[str, Any]:
    """07: Evaluates State-Owned Companies (SOC Ltd), governance, public mandates, and state shareholding."""
    rng = random.Random(seed)
    subskill_id = "07_state_owned_company_soc_ltd_characteristics"

    correct = "The government or state department is the sole or major shareholder to deliver strategic public infrastructure or socio-economic services."
    distractors = [
        "The enterprise is an informal voluntary club that cannot own immovable assets or enter into commercial contracts.",
        "The enterprise distributes 100% of its untaxed revenues as cash dividends directly to private individual investors.",
        "The enterprise is restricted to a maximum of 10 natural members and operates under Act 69 of 1984.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which statement correctly defines a State-Owned Company (SOC Ltd) under South African commercial legislation?"
    )
    explanation = (
        "A State-Owned Company (SOC Ltd) is incorporated under the Companies Act where the government (national, "
        "provincial, or municipal) is the majority or sole shareholder, structured to provide essential public services "
        "(such as electricity, transport, or water) while operating as a corporate juristic person."
    )
    hints = [
        "What does the acronym 'SOC' represent?",
        "Who is the primary shareholder in entities like Eskom SOC Ltd or Transnet SOC Ltd?",
        "The state or a government department holds the controlling shareholding to provide essential infrastructure.",
    ]
    misconceptions = [
        "confusing_state_owned_companies_with_private_companies",
        "believing_soc_entities_have_no_statutory_reporting_duties",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q08_non_profit_company_npc_characteristics(seed: int) -> Dict[str, Any]:
    """08: Analyzes Non-Profit Companies (NPC), public benefit objects, asset locks, and dividend prohibitions."""
    rng = random.Random(seed)
    subskill_id = "08_non_profit_company_npc_characteristics"
    scenario = ENTERPRISE_COMPANIES_BANK[4]  # Non-profit scenario

    correct = "Incorporated for a public benefit or cultural/social objective, and all income and assets must be applied exclusively towards its stated objects with zero profit distribution to members."
    distractors = [
        "Permitted to distribute up to 50% of annual net surplus as cash dividend payouts to founding directors.",
        "Exempted from registering an MOI or lodging annual administrative returns with the CIPC.",
        "Dissolves automatically whenever any founding director resigns or passes away.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['founder']} establishes {scenario['target_name']}. What statutory restriction applies to "
        f"the net income and accumulated assets of a Non-Profit Company (NPC)?"
    )
    explanation = (
        "Under Schedule 1 of the Companies Act 71 of 2008, a Non-Profit Company (NPC) may generate a financial "
        "surplus, but it is strictly prohibited from distributing any dividends or capital gains to its members, "
        "directors, or incorporators. All funds must advance its stated public benefit or cultural objectives."
    )
    hints = [
        "Can a Non-Profit Company pay dividend cheques to its directors or members?",
        "What happens to surplus funds in an NPC at year-end?",
        "All revenue must be reinvested into its public benefit purpose; zero dividends are allowed.",
    ]
    misconceptions = [
        "believing_npcs_cannot_earn_any_revenue_or_surplus",
        "thinking_npc_members_can_share_in_liquidation_proceeds",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q09_company_benefit_legal_personality(seed: int) -> Dict[str, Any]:
    """09: Explains the primary benefit of separate juristic legal personality."""
    rng = random.Random(seed)
    subskill_id = "09_company_benefit_legal_personality"
    scenario = rng.choice(ENTERPRISE_COMPANIES_BANK)

    correct = "The company exists as a distinct legal persona capable of owning property, signing binding contracts, and suing or being sued in its own name."
    distractors = [
        "The founding owner personally owns all corporate machinery and assumes personal liability for company office leases.",
        "The company is legally inseparable from its largest shareholder for all civil and criminal proceedings.",
        "The company avoids having to register with the South African Revenue Service (SARS) or open commercial bank accounts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"When {scenario['founder']} converts {scenario['current_name']} into {scenario['target_name']}, the entity "
        f"acquires 'separate legal personality'. What does this fundamental benefit mean in commercial practice?"
    )
    explanation = (
        "Separate juristic personality establishes an independent legal identity for the company. The company can own "
        "fixed property, execute commercial debt contracts, open bank accounts, and litigate in its own name, completely "
        "distinct from the personal estates and identities of its shareholders."
    )
    hints = [
        "Think of the legal person: who signs commercial contracts in a registered company?",
        "Are company assets owned by the individual shareholder or by the corporate juristic entity?",
        "The company is recognized in law as an independent legal person separate from its shareholders.",
    ]
    misconceptions = [
        "assuming_shareholders_own_company_assets_directly",
        "confusing_juristic_personality_with_individual_human_capacity",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q10_company_benefit_limited_liability(seed: int) -> Dict[str, Any]:
    """10: Evaluates limited liability and the protection of shareholder private estates."""
    rng = random.Random(seed)
    subskill_id = "10_company_benefit_limited_liability"
    scenario = ENTERPRISE_COMPANIES_BANK[0]

    correct = "Shareholders risk losing only the capital amount they invested in purchasing shares, shielding their private homes and personal savings from company creditors."
    distractors = [
        "Shareholders must forfeit their primary residential properties to settle commercial supplier claims if the business becomes insolvent.",
        "Shareholders remain jointly liable for all bank overdrafts taken out by directors without their express knowledge.",
        "Limited liability eliminates all commercial risk, guaranteeing investors a fixed minimum annual dividend return.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['founder']} expresses concern regarding {scenario['liability_risk']}. How does establishing a "
        f"private company with 'limited liability' resolve this concern for the shareholders?"
    )
    explanation = (
        "Limited liability legally restricts an investor's financial risk to the value of the shares they subscribed "
        "for or purchased. Creditors of an insolvent company cannot attach the private homes, personal vehicles, or "
        "private bank accounts of shareholders to recover unpaid company debts."
    )
    hints = [
        "What is the maximum amount an equity shareholder can lose if the company is liquidated?",
        "Can business creditors take away a shareholder's personal house in a standard limited company?",
        "Shareholders can only lose the capital they actually invested in company shares.",
    ]
    misconceptions = [
        "believing_limited_liability_means_creditors_can_attach_shareholder_personal_homes",
        "confusing_limited_liability_with_unlimited_personal_liability",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q11_company_benefit_capital_raising_capacity(seed: int) -> Dict[str, Any]:
    """11: Analyzes the capital raising capacity of companies versus unincorporated entities."""
    rng = random.Random(seed)
    subskill_id = "11_company_benefit_capital_raising_capacity"
    scenario = ENTERPRISE_COMPANIES_BANK[2]  # BioHealth public company scenario

    correct = "Companies can raise extensive equity capital by issuing shares to numerous private investors or the public, and borrow via institutional debentures without personal mortgage pledges."
    distractors = [
        "Companies are statutorily restricted to borrowing solely from personal family savings accounts.",
        "Companies cannot issue shares or debentures and must rely exclusively on informal micro-lenders.",
        "Unincorporated sole proprietors possess superior capital capacity because banks do not require loan collateral from them.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['founder']} require {scenario['capital_need']}. Why do companies possess a decisive "
        f"capital-raising advantage over sole proprietorships and partnerships?"
    )
    explanation = (
        "Companies can issue different classes of shares to large numbers of investors (or the broader investing "
        "public in a public company) and issue long-term debentures. This unlocks vast institutional capital reserves "
        "that far exceed the borrowing capacity of a single owner or small group of partners."
    )
    hints = [
        "How do public companies raise tens of millions of rands on financial markets?",
        "Can a sole trader issue corporate shares or debentures to thousands of investors?",
        "Companies can divide equity into millions of shares and sell them to numerous investors.",
    ]
    misconceptions = [
        "assuming_sole_traders_have_equal_access_to_institutional_capital_markets",
        "confusing_debentures_with_personal_overdraft_facilities",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_capital_raising_hierarchy_svg(seed), "diagram_role": "context"},
    )


def q12_company_benefit_continuity_of_existence(seed: int) -> Dict[str, Any]:
    """12: Explains perpetual succession and corporate continuity across ownership changes."""
    rng = random.Random(seed)
    subskill_id = "12_company_benefit_continuity_of_existence"
    scenario = rng.choice(ENTERPRISE_COMPANIES_BANK)

    correct = "The company maintains perpetual succession, meaning changes in shareholders through retirement, death, or insolvency do not terminate the corporate entity."
    distractors = [
        "The company must immediately liquidate its entire operating asset base whenever any shareholder sells their shares.",
        "The company's CIPC registration lapses automatically upon the retirement of any founding employee.",
        "The company can only continue trading if all original founding shareholders remain alive and actively employed.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"Why is 'continuity of existence' (perpetual succession) considered a major strategic advantage when "
        f"forming {scenario['target_name']} compared to an unincorporated partnership?"
    )
    explanation = (
        "Unlike partnerships (which legally dissolve when a partner retires, dies, or is declared insolvent), a registered "
        "company possesses perpetual succession. The company continues to exist indefinitely regardless of changes in "
        "shareholder ownership or director appointments until formally wound up or deregistered."
    )
    hints = [
        "What happens to a partnership contract when one partner passes away?",
        "Does a company close down if one of its 1 000 shareholders sells their shares?",
        "A company's legal existence is independent of the life or health of its individual owners.",
    ]
    misconceptions = [
        "thinking_companies_dissolve_upon_a_shareholders_death",
        "believing_partnerships_have_automatic_perpetual_continuity",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q13_company_benefit_separation_ownership_and_management(seed: int) -> Dict[str, Any]:
    """13: Evaluates the separation between shareholder ownership and professional director management."""
    rng = random.Random(seed)
    subskill_id = "13_company_benefit_separation_ownership_and_management"
    scenario = rng.choice(ENTERPRISE_COMPANIES_BANK)

    correct = "Shareholders elect a competent Board of Directors with specialized executive skills to manage operations, allowing owners to invest without handling daily technical duties."
    distractors = [
        "Every individual shareholder is legally required to work full-time on the factory floor and supervise daily logistics.",
        "Directors are legally prohibited from managing company finances, requiring shareholders to vote daily on routine supplier invoices.",
        "The separation of ownership and management prevents companies from ever hiring qualified technical specialists.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"How does the statutory separation between ownership (shareholders) and management (Board of Directors) "
        f"benefit the operational growth of {scenario['target_name']}?"
    )
    explanation = (
        "In a company, shareholders do not need technical operational expertise; they appoint skilled, experienced "
        "executive and non-executive directors to steer strategy and daily operations. This professional management "
        "structure enhances operational competence and scalability."
    )
    hints = [
        "Who makes high-level operational decisions in a large registered company?",
        "Do shareholders have to run the company day-to-day, or do they elect directors?",
        "Shareholders delegate operational governance to a professional board of directors.",
    ]
    misconceptions = [
        "believing_every_shareholder_must_personally_manage_daily_operations",
        "confusing_directors_responsibilities_with_shareholder_voting_rights",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q14_company_benefit_transferability_of_shares(seed: int) -> Dict[str, Any]:
    """14: Contrasts transferability of shares in public and private companies with partnership interest transfers."""
    rng = random.Random(seed)
    subskill_id = "14_company_benefit_transferability_of_shares"

    correct = "Public company shares can be traded freely and rapidly on open stock markets (such as the JSE) without requiring the dissolution of the enterprise."
    distractors = [
        "Public company shares can only be transferred if 100% of national citizens provide written notarized consent.",
        "Partnership interests are legally more liquid than public company shares because they require zero documentation.",
        "Transferring private company shares requires national parliamentary approval under the Companies Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Why does the transferability of equity shares represent a superior investment benefit in public companies "
        "compared to member interests in partnerships?"
    )
    explanation = (
        "Public company shares are highly liquid securities traded on established exchanges (such as the JSE) without "
        "disrupting company operations or requiring the firm's dissolution. In a partnership, a partner cannot transfer "
        "their interest without dissolving the partnership or obtaining unanimous consent from all other partners."
    )
    hints = [
        "Can an investor sell JSE shares in minutes through a registered broker?",
        "What happens if one partner wants to sell their partnership share to an outside stranger?",
        "Public company shares can be bought and sold freely on the stock exchange.",
    ]
    misconceptions = [
        "thinking_public_company_shares_cannot_be_sold_without_dissolving_the_firm",
        "confusing_private_company_share_restrictions_with_public_company_liquidity",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q15_company_benefit_profit_sharing_via_dividends(seed: int) -> Dict[str, Any]:
    """15: Analyzes dividend distribution mechanics in proportion to shareholding."""
    rng = random.Random(seed)
    subskill_id = "15_company_benefit_profit_sharing_via_dividends"
    scenario = rng.choice(ENTERPRISE_COMPANIES_BANK)

    correct = "Profits distributed to owners are allocated as declared dividends directly in proportion to the number and class of shares held by each shareholder."
    distractors = [
        "Profits must be divided equally among all employees regardless of whether they own equity shares.",
        "Profits in a company are confiscated entirely by the municipality with zero returns to investors.",
        "Dividends must be distributed based solely on the physical age of the shareholder rather than share ownership.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"When {scenario['target_name']} declares an annual profit distribution, on what basis are dividend payouts "
        f"statutorily allocated among its equity investors?"
    )
    explanation = (
        "In a profit company, distributed returns take the form of dividends declared by the Board of Directors "
        "(subject to satisfying the solvency and liquidity tests). Each shareholder receives dividends strictly in "
        "proportion to the number and class of shares they own."
    )
    hints = [
        "What term describes a company's profit payout to its shareholders?",
        "If Investor A owns 1 000 shares and Investor B owns 10 000 shares, who receives a larger payout?",
        "Dividends are distributed in proportion to the quantity of shares held.",
    ]
    misconceptions = [
        "assuming_all_shareholders_receive_identical_dividend_amounts_regardless_of_shares",
        "confusing_dividends_with_salary_remuneration",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q16_company_benefit_taxation_allowances_and_deductions(seed: int) -> Dict[str, Any]:
    """16: Explains corporate tax benefits, flat corporate tax rate, rebates, and deductible operational expenses."""
    rng = random.Random(seed)
    subskill_id = "16_company_benefit_taxation_allowances_and_deductions"

    correct = "Companies are taxed at a flat corporate tax rate and can claim extensive tax-deductible operational expenses, capital allowances, and rebates for approved social responsibility initiatives."
    distractors = [
        "Companies are exempt from paying any corporate tax or submitting annual returns to SARS.",
        "Sole proprietorships enjoy lower corporate tax rates because their income is taxed on personal progressive brackets reaching up to 45%.",
        "Companies cannot deduct employee salaries, rental fees, or machinery depreciation from their taxable income.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What taxation advantage does an incorporated company enjoy under South African tax legislation compared "
        "to a high-earning sole proprietor?"
    )
    explanation = (
        "Companies pay corporate income tax at a fixed statutory rate rather than progressive individual income tax "
        "brackets (which escalate up to 45%). Furthermore, companies can deduct legitimate operational expenses, "
        "capital depreciation allowances, and claim rebates for accredited socio-economic development contributions."
    )
    hints = [
        "How is individual personal income taxed compared to company corporate profits?",
        "Can companies deduct expenses like business equipment, employee salaries, and commercial rent?",
        "Companies pay a flat corporate tax rate and qualify for deductions and corporate allowances.",
    ]
    misconceptions = [
        "believing_companies_pay_no_tax_at_all",
        "thinking_high_earning_sole_traders_pay_less_tax_than_flat_rate_companies",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_capital_raising_hierarchy_svg(seed), "diagram_role": "context"},
    )


def q17_company_challenge_complex_expensive_formation(seed: int) -> Dict[str, Any]:
    """17: Evaluates formation challenges: registration costs, legal formalities, and CIPC filing requirements."""
    rng = random.Random(seed)
    subskill_id = "17_company_challenge_complex_expensive_formation"
    scenario = rng.choice(ENTERPRISE_COMPANIES_BANK)

    correct = "Establishing a company involves complex legal drafting of the MOI, statutory CIPC filing fees, and administrative registration formalities not required for sole traders."
    distractors = [
        "Establishing a company is completely free of charge and takes place automatically without any documentation.",
        "Sole proprietorships require more expensive constitutional drafting and attorney filings than public companies.",
        "Companies can only be formed if approved by a national referendum of registered voters.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"When {scenario['founder']} considers forming {scenario['target_name']}, what formation challenge arises "
        f"that does not exist when starting a sole proprietorship?"
    )
    explanation = (
        "A sole trader can commence trading immediately with zero formation formalities. Incorporating a company "
        "requires drafting a Memorandum of Incorporation (MOI), lodging formal Notice of Incorporation with the CIPC, "
        "reserving an approved name, and paying statutory legal and administrative registration fees."
    )
    hints = [
        "Does a sole trader need to register an MOI with the CIPC before opening their shop?",
        "What legal documents and costs are involved in formal corporate incorporation?",
        "Companies require formal incorporation documents, CIPC fees, and regulatory filings.",
    ]
    misconceptions = [
        "assuming_sole_traders_face_the_same_administrative_cipc_hurdles_as_companies",
        "believing_company_formation_involves_zero_legal_costs",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_company_formation_workflow_svg(seed), "diagram_role": "context"},
    )


def q18_company_challenge_agency_problem_and_conflict(seed: int) -> Dict[str, Any]:
    """18: Analyzes the agency problem, conflicting director vs shareholder interests, and governance friction."""
    rng = random.Random(seed)
    subskill_id = "18_company_challenge_agency_problem_and_conflict"

    correct = "Conflict of interest may arise between shareholders seeking maximum dividends and directors prioritizing executive remuneration or aggressive corporate expansion."
    distractors = [
        "Directors are legally forced to surrender all their personal property to shareholders each month.",
        "Shareholders always agree unanimously on all daily pricing decisions, eliminating all internal disputes.",
        "The agency problem only occurs in sole proprietorships where the owner disagrees with themselves.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "In corporate governance, what operational challenge arises from the 'agency relationship' between "
        "company shareholders and executive directors?"
    )
    explanation = (
        "The agency problem emerges because directors (the agents) may pursue personal interests (such as excessive "
        "remuneration, prestige projects, or risk aversion) that diverge from the wealth maximization goals of the "
        "shareholders (the principals), creating internal conflict and monitoring costs."
    )
    hints = [
        "Who owns the company versus who runs it on a day-to-day basis?",
        "Can directors have personal goals that conflict with shareholder dividend expectations?",
        "Directors may prioritize executive bonuses or empire-building over shareholder dividend returns.",
    ]
    misconceptions = [
        "assuming_directors_and_shareholders_always_have_identical_financial_incentives",
        "confusing_the_agency_problem_with_customer_supplier_disputes",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q19_company_challenge_public_disclosure_and_auditing(seed: int) -> Dict[str, Any]:
    """19: Evaluates auditing costs, public financial disclosure, and loss of commercial secrecy in public companies."""
    rng = random.Random(seed)
    subskill_id = "19_company_challenge_public_disclosure_and_auditing"

    correct = "Public companies must publish audited financial statements, incurring substantial audit fees and exposing sensitive financial data to competitors."
    distractors = [
        "Public companies are exempted from preparing balance sheets or disclosing executive compensation.",
        "Sole proprietorships are required by law to publish their audited ledgers in national newspapers.",
        "Public financial audits are performed free of charge by volunteer community committees.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Why is mandatory annual financial auditing and public disclosure considered a major operational challenge "
        "for a Public Company (Ltd)?"
    )
    explanation = (
        "The Companies Act mandates that public companies undergo comprehensive annual independent audits, costing "
        "millions of rands in professional accounting fees. Furthermore, public release of annual financial statements "
        "reveals gross margins, debt levels, and profitability to commercial competitors."
    )
    hints = [
        "Does a sole proprietor have to publish their profit figures for competitors to read?",
        "What expenses are incurred when hiring external chartered accounting auditing firms?",
        "Independent audits are costly, and published statements expose financial details to competitors.",
    ]
    misconceptions = [
        "thinking_private_sole_traders_must_publish_audited_financials_to_the_public",
        "believing_independent_audits_incur_no_financial_cost_to_companies",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_forms_of_ownership_comparison_svg(seed), "diagram_role": "context"},
    )


def q20_company_challenge_taxation_burdens(seed: int) -> Dict[str, Any]:
    """20: Analyzes corporate taxation burdens, dividends withholding tax, and compliance overhead."""
    rng = random.Random(seed)
    subskill_id = "20_company_challenge_taxation_burdens"

    correct = "Companies are subject to corporate income tax on taxable company profits, and shareholders are subject to Dividends Withholding Tax on distributions."
    distractors = [
        "Companies pay zero tax on profits, and shareholders receive 100% tax-free income on all payouts.",
        "Sole proprietors pay corporate tax, capital gains tax, and dividends tax on their personal drawings.",
        "SARS allows companies to set their own voluntary tax rates at annual general meetings.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What taxation challenge do companies face regarding company profits and subsequent dividend distributions "
        "to equity shareholders?"
    )
    explanation = (
        "Companies face dual tax exposure: the company pays corporate income tax (CIT) on its taxable profits, "
        "and when the remaining net profits are distributed to shareholders as dividends, Dividends Withholding Tax (DWT) "
        "is levied, requiring rigorous SARS compliance and accounting administration."
    )
    hints = [
        "What tax does the company pay on its net profit before distributing dividends?",
        "What tax is deducted when a shareholder receives a dividend payout?",
        "Company profits are taxed at corporate rates, and distributed dividends face withholding tax.",
    ]
    misconceptions = [
        "confusing_dividends_withholding_tax_with_personal_vat_payments",
        "believing_company_profits_are_never_subject_to_corporate_tax",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_capital_raising_hierarchy_svg(seed), "diagram_role": "context"},
    )


def q21_company_challenge_strict_regulatory_compliance(seed: int) -> Dict[str, Any]:
    """21: Evaluates regulatory compliance: King IV, CIPC annual returns, solvency and liquidity tests."""
    rng = random.Random(seed)
    subskill_id = "21_company_challenge_strict_regulatory_compliance"

    correct = "Companies must adhere to strict regulatory mandates, including the solvency and liquidity tests before distributions, filing CIPC annual returns, and maintaining statutory registers."
    distractors = [
        "Companies are entirely exempt from maintaining shareholder records or registering with the CIPC.",
        "Sole proprietors must satisfy the statutory Solvency and Liquidity Test before drawing pocket money.",
        "The Companies Act permits company directors to distribute assets even if the company is completely bankrupt.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Under Section 4 of the Companies Act 71 of 2008, what strict regulatory compliance test must directors "
        "formally satisfy before authorizing any dividend distribution or share repurchase?"
    )
    explanation = (
        "Before making any distribution, the Board of Directors must formally apply and satisfy the Solvency and "
        "Liquidity Test: verifying that the company's assets equal or exceed its liabilities (solvency) and that the "
        "company will be able to pay its debts as they become due in the ordinary course of business for the next 12 months (liquidity)."
    )
    hints = [
        "What two financial conditions make up the test under Section 4 of the Companies Act?",
        "Can a company pay dividends if it cannot pay its monthly supplier debts?",
        "Directors must verify that assets exceed liabilities and that the company can pay debts for the next 12 months.",
    ]
    misconceptions = [
        "assuming_directors_can_distribute_dividends_at_will_regardless_of_solvency",
        "confusing_the_solvency_test_with_a_simple_bank_balance_check",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_company_formation_workflow_svg(seed), "diagram_role": "context"},
    )


def q22_company_formation_procedure_step_by_step(seed: int) -> Dict[str, Any]:
    """22: Identifies the sequential statutory procedure for company formation."""
    rng = random.Random(seed)
    subskill_id = "22_company_formation_procedure_step_by_step"

    correct = "Name reservation at CIPC -> Draft Memorandum of Incorporation (MOI) -> File Notice of Incorporation with prescribed fee -> Obtain CIPC Registration Certificate."
    distractors = [
        "Issue public prospectus on street corners -> Open commercial bank account -> Announce business name on social media.",
        "Register for personal tax -> Appoint non-executive directors -> Dissolve founding partnership -> Trade without registration.",
        "Obtain national parliament approval -> Submit municipal water bill -> Elect chief executive officer.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What is the correct sequential procedure for incorporating a new company under the Companies Act "
        "No. 71 of 2008 in South Africa?"
    )
    explanation = (
        "The statutory procedure follows a clear sequence: (1) Reserve an original company name at CIPC, (2) Draft the "
        "Memorandum of Incorporation (MOI), (3) File the Notice of Incorporation (Form CoR 14.1) and pay prescribed fees, "
        "and (4) Receive the CIPC Registration Certificate confirming legal juristic personality."
    )
    hints = [
        "What must happen first: reserving a name or drafting the MOI?",
        "When does the company legally become a juristic person?",
        "Name reservation comes first, followed by drafting the MOI, lodging the Notice of Incorporation, and receiving the CIPC Certificate.",
    ]
    misconceptions = [
        "thinking_companies_can_issue_a_public_prospectus_before_incorporation",
        "believing_a_registration_certificate_is_issued_before_lodging_the_moi",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_company_formation_workflow_svg(seed), "diagram_role": "context"},
    )


def q23_company_naming_legal_requirements(seed: int) -> Dict[str, Any]:
    """23: Analyzes statutory naming requirements, name reservation period, and prohibition of misleading names."""
    rng = random.Random(seed)
    subskill_id = "23_company_naming_legal_requirements"

    correct = "The name must be original and not misleading, can be reserved at CIPC for up to six months, and must not incite violence or hatred."
    distractors = [
        "A company name may freely duplicate existing registered trademarks as long as the founder pays a municipal fee.",
        "Name reservation at CIPC is permanent and never expires even if the company never completes registration.",
        "Companies are legally permitted to use offensive words promoting discrimination provided shareholders agree.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which statutory legal requirement applies to the proposed name of a company when registering at the CIPC?"
    )
    explanation = (
        "Under the Companies Act, a company name must be original, distinct from existing registered entities, and not "
        "calculated to mislead the public. It can be reserved for up to 6 months. Names that incite violence, hatred, or "
        "promote unfair discrimination are strictly prohibited."
    )
    hints = [
        "How long can a company name reservation be held before it lapses?",
        "Can a new business register the exact same name as an established competitor?",
        "The name must be original, not misleading, and can be reserved for up to six months.",
    ]
    misconceptions = [
        "believing_name_reservations_last_forever_without_registration",
        "assuming_companies_can_copy_competitor_names_freely",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_company_formation_workflow_svg(seed), "diagram_role": "context"},
    )


def q24_company_name_suffixes_classification(seed: int) -> Dict[str, Any]:
    """24: Classifies mandatory statutory suffixes: (Pty) Ltd, Ltd, Inc, SOC Ltd, NPC."""
    rng = random.Random(seed)
    subskill_id = "24_company_name_suffixes_classification"

    pairs = [
        ("Private Company", "Proprietary Limited or (Pty) Ltd"),
        ("Public Company", "Limited or Ltd"),
        ("Personal Liability Company", "Incorporated or Inc."),
        ("State-Owned Company", "SOC Ltd"),
        ("Non-Profit Company", "NPC"),
    ]
    target_type, target_suffix = rng.choice(pairs)

    other_suffixes = [s for _, s in pairs if s != target_suffix]
    distractors = rng.sample(other_suffixes, 3)

    options = [target_suffix] + distractors
    rng.shuffle(options)

    q_text = (
        f"Under South African company law, what mandatory statutory abbreviation or suffix must appear at the end "
        f"of a registered {target_type}'s official name?"
    )
    explanation = (
        f"Under the Companies Act No. 71 of 2008, each company type must indicate its legal structure through its suffix. "
        f"A {target_type} must officially terminate its corporate name with '{target_suffix}'."
    )
    hints = [
        f"Recall the legal suffix used specifically for a {target_type}.",
        "Look closely at the standard abbreviations registered at CIPC.",
        f"The official suffix for a {target_type} is {target_suffix}.",
    ]
    misconceptions = [
        "confusing_public_ltd_with_private_pty_ltd_suffixes",
        "confusing_personal_liability_inc_with_npc",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=target_suffix,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_company_formation_workflow_svg(seed), "diagram_role": "context"},
    )


def q25_memorandum_of_incorporation_moi_nature_and_role(seed: int) -> Dict[str, Any]:
    """25: Analyzes the nature and constitutional role of the Memorandum of Incorporation (MOI)."""
    rng = random.Random(seed)
    subskill_id = "25_memorandum_of_incorporation_moi_nature_and_role"

    correct = "The MOI serves as the company's constitution, setting out the rights, duties, and responsibilities of shareholders and directors."
    distractors = [
        "The MOI is an informal advertisement leaflet distributed to consumers to announce retail product discounts.",
        "The MOI is a confidential receipt issued by SARS after annual corporate tax has been paid.",
        "The MOI is a temporary temporary permit that expires 30 days after the company begins trading.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What is the fundamental nature and legal purpose of the Memorandum of Incorporation (MOI) in a company?"
    )
    explanation = (
        "The Memorandum of Incorporation (MOI) serves as the supreme constitutional document of a company. It establishes "
        "the legal framework, specifying company objectives, authorized share capital, director authority and restrictions, "
        "shareholder voting procedures, and governance rules."
    )
    hints = [
        "What document serves as the internal 'constitution' of a company?",
        "Does the MOI define the powers and restrictions of the board of directors?",
        "The MOI functions as the constitution of the company, setting out rights, duties, and operational rules.",
    ]
    misconceptions = [
        "confusing_the_moi_with_a_sales_prospectus",
        "believing_the_moi_is_merely_an_informal_internal_memo",
    ]

    return make_6pillar_question(
        subskill_id=subskill_id,
        question_text=q_text,
        options=options,
        correct_answer=correct,
        explanation=explanation,
        hints=hints,
        misconception_tags=misconceptions,
        diagram_spec={"kind": "inline_svg", "svg": build_company_formation_workflow_svg(seed), "diagram_role": "context"},
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_forms_of_ownership_sole_proprietor_characteristics": q01_forms_of_ownership_sole_proprietor_characteristics,
    "02_forms_of_ownership_partnership_characteristics": q02_forms_of_ownership_partnership_characteristics,
    "03_forms_of_ownership_close_corporation_status": q03_forms_of_ownership_close_corporation_status,
    "04_private_company_pty_ltd_characteristics": q04_private_company_pty_ltd_characteristics,
    "05_public_company_ltd_characteristics": q05_public_company_ltd_characteristics,
    "06_personal_liability_company_inc_characteristics": q06_personal_liability_company_inc_characteristics,
    "07_state_owned_company_soc_ltd_characteristics": q07_state_owned_company_soc_ltd_characteristics,
    "08_non_profit_company_npc_characteristics": q08_non_profit_company_npc_characteristics,
    "09_company_benefit_legal_personality": q09_company_benefit_legal_personality,
    "10_company_benefit_limited_liability": q10_company_benefit_limited_liability,
    "11_company_benefit_capital_raising_capacity": q11_company_benefit_capital_raising_capacity,
    "12_company_benefit_continuity_of_existence": q12_company_benefit_continuity_of_existence,
    "13_company_benefit_separation_ownership_and_management": q13_company_benefit_separation_ownership_and_management,
    "14_company_benefit_transferability_of_shares": q14_company_benefit_transferability_of_shares,
    "15_company_benefit_profit_sharing_via_dividends": q15_company_benefit_profit_sharing_via_dividends,
    "16_company_benefit_taxation_allowances_and_deductions": q16_company_benefit_taxation_allowances_and_deductions,
    "17_company_challenge_complex_expensive_formation": q17_company_challenge_complex_expensive_formation,
    "18_company_challenge_agency_problem_and_conflict": q18_company_challenge_agency_problem_and_conflict,
    "19_company_challenge_public_disclosure_and_auditing": q19_company_challenge_public_disclosure_and_auditing,
    "20_company_challenge_taxation_burdens": q20_company_challenge_taxation_burdens,
    "21_company_challenge_strict_regulatory_compliance": q21_company_challenge_strict_regulatory_compliance,
    "22_company_formation_procedure_step_by_step": q22_company_formation_procedure_step_by_step,
    "23_company_naming_legal_requirements": q23_company_naming_legal_requirements,
    "24_company_name_suffixes_classification": q24_company_name_suffixes_classification,
    "25_memorandum_of_incorporation_moi_nature_and_role": q25_memorandum_of_incorporation_moi_nature_and_role,
}

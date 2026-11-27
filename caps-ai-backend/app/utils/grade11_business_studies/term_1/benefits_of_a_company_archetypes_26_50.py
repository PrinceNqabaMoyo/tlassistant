"""Grade 11 Business Studies Term 1 Topic 6: Benefits of a company over other forms of ownership.
Archetypes 26 to 50: MOI, Notice of Incorporation, Prospectus, Comparative Analysis, Governance & Synthesis.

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
# Subskills 26 - 50
# ---------------------------------------------------------------------------

def q26_memorandum_of_incorporation_moi_compulsory_aspects(seed: int) -> Dict[str, Any]:
    """26: Evaluates compulsory aspects that must be detailed in the Memorandum of Incorporation (MOI)."""
    rng = random.Random(seed)
    subskill_id = "26_memorandum_of_incorporation_moi_compulsory_aspects"

    correct = "Name and nature of company, authorized share capital and classes of securities, director numbers and powers, and shareholder meeting procedures."
    distractors = [
        "Weekly cafeteria menu prices, personal home mortgage details of employees, and informal supplier delivery notes.",
        "A list of political donations made by individual staff members and personal social media passwords.",
        "Monthly retail grocery prices and municipal electricity meter readings.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Under the Companies Act No. 71 of 2008, which essential governance aspects must be formally set out in a "
        "company's Memorandum of Incorporation (MOI)?"
    )
    explanation = (
        "The MOI is the constitution of the company. It must specify the company's official name, main objectives, "
        "authorized share capital, classes and rights of securities, number of directors, extent of director powers "
        "and restrictions, and procedures for holding shareholder meetings and voting."
    )
    hints = [
        "What fundamental governance rules must every corporate constitution contain?",
        "Does the MOI govern shares, directors, and shareholder voting rights?",
        "The MOI specifies the company name, share capital, classes of securities, and director powers.",
    ]
    misconceptions = [
        "confusing_the_moi_with_informal_internal_code_of_conduct_pamphlets",
        "believing_the_moi_does_not_regulate_director_authority",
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


def q27_notice_of_incorporation_content_and_lodging(seed: int) -> Dict[str, Any]:
    """27: Analyzes the Notice of Incorporation (Form CoR 14.1) content and CIPC lodging procedure."""
    rng = random.Random(seed)
    subskill_id = "27_notice_of_incorporation_content_and_lodging"

    correct = "Lodged alongside the MOI containing company name, type of company, incorporation date, financial year-end, registered address, and number of initial directors."
    distractors = [
        "Lodged with the Department of Health containing medical check-up records of all founding shareholders.",
        "An advertisement broadcast on radio announcing retail discounts without notifying the CIPC.",
        "A confidential document hidden in the founder's home safe that is never submitted to any regulatory authority.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which statutory information must be included in the Notice of Incorporation lodged with the CIPC to "
        "incorporate a company?"
    )
    explanation = (
        "The Notice of Incorporation (statutory Form CoR 14.1) is lodged with the CIPC together with the MOI. It records "
        "the company's official approved name, category/type of company, formal incorporation date, chosen financial "
        "year-end, registered physical and postal address, and identity/number of initial directors."
    )
    hints = [
        "What key identifying details does CIPC need to issue a formal registration number?",
        "What document accompanies the MOI when applying for company incorporation?",
        "It includes company name, type, incorporation date, financial year-end, address, and directors.",
    ]
    misconceptions = [
        "confusing_the_notice_of_incorporation_with_the_prospectus",
        "believing_the_notice_of_incorporation_can_be_lodged_without_the_moi",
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


def q28_prospectus_meaning_and_legal_mandate(seed: int) -> Dict[str, Any]:
    """28: Explains the meaning, purpose, and statutory mandate of a Prospectus for public companies."""
    rng = random.Random(seed)
    subskill_id = "28_prospectus_meaning_and_legal_mandate"

    correct = "A formal legal document inviting the public to subscribe for shares or debentures, issued within three months of registration and required before any public offering."
    distractors = [
        "An internal employment contract signed by factory cleaners and security guards.",
        "A secret private letter sent exclusively to close family members forbidding them from buying company shares.",
        "A document issued by sole proprietors to invite customers to enter a grocery store competition.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "What is the statutory legal definition and primary purpose of a 'Prospectus' under South African company law?"
    )
    explanation = (
        "A prospectus is a formal, legally regulated disclosure document that invites the general public to purchase or "
        "subscribe for securities (shares or debentures) of a public company. The Companies Act stipulates that securities "
        "cannot be offered to the public without a registered prospectus issued within 3 months of registration."
    )
    hints = [
        "What document must a public company publish when asking the general public to invest capital?",
        "Can a company invite the public to buy shares without a registered prospectus?",
        "A prospectus is a formal legal invitation to the public to subscribe for company shares or debentures.",
    ]
    misconceptions = [
        "thinking_private_companies_are_required_to_issue_a_prospectus",
        "confusing_a_prospectus_with_a_simple_product_marketing_brochure",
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


def q29_prospectus_minimum_subscription_clause(seed: int) -> Dict[str, Any]:
    """29: Analyzes the minimum subscription requirement and 60-day statutory subscription rule."""
    rng = random.Random(seed)
    subskill_id = "29_prospectus_minimum_subscription_clause"

    correct = "The minimum capital amount that must be raised within 60 days of issuing the prospectus to cover preliminary costs and working capital before the company may commence business."
    distractors = [
        "The minimum monthly magazine subscription fee paid by directors for trade journals.",
        "A voluntary deposit paid to local municipal offices that can be refunded after 10 years.",
        "The maximum unlimited amount of debt a sole proprietor is allowed to incur from commercial banks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Under the Companies Act, what does the 'minimum subscription' clause in a public company prospectus mandate "
        "before the enterprise may commence business operations?"
    )
    explanation = (
        "The minimum subscription is the minimum amount of capital that the directors determine must be raised through "
        "share issues to cover initial formation costs, preliminary expenses, and basic working capital. If this threshold "
        "is not reached within 60 days of issuing the prospectus, all subscription monies must be refunded to applicants."
    )
    hints = [
        "What happens if a new public company fails to raise enough capital to pay its start-up launch costs?",
        "Within how many days must the minimum subscription threshold be achieved?",
        "The minimum subscription must be raised within 60 days to cover launch costs before business can start.",
    ]
    misconceptions = [
        "believing_a_public_company_can_begin_trading_even_if_it_raises_zero_capital",
        "confusing_the_60_day_rule_with_annual_tax_submission_deadlines",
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


def q30_initial_public_offering_ipo_mechanisms(seed: int) -> Dict[str, Any]:
    """30: Evaluates Initial Public Offering (IPO) mechanics, underwriter roles, and stock exchange listing."""
    rng = random.Random(seed)
    subskill_id = "30_initial_public_offering_ipo_mechanisms"
    scenario = ENTERPRISE_COMPANIES_BANK[2]  # BioHealth public company scenario

    correct = "The primary issuance where a company offers shares to the public for the first time, typically facilitated by an investment bank underwriter to list on the JSE."
    distractors = [
        "An internal staff lottery where employees win grocery coupons during the annual end-of-year celebration.",
        "A private loan negotiated between two sole proprietors over coffee without issuing any shares.",
        "A government grant handed out to start-ups that never requires any financial reporting or public disclosure.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['target_name']} decides to undertake an 'Initial Public Offering' (IPO) to raise "
        f"{scenario['capital_need']}. Which statement correctly describes the operation of an IPO?"
    )
    explanation = (
        "An Initial Public Offering (IPO) is the first sale of equity shares by an unlisted company to the general public "
        "and institutional investors. This primary offering enables the firm to raise massive capital and transition into "
        "a publicly listed entity on the Johannesburg Securities Exchange (JSE), usually backed by investment bank underwriters."
    )
    hints = [
        "What does 'IPO' stand for in finance and business studies?",
        "Is an IPO for a private company remaining private or transitioning to public listing?",
        "An IPO is the first public sale of shares by a company, allowing it to list on the stock exchange.",
    ]
    misconceptions = [
        "confusing_an_ipo_with_a_secondary_market_share_trade",
        "assuming_sole_proprietorships_can_execute_an_ipo",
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


def q31_secondary_offering_mechanisms(seed: int) -> Dict[str, Any]:
    """31: Distinguishes between primary offerings (IPO) and secondary offerings of shares."""
    rng = random.Random(seed)
    subskill_id = "31_secondary_offering_mechanisms"

    correct = "An offering of new or closely-held shares to investors by a company or existing major shareholder after the company has already conducted an IPO."
    distractors = [
        "A company's initial founding registration before the MOI is approved by the CIPC.",
        "A liquidation auction where a bankrupt sole proprietorship sells used office furniture to the public.",
        "An agreement where customers swap secondhand clothing in return for retail store vouchers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How does a 'Secondary Offering' of securities differ from an 'Initial Public Offering' (IPO) under "
        "company finance principles?"
    )
    explanation = (
        "While an IPO represents the initial issuance of shares to the public to transition a company onto the exchange, "
        "a secondary offering involves the sale of additional newly created shares or existing blocks of closely held shares "
        "by a company or major existing shareholder after the company is already publicly traded."
    )
    hints = [
        "Does a secondary offering take place before or after an IPO has already occurred?",
        "Who sells shares in a secondary offering: an already-listed company or a newly formed sole trader?",
        "A secondary offering occurs after an IPO, selling additional shares or existing blocks of shares.",
    ]
    misconceptions = [
        "believing_a_secondary_offering_is_identical_to_an_initial_registration",
        "confusing_secondary_offerings_with_debt_debenture_repurchases",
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


def q32_prospectus_compulsory_contents(seed: int) -> Dict[str, Any]:
    """32: Analyzes statutory contents required in a Prospectus: financial history, risks, and share details."""
    rng = random.Random(seed)
    subskill_id = "32_prospectus_compulsory_contents"

    correct = "Company overview, management executive profiles, risk analysis, audited financial statements, minimum subscription, and share capital structure."
    distractors = [
        "Private home addresses of all factory labourers and confidential doctor medical notes of retail shoppers.",
        "Political opinions of junior administrative receptionists and local weather forecasts for the upcoming holiday.",
        "Informal customer gossip and unverified social media blog comments.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which combination of statutory disclosures must be rigorously documented inside a company's registered "
        "Prospectus before public investors subscribe for shares?"
    )
    explanation = (
        "The Companies Act requires comprehensive transparency in a prospectus: company mission and product portfolio, "
        "board of directors credentials, analysis of commercial risks, audited statements of assets and liabilities, "
        "cash flow forecasts, pre-incorporation contracts, share classes offered, and the minimum subscription threshold."
    )
    hints = [
        "What financial and operational information do rational investors need before risking capital in shares?",
        "Does a prospectus include audited financial statements, risk factors, and share capital details?",
        "It includes executive profiles, risk analysis, audited financials, share classes, and minimum subscription.",
    ]
    misconceptions = [
        "thinking_a_prospectus_can_omit_financial_risks_and_liabilities",
        "believing_a_prospectus_only_contains_marketing_pictures_without_audited_numbers",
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


def q33_comparative_liability_sole_trader_vs_company(seed: int) -> Dict[str, Any]:
    """33: Compares personal liability: unlimited liability of sole trader vs limited liability of company."""
    rng = random.Random(seed)
    subskill_id = "33_comparative_liability_sole_trader_vs_company"
    scenario = ENTERPRISE_COMPANIES_BANK[0]

    correct = "The sole trader is personally liable with no ceiling, exposing private assets; company shareholders have limited liability, losing only their invested share capital."
    distractors = [
        "Both sole traders and company shareholders enjoy identical limited liability protection under the Companies Act.",
        "Sole traders have limited liability, whereas company shareholders are personally liable for all bank debt.",
        "Company shareholders must surrender their residential title deeds to suppliers upon company insolvency.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"Contrasting {scenario['current_type']} with {scenario['target_type']}, what is the crucial difference "
        f"regarding the owner's legal liability for business debt?"
    )
    explanation = (
        "A sole trader has unlimited liability: legally the business and owner are one persona, meaning personal "
        "homes, vehicles, and private savings can be attached to pay commercial debts. In a company, shareholders "
        "enjoy limited liability: their financial risk is strictly capped at their invested capital in shares."
    )
    hints = [
        "Can creditors seize a sole trader's personal house if the business defaults on debts?",
        "What is the maximum financial loss a company shareholder can suffer upon liquidation?",
        "Sole traders have unlimited liability (personal assets at risk); company shareholders have limited liability.",
    ]
    misconceptions = [
        "believing_sole_proprietors_enjoy_limited_liability_like_companies",
        "assuming_company_shareholders_can_be_forced_to_pay_company_debts_from_personal_savings",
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


def q34_comparative_continuity_partnership_vs_company(seed: int) -> Dict[str, Any]:
    """34: Contrasts continuity: partnership dissolution vs perpetual succession of a company."""
    rng = random.Random(seed)
    subskill_id = "34_comparative_continuity_partnership_vs_company"
    scenario = ENTERPRISE_COMPANIES_BANK[1]

    correct = "A partnership dissolves automatically if any partner resigns, dies, or is declared insolvent; a company has perpetual succession and continues trading uninterrupted."
    distractors = [
        "A partnership continues indefinitely for centuries, while a company automatically closes after 12 months.",
        "Both partnerships and companies dissolve immediately whenever any owner sells their financial interest.",
        "A company must be liquidated and re-incorporated every time a new shareholder buys shares.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"When contrasting a {scenario['current_type']} with a {scenario['target_type']}, how do their legal "
        f"life spans and continuity of existence compare?"
    )
    explanation = (
        "A partnership is an agreement between specific living persons; the withdrawal, retirement, death, or insolvency "
        "of any partner legally dissolves the partnership. In contrast, a company is a separate juristic entity with perpetual "
        "succession that survives changes, deaths, or retirements among its shareholders and directors."
    )
    hints = [
        "What happens to a partnership if one partner resigns or passes away?",
        "Does a company dissolve if a shareholder transfers their shares to someone else?",
        "A partnership dissolves upon a partner's departure; a company has perpetual succession.",
    ]
    misconceptions = [
        "assuming_partnerships_can_survive_the_death_of_a_partner_without_a_new_agreement",
        "thinking_companies_have_limited_lifespans_tied_to_the_founder",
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


def q35_comparative_capital_cc_vs_public_company(seed: int) -> Dict[str, Any]:
    """35: Contrasts capital capacity: CC member ceiling (10) vs Public Company JSE listing & debentures."""
    rng = random.Random(seed)
    subskill_id = "35_comparative_capital_cc_vs_public_company"
    scenario = ENTERPRISE_COMPANIES_BANK[3]

    correct = "A Close Corporation is restricted to capital contributions from a maximum of 10 members; a Public Company can raise billions from thousands of public investors and issue debentures."
    distractors = [
        "A Close Corporation can raise unlimited public capital on the JSE main board, whereas a Public Company is restricted to 10 investors.",
        "Both Close Corporations and Public Companies are limited to raising a maximum of R100 000 in equity capital.",
        "Close Corporations issue debentures to the public, while Public Companies rely exclusively on member personal savings.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['founder']} considers expanding {scenario['current_name']}. How does the capital-raising "
        f"capacity of an existing Close Corporation compare with that of a Public Company?"
    )
    explanation = (
        "A Close Corporation is statutorily restricted to between 1 and 10 natural members under Act 69 of 1984, "
        "severely limiting equity capital to member contributions. A Public Company has no limit on the number of "
        "shareholders, can issue millions of shares to the general public on the JSE, and can float long-term debentures."
    )
    hints = [
        "What is the maximum number of members permitted in a Close Corporation?",
        "Is there any maximum cap on the number of shareholders in a public company?",
        "CCs are limited to 10 members; public companies have unlimited shareholders and can issue public shares and debentures.",
    ]
    misconceptions = [
        "thinking_a_close_corporation_can_invite_thousands_of_public_investors",
        "believing_public_companies_have_a_statutory_limit_on_shareholder_numbers",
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


def q36_comparative_management_sole_proprietor_vs_company(seed: int) -> Dict[str, Any]:
    """36: Contrasts operational management: sole proprietor self-reliance vs specialized corporate board."""
    rng = random.Random(seed)
    subskill_id = "36_comparative_management_sole_proprietor_vs_company"
    scenario = ENTERPRISE_COMPANIES_BANK[0]

    correct = "A sole proprietor manages all functions personally with limited individual skills; a company is steered by a diverse Board of Directors with specialized legal, financial, and technical expertise."
    distractors = [
        "A sole proprietor is legally required to hire an independent board of five directors to approve inventory orders.",
        "Company directors are prohibited from possessing professional qualifications or business degrees.",
        "Management in a company is handled exclusively by suppliers, leaving directors with zero operational authority.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"Comparing the governance structure of {scenario['current_type']} with {scenario['target_type']}, how does "
        f"management capacity differ between the two forms of ownership?"
    )
    explanation = (
        "A sole proprietor must make all marketing, operational, accounting, and legal decisions personally, which "
        "creates bottlenecks and exposes the firm to skill gaps. A company separates ownership from management, appointing "
        "a qualified Board of Directors with complementary specialized competencies to guide corporate strategy."
    )
    hints = [
        "Who handles marketing, finance, and human resources in a one-person shop?",
        "How does a company board utilize specialized skills in executive committees?",
        "Sole proprietors rely on their own skills; companies appoint a board with diverse professional expertise.",
    ]
    misconceptions = [
        "assuming_sole_proprietors_have_access_to_the_same_management_depth_as_corporate_boards",
        "confusing_the_role_of_company_directors_with_unskilled_shareholder_observers",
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


def q37_comparative_taxation_sole_trader_vs_company(seed: int) -> Dict[str, Any]:
    """37: Contrasts taxation frameworks: personal progressive income tax vs corporate flat tax and allowances."""
    rng = random.Random(seed)
    subskill_id = "37_comparative_taxation_sole_trader_vs_company"

    correct = "Sole proprietors pay income tax on business profits at personal sliding tax rates (up to 45%); companies pay a flat corporate income tax rate and claim capital asset allowances."
    distractors = [
        "Sole proprietors pay a flat 10% tax rate, whereas companies pay 80% tax on all revenue before expenses.",
        "Both sole proprietorships and companies pay identical corporate income tax rates directly to municipal offices.",
        "Sole proprietors can issue tax-free dividends, whereas companies are exempted from registering with SARS.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How does the taxation framework applicable to a sole proprietorship differ from that of an incorporated company?"
    )
    explanation = (
        "Because a sole proprietorship lacks separate legal personality, all business profits are treated as personal "
        "income of the owner and taxed according to progressive individual sliding scales (escalating up to 45%). A company "
        "is a juristic taxpayer, paying corporate income tax at a fixed statutory flat rate and utilizing structured corporate "
        "depreciation and expense allowances."
    )
    hints = [
        "Is sole proprietor profit added to the owner's personal income tax return?",
        "What tax rate applies to company profits compared to individual income tax brackets?",
        "Sole proprietors are taxed on personal sliding scales (up to 45%); companies pay a flat corporate income tax rate.",
    ]
    misconceptions = [
        "believing_sole_proprietorships_are_taxed_as_separate_corporate_entities",
        "confusing_corporate_flat_tax_with_personal_vat_exemptions",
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


def q38_conversion_sole_proprietor_to_private_company(seed: int) -> Dict[str, Any]:
    """38: Analyzes the strategic rationale for converting a sole proprietorship into a private company (Pty Ltd)."""
    rng = random.Random(seed)
    subskill_id = "38_conversion_sole_proprietor_to_private_company"
    scenario = ENTERPRISE_COMPANIES_BANK[0]

    correct = "To protect the owner's personal family assets via limited liability and gain juristic standing to secure large commercial contracts and investor equity."
    distractors = [
        "To eliminate all commercial bookkeeping and avoid registering the business with the South African Revenue Service.",
        "To allow the owner to trade securities openly on the Johannesburg Stock Exchange without a prospectus.",
        "To ensure the business closes down automatically whenever the owner goes on an annual family vacation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['founder']} operates {scenario['current_name']}. What is the primary commercial and legal "
        f"justification for converting the business into {scenario['target_name']}?"
    )
    explanation = (
        f"Converting from a sole proprietorship to a private company shields {scenario['founder']}'s personal assets "
        f"from operational liability through limited liability, creates perpetual succession, and establishes juristic "
        f"personality to attract equity co-investors and qualify for commercial enterprise tenders."
    )
    hints = [
        "What liability risks does a sole proprietor face as commercial operations scale up?",
        "Why would an expanding business need corporate status to sign large contracts and attract investors?",
        "Conversion protects personal assets via limited liability and unlocks corporate equity financing.",
    ]
    misconceptions = [
        "thinking_private_companies_allow_direct_jse_public_trading",
        "assuming_conversion_is_done_to_evade_tax_registration",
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


def q39_conversion_partnership_to_personal_liability_company(seed: int) -> Dict[str, Any]:
    """39: Evaluates conversion of a partnership into a Personal Liability Company (Inc.) by professionals."""
    rng = random.Random(seed)
    subskill_id = "39_conversion_partnership_to_personal_liability_company"
    scenario = ENTERPRISE_COMPANIES_BANK[1]

    correct = "To secure perpetual succession and independent corporate contracting while complying with statutory professional rules imposing joint director liability."
    distractors = [
        "To evade all professional ethics codes and grant directors immunity from civil malpractice suits.",
        "To allow the legal practice to sell public shares on the stock exchange to retail day-traders.",
        "To force senior partners to forfeit their law degrees and convert the firm into a state-owned utility.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"Why would the legal partners of {scenario['current_name']} convert their partnership into "
        f"{scenario['target_name']} instead of a standard private company?"
    )
    explanation = (
        "Professional regulatory bodies (such as the Legal Practice Council or IRBA) prohibit members from evading "
        "personal responsibility for professional negligence. An Inc. gives the firm corporate juristic personality and "
        "perpetual continuity while maintaining joint and several liability among directors for professional debts."
    )
    hints = [
        "Why are lawyers, doctors, and auditors required to use 'Inc.' rather than standard '(Pty) Ltd'?",
        "Does an Inc. give perpetual succession even while retaining director liability?",
        "An Inc. provides corporate continuity while satisfying professional regulations regarding director liability.",
    ]
    misconceptions = [
        "assuming_an_inc_allows_lawyers_to_escape_professional_negligence_liability",
        "confusing_an_inc_with_a_public_listed_corporation",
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


def q40_conversion_private_company_to_public_company(seed: int) -> Dict[str, Any]:
    """40: Explains the conversion from a Private Company (Pty Ltd) to a Public Company (Ltd) to raise public equity."""
    rng = random.Random(seed)
    subskill_id = "40_conversion_private_company_to_public_company"
    scenario = ENTERPRISE_COMPANIES_BANK[2]

    correct = "To remove share transfer restrictions, issue a prospectus, and raise large-scale equity capital from the public and institutional investors on the JSE."
    distractors = [
        "To reduce corporate transparency, eliminate independent audits, and dismiss the Board of Directors.",
        "To convert the enterprise into a government-owned municipal department exempt from the Companies Act.",
        "To restrict shareholding exclusively to two immediate family members and close the business to outside capital.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['founder']} want to raise {scenario['capital_need']} for {scenario['target_name']}. "
        f"What is the principal strategic rationale for converting from a Private Company to a Public Company?"
    )
    explanation = (
        "A private company is legally prohibited by its MOI and the Companies Act from inviting the public to subscribe "
        "for shares. Converting to a public company (Ltd) removes this restriction, enabling the enterprise to issue a "
        "registered prospectus, list on the JSE, and unlock massive public equity capital."
    )
    hints = [
        "Can a private company invite the general public to purchase its shares?",
        "What type of company is permitted to list shares on the Johannesburg Securities Exchange?",
        "Converting to a public company removes public offering prohibitions and enables stock exchange capital raising.",
    ]
    misconceptions = [
        "believing_private_companies_can_issue_shares_on_the_jse_without_converting",
        "thinking_public_companies_have_fewer_reporting_regulations_than_private_companies",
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


def q41_state_owned_company_soc_challenges(seed: int) -> Dict[str, Any]:
    """41: Evaluates challenges faced by State-Owned Companies (SOC Ltd): bureaucratic inefficiency and taxpayer burdens."""
    rng = random.Random(seed)
    subskill_id = "41_state_owned_company_soc_challenges"

    correct = "Operational inefficiency, political interference in director appointments, lack of commercial profit incentives, and heavy reliance on state taxpayer bailouts."
    distractors = [
        "Complete lack of legal personality, meaning municipal mayors must personally sign all supplier invoices.",
        "Statutory limitation restricting customer transactions to a maximum of 10 citizens per month.",
        "Total exemption from the Public Finance Management Act (PFMA) and Auditor-General oversight.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which operational and financial challenges are commonly associated with State-Owned Companies (SOC Ltd) "
        "in South Africa?"
    )
    explanation = (
        "State-Owned Companies often suffer from bureaucratic decision-making delays, political interference in board "
        "appointments, lack of employee profit-sharing incentives, and persistent financial deficits that require "
        "government guarantees and taxpayer bailouts to maintain solvency."
    )
    hints = [
        "What happens when state-owned enterprises operate with large financial losses?",
        "Why might state entities struggle with commercial efficiency compared to private competitors?",
        "SOCs often face political interference, operational inefficiencies, and reliance on state bailouts.",
    ]
    misconceptions = [
        "assuming_state_owned_companies_are_always_more_profitable_than_private_firms",
        "believing_taxpayers_never_bear_the_losses_of_state_owned_companies",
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


def q42_non_profit_company_npc_governance(seed: int) -> Dict[str, Any]:
    """42: Analyzes Non-Profit Company (NPC) governance, fiduciary duties, and donor compliance."""
    rng = random.Random(seed)
    subskill_id = "42_non_profit_company_npc_governance"
    scenario = ENTERPRISE_COMPANIES_BANK[4]

    correct = "Directors owe fiduciary duties to apply all donor funds strictly towards the stated public benefit objects, and upon dissolution all remaining assets must transfer to another NPC."
    distractors = [
        "Directors may divide all leftover donor cash among themselves as personal holiday bonuses upon year-end.",
        "An NPC is prohibited from maintaining written accounting records or opening formal banking accounts.",
        "Directors are legally allowed to sell company ambulances to pay personal household utility accounts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"In governing {scenario['target_name']}, what statutory asset lock and fiduciary requirement binds "
        f"the Board of Directors under the Companies Act?"
    )
    explanation = (
        "Under Schedule 1 of the Companies Act, directors of a Non-Profit Company (NPC) owe strict fiduciary duties "
        "to apply income and assets solely to its public benefit mandate. If the NPC is wound up, all surplus assets "
        "must be transferred to another non-profit organization or NPC, rather than distributed to directors or members."
    )
    hints = [
        "What happens to remaining assets when a Non-Profit Company closes down?",
        "Can directors pocket surplus donor funds when an NPC is dissolved?",
        "Surplus assets must be transferred to another non-profit entity; zero distribution to members is allowed.",
    ]
    misconceptions = [
        "believing_npc_directors_can_keep_surplus_funds_upon_dissolution",
        "thinking_npcs_have_no_fiduciary_duties_regarding_donor_funds",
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


def q43_director_personal_liability_reckless_trading(seed: int) -> Dict[str, Any]:
    """43: Evaluates statutory director personal liability for reckless or fraudulent trading under Section 77."""
    rng = random.Random(seed)
    subskill_id = "43_director_personal_liability_reckless_trading"

    correct = "Under Section 77 and Section 22 of the Companies Act, directors who knowingly conduct business recklessly or under insolvent conditions can be held personally liable for all resulting company debts."
    distractors = [
        "The Companies Act grants directors absolute legal immunity for all criminal fraud and commercial theft.",
        "Only junior factory interns can be held liable when executive directors commit fraud.",
        "Directors can only be penalized if they fail to attend company sports events.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "How does the Companies Act No. 71 of 2008 hold company directors personally accountable if they carry "
        "on business recklessly or incur trade debts while knowing the company is hopelessly insolvent?"
    )
    explanation = (
        "While limited liability protects shareholders, Section 22 and Section 77 of the Companies Act state that "
        "directors who knowingly participate in conducting business recklessly, with gross negligence, or with intent "
        "to defraud creditors can be held personally liable for any resulting losses, damages, or debts incurred by the company."
    )
    hints = [
        "Does the corporate veil protect directors who commit deliberate commercial fraud or trade recklessly?",
        "What does Section 77 of the Companies Act enforce against dishonest or negligent directors?",
        "Directors can be held personally liable for company debts if they traded recklessly or fraudulently.",
    ]
    misconceptions = [
        "assuming_limited_liability_shields_directors_from_personal_liability_for_fraud",
        "believing_directors_bear_zero_legal_accountability_under_act_71_of_2008",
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


def q44_scenario_identification_company_benefits(seed: int) -> Dict[str, Any]:
    """44: Identifies specific company benefits (limited liability, capital, continuity) within business scenarios."""
    rng = random.Random(seed)
    subskill_id = "44_scenario_identification_company_benefits"
    scenario = rng.choice(ENTERPRISE_COMPANIES_BANK)

    correct = f"{scenario['benefit_sought']}"
    distractors = [
        "Exemption from paying any corporate tax or filing annual CIPC documentation.",
        "Total elimination of customer complaints through government price-fixing subsidies.",
        "Automatic conversion of all company machinery into municipal state property.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"Scenario: {scenario['founder']} operates {scenario['current_name']}. The business plans to transition to "
        f"{scenario['target_name']} to address {scenario['capital_need']} and {scenario['liability_risk']}. "
        f"Based on this scenario, which key benefit of establishing a company is primarily being targeted?"
    )
    explanation = (
        f"In the scenario, {scenario['founder']} is seeking to transition to {scenario['target_name']} specifically "
        f"to achieve {scenario['benefit_sought']}, capitalizing on the superior capital and legal protections of a company."
    )
    hints = [
        "Read the scenario carefully to identify the core problem the business wants to solve.",
        f"Look at the specific risk: {scenario['liability_risk']}.",
        "Match the scenario's risk or capital constraint to the specific legal advantage of an incorporated company.",
    ]
    misconceptions = [
        "confusing_general_retail_expansion_with_specific_company_legal_benefits",
        "ignoring_the_specific_risk_factors_stated_in_the_scenario",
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


def q45_scenario_identification_company_challenges(seed: int) -> Dict[str, Any]:
    """45: Identifies company challenges (agency conflict, audit costs, public disclosure) from scenario descriptions."""
    rng = random.Random(seed)
    subskill_id = "45_scenario_identification_company_challenges"

    scenarios = [
        (
            "A public retail chain discovers that its financial statements published in the annual report were analyzed by a direct competitor to undercut its profit margins on key product lines.",
            "Loss of financial secrecy and competitive vulnerability through compulsory public disclosure of financial statements.",
            "Elimination of all company income tax liabilities.",
            "Immediate forfeiture of the company's CIPC corporate registration.",
            "Automatic resignation of all company shareholders.",
        ),
        (
            "Shareholders of an engineering firm complain that executive directors voted themselves 40% salary bonuses while cutting shareholder dividend distributions to zero.",
            "The agency problem: conflict of interest between executive management goals and shareholder dividend returns.",
            "Perpetual succession causing company assets to automatically dissolve.",
            "A statutory requirement forcing all shareholders to become full-time machine operators.",
            "The company being forced to convert into an informal sole proprietorship.",
        ),
    ]
    scen_text, correct, d1, d2, d3 = rng.choice(scenarios)
    options = [correct, d1, d2, d3]
    rng.shuffle(options)

    q_text = (
        f"Read the following corporate case:\n\"{scen_text}\"\n\n"
        f"Which recognized challenge of operating as a company is illustrated in this case?"
    )
    explanation = (
        f"The case directly demonstrates {correct.lower()}. Operating as a company entails governance challenges "
        f"including public transparency disclosure costs and the divergence of incentives between directors and shareholders."
    )
    hints = [
        "Examine the core grievance or difficulty described in the case.",
        "Is the challenge related to disclosure to competitors or director-shareholder conflict?",
        f"The case illustrates a recognized corporate governance or transparency challenge of operating as a company.",
    ]
    misconceptions = [
        "assuming_companies_are_immune_to_internal_governance_conflicts",
        "confusing_operational_disclosure_risks_with_routine_sales_fluctuations",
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


def q46_scenario_identification_formation_requirements(seed: int) -> Dict[str, Any]:
    """46: Identifies mandatory formation documents (MOI, Notice of Incorporation) required in a scenario."""
    rng = random.Random(seed)
    subskill_id = "46_scenario_identification_formation_requirements"
    scenario = rng.choice(ENTERPRISE_COMPANIES_BANK)

    correct = "Lodge the Notice of Incorporation (CoR 14.1) along with a signed Memorandum of Incorporation (MOI) and pay prescribed CIPC registration fees."
    distractors = [
        "Distribute unverified promotional leaflets at local shopping malls without any regulatory submissions.",
        "Draft an informal handwritten note signed by neighbours and deposit it in a residential postbox.",
        "Obtain oral permission from the local police station commissioner to start issuing shares.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['founder']} has reserved the name '{scenario['target_name']}' at the CIPC. What mandatory "
        f"procedural step must now be executed to finalize the legal incorporation of the company?"
    )
    explanation = (
        "Once the name is approved and reserved, the incorporators must formally lodge the Notice of Incorporation "
        "(Form CoR 14.1) together with the adopted Memorandum of Incorporation (MOI) and proof of payment of prescribed "
        "fees with the CIPC to obtain the official Registration Certificate."
    )
    hints = [
        "What two primary founding legal documents must be lodged together with the CIPC?",
        "Does the company need to submit an MOI and Notice of Incorporation?",
        "The Notice of Incorporation and signed MOI must be lodged with CIPC alongside prescribed fees.",
    ]
    misconceptions = [
        "thinking_name_reservation_alone_completes_company_registration",
        "believing_companies_can_be_incorporated_without_lodging_an_moi",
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


def q47_forms_of_ownership_comprehensive_matrix(seed: int) -> Dict[str, Any]:
    """47: Synthesizes a comprehensive matrix comparing all 8 forms of ownership across legal dimensions."""
    rng = random.Random(seed)
    subskill_id = "47_forms_of_ownership_comprehensive_matrix"

    matrix_rows = [
        ("Sole Trader", "None (Owner is the business)", "Unlimited personal liability", "Limited (ends upon death/exit)", "Owner personal funds"),
        ("Partnership", "None (Unincorporated)", "Joint and several unlimited liability", "Limited (dissolves on partner exit)", "Combined partner contributions"),
        ("Close Corporation (CC)", "Separate juristic person", "Limited to members' interest", "Perpetual continuity", "Max 10 members capital"),
        ("Private Company (Pty Ltd)", "Separate juristic person", "Limited to share value", "Perpetual continuity", "Private share capital (no public)"),
        ("Public Company (Ltd)", "Separate juristic person", "Limited to share investment", "Perpetual continuity", "Public shares on JSE & debentures"),
    ]
    target_row = rng.choice(matrix_rows)
    other_rows = [r for r in matrix_rows if r[0] != target_row[0]]

    correct = f"{target_row[0]}: Legal Personality = {target_row[1]}; Liability = {target_row[2]}; Continuity = {target_row[3]}."
    distractors = [
        f"{other_rows[0][0]}: Legal Personality = {target_row[1]}; Liability = {other_rows[0][2]}; Continuity = Limited only to 30 days.",
        f"{target_row[0]}: Legal Personality = Unregistered club; Liability = Excluded from all South African laws; Continuity = None.",
        f"{other_rows[1][0]}: Legal Personality = Foreign entity; Liability = Unlimited for customers; Continuity = Permanent dissolution.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"In an ownership classification matrix, which entry correctly aligns legal personality, liability, "
        f"and continuity for a {target_row[0]}?"
    )
    explanation = (
        f"For a {target_row[0]}, the legal reality is: Legal Personality = {target_row[1]}; Liability = {target_row[2]}; "
        f"Continuity = {target_row[3]}. Understanding these core pillars distinguishes incorporated companies from unincorporated forms."
    )
    hints = [
        f"Recall whether a {target_row[0]} has separate legal personality and limited liability.",
        f"How does continuity operate for a {target_row[0]}?",
        "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    ]
    misconceptions = [
        "mixing_up_unincorporated_liability_with_corporate_limited_liability",
        "confusing_partnership_dissolution_rules_with_corporate_perpetual_succession",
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


def q48_corporate_governance_king_iv_alignment(seed: int) -> Dict[str, Any]:
    """48: Evaluates good corporate governance alignment with King IV principles in company structures."""
    rng = random.Random(seed)
    subskill_id = "48_corporate_governance_king_iv_alignment"

    correct = "The Board of Directors must lead ethically and effectively, ensuring transparency, accountability, fairness, and responsible stakeholder inclusivity."
    distractors = [
        "Directors should conceal financial losses from shareholders to prevent stock prices from declining.",
        "The board should prioritize director bonuses over regulatory compliance and tax obligations.",
        "Corporate governance requires eliminating all non-executive directors and forbidding financial audits.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "According to South African corporate governance principles (King IV Code), what core governance duty "
        "is expected of the Board of Directors of an incorporated company?"
    )
    explanation = (
        "King IV emphasizes that the governing body (Board of Directors) should steer the company ethically and "
        "competently, fostering an ethical culture, sustainable performance, effective controls, and trust through "
        "the four governance outcomes: ethical leadership, accountability, transparency, and fairness towards all stakeholders."
    )
    hints = [
        "What are the four core outcomes of the King IV governance framework?",
        "Should company directors act transparently and accountably towards stakeholders?",
        "Eliminate choices that permit boardroom secrecy, ignore stakeholder interests, or prioritize short-term profit over governance.",
    ]
    misconceptions = [
        "believing_corporate_governance_means_directors_can_operate_in_complete_secrecy",
        "confusing_good_governance_with_short_term_profit_maximization_at_all_costs",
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


def q49_strategic_ownership_selection_for_growth(seed: int) -> Dict[str, Any]:
    """49: Guides strategic ownership selection based on enterprise stage, risk exposure, and capital requirements."""
    rng = random.Random(seed)
    subskill_id = "49_strategic_ownership_selection_for_growth"
    scenario = ENTERPRISE_COMPANIES_BANK[0]

    correct = "Transitioning to a Private Company (Pty Ltd) to establish limited liability protection, secure corporate loans, and prepare the foundation for institutional equity growth."
    distractors = [
        "Remaining an informal sole proprietorship to ensure the founder's personal residential home stays exposed to creditor attachments.",
        "Dissolving the business immediately and surrendering commercial equipment to competitors.",
        "Converting into a State-Owned Company (SOC Ltd) by requesting a national government takeover.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        f"{scenario['founder']} faces {scenario['liability_risk']} while planning {scenario['capital_need']}. "
        f"Which strategic ownership decision provides the optimal structural path for sustainable commercial expansion?"
    )
    explanation = (
        f"A private company (Pty Ltd) is the optimal strategic vehicle for {scenario['founder']}: it insulates private "
        f"wealth via limited liability, confers independent juristic personality to sign commercial fleet agreements, "
        f"and allows issuing shares to private equity partners without the complex listing costs of a public company."
    )
    hints = [
        "What form of ownership protects personal assets while allowing private equity investment?",
        "Is a (Pty) Ltd more appropriate for growing commercial enterprises than an unincorporated sole proprietorship?",
        "A Private Company (Pty Ltd) provides limited liability protection and an equity foundation for growth.",
    ]
    misconceptions = [
        "assuming_growing_enterprises_should_remain_sole_proprietorships_despite_high_liability_risks",
        "believing_all_companies_must_immediately_list_on_the_jse_to_grow",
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


def q50_master_company_incorporation_and_governance_synthesis(seed: int) -> Dict[str, Any]:
    """50: Synthesizes company benefits, formation procedures, statutory compliance, and corporate lifecycle governance."""
    rng = random.Random(seed)
    subskill_id = "50_master_company_incorporation_and_governance_synthesis"

    correct = "Companies provide superior risk protection via limited liability, perpetual continuity, and scalable capital access, balanced against statutory formation procedures (MOI/CIPC) and transparent governance."
    distractors = [
        "Companies are informal clubs that require zero paperwork, possess no legal personality, and grant directors immunity from criminal law.",
        "Sole proprietorships are superior to companies in all respects because they allow owners to issue JSE shares without any audits.",
        "The Companies Act bans public equity capital, forcing all expanding businesses to operate as two-person partnerships.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    q_text = (
        "Which comprehensive statement synthesizes the strategic rationale, legal advantages, and regulatory "
        "responsibilities of establishing an incorporated company over unincorporated forms of ownership?"
    )
    explanation = (
        "Establishing a company confers vital strategic advantages: separate legal personality, limited liability shielding "
        "personal assets, perpetual succession, and the power to raise extensive capital via shares. These benefits are "
        "balanced by the statutory responsibilities of incorporating via the CIPC (MOI and Notice of Incorporation), "
        "tax compliance, and adhering to fiduciary governance standards."
    )
    hints = [
        "Consider the full picture: benefits (liability, capital, continuity) versus duties (MOI, CIPC, governance).",
        "Why do expanding enterprises choose incorporation despite the regulatory formalities?",
        "Companies offer limited liability, continuity, and capital scale, balanced by statutory registration and governance.",
    ]
    misconceptions = [
        "viewing_company_formation_only_as_an_administrative_burden_without_recognizing_its_capital_benefits",
        "believing_unincorporated_entities_offer_the_same_corporate_protections",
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


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_memorandum_of_incorporation_moi_compulsory_aspects": q26_memorandum_of_incorporation_moi_compulsory_aspects,
    "27_notice_of_incorporation_content_and_lodging": q27_notice_of_incorporation_content_and_lodging,
    "28_prospectus_meaning_and_legal_mandate": q28_prospectus_meaning_and_legal_mandate,
    "29_prospectus_minimum_subscription_clause": q29_prospectus_minimum_subscription_clause,
    "30_initial_public_offering_ipo_mechanisms": q30_initial_public_offering_ipo_mechanisms,
    "31_secondary_offering_mechanisms": q31_secondary_offering_mechanisms,
    "32_prospectus_compulsory_contents": q32_prospectus_compulsory_contents,
    "33_comparative_liability_sole_trader_vs_company": q33_comparative_liability_sole_trader_vs_company,
    "34_comparative_continuity_partnership_vs_company": q34_comparative_continuity_partnership_vs_company,
    "35_comparative_capital_cc_vs_public_company": q35_comparative_capital_cc_vs_public_company,
    "36_comparative_management_sole_proprietor_vs_company": q36_comparative_management_sole_proprietor_vs_company,
    "37_comparative_taxation_sole_trader_vs_company": q37_comparative_taxation_sole_trader_vs_company,
    "38_conversion_sole_proprietor_to_private_company": q38_conversion_sole_proprietor_to_private_company,
    "39_conversion_partnership_to_personal_liability_company": q39_conversion_partnership_to_personal_liability_company,
    "40_conversion_private_company_to_public_company": q40_conversion_private_company_to_public_company,
    "41_state_owned_company_soc_challenges": q41_state_owned_company_soc_challenges,
    "42_non_profit_company_npc_governance": q42_non_profit_company_npc_governance,
    "43_director_personal_liability_reckless_trading": q43_director_personal_liability_reckless_trading,
    "44_scenario_identification_company_benefits": q44_scenario_identification_company_benefits,
    "45_scenario_identification_company_challenges": q45_scenario_identification_company_challenges,
    "46_scenario_identification_formation_requirements": q46_scenario_identification_formation_requirements,
    "47_forms_of_ownership_comprehensive_matrix": q47_forms_of_ownership_comprehensive_matrix,
    "48_corporate_governance_king_iv_alignment": q48_corporate_governance_king_iv_alignment,
    "49_strategic_ownership_selection_for_growth": q49_strategic_ownership_selection_for_growth,
    "50_master_company_incorporation_and_governance_synthesis": q50_master_company_incorporation_and_governance_synthesis,
}

"""Grade 10 Business Studies - Term 2 - Topic 8: Forms of ownership.
Archetype builders 01 to 25.

Covers:
- Core Criteria: Definition, Legal Personality, Liability, Continuity, Management, Capital, Taxation, Formation
- Profit vs Non-Profit Enterprises
- Sole Trader / Sole Proprietorship (Characteristics, Liability, Continuity, Pros/Cons)
- Partnership (Definition, Agreement Clauses, Joint & Several Liability, Dissolution, Pros/Cons)
- Close Corporation (Grandfathering, Members, Legal Personality, Internal Relations, Pros/Cons)

Strict adherence to:
- 6-Pillar Generator Contract
- 100% Deterministic Python execution (random.Random(seed))
- VECTOR_2D_OR_GRAPH policy
- Zero diagram description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_business_studies.term_2.forms_of_ownership_common import (
    build_forms_comparison_matrix_svg,
    build_liability_continuity_decision_tree_svg,
    make_ownership_question,
    pick_ownership_enterprise,
)

# ---------------------------------------------------------------------------
# Archetype Builders 01 to 25
# ---------------------------------------------------------------------------

def build_01_concept_form_of_ownership_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_ownership_enterprise(rng)

    prompt = (
        "In South African commercial law and business management, which of the following best defines "
        "the concept of a 'form of ownership'?"
    )
    options = [
        "The legal structure and ownership arrangement that determines an enterprise's legal status, liability, and governance.",
        "The specific commercial marketing channel used to distribute manufactured products to retail end-consumers.",
        "The physical office premises leased from a commercial property landlord to conduct daily business trading.",
        "The employment contracts established between trade unions and registered business federations.",
    ]
    correct_idx = 0
    explanation = (
        "A form of ownership refers to the legal position and organizational framework of an enterprise, which "
        "governs owner liability, legal personality, tax obligations, and continuity."
    )
    marking_points = [
        "Defines form of ownership as the legal position and operational structure of a business.",
        "Identifies that it dictates owner liability, continuity, and governance framework.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "ALL")

    return make_ownership_question(
        subskill_id="01_concept_form_of_ownership_definition",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_form_of_ownership_definition",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_02_criteria_legal_personality_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_ownership_enterprise(rng)

    prompt = (
        "Refer to the comparative matrix diagram. When an enterprise possesses a 'separate legal personality' "
        "(juristic personhood), what is the direct legal consequence for contracts and legal actions?"
    )
    options = [
        "The business entity can enter into contracts, sue, and be sued in its own name independently of its owners.",
        "The owner's personal bank account is legally combined with the business account for all commercial transactions.",
        "The business is exempt from paying any South African corporate or personal taxes to SARS.",
        "Creditors may immediately attach the founder's private home and personal assets without a court judgment against the company.",
    ]
    correct_idx = 0
    explanation = (
        "Separate legal personality means the law treats the business as a distinct juristic person capable of owning assets, "
        "incurring liabilities, entering contracts, and taking legal action in its own registered name."
    )
    marking_points = [
        "Defines separate legal personality as distinct juristic existence separate from owners.",
        "Confirms the entity contracts, owns assets, and litigates in its own corporate name.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PTY")

    return make_ownership_question(
        subskill_id="02_criteria_legal_personality_distinction",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_separate_legal_entity_with_owner",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_03_criteria_limited_vs_unlimited_liability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the decision tree diagram. If an entrepreneur operates an enterprise subject to 'unlimited liability' "
        "and the business is declared insolvent owing R850,000 to creditors, how are those debts recovered?"
    )
    options = [
        "The owner is personally liable for all business debts; personal assets (house, car, savings) can be attached and liquidated.",
        "Creditors can only recover debts up to the initial capital contribution made by the entrepreneur.",
        "The South African government settles all outstanding trade balances via the Small Enterprise Finance Agency.",
        "All business liabilities are automatically written off upon deregistration without touching private assets.",
    ]
    correct_idx = 0
    explanation = (
        "Unlimited liability means there is no legal distinction between the owner's estate and the business. If business assets "
        "are insufficient to satisfy debts, the owner's personal possessions may be attached and sold."
    )
    marking_points = [
        "Identifies that unlimited liability places the owner's personal estate at financial risk.",
        "Explains that personal assets can be seized and liquidated to satisfy business creditors.",
    ]
    diag = build_liability_continuity_decision_tree_svg(seed, "LIABILITY")

    return make_ownership_question(
        subskill_id="03_criteria_limited_vs_unlimited_liability",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_limited_and_unlimited_liability",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_04_criteria_continuity_of_existence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What does 'continuity of existence' (perpetual succession) signify in relation to registered corporate entities "
        "such as private and public companies?"
    )
    options = [
        "The business continues to exist as a legal entity despite changes in shareholding, death, retirement, or insolvency of owners.",
        "The business must cease operations and be dissolved immediately upon the death or resignation of any founding shareholder.",
        "The enterprise must renew its commercial operating license with the municipality on an annual basis.",
        "The company is legally prohibited from amending its core founding objectives or business activities.",
    ]
    correct_idx = 0
    explanation = (
        "Continuity of existence (perpetual succession) ensures that a registered company continues operating unaffected "
        "by the death, insolvency, mental incapacity, or retirement of its shareholders or directors."
    )
    marking_points = [
        "Defines continuity of existence as perpetual succession of the juristic entity.",
        "Explains that corporate operations continue uninterrupted when ownership changes.",
    ]
    diag = build_liability_continuity_decision_tree_svg(seed, "CONTINUITY")

    return make_ownership_question(
        subskill_id="04_criteria_continuity_of_existence",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_continuity_of_existence",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_05_criteria_management_control_delegation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does the management and control structure of a large public company (Ltd) typically differ "
        "from that of a sole trader?"
    )
    options = [
        "In a public company, ownership is separated from control through an elected board of directors, whereas a sole trader manages directly.",
        "A sole trader must appoint a board of executive directors registered with CIPC to approve everyday retail purchases.",
        "In a public company, every individual retail shareholder has equal executive authority to sign vendor contracts daily.",
        "A sole trader is legally required to hold an Annual General Meeting with independent external auditors each quarter.",
    ]
    correct_idx = 0
    explanation = (
        "In large companies there is a separation between ownership (shareholders) and management (board of directors and executive officers). "
        "Conversely, a sole trader typically owns and directly manages all operational and strategic decisions."
    )
    marking_points = [
        "Highlights separation of ownership and management in registered corporate bodies.",
        "Contrasts direct owner-management in unincorporated businesses with delegated governance in companies.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PUBLIC")

    return make_ownership_question(
        subskill_id="05_criteria_management_control_delegation",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_ownership_with_managerial_control",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_06_criteria_capital_formation_capacity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which form of ownership possesses the greatest legal capacity to mobilize vast amounts of expansion capital "
        "from the South African investing public?"
    )
    options = [
        "Public Company (Ltd), because it can issue shares and debentures to the general public and list on the JSE.",
        "Sole Trader, because a single individual has unrestricted access to international sovereign wealth funds.",
        "Partnership, because the 20 partners are prohibited from borrowing commercial bank loans.",
        "Close Corporation (CC), because its membership is legally capped at ten individual contributors.",
    ]
    correct_idx = 0
    explanation = (
        "Public companies can raise substantial capital by issuing prospectuses and offering shares and debt instruments "
        "to institutional investors and the general public on recognized exchanges like the JSE."
    )
    marking_points = [
        "Identifies Public Company (Ltd) as possessing highest capital-raising capacity.",
        "Explains that public prospectus offerings and stock exchange listings attract extensive capital.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PUBLIC")

    return make_ownership_question(
        subskill_id="06_criteria_capital_formation_capacity",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_capital_raising_capacity",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_07_criteria_taxation_progressive_vs_corporate(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the comparative matrix. How does the South African tax treatment of a sole proprietor "
        "differ fundamentally from that of a private company ((Pty) Ltd)?"
    )
    options = [
        "A sole proprietor is taxed on net business profit at progressive personal income tax rates (up to 45%), while a company pays flat corporate income tax (27%).",
        "A sole proprietor pays a flat 10% company tax, while a private company is exempt from paying income tax to SARS.",
        "Both sole proprietors and private companies are taxed exclusively through local municipal property rates.",
        "A private company's profits are added directly to the personal tax returns of all its employees.",
    ]
    correct_idx = 0
    explanation = (
        "Sole traders and partners pay personal income tax on net profits using SARS progressive individual income tax tables "
        "(ranging from 18% to 45%). Companies pay a flat corporate income tax rate (currently 27%) on taxable net profits."
    )
    marking_points = [
        "Distinguishes progressive personal tax rates (18-45%) for sole proprietors from flat corporate tax (27%).",
        "Understands that companies are taxed as distinct legal entities by SARS.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "SOLE")

    return make_ownership_question(
        subskill_id="07_criteria_taxation_progressive_vs_corporate",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_personal_and_corporate_tax_treatment",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Analyzing",
    )


def build_08_criteria_formation_procedure_formalities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which statutory agency in South Africa is responsible for the legal registration and incorporation of companies, "
        "co-operatives, and intellectual property?"
    )
    options = [
        "Companies and Intellectual Property Commission (CIPC).",
        "Commission for Conciliation, Mediation and Arbitration (CCMA).",
        "South African Reserve Bank (SARB).",
        "National Consumer Commission (NCC).",
    ]
    correct_idx = 0
    explanation = (
        "CIPC (Companies and Intellectual Property Commission) is the statutory body established under the Companies Act "
        "responsible for registering companies, non-profits, co-operatives, trademarks, and patents in South Africa."
    )
    marking_points = [
        "Identifies the CIPC as the official regulatory body for business entity incorporation.",
        "Demonstrates understanding of statutory formation formalities under the Companies Act.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PTY")

    return make_ownership_question(
        subskill_id="08_criteria_formation_procedure_formalities",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_statutory_registration_bodies",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_09_profit_vs_non_profit_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is the foundational distinction between a profit-seeking company ((Pty) Ltd or Ltd) "
        "and a Non-Profit Company (NPC) incorporated in South Africa?"
    )
    options = [
        "A profit company exists to generate financial returns for shareholders, whereas an NPC uses its income to advance public benefit objectives with no dividend distributions.",
        "A profit company operates without any business budget, while an NPC is forbidden from hiring paid employees.",
        "An NPC is owned by the municipal mayor, while a profit company is always owned by the national treasury.",
        "A profit company is exempt from labor legislation, whereas an NPC must obey the Basic Conditions of Employment Act.",
    ]
    correct_idx = 0
    explanation = (
        "Profit companies seek to generate financial surplus distributed as dividends to shareholders. Non-Profit Companies (NPCs) "
        "are incorporated for public benefit, cultural, or social purposes and are legally prohibited from distributing profits to incorporators."
    )
    marking_points = [
        "Differentiates wealth generation for shareholders from public benefit purposes.",
        "States that NPCs are prohibited from paying out profits or dividends to founders.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "ALL")

    return make_ownership_question(
        subskill_id="09_profit_vs_non_profit_distinction",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_non_profit_legal_purpose",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_10_sole_trader_definition_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_ownership_enterprise(rng)

    prompt = (
        f"Consider an enterprise such as {ent['name']}, founded and operated by a single entrepreneur. "
        "Which set of characteristics accurately depicts a sole trader (sole proprietorship)?"
    )
    options = [
        "Single owner, no separate legal personality, unlimited liability, full managerial autonomy, and informal formation.",
        "Multiple shareholders, separate legal entity, limited liability, mandatory external audit, and JSE listing.",
        "Registered with minimum 5 members, democratic one-member-one-vote rule, and perpetual succession.",
        "Formed by founding statement with CIPC, maximum 10 members, and required accounting officer.",
    ]
    correct_idx = 0
    explanation = (
        "A sole trader is an unincorporated business owned, financed, and managed by one person who assumes all operational "
        "risks, bears unlimited liability, and retains all profits after tax."
    )
    marking_points = [
        "Lists core characteristics of a sole proprietorship: single owner, unlimited liability, direct management.",
        "Recognizes absence of separate legal personality and informality of formation.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "SOLE")

    return make_ownership_question(
        subskill_id="10_sole_trader_definition_characteristics",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="mischaracterizing_sole_proprietorship",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_11_sole_trader_unlimited_liability_risk(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "A sole trader incurs R400,000 in trade debts purchasing inventory. The business assets realize only R150,000 "
        "during liquidation. What is the legal exposure of the sole trader under South African insolvency law?"
    )
    options = [
        "The sole trader is personally liable for the remaining R250,000 balance, and creditors may attach personal property.",
        "The sole trader's financial liability is strictly capped at the R150,000 business inventory realized.",
        "The creditors must absorb the R250,000 shortfall because unincorporated businesses carry sovereign liability insurance.",
        "The sole trader must convert the business into a partnership to legally dismiss the remaining R250,000 debt.",
    ]
    correct_idx = 0
    explanation = (
        "Because a sole proprietorship lacks separate juristic personhood, the owner and business are legally identical. "
        "The owner remains personally liable for the unpaid R250,000 balance from private assets."
    )
    marking_points = [
        "Applies unlimited liability principle to an insolvency scenario.",
        "Explains that creditors can seize the owner's personal assets to recover the outstanding balance.",
    ]
    diag = build_liability_continuity_decision_tree_svg(seed, "LIABILITY")

    return make_ownership_question(
        subskill_id="11_sole_trader_unlimited_liability_risk",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="failing_to_apply_unlimited_liability_to_sole_owner",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_12_sole_trader_continuity_vulnerability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why does a sole proprietorship inherently lack continuity of existence (perpetual succession)?"
    )
    options = [
        "The enterprise and the owner are legally one and the same entity; if the owner dies or is declared insolvent, the business legally ceases to exist.",
        "The Companies Act explicitly revokes the operating license of any business older than five years.",
        "A sole trader is legally required to transfer ownership to the municipality every twenty-four months.",
        "The business is dissolved automatically as soon as it employs more than three salaried workers.",
    ]
    correct_idx = 0
    explanation = (
        "A sole trader has no separate legal identity. Therefore, upon the owner's death, mental incapacity, or bankruptcy, "
        "the legal existence of the business terminates and its assets form part of the deceased or insolvent estate."
    )
    marking_points = [
        "Explains that absence of separate legal personhood causes the business to terminate on owner's death/insolvency.",
        "Contrasts sole trader vulnerability with corporate perpetual succession.",
    ]
    diag = build_liability_continuity_decision_tree_svg(seed, "CONTINUITY")

    return make_ownership_question(
        subskill_id="12_sole_trader_continuity_vulnerability",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_sole_trader_dissolution",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_13_sole_trader_advantages_flexibility(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which of the following represents a primary advantage of operating as a sole trader?"
    )
    options = [
        "Complete managerial freedom, prompt decision-making, minimal legal formalities, and entitlement to 100% of net profits.",
        "Ability to raise billions of rands by issuing shares on the Johannesburg Stock Exchange.",
        "Complete protection of personal assets from business creditors in case of financial distress.",
        "Perpetual legal continuity independent of the owner's lifespan or health.",
    ]
    correct_idx = 0
    explanation = (
        "Key advantages of a sole trader include quick decision-making without consulting partners/directors, simple and inexpensive "
        "setup, privacy of financial affairs, and full retention of all profits."
    )
    marking_points = [
        "Identifies managerial autonomy, speed of decisions, and profit retention as key advantages.",
        "Recognizes simplicity and low administrative startup costs.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "SOLE")

    return make_ownership_question(
        subskill_id="13_sole_trader_advantages_flexibility",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="overstating_sole_trader_corporate_privileges",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_14_sole_trader_disadvantages_growth_limits(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is a major growth limitation and structural disadvantage faced by a successful sole trader?"
    )
    options = [
        "Capital is limited to the owner's personal savings and borrowing capacity, creating difficulty in financing large-scale expansion.",
        "The entrepreneur is legally barred from advertising goods or services in regional newspapers.",
        "The South African Revenue Service forces the sole trader to surrender 90% of gross revenue as municipal rates.",
        "The business must obtain written approval from CIPC for every item of inventory ordered from suppliers.",
    ]
    correct_idx = 0
    explanation = (
        "Disadvantages of a sole trader include limited capital-raising power (restricted to personal assets/creditworthiness), "
        "unlimited liability, lack of continuity, and heavy workload due to limited specialization."
    )
    marking_points = [
        "Identifies restricted capital-raising ability as a key constraint on expansion.",
        "Highlights unlimited liability and dependence on a single individual's capacity.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "SOLE")

    return make_ownership_question(
        subskill_id="14_sole_trader_disadvantages_growth_limits",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_sole_trader_limitations",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_15_partnership_definition_formation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which statement accurately outlines the statutory definition and formation requirement of a general partnership in South Africa?"
    )
    options = [
        "An agreement between two or more persons (usually 2 to 20) who pool capital, skills, or assets to conduct business for mutual profit.",
        "A formal juristic entity requiring at least three directors and registration of a prospectus with the JSE.",
        "A corporate structure created exclusively by state organs to manage national rail and postal infrastructure.",
        "A non-profit association of 50 community volunteers sharing no commercial income or trading surplus.",
    ]
    correct_idx = 0
    explanation = (
        "A partnership is an association of 2 or more individuals (conventionally 2 to 20, though professional partnerships like attorneys "
        "may exceed 20) who contractually agree to contribute capital, skills, or labor to carry on a joint commercial enterprise for profit."
    )
    marking_points = [
        "Defines partnership as an agreement between 2 or more parties pooling resources for profit.",
        "Recognizes absence of separate juristic entity status.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PARTNER")

    return make_ownership_question(
        subskill_id="15_partnership_definition_formation",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misdefining_partnership_parameters",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_16_partnership_contract_essential_clauses(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Although a verbal partnership is legally binding, why is it strongly recommended that prospective partners "
        "draft and sign a written Partnership Agreement (Articles of Partnership)?"
    )
    options = [
        "To clearly stipulate capital contributions, profit-and-loss sharing ratios, partner responsibilities, and dissolution procedures to prevent disputes.",
        "Because without a signed contract, the business is automatically classified as a state-owned entity by SARS.",
        "To allow partners to trade public shares on international financial stock exchanges without CIPC clearance.",
        "To grant partners complete immunity from all commercial debts incurred in the ordinary course of business.",
    ]
    correct_idx = 0
    explanation = (
        "A written partnership agreement establishes clear operational rules, capital contributions, profit/loss sharing percentages, "
        "decision-making authority, dispute resolution protocols, and exit/dissolution procedures, minimizing future litigation."
    )
    marking_points = [
        "Explains purpose of a written partnership agreement in preventing ambiguities and disputes.",
        "Identifies key clauses: capital ratio, profit sharing, roles, and dissolution terms.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PARTNER")

    return make_ownership_question(
        subskill_id="16_partnership_contract_essential_clauses",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_importance_of_partnership_agreement",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_17_partnership_joint_and_several_liability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "In a general partnership between Sipho and Johan, Sipho signs a binding supplier contract for R600,000 without Johan's knowledge. "
        "If the business cannot settle the account, what is Johan's legal exposure under 'joint and several liability'?"
    )
    options = [
        "Johan can be held individually liable for the full R600,000 balance from his personal assets, even though he did not personally sign the agreement.",
        "Johan has zero liability because he did not personally sign the procurement invoice.",
        "Johan is only liable for R10,000, which is the statutory small-claims cap for unincorporated partners.",
        "The creditor can only demand settlement from the South African Small Business Ombud.",
    ]
    correct_idx = 0
    explanation = (
        "Under joint and several liability, each partner acts as an agent of the partnership. Any contract signed in the ordinary "
        "course of business binds all partners. Creditors may sue all partners jointly, or recover the entire outstanding debt from any single partner individually."
    )
    marking_points = [
        "Defines joint and several liability in a partnership context.",
        "Explains that any individual partner can be sued for the entire partnership obligation.",
    ]
    diag = build_liability_continuity_decision_tree_svg(seed, "LIABILITY")

    return make_ownership_question(
        subskill_id="17_partnership_joint_and_several_liability",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_joint_and_several_liability",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Applying",
    )


def build_18_partnership_continuity_and_dissolution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What occurs to the legal existence of a three-person partnership if one of the partners unexpectedly passes away or resigns?"
    )
    options = [
        "The existing partnership is automatically dissolved by law, and the remaining partners must establish a new partnership agreement to continue.",
        "The partnership continues seamlessly under perpetual succession registered at the master of the high court.",
        "The deceased partner's shares are automatically sold on the Johannesburg Stock Exchange to the highest bidder.",
        "The enterprise is taken over by the provincial government and converted into a public utility.",
    ]
    correct_idx = 0
    explanation = (
        "A partnership lacks continuity of existence. The death, retirement, insolvency, or withdrawal of any single partner automatically "
        "dissolves the existing legal partnership. If remaining partners wish to proceed, a new partnership contract must be concluded."
    )
    marking_points = [
        "States that death, resignation, or insolvency of a partner dissolves the partnership.",
        "Notes that a new partnership agreement is required for continuing business operations.",
    ]
    diag = build_liability_continuity_decision_tree_svg(seed, "CONTINUITY")

    return make_ownership_question(
        subskill_id="18_partnership_continuity_and_dissolution",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="assuming_partnerships_have_perpetual_continuity",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_19_partnership_advantages_pooled_resources(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which of the following describes a key operational and financial advantage of forming a partnership "
        "over continuing as a sole trader?"
    )
    options = [
        "Access to greater capital reserves, pooled diverse skills and management expertise, and shared workload and business risks.",
        "Immunity of partners' personal assets from attachment by commercial creditors during liquidation.",
        "Complete confidentiality of corporate records with permanent exemption from paying income tax to SARS.",
        "Unilateral decision-making where one partner can ignore all other partners without contractual consequence.",
    ]
    correct_idx = 0
    explanation = (
        "Partnerships combine financial capital from multiple individuals, bring together complementary professional skills "
        "(e.g., accounting, marketing, technical), allow specialization, and share operational responsibilities."
    )
    marking_points = [
        "Identifies pooling of financial capital and complementary skills as key advantages.",
        "Highlights shared workload, specialization, and broader creditworthiness.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PARTNER")

    return make_ownership_question(
        subskill_id="19_partnership_advantages_pooled_resources",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="overstating_partnership_advantages",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_20_partnership_disadvantages_interpersonal_conflict(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is a prominent interpersonal and governance drawback frequently encountered in commercial partnerships?"
    )
    options = [
        "Potential friction, personality clashes, and delayed decision-making, combined with the risk that a dishonest partner can legally bind all others.",
        "Requirement to publish an audited financial prospectus in nationwide newspapers every calendar month.",
        "Statutory mandate requiring partnerships to register with the Johannesburg Stock Exchange before trading.",
        "Strict cap limiting gross partnership revenue to less than R50,000 per financial year.",
    ]
    correct_idx = 0
    explanation = (
        "Major disadvantages of partnerships include disagreements among partners that paralyze operations, slower decision-making, "
        "unlimited joint and several liability, and the risk of mutual agency (one partner's poor judgment binds all partners)."
    )
    marking_points = [
        "Identifies interpersonal conflict, divided authority, and slow decisions as major disadvantages.",
        "Highlights risk of mutual agency under joint and several liability.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PARTNER")

    return make_ownership_question(
        subskill_id="20_partnership_disadvantages_interpersonal_conflict",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="ignoring_agency_risk_in_partnerships",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_21_close_corporation_cc_nature_grandfathering(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Under the South African Companies Act 71 of 2008, what is the exact legal status regarding the registration "
        "of new Close Corporations (CCs)?"
    )
    options = [
        "No new Close Corporations may be registered; however, existing CCs registered prior to 1 May 2011 may continue operating indefinitely.",
        "All existing Close Corporations were declared illegal and forcibly liquidated by CIPC on 1 May 2011.",
        "Entrepreneurs can freely register new Close Corporations by submitting an oral application to the local magistrate.",
        "Close Corporations are now the mandatory legal form for all foreign multinational corporations operating in South Africa.",
    ]
    correct_idx = 0
    explanation = (
        "Since the enactment of the Companies Act 71 of 2008 on 1 May 2011, no new Close Corporations can be formed. "
        "Existing CCs are grandfathered and may continue operating under the Close Corporations Act or voluntarily convert into private companies ((Pty) Ltd)."
    )
    marking_points = [
        "Recognizes that no new CCs may be formed after 1 May 2011 under Companies Act 2008.",
        "Confirms existing CCs remain legally recognized and operational.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "CC")

    return make_ownership_question(
        subskill_id="21_close_corporation_cc_nature_grandfathering",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="believing_new_close_corporations_can_still_be_registered",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_22_close_corporation_membership_parameters(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What are the statutory membership limits and ownership units governing an existing South African Close Corporation (CC)?"
    )
    options = [
        "Between 1 and 10 natural persons, holding ownership expressed as a percentage member's interest totaling 100%.",
        "Unlimited corporate bodies holding transferable equity shares traded freely on the stock exchange.",
        "Minimum 20 institutional trusts holding debentures with voting veto powers.",
        "Strictly 1 single owner holding promissory notes redeemable at the Reserve Bank.",
    ]
    correct_idx = 0
    explanation = (
        "A Close Corporation consists of 1 to 10 members who must be natural persons (human beings, with very narrow trust exceptions). "
        "Ownership is not represented by shares, but by a percentage member's interest totaling 100%."
    )
    marking_points = [
        "Identifies membership range: 1 to 10 natural persons.",
        "States that ownership is held as a percentage member's interest (totaling 100%), not shares.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "CC")

    return make_ownership_question(
        subskill_id="22_close_corporation_membership_parameters",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_members_interest_with_company_shares",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_23_close_corporation_legal_personality_liability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the comparative matrix. How does the legal liability of members in a Close Corporation (CC) "
        "compare to that of partners in a general partnership?"
    )
    options = [
        "CC members enjoy limited liability as the CC is a separate juristic person, whereas partners have unlimited joint and several liability.",
        "CC members have unlimited liability for all corporate debts, whereas partners are completely immune from business liabilities.",
        "Both CC members and partnership owners have identical unlimited personal liability for all commercial defaults.",
        "CC members are personally prosecuted for civil debts, whereas partnerships are exempt from South African civil law.",
    ]
    correct_idx = 0
    explanation = (
        "A CC has separate legal personality under the Close Corporations Act 69 of 1984, shielding members with limited liability "
        "(members lose only their capital contribution). In contrast, general partners have unlimited joint and several liability."
    )
    marking_points = [
        "Contrasts limited liability of CC members with unlimited liability of partners.",
        "Explains that CC's separate legal personality protects members' personal assets.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "CC")

    return make_ownership_question(
        subskill_id="23_close_corporation_legal_personality_liability",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_cc_limited_liability_with_partnership_unlimited",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_24_close_corporation_management_internal_relations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "In a Close Corporation, what legal instrument governs the internal managerial relationship, voting rights, "
        "and dispute resolution mechanisms among members?"
    )
    options = [
        "An Association Agreement entered into between the members.",
        "A formal public Prospectus approved by the Financial Sector Conduct Authority.",
        "A collective bargaining agreement drafted by registered trade unions.",
        "A municipal town planning zoning certificate.",
    ]
    correct_idx = 0
    explanation = (
        "Members of a CC may enter into an Association Agreement to govern their internal affairs, division of duties, "
        "voting protocols, and dispute procedures. Unlike the Founding Statement (CK1), the Association Agreement is not a public document."
    )
    marking_points = [
        "Identifies Association Agreement as the internal governing contract of a CC.",
        "Explains that it regulates member voting rights, duties, and operational relationships.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "CC")

    return make_ownership_question(
        subskill_id="24_close_corporation_management_internal_relations",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_association_agreement_with_founding_statement",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Understanding",
    )


def build_25_close_corporation_advantages_and_limitations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which of the following summarizes the principal advantage and the main structural limitation "
        "of a Close Corporation?"
    )
    options = [
        "Advantage: Separate legal personality and limited liability with simpler compliance; Limitation: Membership capped at 10, restricting capital growth.",
        "Advantage: Can offer shares to the public on the JSE; Limitation: Members bear unlimited personal liability.",
        "Advantage: Zero taxation on corporate profits; Limitation: Must be dissolved after exactly five years.",
        "Advantage: Owners have no personal involvement in management; Limitation: Requires at least 50 directors.",
    ]
    correct_idx = 0
    explanation = (
        "The primary benefit of a CC is separate legal entity status and limited liability without the heavy statutory formalities "
        "of public companies. Its major limitation is the 10-member ceiling, which severely restricts capital expansion."
    )
    marking_points = [
        "Identifies advantages: limited liability, separate legal personality, relatively simple administration.",
        "Identifies limitation: 10-member cap restricting capital accumulation.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "CC")

    return make_ownership_question(
        subskill_id="25_close_corporation_advantages_and_limitations",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misassessing_cc_operational_boundaries",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


# ---------------------------------------------------------------------------
# Registry Map 01 to 25
# ---------------------------------------------------------------------------
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_concept_form_of_ownership_definition": build_01_concept_form_of_ownership_definition,
    "02_criteria_legal_personality_distinction": build_02_criteria_legal_personality_distinction,
    "03_criteria_limited_vs_unlimited_liability": build_03_criteria_limited_vs_unlimited_liability,
    "04_criteria_continuity_of_existence": build_04_criteria_continuity_of_existence,
    "05_criteria_management_control_delegation": build_05_criteria_management_control_delegation,
    "06_criteria_capital_formation_capacity": build_06_criteria_capital_formation_capacity,
    "07_criteria_taxation_progressive_vs_corporate": build_07_criteria_taxation_progressive_vs_corporate,
    "08_criteria_formation_procedure_formalities": build_08_criteria_formation_procedure_formalities,
    "09_profit_vs_non_profit_distinction": build_09_profit_vs_non_profit_distinction,
    "10_sole_trader_definition_characteristics": build_10_sole_trader_definition_characteristics,
    "11_sole_trader_unlimited_liability_risk": build_11_sole_trader_unlimited_liability_risk,
    "12_sole_trader_continuity_vulnerability": build_12_sole_trader_continuity_vulnerability,
    "13_sole_trader_advantages_flexibility": build_13_sole_trader_advantages_flexibility,
    "14_sole_trader_disadvantages_growth_limits": build_14_sole_trader_disadvantages_growth_limits,
    "15_partnership_definition_formation": build_15_partnership_definition_formation,
    "16_partnership_contract_essential_clauses": build_16_partnership_contract_essential_clauses,
    "17_partnership_joint_and_several_liability": build_17_partnership_joint_and_several_liability,
    "18_partnership_continuity_and_dissolution": build_18_partnership_continuity_and_dissolution,
    "19_partnership_advantages_pooled_resources": build_19_partnership_advantages_pooled_resources,
    "20_partnership_disadvantages_interpersonal_conflict": build_20_partnership_disadvantages_interpersonal_conflict,
    "21_close_corporation_cc_nature_grandfathering": build_21_close_corporation_cc_nature_grandfathering,
    "22_close_corporation_membership_parameters": build_22_close_corporation_membership_parameters,
    "23_close_corporation_legal_personality_liability": build_23_close_corporation_legal_personality_liability,
    "24_close_corporation_management_internal_relations": build_24_close_corporation_management_internal_relations,
    "25_close_corporation_advantages_and_limitations": build_25_close_corporation_advantages_and_limitations,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

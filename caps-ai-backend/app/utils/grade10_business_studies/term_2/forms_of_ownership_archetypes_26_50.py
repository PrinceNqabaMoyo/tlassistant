"""Grade 10 Business Studies - Term 2 - Topic 8: Forms of ownership.
Archetype builders 26 to 50.

Covers:
- Private Company ((Pty) Ltd): Nature, MOI/CIPC, Governance, Share Restrictions, Audit Rules, Pros/Cons
- Personal Liability Company (Inc.): Nature, Joint & Several Director Liability
- Public Company (Ltd): Nature, Prospectus, Governance & AGM, Statutory Audits, JSE Listing, Pros/Cons
- State-Owned Company (SOC Ltd): Nature, Public Mandate, Key Examples
- Non-Profit Company (NPC): Public Benefit Purpose, Section 18A Tax Status, Asset Lock
- Co-operatives: Principles, 1-Member-1-Vote, Types in SA, Registration Requirements
- Comparative Evaluation & Master Transition Case: Sole Trader vs (Pty) Ltd, (Pty) Ltd vs Ltd, Strategic Selection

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
    build_company_capital_structure_svg,
    build_forms_comparison_matrix_svg,
    build_liability_continuity_decision_tree_svg,
    make_ownership_question,
    pick_ownership_enterprise,
)

# ---------------------------------------------------------------------------
# Archetype Builders 26 to 50
# ---------------------------------------------------------------------------

def build_26_private_company_pty_ltd_legal_nature(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Under the South African Companies Act 71 of 2008, what is the legal nature and liability framework "
        "of a private company ((Proprietary) Limited / (Pty) Ltd)?"
    )
    options = [
        "A separate juristic person with perpetual succession, where shareholders enjoy limited liability up to the nominal value of their shares.",
        "An unincorporated association where the founding director carries unlimited personal liability for all corporate debts.",
        "A municipal entity governed directly by the provincial Department of Cooperative Governance.",
        "A temporary partnership that is legally dissolved at the conclusion of every twelve-month financial cycle.",
    ]
    correct_idx = 0
    explanation = (
        "A private company is an incorporated juristic person separate from its shareholders and directors. Shareholders have limited liability "
        "(they cannot lose more than the money they invested in shares), and the company enjoys perpetual succession."
    )
    marking_points = [
        "Identifies private company as a separate juristic entity with perpetual continuity.",
        "Explains that shareholders enjoy limited liability protecting personal assets.",
    ]
    diag = build_company_capital_structure_svg(seed, "PRIVATE")

    return make_ownership_question(
        subskill_id="26_private_company_pty_ltd_legal_nature",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_private_company_legal_status",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_27_private_company_formation_moi_cipc(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is the primary constitutional founding document required to register and incorporate a private company "
        "with the Companies and Intellectual Property Commission (CIPC)?"
    )
    options = [
        "Memorandum of Incorporation (MOI).",
        "Founding Statement CK1.",
        "Statutory Public Prospectus.",
        "National Credit Regulator Registration Certificate.",
    ]
    correct_idx = 0
    explanation = (
        "Under the Companies Act 71 of 2008, the sole constitutional founding document of a company is the Memorandum of Incorporation (MOI). "
        "It sets out the rights, duties, and responsibilities of shareholders, directors, and the company."
    )
    marking_points = [
        "Identifies the Memorandum of Incorporation (MOI) as the constitutional document of a company.",
        "Recognizes that CIPC requires the MOI for formal registration.",
    ]
    diag = build_company_capital_structure_svg(seed, "PRIVATE")

    return make_ownership_question(
        subskill_id="27_private_company_formation_moi_cipc",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_moi_with_legacy_founding_statements",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Remembering",
    )


def build_28_private_company_shareholders_and_directors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What are the statutory minimum requirements for shareholders and directors in a private company ((Pty) Ltd) "
        "under South African corporate law?"
    )
    options = [
        "At least one shareholder and at least one director (the sole shareholder may also serve as the sole director).",
        "At least three shareholders and a mandatory minimum of seven non-executive directors.",
        "Exactly ten shareholders and zero directors, managed exclusively by an independent accounting officer.",
        "Minimum fifty shareholders and at least three executive directors approved by Parliament.",
    ]
    correct_idx = 0
    explanation = (
        "Under the Companies Act 2008, a private company requires at least one shareholder and at least one director. "
        "A single person can act as both the sole shareholder and the sole director."
    )
    marking_points = [
        "States minimum requirements: at least 1 shareholder and at least 1 director.",
        "Confirms that one natural person can fulfill both roles simultaneously.",
    ]
    diag = build_company_capital_structure_svg(seed, "PRIVATE")

    return make_ownership_question(
        subskill_id="28_private_company_shareholders_and_directors",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_minimum_shareholder_and_director_numbers",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_29_private_company_capital_and_share_restriction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the capital and governance comparison diagram. What major legal restriction applies to the shares "
        "of a private company ((Pty) Ltd)?"
    )
    options = [
        "Shares cannot be offered to the general public, and share transfers are restricted by the Memorandum of Incorporation.",
        "Shares must be freely traded on the open market of the Johannesburg Stock Exchange.",
        "Shareholders are prohibited from receiving any cash dividends or capital growth.",
        "The company is legally prohibited from having more than two shareholders at any time.",
    ]
    correct_idx = 0
    explanation = (
        "A private company's MOI must restrict the transferability of its shares and prohibit offering any of its securities "
        "to the general public. Private company shares cannot be listed or traded openly on a public stock exchange."
    )
    marking_points = [
        "Identifies prohibition against offering shares or securities to the public.",
        "States that share transfers are restricted according to the MOI.",
    ]
    diag = build_company_capital_structure_svg(seed, "PRIVATE")

    return make_ownership_question(
        subskill_id="29_private_company_capital_and_share_restriction",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="assuming_private_companies_can_issue_public_shares",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_30_private_company_financial_reporting_audit_exemption(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How does the Companies Act 71 of 2008 regulate the external auditing of annual financial statements "
        "for private companies ((Pty) Ltd)?"
    )
    options = [
        "Private companies are generally exempt from mandatory external audits unless their Public Interest Score (PIS) exceeds statutory thresholds or their MOI requires it.",
        "Every private company must submit daily audited financial statements to the South African Reserve Bank.",
        "Auditing is strictly prohibited for all privately held commercial corporations in South Africa.",
        "Only foreign-owned private companies are permitted to compile financial statements.",
    ]
    correct_idx = 0
    explanation = (
        "Unlike public companies, private companies are not automatically required to undergo a full independent statutory audit, "
        "unless they exceed certain Public Interest Score (PIS) thresholds (e.g. 100 or 350 points) or their MOI voluntarily stipulates an audit."
    )
    marking_points = [
        "Explains that statutory audits for private companies depend on the Public Interest Score (PIS) or MOI provisions.",
        "Contrasts this conditional requirement with mandatory annual audits for public companies.",
    ]
    diag = build_company_capital_structure_svg(seed, "PRIVATE")

    return make_ownership_question(
        subskill_id="30_private_company_financial_reporting_audit_exemption",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="believing_all_companies_have_identical_audit_mandates",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Analyzing",
    )


def build_31_private_company_advantages_growth_potential(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which of the following describes a prominent advantage of structuring a growing business as a private company ((Pty) Ltd)?"
    )
    options = [
        "Limited liability for shareholders, perpetual succession, no statutory maximum limit on shareholders, and enhanced commercial credibility.",
        "Complete freedom from paying corporate income tax or registering employees for UIF.",
        "Ability to forcibly seize neighboring private property for corporate expansion without compensation.",
        "Automatic listing on international stock exchanges without submitting financial records.",
    ]
    correct_idx = 0
    explanation = (
        "The Companies Act 2008 removed the former 50-shareholder limit for private companies, allowing unlimited private shareholders. "
        "Combined with limited liability and perpetual succession, this provides an excellent vehicle for substantial expansion."
    )
    marking_points = [
        "Identifies key advantages: limited liability, perpetual succession, no maximum shareholder limit.",
        "Notes enhanced credibility with lenders, suppliers, and institutional clients.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PTY")

    return make_ownership_question(
        subskill_id="31_private_company_advantages_growth_potential",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="overlooking_expanded_shareholder_capacity_under_2008_act",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_32_private_company_disadvantages_compliance_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is a primary disadvantage and operational burden of operating as a private company ((Pty) Ltd) "
        "compared to a sole trader?"
    )
    options = [
        "Greater formation expenses, administrative complexity, ongoing statutory filings with CIPC, and compliance with the Companies Act.",
        "The founder must personally repay all corporate debts out of private pocket if the company goes into liquidation.",
        "The company is legally prohibited from hiring more than five full-time employees.",
        "The business must close down permanently whenever a director takes annual leave.",
    ]
    correct_idx = 0
    explanation = (
        "Disadvantages of a private company include higher setup and legal costs (MOI, CIPC fees), administrative record-keeping, "
        "statutory annual returns to CIPC, compliance with the Companies Act, and potential restrictions on share liquidity."
    )
    marking_points = [
        "Identifies administrative complexity and CIPC statutory compliance costs as key drawbacks.",
        "Contrasts formal legal procedures with informal simplicity of unincorporated businesses.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PTY")

    return make_ownership_question(
        subskill_id="32_private_company_disadvantages_compliance_costs",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_corporate_regulatory_burden",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_33_personal_liability_company_inc_nature(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which types of professional practitioners in South Africa typically register as a Personal Liability Company "
        "using the suffix 'Incorporated' or 'Inc.'?"
    )
    options = [
        "Attorneys, medical practitioners, chartered accountants, and engineers whose regulatory bodies mandate personal accountability.",
        "Street vendors and informal spaza shop operators trading fast-moving perishable consumer goods.",
        "Heavy mineral mining conglomerates listed on the London and New York stock exchanges.",
        "Voluntary charitable feeding schemes distributing free soup to destitute families.",
    ]
    correct_idx = 0
    explanation = (
        "A Personal Liability Company (name ends in 'Inc.' or 'Incorporated') is used primarily by professional service providers "
        "(such as attorneys, doctors, and engineers) whose statutory councils require practitioners to retain personal liability for professional work."
    )
    marking_points = [
        "Identifies professional practices (attorneys, doctors, accountants) as primary users of Inc. structures.",
        "Recognizes that professional ethical bodies prohibit sheltering professional negligence behind limited liability.",
    ]
    diag = build_liability_continuity_decision_tree_svg(seed, "LIABILITY")

    return make_ownership_question(
        subskill_id="33_personal_liability_company_inc_nature",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misidentifying_personal_liability_company_purpose",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_34_personal_liability_company_director_joint_liability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is the distinctive statutory liability rule governing the directors of a Personal Liability Company (Inc.) "
        "under Section 19(3) of the South African Companies Act?"
    )
    options = [
        "Directors (past and present) are jointly and severally liable together with the company for all contractual debts incurred during their periods of office.",
        "Directors are entirely immune from all commercial and civil liability under all circumstances.",
        "Directors are only liable if they own more than 95% of the issued voting shares.",
        "Creditors may only claim against directors after thirty years of non-payment by the company.",
    ]
    correct_idx = 0
    explanation = (
        "In a Personal Liability Company, the directors and former directors are jointly and severally liable, together with the company, "
        "for any debts and liabilities contracted during their respective terms of office."
    )
    marking_points = [
        "States that directors are jointly and severally liable with the company for debts contracted during their tenure.",
        "Highlights the unique exception to standard corporate limited liability.",
    ]
    diag = build_liability_continuity_decision_tree_svg(seed, "LIABILITY")

    return make_ownership_question(
        subskill_id="34_personal_liability_company_director_joint_liability",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="assuming_inc_directors_have_standard_limited_liability",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Analyzing",
    )


def build_35_public_company_ltd_legal_nature_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is the primary commercial purpose and defining characteristic of a Public Company (name ending in 'Limited' or 'Ltd')?"
    )
    options = [
        "To raise substantial investment capital by issuing shares and securities to the general public, often listed on the stock exchange.",
        "To operate exclusively as a state department providing free municipal sanitation.",
        "To provide a tax-free vehicle for small family partnerships with fewer than three customers.",
        "To conduct secret business operations without filing any financial records with regulatory authorities.",
    ]
    correct_idx = 0
    explanation = (
        "A public company is designed to aggregate capital from broad segments of the public and institutional investors. "
        "Its shares can be publicly offered and traded on stock markets like the JSE, and its name must end with 'Limited' or 'Ltd'."
    )
    marking_points = [
        "Defines public company as a corporate body designed to raise capital from the investing public.",
        "Recognizes the ability to offer transferable shares and list on financial exchanges.",
    ]
    diag = build_company_capital_structure_svg(seed, "PUBLIC")

    return make_ownership_question(
        subskill_id="35_public_company_ltd_legal_nature_purpose",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_public_company_purpose",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_36_public_company_naming_and_prospectus_mandate(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Before a public company (Ltd) may legally invite members of the general public to subscribe for shares, "
        "which legal document must it publish and file with the CIPC?"
    )
    options = [
        "A formal Prospectus disclosing full verified details of the company's financial status, directors, and commercial prospects.",
        "An informal handwritten memo posted on the local community noticeboard.",
        "A standard wholesale commercial delivery invoice.",
        "A municipal zoning clearance certificate.",
    ]
    correct_idx = 0
    explanation = (
        "A public company must issue a formal Prospectus containing comprehensive, audited details of its financial performance, "
        "directors, risks, and intended use of capital before offering shares to the public. The prospectus must be registered with CIPC."
    )
    marking_points = [
        "Identifies the formal Prospectus as the required legal disclosure document.",
        "Explains that the prospectus must be approved and registered with CIPC before public share subscription.",
    ]
    diag = build_company_capital_structure_svg(seed, "PUBLIC")

    return make_ownership_question(
        subskill_id="36_public_company_naming_and_prospectus_mandate",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="failing_to_recognize_prospectus_mandate",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_37_public_company_governance_board_and_agm(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Under the Companies Act 71 of 2008, what is the statutory minimum number of directors required for a public company (Ltd), "
        "and what annual governance forum must it convene?"
    )
    options = [
        "A minimum of three directors, and it must convene a mandatory Annual General Meeting (AGM) of shareholders.",
        "A minimum of one director, and meetings with shareholders are strictly voluntary once every decade.",
        "Exactly twenty directors, and it must hold weekly parliamentary hearings.",
        "Zero directors, with governance managed solely through online public opinion polls.",
    ]
    correct_idx = 0
    explanation = (
        "A public company must have at least three directors. It is legally mandated to hold an Annual General Meeting (AGM) "
        "within 18 months of incorporation, and thereafter once every calendar year (no more than 15 months apart), to present audited financials and elect directors."
    )
    marking_points = [
        "States the statutory requirement: minimum 3 directors for a public company.",
        "Identifies mandatory Annual General Meeting (AGM) of shareholders.",
    ]
    diag = build_company_capital_structure_svg(seed, "PUBLIC")

    return make_ownership_question(
        subskill_id="37_public_company_governance_board_and_agm",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_director_thresholds_between_private_and_public_companies",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Remembering",
    )


def build_38_public_company_financial_disclosure_statutory_audit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Why does South African corporate legislation impose mandatory annual external independent audits "
        "and public financial disclosure on all public companies (Ltd)?"
    )
    options = [
        "To protect public investors, creditors, and shareholders by ensuring transparency, accountability, and reliability in reported financial statements.",
        "To enable competitors to copy the proprietary manufacturing recipes of the company without paying royalties.",
        "To eliminate all income tax liabilities owed by the corporation to the National Treasury.",
        "To ensure that only registered commercial banks are allowed to buy wholesale goods.",
    ]
    correct_idx = 0
    explanation = (
        "Because public companies utilize public funds and trade securities openly, mandatory external audits by registered independent auditors "
        "safeguard investor confidence, prevent fraud, and provide transparent disclosure to capital markets."
    )
    marking_points = [
        "Explains that mandatory independent audits safeguard public investor capital.",
        "Highlights statutory transparency and market accountability obligations under the Companies Act.",
    ]
    diag = build_company_capital_structure_svg(seed, "PUBLIC")

    return make_ownership_question(
        subskill_id="38_public_company_financial_disclosure_statutory_audit",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="underestimating_reasons_for_public_company_transparency",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_39_public_company_advantages_liquidity_capital(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which of the following highlights the primary commercial and financial benefits of a public company (Ltd)?"
    )
    options = [
        "Unrivalled capacity to raise massive equity capital, freely transferable liquid shares, limited liability, and perpetual corporate continuity.",
        "Total secrecy of financial statements and zero statutory record-keeping obligations.",
        "Immunity of executive directors from all criminal and civil law enforcement.",
        "Absolute right of the founding CEO to spend company reserves without board approval.",
    ]
    correct_idx = 0
    explanation = (
        "Major advantages of a public company include access to large capital pools via public share and bond offerings, "
        "shareholder liquidity (shares can be sold quickly on the JSE), limited liability, and professional governance."
    )
    marking_points = [
        "Identifies capacity to mobilize vast capital through public share issues.",
        "Highlights high liquidity of shares and separation of ownership from management.",
    ]
    diag = build_company_capital_structure_svg(seed, "PUBLIC")

    return make_ownership_question(
        subskill_id="39_public_company_advantages_liquidity_capital",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misunderstanding_public_company_benefits",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_40_public_company_disadvantages_takeover_and_loss_of_control(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What is a significant governance vulnerability and disadvantage faced by founders who list their business "
        "as a public company on the JSE?"
    )
    options = [
        "Original founders may lose operational control through shareholder dilution, board voting, or hostile corporate takeovers.",
        "The founders are forced to pay double personal income tax on all sales made by retail stores.",
        "The company is legally prohibited from borrowing money from commercial banks.",
        "All corporate property automatically reverts to the municipality after three years.",
    ]
    correct_idx = 0
    explanation = (
        "Because public company shares are freely traded, external investors can accumulate voting stakes, potentially replacing "
        "the founding management team or executing hostile takeovers. High compliance costs and disclosure obligations also reduce strategic secrecy."
    )
    marking_points = [
        "Identifies risk of dilution and loss of managerial control by founding entrepreneurs.",
        "Highlights vulnerability to hostile takeovers and heavy compliance costs.",
    ]
    diag = build_company_capital_structure_svg(seed, "PUBLIC")

    return make_ownership_question(
        subskill_id="40_public_company_disadvantages_takeover_and_loss_of_control",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="overlooking_loss_of_control_risk_in_public_listings",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_41_state_owned_company_soc_ltd_nature_mandate(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "How is a State-Owned Company (name ending in 'SOC Ltd') defined under South African corporate law, "
        "and what is its foundational mandate?"
    )
    options = [
        "An enterprise in which the state holds ownership control, established to provide strategic public infrastructure, basic services, or socio-economic development.",
        "A private partnership between two local municipal councilors operating a neighborhood fast-food franchise.",
        "An informal community stokvel established to buy bulk groceries at wholesale prices.",
        "A foreign multinational corporation operating offshore without paying South African import tariffs.",
    ]
    correct_idx = 0
    explanation = (
        "A State-Owned Company (SOC Ltd) is an enterprise falling within the Public Finance Management Act (PFMA) or owned by the government, "
        "established to meet socio-economic and strategic public development mandates (e.g. power generation, rail freight, water infrastructure)."
    )
    marking_points = [
        "Defines SOC Ltd as an enterprise owned or controlled by the state.",
        "Explains its mandate to deliver strategic public infrastructure and socio-economic services.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PUBLIC")

    return make_ownership_question(
        subskill_id="41_state_owned_company_soc_ltd_nature_mandate",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misdefining_state_owned_companies",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_42_state_owned_company_examples_and_challenges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which of the following pairs correctly identifies prominent South African State-Owned Companies (SOC Ltd), "
        "and what fundamental challenge do they frequently confront?"
    )
    options = [
        "Eskom SOC Ltd and Transnet SOC Ltd; balancing public social service mandates with commercial financial sustainability and operational efficiency.",
        "Shoprite Ltd and Pick n Pay Ltd; inability to sell food to private retail consumers.",
        "Sasol Ltd and Anglo American Ltd; total prohibition against hiring South African engineers.",
        "Discovery Ltd and Vodacom Ltd; requirement to distribute free mobile phones to all citizens.",
    ]
    correct_idx = 0
    explanation = (
        "Prominent SOCs include Eskom, Transnet, SABC, and the Post Office. A major ongoing challenge is balancing their socio-economic mandate "
        "(affordable services for all citizens) with commercial viability, sound corporate governance, and debt management."
    )
    marking_points = [
        "Identifies Eskom and Transnet as major South African State-Owned Companies.",
        "Explains the operational dilemma of balancing public developmental mandates with fiscal viability.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "PUBLIC")

    return make_ownership_question(
        subskill_id="42_state_owned_company_examples_and_challenges",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_private_listed_companies_with_state_owned_enterprises",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_43_non_profit_company_npc_purpose_and_assets(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Under the Companies Act 71 of 2008, what strict legal restriction applies to the assets, net income, "
        "and liquidation proceeds of a Non-Profit Company (NPC)?"
    )
    options = [
        "Income and assets must be applied solely to advancing its stated public benefit objectives; no dividends or capital may be distributed to incorporators or directors.",
        "All net income must be split equally among the founding directors as year-end executive bonuses.",
        "Upon dissolution, remaining corporate funds are transferred to the personal bank accounts of the directors' families.",
        "The company must invest 100% of all public donations in speculative offshore cryptocurrency markets.",
    ]
    correct_idx = 0
    explanation = (
        "An NPC is subject to an asset lock. All income and assets must be applied solely to promoting its public benefit or social objectives. "
        "Upon winding up, residual assets must be transferred to another NPC or public benefit organization, never distributed to members or directors."
    )
    marking_points = [
        "Explains that NPC income and assets must be applied exclusively to public benefit objectives.",
        "Highlights the prohibition against distributing profits or dividends to incorporators/directors (asset lock).",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "ALL")

    return make_ownership_question(
        subskill_id="43_non_profit_company_npc_purpose_and_assets",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="assuming_npc_directors_can_draw_dividend_distributions",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_44_non_profit_company_governance_and_tax_exemption(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What governance structure is required for an NPC (minimum directors), and how can it obtain tax exemption "
        "on donor funding in South Africa?"
    )
    options = [
        "It must appoint at least three directors, and apply for Public Benefit Organisation (PBO) status under Section 18A of the Income Tax Act.",
        "It requires only one director, and is automatically exempt from all municipal water and electricity tariffs.",
        "It must be managed by the Minister of Trade and Industry, with zero private citizen involvement.",
        "It must issue non-voting shares traded daily on the Johannesburg Stock Exchange.",
    ]
    correct_idx = 0
    explanation = (
        "An NPC requires at least three directors. To qualify for tax exemption on revenues and allow donors to deduct donations "
        "from their taxable income, the NPC must register as a Public Benefit Organisation (PBO) under Section 18A / Section 30 with SARS."
    )
    marking_points = [
        "States minimum director requirement: at least 3 directors for an NPC.",
        "Explains SARS Section 18A PBO registration for donor tax-deductibility and tax exemption.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "ALL")

    return make_ownership_question(
        subskill_id="44_non_profit_company_governance_and_tax_exemption",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_npc_incorporation_with_sars_pbo_tax_exemption",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Understanding",
    )


def build_45_cooperatives_principles_and_values(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Which internationally recognized democratic governance principle is central to the operation "
        "of a Co-operative in South Africa?"
    )
    options = [
        "One member, one vote, regardless of the amount of capital or shares contributed by each individual member.",
        "Voting power proportional to the monetary rand value of equity shares held by the investor.",
        "Decisions made exclusively by external commercial banks holding commercial debt debentures.",
        "The oldest founding member holds absolute veto power over all commercial resolutions.",
    ]
    correct_idx = 0
    explanation = (
        "Co-operatives operate on the core principle of democratic member control: 'one member, one vote'. Unlike joint-stock companies "
        "where voting power is tied to share ownership, every member in a co-operative has equal voice regardless of capital contributed."
    )
    marking_points = [
        "Identifies 'one member, one vote' as the defining democratic principle of co-operatives.",
        "Contrasts democratic member control with share-weighted voting in companies.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "CO-OP")

    return make_ownership_question(
        subskill_id="45_cooperatives_principles_and_values",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="assuming_cooperatives_use_share_weighted_voting",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_46_cooperatives_types_in_south_africa(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "A group of 30 smallholder grain farmers combine their financial resources to purchase bulk fertilizer, "
        "share expensive harvesters, and negotiate bulk transport tariffs. Which type of co-operative have they established?"
    )
    options = [
        "An Agricultural Co-operative.",
        "A Financial Services / Banking Co-operative (SACCO).",
        "A Housing Co-operative.",
        "A Consumer Wholesale Co-operative.",
    ]
    correct_idx = 0
    explanation = (
        "An Agricultural Co-operative enables producers to pool resources for purchasing farm inputs (fertilizer, seeds), "
        "sharing expensive machinery, processing produce, and marketing harvests collectively to achieve economies of scale."
    )
    marking_points = [
        "Classifies the enterprise as an Agricultural Co-operative based on pooling of farming inputs and equipment.",
        "Demonstrates understanding of co-operative classifications in South Africa.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "CO-OP")

    return make_ownership_question(
        subskill_id="46_cooperatives_types_in_south_africa",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misclassifying_types_of_cooperatives",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Applying",
    )


def build_47_cooperatives_registration_and_naming(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "What are the statutory formation requirements under the Co-operatives Act regarding minimum membership "
        "and legal naming convention for a primary co-operative in South Africa?"
    )
    options = [
        "A minimum of five members, and the registered name must end with the words 'Co-operative Limited' or 'Co-op Ltd'.",
        "At least fifty directors, and the name must end with 'State Corporation'.",
        "Exactly two partners, and the name must include 'Unincorporated & Associates'.",
        "A single natural person, and the name must end with 'Proprietary Unlimited'.",
    ]
    correct_idx = 0
    explanation = (
        "Under the Co-operatives Act 14 of 2005 (as amended), a primary co-operative requires a minimum of five natural or juristic persons. "
        "The statutory naming rule mandates that the name must end with the words 'Co-operative Limited' or the abbreviation 'Co-op Ltd'."
    )
    marking_points = [
        "States minimum membership: at least 5 members for a primary co-operative.",
        "Identifies mandatory suffix: 'Co-operative Limited' or 'Co-op Ltd'.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "CO-OP")

    return make_ownership_question(
        subskill_id="47_cooperatives_registration_and_naming",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="misremembering_cooperative_statutory_thresholds",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Remembering",
    )


def build_48_comparative_matrix_sole_proprietor_vs_private_company(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the comparative legal matrix diagram. Which comparative statement accurately contrasts "
        "a sole proprietorship with a private company ((Pty) Ltd)?"
    )
    options = [
        "A sole proprietor has unlimited liability and no legal continuity, whereas a private company is a separate juristic entity offering limited liability and perpetual succession.",
        "A sole proprietor issues public shares on the JSE, whereas a private company is legally barred from owning movable assets.",
        "A sole proprietor pays flat corporate tax of 27%, whereas a private company pays personal income tax up to 45%.",
        "Both entities require a minimum of ten registered directors before commencing commercial operations.",
    ]
    correct_idx = 0
    explanation = (
        "A sole trader has no separate legal entity, unlimited liability, and lacks continuity. A private company ((Pty) Ltd) "
        "is an incorporated juristic person providing limited liability to shareholders and perpetual succession."
    )
    marking_points = [
        "Contrasts unlimited liability and lack of continuity in sole proprietorship with corporate privileges of (Pty) Ltd.",
        "Identifies separate legal entity status in a private company.",
    ]
    diag = build_forms_comparison_matrix_svg(seed, "SOLE")

    return make_ownership_question(
        subskill_id="48_comparative_matrix_sole_proprietor_vs_private_company",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="confusing_sole_proprietor_and_company_legal_attributes",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_49_comparative_matrix_private_vs_public_company(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    prompt = (
        "Refer to the company capital and governance model diagram. Which distinction correctly contrasts "
        "a Private Company ((Pty) Ltd) with a Public Company (Ltd)?"
    )
    options = [
        "A private company cannot offer shares to the public and needs minimum 1 director; a public company may invite public share subscriptions via a prospectus and requires minimum 3 directors.",
        "A private company requires an annual audit by the Auditor-General, while a public company never publishes financial statements.",
        "A private company must list on the Johannesburg Stock Exchange, while a public company is strictly forbidden from trading securities.",
        "A private company's name ends in 'Ltd', whereas a public company's name ends in '(Pty) Ltd'.",
    ]
    correct_idx = 0
    explanation = (
        "Private companies cannot offer shares to the public, restrict share transfers, and need at least 1 director. "
        "Public companies can raise capital from the general public via a registered prospectus, trade freely on stock exchanges, and require at least 3 directors."
    )
    marking_points = [
        "Contrasts restriction on public shares in (Pty) Ltd with public capital offerings via prospectus in Ltd.",
        "Distinguishes director minimums: 1 for private company vs 3 for public company.",
    ]
    diag = build_company_capital_structure_svg(seed, "COMPARISON")

    return make_ownership_question(
        subskill_id="49_comparative_matrix_private_vs_public_company",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="inverting_private_and_public_company_characteristics",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analyzing",
    )


def build_50_entrepreneurial_selection_master_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ent = pick_ownership_enterprise(rng)

    prompt = (
        "An entrepreneur successfully operating a sole proprietorship wants to expand into nationwide warehousing. "
        "She requires R15 million in capital from angel investors and wants to protect her family home from business insolvency risk. "
        "Which form of ownership should she select?"
    )
    options = [
        "Private Company ((Pty) Ltd), because it provides limited liability to protect personal assets and allows multiple equity investors without requiring expensive public JSE listing costs.",
        "General Partnership, because her partners will automatically bear all debts while she enjoys 100% limited liability.",
        "New Close Corporation, because it can be registered at the local police station with zero statutory compliance.",
        "Sole Trader, because personal borrowing from commercial banks is completely risk-free regardless of debt volume.",
    ]
    correct_idx = 0
    explanation = (
        "A private company ((Pty) Ltd) provides limited liability (shielding personal estate), separate legal personality, "
        "perpetual succession, and the ability to issue equity shares to angel investors, without the onerous and costly disclosure obligations of a public JSE listing."
    )
    marking_points = [
        "Evaluates entrepreneurial scenario criteria: liability protection and equity capital requirements.",
        "Justifies selection of Private Company ((Pty) Ltd) as the optimal expansion vehicle.",
    ]
    diag = build_liability_continuity_decision_tree_svg(seed, "DECISION")

    return make_ownership_question(
        subskill_id="50_entrepreneurial_selection_master_case",
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="recommending_inappropriate_ownership_structure_for_expansion",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Evaluating",
    )


# ---------------------------------------------------------------------------
# Registry Map 26 to 50
# ---------------------------------------------------------------------------
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_private_company_pty_ltd_legal_nature": build_26_private_company_pty_ltd_legal_nature,
    "27_private_company_formation_moi_cipc": build_27_private_company_formation_moi_cipc,
    "28_private_company_shareholders_and_directors": build_28_private_company_shareholders_and_directors,
    "29_private_company_capital_and_share_restriction": build_29_private_company_capital_and_share_restriction,
    "30_private_company_financial_reporting_audit_exemption": build_30_private_company_financial_reporting_audit_exemption,
    "31_private_company_advantages_growth_potential": build_31_private_company_advantages_growth_potential,
    "32_private_company_disadvantages_compliance_costs": build_32_private_company_disadvantages_compliance_costs,
    "33_personal_liability_company_inc_nature": build_33_personal_liability_company_inc_nature,
    "34_personal_liability_company_director_joint_liability": build_34_personal_liability_company_director_joint_liability,
    "35_public_company_ltd_legal_nature_purpose": build_35_public_company_ltd_legal_nature_purpose,
    "36_public_company_naming_and_prospectus_mandate": build_36_public_company_naming_and_prospectus_mandate,
    "37_public_company_governance_board_and_agm": build_37_public_company_governance_board_and_agm,
    "38_public_company_financial_disclosure_statutory_audit": build_38_public_company_financial_disclosure_statutory_audit,
    "39_public_company_advantages_liquidity_capital": build_39_public_company_advantages_liquidity_capital,
    "40_public_company_disadvantages_takeover_and_loss_of_control": build_40_public_company_disadvantages_takeover_and_loss_of_control,
    "41_state_owned_company_soc_ltd_nature_mandate": build_41_state_owned_company_soc_ltd_nature_mandate,
    "42_state_owned_company_examples_and_challenges": build_42_state_owned_company_examples_and_challenges,
    "43_non_profit_company_npc_purpose_and_assets": build_43_non_profit_company_npc_purpose_and_assets,
    "44_non_profit_company_governance_and_tax_exemption": build_44_non_profit_company_governance_and_tax_exemption,
    "45_cooperatives_principles_and_values": build_45_cooperatives_principles_and_values,
    "46_cooperatives_types_in_south_africa": build_46_cooperatives_types_in_south_africa,
    "47_cooperatives_registration_and_naming": build_47_cooperatives_registration_and_naming,
    "48_comparative_matrix_sole_proprietor_vs_private_company": build_48_comparative_matrix_sole_proprietor_vs_private_company,
    "49_comparative_matrix_private_vs_public_company": build_49_comparative_matrix_private_vs_public_company,
    "50_entrepreneurial_selection_master_case": build_50_entrepreneurial_selection_master_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

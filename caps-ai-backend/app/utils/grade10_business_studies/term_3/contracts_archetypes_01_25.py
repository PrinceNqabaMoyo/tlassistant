"""Grade 10 Business Studies - Term 4 - Topic 16: Contracts.
Archetypes 01 to 25.

Grounding:
- curriculum_docs_auto/BusinessStudies_Gr10/Term 4/05. Contracts.md
- CAPS Term 4 Business Studies Curriculum Requirements

Strict Standards:
- Subskills 01-25 with semantic IDs
- Zero synthetic shims
- Zero diagram description leaks
- 6-pillar generator contract
- File size strictly < 1500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict

from .contracts_common import (
    build_commercial_contracts_matrix_svg,
    build_contract_validity_framework_svg,
    make_contract_question,
    pick_contract_scenario,
)


def generate_archetype_01(seed: int) -> Dict[str, Any]:
    """01_meaning_and_enforceability_of_contract: Legal definition and enforceability of a contract."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "01_meaning_and_enforceability_of_contract"

    prompt = (
        f"'{scen['business']}' in {scen['city']} enters into an agreement with a logistics supplier. "
        "Which statement provides the authentic legal definition of a contract according to South African commercial law?"
    )
    options = [
        "An agreement enforceable by law between two or more parties, in which they promise to fulfill certain legally binding obligations.",
        "An informal social promise between friends that carries no legal consequences if broken.",
        "A unilateral announcement published in a newspaper that forces the public to purchase goods.",
        "A verbal suggestion made during a business luncheon that cannot be challenged in a magistrate's court.",
    ]
    expl = "Per CAPS, a contract is formally defined as an agreement enforceable by law between two or more parties, creating legally binding obligations."
    schema = [
        "Define contract as an agreement enforceable by law between two or more parties",
        "Identify creation of legally binding obligations and mutual commitments",
    ]
    diag = build_contract_validity_framework_svg(seed, "OFFER")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_contract_definition", diag, "easy", "Remembering")


def generate_archetype_02(seed: int) -> Dict[str, Any]:
    """02_parties_to_a_contract_and_obligations: Identifying parties and reciprocal duties."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "02_parties_to_a_contract_and_obligations"

    prompt = (
        f"In an agreement signed between '{scen['business']}' (represented by {scen['owner']}) and a commercial equipment supplier, "
        "what does the principle of 'reciprocal contractual obligations' require from the parties?"
    )
    options = [
        "Each party is legally bound to perform their agreed duty (such as delivering machinery or paying the agreed price) in exchange for the other party's performance.",
        "The supplier must deliver goods for free whenever the buyer experiences cash flow shortages.",
        "The buyer has the exclusive right to alter the payment amount at will without notifying the supplier.",
        "Only one party has legal duties, while the other party has no obligations whatsoever.",
    ]
    expl = "In a reciprocal contract, both parties undertake binding duties: one party's right corresponds to the other party's obligation (e.g. delivery against payment)."
    schema = [
        "Explain reciprocal nature of contractual obligations",
        "Identify binding duties undertaken by respective parties",
    ]
    diag = build_contract_validity_framework_svg(seed, "OFFER")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_reciprocal_obligations", diag, "medium", "Understanding")


def generate_archetype_03(seed: int) -> Dict[str, Any]:
    """03_essential_elements_offer_and_acceptance: Mutual consensus through offer and acceptance."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "03_essential_elements_offer_and_acceptance"

    prompt = (
        f"{scen['owner']} emails a formal written quotation to sell {scen['activity']} products at R150 per unit, "
        "stating that the quotation is open for 14 days. The customer replies on Day 5: 'I accept your quote unconditionally.' "
        "What legal conclusion arises under the principles of offer and acceptance?"
    )
    options = [
        "A valid, legally binding agreement is concluded because an unequivocal offer was met with an unconditional acceptance.",
        "No agreement exists because all commercial contracts require the approval of a High Court judge.",
        "The agreement is invalid because acceptance must always be delivered by hand in physical paper format.",
        "The seller is entitled to double the price immediately before delivering the goods.",
    ]
    expl = "A contract comes into legal existence when a clear, definite offer is unequivocally accepted without modifications within the validity period."
    schema = [
        "Identify valid conclusion of contract via unequivocal offer and unconditional acceptance",
        "Explain legal significance of mutual consensus (meeting of minds)",
    ]
    diag = build_contract_validity_framework_svg(seed, "OFFER")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_offer_and_acceptance", diag, "medium", "Applying")


def generate_archetype_04(seed: int) -> Dict[str, Any]:
    """04_voluntary_consensus_absence_of_duress: Voluntary consent and absence of coercion / duress."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "04_voluntary_consensus_absence_of_duress"

    prompt = (
        f"A competitor threatens to physically vandalize '{scen['business']}'s operating premises in {scen['city']} "
        f"unless {scen['owner']} signs an agreement surrendering a lucrative delivery contract. "
        "Why is an agreement signed under physical threats or coercion legally flawed?"
    )
    options = [
        "It lacks voluntary consensus (genuine meeting of minds) due to duress, making the contract voidable at the option of the victimized party.",
        "It is fully valid and legally enforceable because the signature itself proves willing agreement.",
        "It is automatically transformed into an employment contract under the BCEA.",
        "It requires the victim to pay financial damages to the party making the threats.",
    ]
    expl = "A valid contract requires voluntary consensus. Agreements signed under duress, threat, or intimidation lack genuine consent and are voidable by the aggrieved party."
    schema = [
        "Explain impact of duress on voluntary consensus and contractual validity",
        "Classify contracts induced by intimidation as voidable by the victim",
    ]
    diag = build_contract_validity_framework_svg(seed, "OFFER")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_duress_and_consent", diag, "medium", "Analyzing")


def generate_archetype_05(seed: int) -> Dict[str, Any]:
    """05_contractual_capacity_minors_and_insolvency: Legal capacity of contracting parties."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "05_contractual_capacity_minors_and_insolvency"

    prompt = (
        "Under South African law, which of the following individuals possesses FULL, unassisted contractual capacity "
        "to enter into a commercial lease agreement on behalf of a business?"
    )
    options = [
        "A mentally competent adult aged 28 who is solvent and not under curatorship.",
        "A 14-year-old minor acting without the consent or assistance of a parent or legal guardian.",
        "An individual whose estate has been declared insolvent by the High Court and has not yet been rehabilitated.",
        "A person who was clinically intoxicated and incapable of understanding the transaction at the time of signing.",
    ]
    expl = "Contractual capacity requires reaching the legal age of majority (18 in SA), being mentally sound, and being solvent. Unassisted minors and unrehabilitated insolvents have restricted capacity."
    schema = [
        "Identify requirements for full contractual capacity under South African law",
        "Recognize legal restrictions on unassisted minors and unrehabilitated insolvents",
    ]
    diag = build_contract_validity_framework_svg(seed, "CAPACITY")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_contractual_capacity", diag, "easy", "Understanding")


def generate_archetype_06(seed: int) -> Dict[str, Any]:
    """06_legality_and_public_policy_requirement: Lawfulness of contractual purpose and public policy."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "06_legality_and_public_policy_requirement"

    prompt = (
        f"Two merchants sign a written contract agreeing to import banned counterfeit medicine into South Africa and share the profits. "
        "Why will a South African court refuse to enforce this agreement if one party fails to pay the other?"
    )
    options = [
        "The agreement is void and unenforceable because its subject matter is illegal and contrary to statutory law and public policy.",
        "The agreement can only be enforced if both merchants hold degrees in pharmacology.",
        "The court will enforce the contract but charge a 50% municipal stamp duty fee.",
        "The agreement is valid as long as both parties signed in front of a commissioner of oaths.",
    ]
    expl = "The lawfulness requirement dictates that contractual purpose and performance must not breach statutes or common law, nor be contrary to public policy. Illegal agreements are void ab initio."
    schema = [
        "State legality requirement: subject matter must not violate law or public policy",
        "Explain why courts refuse to enforce unlawful or immoral contracts",
    ]
    diag = build_contract_validity_framework_svg(seed, "LEGALITY")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_contract_legality", diag, "easy", "Understanding")


def generate_archetype_07(seed: int) -> Dict[str, Any]:
    """07_possibility_and_certainty_of_performance: Physical possibility and certainty of terms."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "07_possibility_and_certainty_of_performance"

    prompt = (
        f"A contractor promises '{scen['business']}' in writing to 'deliver a magical flying carpet that operates without fuel by next Tuesday' "
        "in exchange for R500,000. Why is this agreement legally invalid?"
    )
    options = [
        "Performance is objectively impossible from inception (impossibilium nulla obligatio est), meaning no binding legal obligation is created.",
        "The contract is fully valid because both parties freely agreed to the terms.",
        "The contractor can be sent to prison for failing to deliver the mythical carpet.",
        "The contract is valid but must be registered with the Civil Aviation Authority.",
    ]
    expl = "Contractual performance must be physically and legally possible at the time the agreement is formed. Agreements requiring objectively impossible performance cannot create valid legal duties."
    schema = [
        "Identify objective impossibility of performance as a ground for contractual invalidity",
        "Distinguish objective physical impossibility from subjective difficulty",
    ]
    diag = build_contract_validity_framework_svg(seed, "POSSIBILITY")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_possibility_of_performance", diag, "medium", "Understanding")


def generate_archetype_08(seed: int) -> Dict[str, Any]:
    """08_written_vs_verbal_formalities: Legal formalities - Written vs verbal contracts."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "08_written_vs_verbal_formalities"

    prompt = (
        f"{scen['owner']} verbally agrees to purchase second-hand office furniture from a local supplier for R12,000. "
        "Which statement accurately reflects the legal standing of verbal contracts in South African commercial law?"
    )
    options = [
        "Verbal agreements are legally binding and enforceable if their terms can be proven, although putting them in writing provides better evidential certainty.",
        "All verbal contracts are automatically null and void unless registered at the Deeds Office.",
        "Verbal contracts are only binding on children under 10 years of age.",
        "A verbal contract can be half-written and half-verbal without any formal agreement.",
    ]
    expl = "In South Africa, most contracts do not require written formalities to be binding. Verbal contracts are legally valid, though written contracts provide clear proof of terms."
    schema = [
        "Explain legal enforceability of verbal agreements under South African law",
        "Highlight evidentiary advantages of written, signed contracts",
    ]
    diag = build_contract_validity_framework_svg(seed, "FORMALITIES")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_verbal_contract_validity", diag, "medium", "Understanding")


def generate_archetype_09(seed: int) -> Dict[str, Any]:
    """09_statutory_and_constitutional_compliance: Alignment with statutes and the Constitution."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "09_statutory_and_constitutional_compliance"

    prompt = (
        f"A commercial contract drafted by '{scen['business']}' contains a clause stating that employees "
        "waive all fundamental constitutional rights to fair labour practices and may not join a registered trade union. "
        "What is the legal effect of this specific clause?"
    )
    options = [
        "The clause is invalid and struck down as unlawful because contractual terms cannot override the Constitution or mandatory labour legislation.",
        "The clause is enforceable because private commercial contracts take precedence over national legislation.",
        "The clause is valid only if the employee received a 5% signing bonus.",
        "The clause automatically makes the entire business an informal trading entity.",
    ]
    expl = "The Constitution is the supreme law of the Republic. Contractual terms that violate fundamental constitutional rights or contravene statutory protections are unenforceable."
    schema = [
        "State supremacy of the Constitution and statutory labour rights over private contracts",
        "Explain invalidity of contractual clauses attempting to waive constitutional rights",
    ]
    diag = build_contract_validity_framework_svg(seed, "LEGALITY")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_constitutional_supremacy", diag, "medium", "Applying")


def generate_archetype_10(seed: int) -> Dict[str, Any]:
    """10_distinction_void_and_voidable_contracts: Distinguishing void and voidable contracts."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "10_distinction_void_and_voidable_contracts"

    prompt = (
        "In commercial law, what is the crucial legal distinction between a 'VOID' contract and a 'VOIDABLE' contract?"
    )
    options = [
        "A void contract has no legal effect from inception (null ab initio); a voidable contract remains valid and binding until the innocent party chooses to rescind or cancel it.",
        "A void contract is written in English, whereas a voidable contract is written in Afrikaans.",
        "A void contract involves cash payments, while a voidable contract involves credit cards.",
        "A void contract can only be terminated by the President of South Africa.",
    ]
    expl = "A void contract produces no legal rights from the start. A voidable contract is valid when formed, but defective (e.g. through misrepresentation or duress), giving the aggrieved party the right to cancel."
    schema = [
        "Differentiate void contracts (null ab initio) from voidable contracts",
        "Identify right of rescission held by the innocent party in a voidable agreement",
    ]
    diag = build_contract_validity_framework_svg(seed, "FORMALITIES")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_void_vs_voidable", diag, "hard", "Analyzing")


def generate_archetype_11(seed: int) -> Dict[str, Any]:
    """11_misrepresentation_and_fraud_in_contracts: False statements inducing contract formation."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "11_misrepresentation_and_fraud_in_contracts"

    prompt = (
        f"A seller falsely assures {scen['owner']} that a used {scen['asset']} has only operated for 200 hours and was fully serviced last week, "
        "knowing that the machine has run for 5,000 hours and suffers engine cracks. Relying on this falsehood, the business buys the machine. "
        "What legal recourse does the business have upon discovering the fraudulent misrepresentation?"
    )
    options = [
        "Cancel the contract, return the machine, recover all money paid, and claim compensatory financial damages for losses suffered.",
        "Pay the seller an additional bonus fee to compensate for the engine cracks.",
        "There is no recourse because the buyer should have guessed the seller was lying.",
        "Forfeit the machine to the local police department without receiving any refund.",
    ]
    expl = "Fraudulent misrepresentation induces agreement through intentional deceit. The innocent party may rescind the voidable contract and sue for delictual damages for fraud."
    schema = [
        "Identify remedies for fraudulent misrepresentation: rescission and damages",
        "Explain how fraudulent inducement renders a contract voidable",
    ]
    diag = build_contract_validity_framework_svg(seed, "FORMALITIES")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_misrepresentation_remedies", diag, "medium", "Applying")


def generate_archetype_12(seed: int) -> Dict[str, Any]:
    """12_overview_of_five_commercial_contracts: Overview of the 5 CAPS commercial contracts."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "12_overview_of_five_commercial_contracts"

    prompt = (
        f"In Grade 10 Business Studies, entrepreneurs study five standard commercial contracts commonly entered into by businesses. "
        "Which of the following lists represents these exact FIVE types of contracts?"
    )
    options = [
        "Employment contracts, insurance contracts, hire purchase contracts, lease contracts, and rental contracts.",
        "Marriage certificates, international peace treaties, driver licences, library cards, and betting slips.",
        "School report cards, municipal water bills, supermarket till slips, and vehicle registration discs.",
        "Constitution of South Africa, criminal charge sheets, hospital admission forms, and passport stamps.",
    ]
    expl = "The five core business contracts prescribed in CAPS are: (1) Employment, (2) Insurance, (3) Hire Purchase, (4) Lease, and (5) Rental contracts."
    schema = [
        'Recall five standard commercial contracts prescribed under the National Curriculum syllabus',
        "Distinguish commercial business contracts from personal administrative documents",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "EMPLOYMENT")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_five_commercial_contracts", diag, "easy", "Remembering")


def generate_archetype_13(seed: int) -> Dict[str, Any]:
    """13_employment_contract_statutory_purpose: Purpose and legal framework of employment contracts."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "13_employment_contract_statutory_purpose"

    prompt = (
        f"'{scen['business']}' hires {scen['employee']} as a {scen['role']}. "
        "What is the primary legal purpose of concluding a formal employment contract between the employer and the employee?"
    )
    options = [
        "To clearly establish the terms, duties, working conditions, and remuneration while ensuring compliance with statutory labour laws such as the BCEA.",
        "To permit the employer to dismiss the worker without any disciplinary hearing whenever sales drop.",
        "To prevent the worker from ever taking medical sick leave during their employment.",
        "To transfer all personal assets of the employee into the employer's bank account.",
    ]
    expl = "An employment contract governs the employment relationship, detailing rights, remuneration, and duties, anchored by minimum statutory standards under the BCEA."
    schema = [
        "State legal purpose of an employment contract in defining reciprocal employment rights",
        "Link employment contracts to statutory standards under the BCEA and LRA",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "EMPLOYMENT")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_employment_contract_purpose", diag, "easy", "Understanding")


def generate_archetype_14(seed: int) -> Dict[str, Any]:
    """14_employment_contract_mandatory_clauses: Mandatory clauses required in an employment contract."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "14_employment_contract_mandatory_clauses"

    prompt = (
        f"In drafting an employment contract for {scen['employee']} at '{scen['business']}', {scen['owner']} must include all mandatory particulars. "
        "Which group of aspects is legally required to appear in an employment contract?"
    )
    options = [
        "Details of employer and employee, job title and description, remuneration and benefits, ordinary working hours, leave entitlements, and termination terms.",
        "The employee's political voting record, personal bank PIN code, and home grocery shopping list.",
        "The employer's confidential business plan, list of competitors, and personal home mortgage records.",
        "The names of all extended family members and childhood school certificates of the employee.",
    ]
    expl = "Per CAPS, employment contracts must specify identities, job description, wage/salary package, working hours, leave entitlements, overtime rates, and notice periods."
    schema = [
        "List mandatory clauses required in an employment contract per CAPS",
        "Distinguish statutory employment terms from confidential or irrelevant personal data",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "EMPLOYMENT")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_employment_contract_clauses", diag, "medium", "Remembering")


def generate_archetype_15(seed: int) -> Dict[str, Any]:
    """15_employment_bcea_working_hours_and_leave: Statutory working hours, overtime, and leave entitlements."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "15_employment_bcea_working_hours_and_leave"

    prompt = (
        f"A draft contract for {scen['employee']} states that ordinary working hours will be 55 hours per week without overtime pay, "
        "and grants only 5 days of annual leave per year. How does this clause measure against the Basic Conditions of Employment Act (BCEA)?"
    )
    options = [
        "It is illegal because the BCEA sets a statutory ceiling of 45 ordinary hours per week and mandates at least 21 consecutive days of paid annual leave.",
        "It is fully legal because employers have the right to set any working hours they choose.",
        "It is legal provided the employee is given free tea and coffee during working shifts.",
        "It is legal only in businesses that employ fewer than 100 workers.",
    ]
    expl = "The BCEA stipulates maximum ordinary working hours of 45 hours per week, overtime remuneration at 1.5 times normal pay, and a minimum of 21 consecutive days paid annual leave."
    schema = [
        "Identify statutory working hours ceiling (45 hours) under the BCEA",
        "State minimum annual leave entitlement (21 consecutive days)",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "EMPLOYMENT")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_bcea_statutory_minimums", diag, "medium", "Applying")


def generate_archetype_16(seed: int) -> Dict[str, Any]:
    """16_employment_employer_rights_and_duties: Employer rights and duties under the employment contract."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "16_employment_employer_rights_and_duties"

    prompt = (
        f"Under South African labour law, which of the following is a primary STATUTORY DUTY of '{scen['business']}' "
        f"as an employer towards its worker {scen['employee']}?"
    )
    options = [
        "Provide fair remuneration, ensure a safe and healthy working environment, and grant statutory leave entitlements.",
        "Confiscate the employee's national identity book and passport until all company tools are returned.",
        "Force the employee to work double shifts on public holidays without extra pay.",
        "Dictate which political party the employee must vote for in national elections.",
    ]
    expl = "Employers are legally bound to pay fair wages on agreed dates, maintain a safe workplace complying with OHSA, and respect statutory leave provisions."
    schema = [
        "Identify core statutory duties of an employer: remuneration, safe workplace, and leave",
        "Distinguish lawful employer authority from unlawful workplace violations",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "EMPLOYMENT")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_employer_statutory_duties", diag, "easy", "Understanding")


def generate_archetype_17(seed: int) -> Dict[str, Any]:
    """17_employment_employee_rights_and_duties: Employee rights and duties under the employment contract."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "17_employment_employee_rights_and_duties"

    prompt = (
        f"In return for receiving a monthly salary, what is {scen['employee']}'s fundamental legal obligation "
        f"towards '{scen['business']}' under the employment contract?"
    )
    options = [
        "Make services available within agreed hours, perform duties with reasonable skill and care, and act in good faith in the best interests of the employer.",
        "Pay the employer's municipal water and electricity bills out of personal savings.",
        "Work without taking meal intervals to increase factory production output.",
        "Share the employer's confidential client list with competing businesses.",
    ]
    expl = "Employees have a duty to make personal service available, execute tasks diligently, obey lawful instructions, and maintain loyalty and good faith without dishonesty."
    schema = [
        "State employee duties: service availability, diligence, and fiduciary good faith",
        "Explain reciprocal performance expected from employees in employment contracts",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "EMPLOYMENT")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_employee_legal_duties", diag, "easy", "Understanding")


def generate_archetype_18(seed: int) -> Dict[str, Any]:
    """18_employment_termination_procedures: Lawful termination of an employment contract."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "18_employment_termination_procedures"

    prompt = (
        f"{scen['owner']} wants to terminate the employment contract of a worker at '{scen['business']}'. "
        "Which procedure must be strictly followed according to the Labour Relations Act (LRA) to ensure lawful and fair dismissal?"
    )
    options = [
        "Provide valid substantive reasons (misconduct, incapacity, or operational requirements) and follow a procedurally fair hearing before termination.",
        "Send an instant text message informing the worker they are dismissed immediately without any hearing.",
        "Lock the factory gates and refuse to give the worker their earned monthly salary.",
        "Report the worker to the municipal traffic department to revoke their driver's licence.",
    ]
    expl = "Under the LRA, dismissals must be both substantively fair (a valid reason relating to conduct, capacity, or operational retrenchment) and procedurally fair (proper disciplinary inquiry)."
    schema = [
        "Explain substantive and procedural fairness requirements for lawful employment termination",
        "Identify grounds for fair dismissal under the Labour Relations Act",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "EMPLOYMENT")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_unfair_dismissal", diag, "medium", "Applying")


def generate_archetype_19(seed: int) -> Dict[str, Any]:
    """19_insurance_contract_insurer_and_insured: Insurance contract roles - Insurer and Insured."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "19_insurance_contract_insurer_and_insured"

    prompt = (
        f"'{scen['business']}' signs an insurance contract with Mutual Shield Assurance to cover its {scen['asset']}. "
        "In this commercial agreement, what specific legal roles do Mutual Shield Assurance and the business occupy?"
    )
    options = [
        "Mutual Shield Assurance is the INSURER undertaking to indemnify losses; the business is the INSURED policyholder paying monthly premiums.",
        "Mutual Shield Assurance becomes the outright owner of the asset; the business becomes a tenant.",
        "The business is the insurer guaranteeing profits for Mutual Shield Assurance.",
        "Both entities are joint partners sharing all commercial operating profits.",
    ]
    expl = "An insurance contract involves the insurer (the company covering the risk) and the insured (the policyholder paying premiums in return for indemnification)."
    schema = [
        "Identify the roles of insurer and insured in an insurance contract",
        "Define reciprocal roles of premium payment and indemnification",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "INSURANCE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_insurance_roles", diag, "easy", "Remembering")


def generate_archetype_20(seed: int) -> Dict[str, Any]:
    """20_insurance_premium_and_compensation_principles: Premium payment and risk transfer principles."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "20_insurance_premium_and_compensation_principles"

    prompt = (
        f"What is the fundamental economic and legal purpose of paying monthly premiums under an insurance contract for '{scen['business']}'?"
    )
    options = [
        "To transfer the financial risk of potential catastrophic loss or damage from the enterprise to the insurance company in exchange for an agreed fee.",
        "To earn compound investment interest that can be withdrawn as cash bonuses every Friday.",
        "To guarantee that the insured assets will never suffer physical wear and tear.",
        "To avoid paying corporate income tax to the South African Revenue Service.",
    ]
    expl = "Insurance operates on the principle of risk transfer: in exchange for regular premium payments, the financial burden of an uncertain future loss is shifted to the insurer."
    schema = [
        "Explain risk transfer mechanism of commercial insurance contracts",
        "Define role of monthly insurance premiums in securing financial indemnification",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "INSURANCE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_insurance_risk_transfer", diag, "easy", "Understanding")


def generate_archetype_21(seed: int) -> Dict[str, Any]:
    """21_insurance_utmost_good_faith_and_honesty: Duty of utmost good faith (uberrima fides) and disclosure."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "21_insurance_utmost_good_faith_and_honesty"

    prompt = (
        f"When applying for vehicle insurance on a haulage truck, {scen['owner']} deliberately conceals that the vehicle has "
        "defective brakes and had two previous rollover accidents. If the truck later crashes due to brake failure, "
        "what legal consequence can the insurer enforce?"
    )
    options = [
        "Repudiate the claim and refuse to pay compensation because the insured breached the duty of utmost good faith (uberrima fides) by concealing material facts.",
        "The insurer is legally forced to buy the business a brand new luxury truck immediately.",
        "The insurer must pay the claim in full and double the insured amount.",
        "The insurer must apologize to the owner and waive all future monthly premiums.",
    ]
    expl = "Insurance contracts require utmost good faith (uberrima fides). If the insured dishonest or conceals material risk factors, the insurer is entitled to repudiate the claim."
    schema = [
        "Define the doctrine of utmost good faith (uberrima fides) in insurance contracts",
        "Explain consequences of non-disclosure and misrepresentation on insurance claims",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "INSURANCE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_uberrima_fides", diag, "medium", "Applying")


def generate_archetype_22(seed: int) -> Dict[str, Any]:
    """22_personal_insurance_life_content_and_medical: Types of personal insurance policies."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "22_personal_insurance_life_content_and_medical"

    policies = [
        ("Life insurance", "provides financial compensation for the policyholder's surviving dependents in the event of death"),
        ("Home and content insurance", "indemnifies an individual against household losses resulting from fire, storm, or burglary"),
        ("Medical insurance (medical aid)", "covers hospitalization and prescribed healthcare costs incurred by the policyholder"),
        ("Disability insurance", "provides compensation or replacement income if the insured suffers permanent physical disability preventing work"),
    ]
    pol_name, pol_desc = rng.choice(policies)

    prompt = (
        f"An individual takes out an insurance contract that {pol_desc}. "
        f"Which category of personal insurance is this policyholder utilizing?"
    )
    all_names = [p[0] for p in policies]
    all_names.remove(pol_name)
    rng.shuffle(all_names)
    options = [pol_name] + all_names[:3]
    rng.shuffle(options)
    correct_idx = options.index(pol_name)

    expl = f"'{pol_name}' is the specific personal insurance policy that {pol_desc}."
    schema = [
        f"Correctly classify personal insurance policy as {pol_name}",
        "Link personal risk coverage to specific policy types per CAPS",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "INSURANCE")
    return make_contract_question(subskill_id, seed, prompt, options, correct_idx, expl, schema, "misconception_personal_insurance_types", diag, "easy", "Remembering")


def generate_archetype_23(seed: int) -> Dict[str, Any]:
    """23_business_insurance_property_liability_and_disaster: Types of business insurance policies."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "23_business_insurance_property_liability_and_disaster"

    biz_policies = [
        ("Property insurance", "protects physical buildings, factories, and warehouses against fire and storm damage"),
        ("General public liability insurance", "indemnifies the business against lawsuits if a customer is injured on business premises due to negligence"),
        ("Fleet vehicle insurance", "compensates the business for collision damage, theft, or hijacking of commercial delivery trucks"),
        ("Workers' compensation (COIDA)", "compensates employees for medical treatment and lost income following workplace injuries or occupational diseases"),
    ]
    b_name, b_desc = rng.choice(biz_policies)

    prompt = (
        f"'{scen['business']}' takes out a specialized business policy that {b_desc}. "
        f"Which form of business insurance contract does this represent?"
    )
    all_b = [p[0] for p in biz_policies]
    all_b.remove(b_name)
    rng.shuffle(all_b)
    options = [b_name] + all_b[:3]
    rng.shuffle(options)
    correct_idx = options.index(b_name)

    expl = f"'{b_name}' is the standard commercial insurance instrument designed to {b_desc}."
    schema = [
        f"Identify commercial insurance coverage as {b_name}",
        "Distinguish business liability, asset, and compensation insurance policies",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "INSURANCE")
    return make_contract_question(subskill_id, seed, prompt, options, correct_idx, expl, schema, "misconception_business_insurance_types", diag, "easy", "Remembering")


def generate_archetype_24(seed: int) -> Dict[str, Any]:
    """24_insurance_claims_processing_and_ombudsman: Claim settlement and role of the Insurance Ombudsman."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "24_insurance_claims_processing_and_ombudsman"

    prompt = (
        f"When '{scen['business']}' submits an authentic storm damage claim, the insurance company delays processing for six months "
        "and unfairly repudiates the claim without valid legal grounds. Which statutory ombud institution exists in South Africa "
        "to adjudicate complaints and resolve disputes between policyholders and insurance companies fairly?"
    )
    options = [
        "The Ombudsman for Short-Term / Long-Term Insurance (National Financial Ombud Scheme).",
        "The Commission for Conciliation, Mediation and Arbitration (CCMA).",
        "The South African Revenue Service (SARS) Tax Tribunal.",
        "The Competition Tribunal of South Africa.",
    ]
    expl = "Disputes concerning unfair repudiation or claims delays by insurance companies are referred to the Insurance Ombudsman (now part of the National Financial Ombud Scheme)."
    schema = [
        "Identify the Insurance Ombudsman as the official dispute resolution body for insurance claims",
        "Differentiate insurance dispute bodies from labour (CCMA) and tax tribunals",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "INSURANCE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_insurance_ombudsman", diag, "medium", "Understanding")


def generate_archetype_25(seed: int) -> Dict[str, Any]:
    """25_hire_purchase_concept_and_ownership_transfer: Hire purchase concept and ownership retention."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "25_hire_purchase_concept_and_ownership_transfer"

    prompt = (
        f"'{scen['business']}' enters into a Hire Purchase agreement to acquire a {scen['asset']}. "
        "The business pays a 10% deposit and takes physical possession of the machine immediately, agreeing to pay 36 monthly instalments. "
        "At what exact point does legal ownership of the asset transfer to the business?"
    )
    options = [
        "Legal ownership remains with the seller and only transfers to the buyer once the final instalment and all fees are paid in full.",
        "Ownership transfers immediately when the initial 10% deposit is paid.",
        "Ownership transfers as soon as the equipment arrives at the factory gates.",
        "The buyer never gains ownership under any circumstances, even after paying all instalments.",
    ]
    expl = "In a hire purchase agreement, possession is transferred at inception, but legal ownership is retained by the seller until the final instalment has been settled."
    schema = [
        "State hire purchase ownership rule: ownership transfers only upon final payment",
        "Differentiate physical possession from legal ownership during instalment term",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "HIRE PURCHASE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_hire_purchase_ownership", diag, "medium", "Understanding")


# ---------------------------------------------------------------------------
# Mapping of Subskills 01 to 25
# ---------------------------------------------------------------------------
BUILDERS_01_25 = {
    "01_meaning_and_enforceability_of_contract": generate_archetype_01,
    "02_parties_to_a_contract_and_obligations": generate_archetype_02,
    "03_essential_elements_offer_and_acceptance": generate_archetype_03,
    "04_voluntary_consensus_absence_of_duress": generate_archetype_04,
    "05_contractual_capacity_minors_and_insolvency": generate_archetype_05,
    "06_legality_and_public_policy_requirement": generate_archetype_06,
    "07_possibility_and_certainty_of_performance": generate_archetype_07,
    "08_written_vs_verbal_formalities": generate_archetype_08,
    "09_statutory_and_constitutional_compliance": generate_archetype_09,
    "10_distinction_void_and_voidable_contracts": generate_archetype_10,
    "11_misrepresentation_and_fraud_in_contracts": generate_archetype_11,
    "12_overview_of_five_commercial_contracts": generate_archetype_12,
    "13_employment_contract_statutory_purpose": generate_archetype_13,
    "14_employment_contract_mandatory_clauses": generate_archetype_14,
    "15_employment_bcea_working_hours_and_leave": generate_archetype_15,
    "16_employment_employer_rights_and_duties": generate_archetype_16,
    "17_employment_employee_rights_and_duties": generate_archetype_17,
    "18_employment_termination_procedures": generate_archetype_18,
    "19_insurance_contract_insurer_and_insured": generate_archetype_19,
    "20_insurance_premium_and_compensation_principles": generate_archetype_20,
    "21_insurance_utmost_good_faith_and_honesty": generate_archetype_21,
    "22_personal_insurance_life_content_and_medical": generate_archetype_22,
    "23_business_insurance_property_liability_and_disaster": generate_archetype_23,
    "24_insurance_claims_processing_and_ombudsman": generate_archetype_24,
    "25_hire_purchase_concept_and_ownership_transfer": generate_archetype_25,
}

SUBSKILLS_01_25 = list(BUILDERS_01_25.keys())

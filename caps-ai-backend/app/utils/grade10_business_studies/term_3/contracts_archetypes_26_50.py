"""Grade 10 Business Studies - Term 4 - Topic 16: Contracts.
Archetypes 26 to 50.

Grounding:
- curriculum_docs_auto/BusinessStudies_Gr10/Term 4/05. Contracts.md
- CAPS Term 4 Business Studies Curriculum Requirements

Strict Standards:
- Subskills 26-50 with semantic IDs
- Zero synthetic shims
- Zero diagram description leaks
- 6-pillar generator contract
- File size strictly < 1500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict

from .contracts_common import (
    build_breach_and_remedies_flowchart_svg,
    build_commercial_contracts_matrix_svg,
    build_contract_validity_framework_svg,
    make_contract_question,
    pick_contract_scenario,
)


def generate_archetype_26(seed: int) -> Dict[str, Any]:
    """26_hire_purchase_cash_price_vs_total_instalments: Comparing cash price vs total instalment cost."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "26_hire_purchase_cash_price_vs_total_instalments"

    cash_price = 150000
    deposit = 15000
    months = 24
    monthly_installment = 7500
    total_paid = deposit + (months * monthly_installment)
    finance_charge = total_paid - cash_price

    prompt = (
        f"'{scen['business']}' considers acquiring a {scen['asset']}. The upfront cash purchase price is R{cash_price:,}. "
        f"Under a Hire Purchase contract, the business pays a deposit of R{deposit:,} and {months} monthly instalments of R{monthly_installment:,}. "
        f"What is the total amount paid under hire purchase, and what financial cost does the difference represent?"
    )
    correct_ans = f"Total paid is R{total_paid:,}; the extra R{finance_charge:,} represents financing charges and interest paid for deferred credit."
    wrong_1 = f"Total paid is R{cash_price:,}; hire purchase involves zero interest or administrative charges."
    wrong_2 = f"Total paid is R{deposit:,}; the monthly instalments are optional gifts."
    wrong_3 = f"Total paid is R{total_paid + 50000:,}; including mandatory municipal penalty levies."

    options = [correct_ans, wrong_1, wrong_2, wrong_3]
    expl = f"Total instalments = R{deposit:,} + ({months} x R{monthly_installment:,}) = R{total_paid:,}. The difference of R{finance_charge:,} covers interest and credit fees."
    schema = [
        "Calculate total hire purchase cost from deposit plus instalments",
        "Explain that instalment sales exceed cash price due to finance interest charges",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "HIRE PURCHASE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_hire_purchase_cost", diag, "medium", "Applying")


def generate_archetype_27(seed: int) -> Dict[str, Any]:
    """27_hire_purchase_advantages_and_risks_for_business: Business benefits and risks of hire purchase."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "27_hire_purchase_advantages_and_risks_for_business"

    prompt = (
        f"What is the major strategic ADVANTAGE for '{scen['business']}' in using a Hire Purchase contract "
        f"to obtain productive industrial equipment rather than waiting to save the full cash price?"
    )
    options = [
        "The business gains immediate operational use of revenue-generating assets without depleting scarce cash reserves.",
        "The business is legally excused from paying any instalments if monthly revenues drop.",
        "The asset becomes immune to mechanical breakdown and normal wear and tear.",
        "The business avoids having to register for company tax with SARS.",
    ]
    expl = "Hire purchase enables immediate access to productive machinery, allowing the business to earn revenue while paying off the capital asset over time."
    schema = [
        "Identify liquidity and operational advantage of hire purchase financing",
        "Explain capital preservation through instalment asset acquisition",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "HIRE PURCHASE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_hire_purchase_benefits", diag, "easy", "Understanding")


def generate_archetype_28(seed: int) -> Dict[str, Any]:
    """28_hire_purchase_customer_default_and_repossession: Default on instalments and statutory repossession."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "28_hire_purchase_customer_default_and_repossession"

    prompt = (
        f"If a customer who purchased commercial goods under Hire Purchase defaults on four consecutive monthly instalments, "
        "what legal remedy is available to the credit provider under the National Credit Act (NCA)?"
    )
    options = [
        "Issue a section 129 default notice, obtain a court order, repossess the goods (since ownership was retained), and claim outstanding arrears.",
        "Physically assault the defaulting debtor and confiscate their personal residential furniture without a court order.",
        "Demand that the debtor's children work in the seller's factory to pay off the debt.",
        "There is no legal remedy because the customer automatically becomes the permanent owner after missing payments.",
    ]
    expl = "Because the seller retains ownership until the final payment, the credit provider may follow NCA statutory procedures to cancel the agreement, repossess the goods, and recover arrears."
    schema = [
        "Explain credit provider remedies upon debtor default under NCA",
        "Identify lawful repossession procedures via statutory notice and court order",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "HIRE PURCHASE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_hire_purchase_default", diag, "medium", "Applying")


def generate_archetype_29(seed: int) -> Dict[str, Any]:
    """29_lease_contract_lessor_and_lessee_roles: Lease contract definitions - Lessor and Lessee."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "29_lease_contract_lessor_and_lessee_roles"

    prompt = (
        f"'{scen['business']}' enters into an equipment lease agreement with Industrial Rentals Ltd for a {scen['asset']}. "
        "Which statement correctly identifies the contractual parties and their core relationship?"
    )
    options = [
        "Industrial Rentals Ltd is the LESSOR (asset owner); '{scen['business']}' is the LESSEE paying regular fees for the right to use the asset.",
        "'{scen['business']}' is the lessor; Industrial Rentals Ltd is the lessee paying wages.",
        "Both parties are co-owners of the equipment sharing equity dividends.",
        "Industrial Rentals Ltd is the employee; the business is the employer under the BCEA.",
    ]
    expl = "In a lease agreement, the lessor is the owner granting temporary use of the asset, and the lessee is the user paying monthly lease fees."
    schema = [
        "Define lessor (asset owner) and lessee (user paying periodic fee)",
        "Identify legal nature of a commercial lease agreement",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "LEASE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_lease_parties", diag, "easy", "Remembering")


def generate_archetype_30(seed: int) -> Dict[str, Any]:
    """30_lease_movable_vs_immovable_assets: Movable vs immovable leased commercial assets."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "30_lease_movable_vs_immovable_assets"

    prompt = (
        f"In commercial operations, '{scen['business']}' can lease both movable and immovable assets. "
        "Which of the following pairings correctly classifies a MOVABLE leased asset versus an IMMOVABLE leased asset?"
    )
    options = [
        "Movable asset: Heavy freight delivery truck; Immovable asset: Industrial manufacturing factory and land.",
        "Movable asset: Multi-storey brick office building; Immovable asset: Desktop computer.",
        "Movable asset: Farmland plot; Immovable asset: Photocopier machine.",
        "Movable asset: Railway line; Immovable asset: Factory supervisor.",
    ]
    expl = "Movable assets can be relocated without damage (vehicles, machinery, computers). Immovable assets are fixed to the soil (land, buildings, warehouses)."
    schema = [
        "Distinguish movable commercial assets from immovable property in leasing",
        "Provide authentic business examples of movable and immovable leased assets",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "LEASE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_movable_vs_immovable", diag, "easy", "Understanding")


def generate_archetype_31(seed: int) -> Dict[str, Any]:
    """31_lease_contract_rights_and_duties_of_lessor: Rights and duties of the lessor."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "31_lease_contract_rights_and_duties_of_lessor"

    prompt = (
        f"As the LESSOR in a commercial equipment lease agreement, what is Industrial Rentals Ltd's "
        f"primary legal obligation towards '{scen['business']}' (the lessee)?"
    )
    options = [
        "Deliver the asset in proper working order on the agreed commencement date and guarantee undisturbed possession during the lease term.",
        "Take back the equipment every Friday evening and lock it in the lessor's home garage.",
        "Pay the lessee's factory electricity bills and employee wages.",
        "Sell the equipment to a third party without informing the current lessee.",
    ]
    expl = "The lessor is bound to deliver the leased asset in good working condition fit for purpose, and ensure the lessee enjoys undisturbed use without wrongful interference."
    schema = [
        "State lessor's core legal duties: delivery in good condition and quiet enjoyment",
        "Identify lessor responsibilities regarding asset availability",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "LEASE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_lessor_obligations", diag, "medium", "Understanding")


def generate_archetype_32(seed: int) -> Dict[str, Any]:
    """32_lease_contract_rights_and_duties_of_lessee: Rights and duties of the lessee."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "32_lease_contract_rights_and_duties_of_lessee"

    prompt = (
        f"As the LESSEE leasing a {scen['asset']}, what is '{scen['business']}'s fundamental legal obligation "
        "under the lease contract?"
    )
    options = [
        "Pay the agreed lease premiums on time, exercise reasonable care in using the asset, and return it in good condition at the end of the lease period.",
        "Dismantle the asset and sell its spare parts to overseas scrap dealers.",
        "Refuse to pay lease fees whenever the weather is rainy.",
        "Register the leased machine under the business's personal property ownership at CIPC.",
    ]
    expl = "The lessee must pay lease premiums promptly, use the asset with due care according to instructions, and return the asset upon contract expiration."
    schema = [
        "State lessee duties: timely payment of rental premiums and prudent asset care",
        "Explain obligation to return leased asset upon contract termination",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "LEASE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_lessee_obligations", diag, "easy", "Understanding")


def generate_archetype_33(seed: int) -> Dict[str, Any]:
    """33_lease_asset_maintenance_and_alterations: Maintenance duties and structural alterations."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "33_lease_asset_maintenance_and_alterations"

    prompt = (
        f"{scen['owner']} wants to modify the internal engine configuration of a leased {scen['asset']} "
        "to increase operating speeds. According to standard leasing law, what must the lessee do before making structural alterations?"
    )
    options = [
        "Obtain prior written authorization and consent from the lessor before making any material structural alterations or improvements.",
        "Modify the equipment immediately in secret and refuse to allow the lessor onto the factory floor.",
        "Declare the asset broken and demand a cash refund from the municipal council.",
        "Alterations are strictly permitted at the lessee's sole discretion without informing anyone.",
    ]
    expl = "A lessee does not own the asset and cannot make structural modifications or improvements without the express prior written consent of the lessor."
    schema = [
        "Explain requirement of lessor's prior consent for asset modifications",
        "Link property ownership limitations to restrictions on lessee alterations",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "LEASE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_lease_alterations", diag, "medium", "Applying")


def generate_archetype_34(seed: int) -> Dict[str, Any]:
    """34_lease_vs_outright_purchase_tradeoffs: Commercial tradeoffs between leasing and purchasing."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "34_lease_vs_outright_purchase_tradeoffs"

    prompt = (
        f"'{scen['business']}' evaluates whether to lease or purchase outright a specialized {scen['asset']}. "
        "What is a major DISADVANTAGE of leasing the asset over a long-term 5-year period?"
    )
    options = [
        "The business never acquires equity ownership of the asset, and the cumulative lease fees paid will often far exceed the asset's original cash purchase price.",
        "The business is forbidden from using the machine during ordinary working hours.",
        "Leasing is illegal for registered companies under South African commercial law.",
        "The business must surrender 50% of its equity shares to the lessor.",
    ]
    expl = "While leasing preserves initial working capital, the lessee never owns the asset, and total rental payments over time typically exceed outright purchase costs."
    schema = [
        "Analyze commercial tradeoffs between leasing and purchasing assets",
        "Highlight total cost accumulation and lack of asset equity in leasing",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "LEASE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_lease_vs_buy_tradeoff", diag, "medium", "Analyzing")


def generate_archetype_35(seed: int) -> Dict[str, Any]:
    """35_rental_contract_landlord_and_tenant_roles: Rental contracts - Landlord and Tenant roles."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "35_rental_contract_landlord_and_tenant_roles"

    prompt = (
        f"In a residential or commercial rental contract concluded in {scen['city']}, "
        "what defines the legal relationship between the LANDLORD and the TENANT?"
    )
    options = [
        "The landlord grants temporary occupation and peaceful enjoyment of property; the tenant pays monthly rent and promises to maintain the property.",
        "The tenant becomes the registered owner of the title deed at the municipal land office.",
        "The landlord is legally responsible for feeding the tenant and doing their personal laundry.",
        "The tenant is an employee of the landlord governed by the BCEA.",
    ]
    expl = "A rental agreement involves a landlord letting premises to a tenant for occupancy in exchange for agreed rental consideration and care of premises."
    schema = [
        "Define roles of landlord and tenant in a rental contract",
        "Identify rights of occupation and reciprocal duty of rental payment",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "RENTAL")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_rental_contract_parties", diag, "easy", "Remembering")


def generate_archetype_36(seed: int) -> Dict[str, Any]:
    """36_rental_housing_act_and_housing_tribunal: Rental Housing Act (No. 50 of 1999) & Rental Housing Tribunal."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "36_rental_housing_act_and_housing_tribunal"

    prompt = (
        f"A dispute arises between a landlord and tenant regarding unlawful deposit deductions and sudden disconnection of utilities. "
        "Which statutory body established under the Rental Housing Act (No. 50 of 1999) adjudicates these residential rental disputes fairly without expensive legal fees?"
    )
    options = [
        "The Rental Housing Tribunal.",
        "The South African Reserve Bank Prudential Authority.",
        "The Competition Commission of South Africa.",
        "The Labour Appeal Court.",
    ]
    expl = "The Rental Housing Act creates provincial Rental Housing Tribunals to investigate complaints, mediate conflicts, and resolve landlord-tenant disputes expeditiously."
    schema = [
        "Identify Rental Housing Tribunal as statutory dispute resolution body",
        "Cite the Rental Housing Act (No. 50 of 1999) as governing legislation",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "RENTAL")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_rental_housing_tribunal", diag, "easy", "Remembering")


def generate_archetype_37(seed: int) -> Dict[str, Any]:
    """37_rental_landlord_obligations_and_wear_and_tear: Landlord obligations - Maintenance and wear & tear."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "37_rental_landlord_obligations_and_wear_and_tear"

    prompt = (
        "During a tenancy, heavy winter rain causes severe roof leaks and structural cracking in the leased premises. "
        "Under standard South African rental law, who is legally responsible for repairing major structural defects and fair wear and tear?"
    )
    options = [
        "The landlord is legally responsible for maintaining the structural exterior, roof, and repairing damage caused by fair wear and tear.",
        "The tenant must pay 100% of all structural building repairs out of personal savings.",
        "The local municipal mayor must personally repair the roof.",
        "The repairs must remain unfixed until the property collapses.",
    ]
    expl = "The landlord is legally obliged to keep the structural framework, roof, and exterior plumbing in good repair, maintaining the premises fit for purpose."
    schema = [
        "State landlord's duty to maintain structural integrity and repair wear and tear",
        "Distinguish structural maintenance from minor tenant damage",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "RENTAL")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_landlord_maintenance_duties", diag, "medium", "Understanding")


def generate_archetype_38(seed: int) -> Dict[str, Any]:
    """38_rental_tenant_obligations_and_property_care: Tenant obligations - Punctual payment and property care."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "38_rental_tenant_obligations_and_property_care"

    prompt = (
        "Which of the following represents a primary LEGAL DUTY of a tenant occupying rented commercial or residential premises?"
    )
    options = [
        "Pay the agreed rent on or before the due date and maintain the interior of the premises in a clean and undamaged state.",
        "Withhold rent payments whenever personal grocery expenses increase.",
        "Sublet the property to third parties without the landlord's knowledge or consent.",
        "Demolish interior load-bearing walls without engineering approval.",
    ]
    expl = "The tenant's primary duties are to pay rent timeously on the agreed date, use the property only for its agreed purpose, and care for the premises diligently."
    schema = [
        "Identify tenant's duties: punctual rent payment and diligent property care",
        "Recognize breaches such as unauthorized subletting or property damage",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "RENTAL")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_tenant_duties", diag, "easy", "Understanding")


def generate_archetype_39(seed: int) -> Dict[str, Any]:
    """39_rental_deposit_and_unreasonable_disturbance: Rental security deposits and quiet enjoyment."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "39_rental_deposit_and_unreasonable_disturbance"

    prompt = (
        "A landlord repeatedly enters a rented property late at night without prior notice or emergency justification, "
        "disturbing the tenant's privacy. Which fundamental legal right of the tenant is being violated?"
    )
    options = [
        "The right to undisturbed, peaceful possession (quiet enjoyment) of the rented premises during the subsistence of the lease.",
        "The right to receive free groceries from the landlord every month.",
        "The right to claim 50% ownership of the landlord's personal banking accounts.",
        "The right to stop paying municipal property rates and taxes.",
    ]
    expl = "The landlord must not interfere with the tenant's quiet enjoyment. Entry without consent, prior notice, or lawful justification breaches the covenant of quiet enjoyment."
    schema = [
        "Define the tenant's right to peaceful possession and quiet enjoyment",
        "Identify landlord conduct constituting unlawful disturbance and breach",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "RENTAL")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_quiet_enjoyment", diag, "medium", "Applying")


def generate_archetype_40(seed: int) -> Dict[str, Any]:
    """40_breach_of_contract_definition_and_examples: Definition and forms of breach of contract."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "40_breach_of_contract_definition_and_examples"

    prompt = (
        f"A freight transporter contracted by '{scen['business']}' fails to arrive on the agreed date, refuses to answer phone calls, "
        "and leaves perishable export shipments stranded on the factory loading dock. What legal concept does this total failure of performance represent?"
    )
    options = [
        "A material breach of contract (mora debitoris / repudiation), giving the innocent party legal rights to remedies.",
        "Lawful exercise of administrative authority under the BCEA.",
        "Automatic discharge of all contractual obligations by mutual consent.",
        "An act of nature that relieves the transporter of all legal liabilities.",
    ]
    expl = "Breach of contract occurs when a party defaults on, repudiates, or defectively performs contractual obligations without lawful justification."
    schema = [
        "Define breach of contract as failure or refusal to perform lawful contractual duties",
        "Identify non-performance and repudiation as forms of contractual breach",
    ]
    diag = build_breach_and_remedies_flowchart_svg(seed, "DAMAGES")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_breach_of_contract", diag, "easy", "Understanding")


def generate_archetype_41(seed: int) -> Dict[str, Any]:
    """41_remedies_for_breach_specific_performance: Legal remedy - Order for specific performance."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "41_remedies_for_breach_specific_performance"

    prompt = (
        f"A machinery manufacturer takes R100,000 from '{scen['business']}' to deliver a unique, custom-fabricated {scen['asset']}, "
        "but later refuses to deliver the machine because prices have increased. {scen['owner']} applies to the High Court for an 'Order of Specific Performance'. "
        "What does an Order of Specific Performance compel the defaulting party to do?"
    )
    options = [
        "To perform and fulfill their exact contractual obligations as originally agreed, compelling delivery of the specified machine.",
        "To pay a 50% criminal penalty fine directly to the South African Police Service.",
        "To surrender all personal passports and leave the country within 48 hours.",
        "To dissolve their company and give all factory tools to the magistrate.",
    ]
    expl = "An order for specific performance is an equitable judicial order requiring the defaulting party to carry out the precise obligations promised in the contract."
    schema = [
        "Define specific performance as a court order compelling actual fulfillment of contractual duty",
        "Distinguish specific performance from financial damage compensation",
    ]
    diag = build_breach_and_remedies_flowchart_svg(seed, "SPECIFIC PERFORMANCE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_specific_performance", diag, "medium", "Understanding")


def generate_archetype_42(seed: int) -> Dict[str, Any]:
    """42_remedies_for_breach_cancellation_and_damages: Legal remedies - Contract cancellation and financial damages."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "42_remedies_for_breach_cancellation_and_damages"

    prompt = (
        f"Following a severe material breach where a supplier delivered completely rotten raw materials to '{scen['business']}', "
        f"{scen['owner']} cancels the agreement and claims R45,000 in damages. What is the legal objective of awarding compensatory damages in contract law?"
    )
    options = [
        "To place the innocent party in the financial position they would have occupied had the contract been properly and faithfully performed.",
        "To punish the defaulting party by imprisoning them for 10 years without trial.",
        "To enrich the innocent party beyond any actual losses they suffered.",
        "To pay municipal rates on behalf of local government councillors.",
    ]
    expl = "Contractual damages aim to place the aggrieved party in the financial position they would have been in if the contract had been properly performed (positive interdict / expectation interest)."
    schema = [
        "State purpose of contractual damages: placing innocent party in position of proper performance",
        "Identify cancellation and financial compensation as cumulative remedies for material breach",
    ]
    diag = build_breach_and_remedies_flowchart_svg(seed, "DAMAGES")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_contract_damages_purpose", diag, "hard", "Analyzing")


def generate_archetype_43(seed: int) -> Dict[str, Any]:
    """43_discharge_by_performance_and_fulfillment: Termination of contract by proper performance."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "43_discharge_by_performance_and_fulfillment"

    prompt = (
        f"'{scen['business']}' orders 100 units of raw materials. The supplier delivers the exact grade on time, "
        "and the business pays the invoice in full via EFT. What is the legal status of the contract upon completion of these reciprocal acts?"
    )
    options = [
        "The contract is lawfully discharged and terminated by proper and complete performance of all contractual obligations.",
        "The contract remains active permanently for the next 100 years.",
        "The supplier is guilty of a statutory breach for accepting payment.",
        "The business is legally obligated to continue paying monthly fees forever.",
    ]
    expl = "Proper, complete, and defect-free performance of all agreed obligations by both parties naturally and lawfully discharges the contract."
    schema = [
        "Identify proper performance as the primary natural mode of contract termination",
        "Explain discharge of obligations upon mutual complete fulfillment",
    ]
    diag = build_breach_and_remedies_flowchart_svg(seed, "PERFORMANCE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_discharge_by_performance", diag, "easy", "Remembering")


def generate_archetype_44(seed: int) -> Dict[str, Any]:
    """44_discharge_by_mutual_agreement_and_waiver: Termination by mutual agreement, release, and novation."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "44_discharge_by_mutual_agreement_and_waiver"

    prompt = (
        f"Both '{scen['business']}' and an equipment lessor agree in writing that market shifts make their current 3-year contract "
        "unviable for both sides, and they mutually agree to cancel the contract without either party paying damages. "
        "Which recognized mode of contractual termination has taken place?"
    )
    options = [
        "Termination by mutual agreement and mutual release.",
        "Unlawful unilateral breach of contract.",
        "Criminal repudiation of public policy.",
        "Statutory insolvency under the Companies Act.",
    ]
    expl = "Contracts can be terminated by mutual agreement (release, waiver, or cancellation) where both parties voluntarily consent to end reciprocal duties."
    schema = [
        "Recognize termination of contract by voluntary mutual agreement",
        "Distinguish consensual cancellation from wrongful unilateral breach",
    ]
    diag = build_contract_validity_framework_svg(seed, "TERMINATION")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_mutual_termination", diag, "easy", "Understanding")


def generate_archetype_45(seed: int) -> Dict[str, Any]:
    """45_frustration_and_supervening_impossibility: Supervening impossibility of performance (force majeure)."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "45_frustration_and_supervening_impossibility"

    prompt = (
        f"A commercial venue booked by '{scen['business']}' for a major trade exhibition is completely destroyed by an unforeseen "
        "lightning fire two days before the event, without fault by either party. What is the legal effect of this supervening impossibility?"
    )
    options = [
        "The contract is discharged by supervening impossibility of performance (vis major / casus fortuitus), relieving both parties of future duties.",
        "The venue owner must personally rebuild the entire complex within 24 hours.",
        "The business can sue the venue owner for criminal breach of contract.",
        "The contract remains valid and the event must proceed among the burning rubble.",
    ]
    expl = "Supervening impossibility (act of God, vis major) arising without fault after conclusion renders performance objectively impossible, terminating the contract."
    schema = [
        "Define supervening impossibility of performance (vis major / casus fortuitus)",
        "Explain discharge of contractual duties when performance becomes objectively impossible without fault",
    ]
    diag = build_contract_validity_framework_svg(seed, "POSSIBILITY")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_supervening_impossibility", diag, "medium", "Applying")


def generate_archetype_46(seed: int) -> Dict[str, Any]:
    """46_dispute_resolution_mechanisms_and_mediation: Alternative dispute resolution (mediation and arbitration)."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "46_dispute_resolution_mechanisms_and_mediation"

    prompt = (
        f"To avoid expensive, lengthy litigation in the High Court, '{scen['business']}' includes an 'Arbitration Clause' in its contracts. "
        "What is a primary advantage of resolving commercial contractual disputes through private arbitration or mediation?"
    )
    options = [
        "It provides a faster, confidential, and cost-effective resolution guided by specialized industry experts without public court delays.",
        "It guarantees that the business will win 100% of all disputes regardless of facts.",
        "It eliminates the need to follow any South African laws or legal principles.",
        "It makes the decision optional, allowing parties to ignore arbitral awards at will.",
    ]
    expl = "Alternative dispute resolution (mediation and arbitration) offers speedy, confidential, cost-effective resolution by independent specialists without public court backlog."
    schema = [
        "Identify commercial benefits of arbitration and mediation clauses",
        "Explain advantages of ADR over lengthy and expensive court litigation",
    ]
    diag = build_contract_validity_framework_svg(seed, "TERMINATION")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_adr_advantages", diag, "easy", "Understanding")


def generate_archetype_47(seed: int) -> Dict[str, Any]:
    """47_consumer_protection_act_unfair_terms: Consumer Protection Act (CPA) and unfair contractual terms."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "47_consumer_protection_act_unfair_terms"

    prompt = (
        f"A supplier inserts a clause into a sales contract stating: 'The supplier accepts zero liability for delivering defective, hazardous goods, "
        "and the customer waives all rights to cancel or claim refunds.' Under the Consumer Protection Act (CPA) (No. 68 of 2008), what is the legal status of this clause?"
    )
    options = [
        "The clause is void, unfair, and unenforceable because the CPA prohibits terms that exempt suppliers from liability for gross negligence or deny statutory warranty rights.",
        "The clause is fully valid because freedom of contract allows suppliers to exclude all consumer rights.",
        "The clause is valid provided it is printed in very small font size.",
        "The clause applies only to transactions exceeding R10,000,000.",
    ]
    expl = "The Consumer Protection Act prohibits unfair, unreasonable, or unjust contract terms. Clauses attempting to exclude liability for gross negligence or deny statutory returns are void."
    schema = [
        "State CPA protections against unfair, unjust, and unreasonable contract terms",
        "Identify statutory consumer warranty and cancellation rights overriding unfair waiver clauses",
    ]
    diag = build_contract_validity_framework_svg(seed, "LEGALITY")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_cpa_unfair_terms", diag, "medium", "Applying")


def generate_archetype_48(seed: int) -> Dict[str, Any]:
    """48_evaluating_flawed_employment_contract_case: Case study evaluation of an employment contract defect."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "48_evaluating_flawed_employment_contract_case"

    prompt = (
        f"An employment contract signed by a factory operator at '{scen['business']}' specifies: "
        "Ordinary working hours: 50 hours/week; Annual leave: 10 days; Overtime pay: None (normal hourly rate applies); Notice period: 2 hours. "
        "Which critique and recommendation correctly aligns this contract with the Basic Conditions of Employment Act (BCEA)?"
    )
    options = [
        "The contract breaches the BCEA; ordinary hours must be reduced to maximum 45 hours, annual leave increased to 21 consecutive days, and overtime compensated at 1.5 times normal pay.",
        "The contract is fully compliant and the employer should reduce annual leave to zero days.",
        "The contract is void only if the employee has completed 20 years of service.",
        "The contract should be replaced with an informal handshake agreement.",
    ]
    expl = "The contract contravenes BCEA minimums: ordinary hours must not exceed 45 hours/week, overtime requires at least 1.5 times normal pay, and annual leave must be at least 21 consecutive days."
    schema = [
        "Evaluate flawed employment contract clauses against BCEA statutory standards",
        "Formulate corrective recommendations: 45 ordinary hours, 21 days leave, 1.5x overtime",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "EMPLOYMENT")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_bcea_contract_remediation", diag, "hard", "Evaluating")


def generate_archetype_49(seed: int) -> Dict[str, Any]:
    """49_evaluating_commercial_lease_dispute_case: Case study evaluation of a commercial lease dispute."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "49_evaluating_commercial_lease_dispute_case"

    prompt = (
        f"A commercial landlord locks '{scen['business']}' out of its workshop on the 2nd day of the month without any court order, "
        "claiming that the monthly rent (due on the 1st) had not reflected in the landlord's account. "
        "How should an adjudicator evaluate this action under South African contract and property law?"
    )
    options = [
        "The lockout is unlawful spoliation and a breach of the lease; the landlord cannot take the law into their own hands and must follow lawful notice and court eviction procedures.",
        "The lockout is fully lawful because landlords can lock tenants out at any time without notice.",
        "The landlord is legally entitled to seize all tenant machinery and sell it immediately at a street market.",
        "The tenant has no legal rights because commercial leases are exempt from South African law.",
    ]
    expl = "A landlord cannot resort to self-help (unlawful spoliation) by locking out a tenant. Lawful breach procedures require written notice to remedy followed by court summons and eviction."
    schema = [
        "Analyze landlord lockout as unlawful self-help / spoliation",
        "Explain lawful procedures for addressing tenant payment default",
    ]
    diag = build_commercial_contracts_matrix_svg(seed, "LEASE")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_unlawful_spoliation_lockout", diag, "hard", "Evaluating")


def generate_archetype_50(seed: int) -> Dict[str, Any]:
    """50_master_contract_validity_and_enforcement_synthesis: Comprehensive master synthesis on contract formation and enforcement."""
    rng = random.Random(seed)
    scen = pick_contract_scenario(rng)
    subskill_id = "50_master_contract_validity_and_enforcement_synthesis"

    prompt = (
        f"'{scen['business']}' enters into a major multi-million Rand contract with an international retail chain. "
        "The agreement features: clear offer and acceptance by authorized solvent executives, lawful commercial purposes, "
        "certain and achievable delivery schedules, written and signed execution, compliance with the BCEA and CPA, and an arbitration dispute clause. "
        "Which comprehensive finding regarding the contract's legal status is most accurate?"
    )
    options = [
        "The contract is valid, binding, and fully enforceable in law because it fulfills all essential requirements of contractual validity and statutory compliance.",
        "The contract is automatically void because private enterprises cannot conclude contracts exceeding R1,000,000.",
        "The contract is voidable at the sole discretion of any competing business in the province.",
        "The contract has no legal force until it is ratified by the South African Parliament.",
    ]
    expl = "A contract possessing mutual consensus, contractual capacity, lawful purpose, physical possibility, certainty, and compliance with statutory formalities is fully valid and legally binding."
    schema = [
        "Synthesize all six pillars of contractual validity to establish enforceable contract status",
        "Differentiate valid, enforceable contracts from flawed, void, or voidable agreements",
    ]
    diag = build_contract_validity_framework_svg(seed, "OFFER")
    return make_contract_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_master_contract_validity", diag, "hard", "Evaluating")


# ---------------------------------------------------------------------------
# Mapping of Subskills 26 to 50
# ---------------------------------------------------------------------------
BUILDERS_26_50 = {
    "26_hire_purchase_cash_price_vs_total_instalments": generate_archetype_26,
    "27_hire_purchase_advantages_and_risks_for_business": generate_archetype_27,
    "28_hire_purchase_customer_default_and_repossession": generate_archetype_28,
    "29_lease_contract_lessor_and_lessee_roles": generate_archetype_29,
    "30_lease_movable_vs_immovable_assets": generate_archetype_30,
    "31_lease_contract_rights_and_duties_of_lessor": generate_archetype_31,
    "32_lease_contract_rights_and_duties_of_lessee": generate_archetype_32,
    "33_lease_asset_maintenance_and_alterations": generate_archetype_33,
    "34_lease_vs_outright_purchase_tradeoffs": generate_archetype_34,
    "35_rental_contract_landlord_and_tenant_roles": generate_archetype_35,
    "36_rental_housing_act_and_housing_tribunal": generate_archetype_36,
    "37_rental_landlord_obligations_and_wear_and_tear": generate_archetype_37,
    "38_rental_tenant_obligations_and_property_care": generate_archetype_38,
    "39_rental_deposit_and_unreasonable_disturbance": generate_archetype_39,
    "40_breach_of_contract_definition_and_examples": generate_archetype_40,
    "41_remedies_for_breach_specific_performance": generate_archetype_41,
    "42_remedies_for_breach_cancellation_and_damages": generate_archetype_42,
    "43_discharge_by_performance_and_fulfillment": generate_archetype_43,
    "44_discharge_by_mutual_agreement_and_waiver": generate_archetype_44,
    "45_frustration_and_supervening_impossibility": generate_archetype_45,
    "46_dispute_resolution_mechanisms_and_mediation": generate_archetype_46,
    "47_consumer_protection_act_unfair_terms": generate_archetype_47,
    "48_evaluating_flawed_employment_contract_case": generate_archetype_48,
    "49_evaluating_commercial_lease_dispute_case": generate_archetype_49,
    "50_master_contract_validity_and_enforcement_synthesis": generate_archetype_50,
}

SUBSKILLS_26_50 = list(BUILDERS_26_50.keys())

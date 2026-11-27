"""Grade 11 Business Studies - Term 1 - Topic 7: Avenues of acquiring businesses.
Archetypes 26 to 50: Franchising Disadvantages & Contracts, Outsourcing (Advantages, Disadvantages, Contracts),
Leasing (Advantages, Disadvantages, Contracts), and Comparative Avenues Decision Matrix.

Strictly compliant with:
- 6-Pillar Generator Contract
- 25 distinct semantic snake_case subskills (zero _subskill_N shims)
- Dynamic seed variation (random.Random(seed))
- VECTOR_2D_OR_GRAPH diagram specs
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .avenues_of_acquiring_businesses_common import (
    SA_AVENUES_SCENARIOS,
    build_avenues_decision_tree_svg,
    build_franchisor_franchisee_ecosystem_svg,
    build_leasing_vs_buying_cashflow_svg,
    make_avenue_question,
)

# ---------------------------------------------------------------------------
# Archetype Builders 26 to 50
# ---------------------------------------------------------------------------

def q26_franchise_lack_creativity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="franchisee")
    
    prompt = (
        f"An innovative chef acquires a franchise outlet in {sc['city']} but wishes to experiment with custom recipes and interior redesign. "
        "Why does running a franchise severely restrict an entrepreneur's creative freedom?"
    )
    options = [
        "Franchise contracts strictly dictate standard menus, brand appearance, operating hours, and suppliers, leaving little to no room for personal innovation.",
        "The South African Constitution prohibits chefs from inventing new meals.",
        "Franchise chefs are legally barred from speaking to customers.",
        "The Competition Tribunal prosecutes any restaurant that introduces vegetarian dishes.",
    ]
    correct_idx = 0
    expl = "Franchises depend on nationwide uniformity. The franchise agreement mandates strict adherence to standardized menus, decor, uniforms, and operations, curbing the franchisee's personal creativity."
    points = [
        "Strict contractual guidelines require uniform menus, branding, and operations.",
        "Limits entrepreneurial innovation as all outlets must maintain standardized brand identity.",
    ]
    return make_avenue_question(
        "26_franchise_disadvantages_lack_of_operational_creativity",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_constitutional_or_competition_tribunal_bans_on_creativity",
        diagram_spec=diag,
    )


def q27_franchise_reputation_damage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="franchisee")
    
    prompt = (
        f"A franchise outlet 300 km away from {sc['city']} suffers a severe food hygiene scandal that trends negatively on social media. "
        "How can poor performance or misconduct by other franchisees unfairly damage a diligent store owner?"
    )
    options = [
        "All outlets share the same brand name and trademarks; public scandals at one store tarnish the entire franchise network's reputation.",
        "The innocent franchisee is automatically arrested and jailed by the police.",
        "The innocent store is forced to pay all municipal fines incurred by the guilty store.",
        "The Department of Employment and Labour revokes all private business licences in the province.",
    ]
    correct_idx = 0
    expl = "Because all stores trade under identical branding, negative publicity, poor hygiene, or rude service at any individual outlet damages consumer trust across the entire national network."
    points = [
        "Shared brand identity means one poorly managed store damages public perception of all outlets.",
        "Individual franchisees have zero control over standards maintained at sister outlets.",
    ]
    return make_avenue_question(
        "27_franchise_disadvantages_reputational_damage_from_outlets",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_innocent_franchisees_are_criminally_arrested_for_sister_store_errors",
        diagram_spec=diag,
    )


def q28_franchise_contractual_implications(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_franchisor_franchisee_ecosystem_svg(seed)
    
    prompt = (
        "In standard South African practice, which vital operational and legal terms must be explicitly detailed in a formal franchise agreement?"
    )
    options = [
        "Product/service policies, royalty percentages and payment dates, form of ownership, operational specifications, and termination clauses.",
        "Personal medical records of all the franchisee's extended family members.",
        "A clause exempting the franchise from paying personal income tax to SARS.",
        "An agreement that all customer complaints are referred directly to the Constitutional Court.",
    ]
    correct_idx = 0
    expl = "A franchise agreement must stipulate product standards, royalty fees, payment dates, legal form of ownership, marketing/pricing specifications, and termination terms outlining exit conditions."
    points = [
        "Stipulates operational policies, standards, and product specifications.",
        "Defines royalty fee schedules, ownership structures, and contractual termination grounds.",
    ]
    return make_avenue_question(
        "28_franchise_contractual_implications_and_termination",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_franchise_contracts_with_medical_records_or_tax_exemptions",
        diagram_spec=diag,
    )


def q29_outsourcing_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed, highlight="outsource")
    
    prompt = (
        f"{sc['venture']} contracts an external firm to manage its payroll processing, building security, and office cleaning. "
        "What is the definition of 'outsourcing' in Business Studies?"
    )
    options = [
        "The business practice of hiring an outside specialized party to perform non-core services traditionally performed in-house by internal staff.",
        "The complete sale and permanent liquidation of all enterprise manufacturing machinery.",
        "An agreement where striking employees refuse to report for scheduled shift work.",
        "The registration of an exclusive technological invention patent with CIPC.",
    ]
    correct_idx = 0
    expl = "Outsourcing is contracting out non-core or peripheral business operations (such as IT maintenance, cleaning, catering, logistics, or security) to an independent specialized service provider."
    points = [
        "Contracting non-core business activities to an external specialist firm.",
        "Replaces in-house execution with specialized service agreements to cut overheads.",
    ]
    return make_avenue_question(
        "29_outsourcing_definition_and_non_core_functions",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_outsourcing_with_liquidation_strikes_or_patents",
        diagram_spec=diag,
    )


def q30_outsourcing_cost_reduction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed, highlight="outsource")
    
    prompt = (
        f"By outsourcing cleaning and security guarding in {sc['city']}, {sc['venture']} reduced monthly administrative expenses. "
        "How does outsourcing non-core functions generate cost savings for an enterprise?"
    )
    options = [
        "It eliminates full-time employee benefit overheads (pension, medical aid, leave pay) and avoids capital investment in specialized equipment.",
        "It legally permits the firm to pay zero corporate income tax on all annual earnings.",
        "It eliminates all utility water and electricity charges billed by the municipality.",
        "It guarantees that outsourced workers will perform duties without charging any fee.",
    ]
    correct_idx = 0
    expl = "Outsourcing converts fixed payroll overheads (pensions, leave pay, benefits) and capital equipment outlays into a predictable, variable operating fee, often lowering total labour costs."
    points = [
        "Decreases fixed payroll costs, employee benefits, and supervisory overheads.",
        "Avoids heavy capital expenditure on non-core equipment and specialist technology.",
    ]
    return make_avenue_question(
        "30_outsourcing_cost_reduction_and_overhead_savings",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_outsourcing_grants_corporate_income_tax_immunity",
        diagram_spec=diag,
    )


def q31_outsourcing_core_vision(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed, highlight="outsource")
    
    prompt = (
        f"Instead of spending executive time managing cleaning rosters and network routers, management at {sc['venture']} focuses on client consulting. "
        "What strategic advantage does outsourcing offer regarding an organization's core business vision?"
    )
    options = [
        "It frees up leadership time, capital, and staff energy to focus exclusively on core revenue-generating business activities and strategic goals.",
        "It allows executive directors to dissolve the human resource department entirely.",
        "It ensures that competitors will automatically withdraw from the regional market.",
        "It eliminates all need for executive strategic planning meetings.",
    ]
    correct_idx = 0
    expl = "By delegating peripheral operational headaches to outside specialists, business managers can dedicate their undivided attention and resources to core capabilities, customer service, and market growth."
    points = [
        "Allows management to focus on primary core competencies and revenue generation.",
        "Prevents non-core administrative distractions from diluting leadership attention.",
    ]
    return make_avenue_question(
        "31_outsourcing_focus_on_core_vision_and_competencies",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_outsourcing_causes_competitors_to_withdraw_from_market",
        diagram_spec=diag,
    )


def q32_outsourcing_expert_skills(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed, highlight="outsource")
    
    prompt = (
        f"{sc['venture']} requires high-end server cybersecurity but cannot afford a full-time senior security architect. "
        "How does outsourcing solve this technical challenge effectively?"
    )
    options = [
        "It provides immediate access to specialized, cutting-edge expertise and advanced technology without the expense of hiring full-time permanent experts.",
        "It allows the firm to hack competitor servers without criminal liability under the Cybercrimes Act.",
        "It forces the external provider to transfer all intellectual property ownership to the client for free.",
        "It makes the business immune to international computer virus infections forever.",
    ]
    correct_idx = 0
    expl = "Specialized outsourcing vendors employ top-tier professionals and maintain advanced systems. Clients access these high-level skills on-demand without carrying exorbitant permanent salary overheads."
    points = [
        "Access to specialized industry experts and state-of-the-art technological tools.",
        "Eliminates the heavy financial burden of recruiting and retaining permanent technical specialists.",
    ]
    return make_avenue_question(
        "32_outsourcing_access_to_specialized_expert_skills",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_it_outsourcing_with_lawful_hacking_or_immunity_from_viruses",
        diagram_spec=diag,
    )


def q33_outsourcing_cyclical_demand(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed, highlight="outsource")
    
    prompt = (
        f"During seasonal peak agricultural harvest months in {sc['city']}, {sc['venture']} requires 40 extra packaging staff for six weeks only. "
        "How does outsourcing provide essential operational staffing flexibility during cyclical demand periods?"
    )
    options = [
        "The business scales labour capacity up during peak seasons and scales down during quiet periods without incurring permanent employment liabilities.",
        "The temporary workers can be dismissed without pay at five minutes' notice.",
        "The business avoids having to pay Value Added Tax on harvested agricultural crops.",
        "Temporary workers are legally prohibited from eating food on company premises.",
    ]
    correct_idx = 0
    expl = "Outsourcing provides flexible labour scaling to meet cyclical, seasonal, or project-based spikes in demand, preventing the business from being burdened with redundant permanent staff during off-peak times."
    points = [
        "Provides flexible workforce scaling aligned with seasonal and cyclical demand.",
        "Avoids permanent retrenchment costs and excess labour overhead during slow periods.",
    ]
    return make_avenue_question(
        "33_outsourcing_staffing_flexibility_and_cyclical_demand",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_labour_flexibility_with_illegal_dismissal_practices",
        diagram_spec=diag,
    )


def q34_outsourcing_staff_turnover(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed, highlight="outsource")
    
    prompt = (
        f"A commercial enterprise in {sc['city']} suffers high staff turnover in its warehouse dispatch department. "
        "How does outsourcing this function to a logistics provider guarantee business continuity?"
    )
    options = [
        "The external service provider is contractually obligated to maintain required staffing levels, automatically replacing any absent or departing workers.",
        "The external provider confiscates departing employees' South African identity documents.",
        "The enterprise is exempt from complying with the Basic Conditions of Employment Act.",
        "Departing workers are legally barred from ever working for another employer.",
    ]
    correct_idx = 0
    expl = "Under a service contract, the outsourcing provider manages staff recruitment, sickness relief, and replacement. The client business is guaranteed continuous service delivery regardless of individual worker resignations."
    points = [
        "Ensures operational continuity during periods of high employee turnover.",
        "The service provider carries the responsibility of immediate worker replacement.",
    ]
    return make_avenue_question(
        "34_outsourcing_continuity_during_high_staff_turnover",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_service_providers_can_confiscate_identity_documents",
        diagram_spec=diag,
    )


def q35_outsourcing_loss_control(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed, highlight="outsource")
    
    prompt = (
        f"Following the outsourcing of customer delivery dispatch at {sc['venture']}, delivery delays and driver complaints escalated. "
        "Which major disadvantage of outsourcing does this situation demonstrate?"
    )
    options = [
        "Loss of direct management control over the execution, quality, and day-to-day performance of the outsourced function.",
        "An immediate increase in statutory corporate income tax rates.",
        "The Competition Commission forcing the business into statutory liquidation.",
        "The business being required to hire 50 new full-time board directors.",
    ]
    correct_idx = 0
    expl = "When an activity is outsourced, direct managerial oversight is lost. The client cannot directly instruct the contractor's staff, which can lead to quality degradation, miscommunication, and customer frustration."
    points = [
        "Loss of direct managerial control over service quality and daily execution.",
        "Lack of personal care and direct oversight may lead to customer dissatisfaction.",
    ]
    return make_avenue_question(
        "35_outsourcing_disadvantages_loss_of_management_control",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_loss_of_management_control_with_competition_commission_liquidation",
        diagram_spec=diag,
    )


def q36_outsourcing_confidentiality_risk(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed, highlight="outsource")
    
    prompt = (
        f"{sc['venture']} considers outsourcing its human resource payroll and employee medical aid administration. "
        "What critical risk must management consider regarding sensitive organizational data?"
    )
    options = [
        "Confidentiality breaches and data privacy risks, where sensitive financial, salary, or medical records could be leaked or compromised by the third party.",
        "The external provider gaining automatic legal custody of all employee children.",
        "Employees losing their constitutional right to vote in national elections.",
        "The South African Police Service seizing company bank accounts without a warrant.",
    ]
    correct_idx = 0
    expl = "Sharing sensitive internal data—such as payroll details, employee medical history, customer databases, or proprietary formulas—with external vendors creates serious data security and POPIA compliance risks."
    points = [
        "Risk of data leakage, breach of privacy, and loss of trade secrets.",
        "Exposes sensitive payroll, financial, or medical data to third-party vulnerabilities.",
    ]
    return make_avenue_question(
        "36_outsourcing_disadvantages_confidentiality_and_data_risk",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_data_privacy_risks_with_loss_of_voting_rights",
        diagram_spec=diag,
    )


def q37_outsourcing_supplier_failure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed, highlight="outsource")
    
    prompt = (
        f"An outsourced component supplier for {sc['venture']} suddenly entered business rescue and halted deliveries. "
        "What operational vulnerability arises when an enterprise becomes excessively dependent on an outsourced vendor?"
    )
    options = [
        "Vulnerability to third-party operational bottlenecks or bankruptcy, which can halt client production and cause severe customer dissatisfaction.",
        "The client business is automatically liable to pay all personal debts of the vendor's directors.",
        "The client business is stripped of its registered corporate trademark by CIPC.",
        "All client factory workers are instantly transferred to state employment.",
    ]
    correct_idx = 0
    expl = "Heavy reliance on an external provider creates severe counterparty risk. If the vendor experiences labour strikes, technical breakdown, or financial insolvency, the client's operations suffer immediate disruption."
    points = [
        "Vulnerability to vendor insolvency, strikes, or service delivery failure.",
        "Inability of vendor to deliver halts client operations and causes customer loss.",
    ]
    return make_avenue_question(
        "37_outsourcing_disadvantages_dependence_and_supplier_failure",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_client_is_personally_liable_for_bankrupt_vendor_debts",
        diagram_spec=diag,
    )


def q38_outsourcing_hidden_costs_morale(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed, highlight="outsource")
    
    prompt = (
        f"When management at {sc['venture']} announced that internal packaging would be outsourced, existing staff became anxious and unmotivated. "
        "How can outsourcing negatively affect internal employee morale, and what hidden costs can emerge?"
    )
    options = [
        "Staff may fear future retrenchments leading to low morale, while hidden costs emerge in renegotiation fees, legal monitoring, and quality audits.",
        "Staff are legally forced to work double shifts without overtime pay.",
        "The business is exempt from paying corporate tax on packaging materials.",
        "The trade union is automatically dissolved by the Department of Employment and Labour.",
    ]
    correct_idx = 0
    expl = "Outsourcing triggers job insecurity and resentment among internal staff. Additionally, unexpected expenses (contract drafting, SLA dispute management, monitoring vendor quality) often erode anticipated savings."
    points = [
        "Triggers job insecurity and damages internal workforce morale.",
        "Incurs hidden costs in contract negotiation, legal oversight, and quality audits.",
    ]
    return make_avenue_question(
        "38_outsourcing_disadvantages_hidden_costs_and_staff_morale",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_outsourcing_dissolves_trade_unions_automatically",
        diagram_spec=diag,
    )


def q39_outsourcing_contractual_sla(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_avenues_decision_tree_svg(seed, highlight="outsource")
    
    prompt = (
        "In standard South African practice, which vital clauses and commitments must be clearly articulated in a formal outsourcing agreement?"
    )
    options = [
        "Precise responsibilities and rights of both parties, service level benchmarks (SLAs), duration of contract, payment terms, and confidentiality clauses.",
        "An agreement that the service provider will pay all personal income taxes of the client company's CEO.",
        "A clause transferring ownership of all client real estate property to the contractor.",
        "A waiver exempting both businesses from complying with the South African Constitution.",
    ]
    correct_idx = 0
    expl = "An outsourcing contract must define service deliverables, performance metrics (SLAs), contract duration, fee structures, non-disclosure/confidentiality protections, and termination penalties."
    points = [
        "Outlines rights, duties, performance standards, and deliverables of both parties.",
        "Includes strict confidentiality protections, contract duration, and dispute terms.",
    ]
    return make_avenue_question(
        "39_outsourcing_contractual_implications_sla_clauses",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_outsourcing_contracts_with_constitutional_waivers",
        diagram_spec=diag,
    )


def q40_leasing_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_leasing_vs_buying_cashflow_svg(seed, highlight="Capital Outlay")
    
    prompt = (
        f"{sc['venture']} signs an agreement to rent heavy manufacturing machinery from {sc['partner']} for a fixed monthly fee over three years. "
        "What is the definition of 'leasing' in Business Studies?"
    )
    options = [
        "A contractual agreement where a lessor grants a lessee the right to use an asset (equipment/property) for a specified period in exchange for regular rental payments.",
        "An illegal contract where stolen equipment is purchased in informal street markets.",
        "A permanent corporate merger combining two competing manufacturing companies into one.",
        "A formal strike notice served on employers under Section 64 of the Labour Relations Act.",
    ]
    correct_idx = 0
    expl = "Leasing is a contractual arrangement whereby the owner of an asset (lessor) allows another party (lessee) to possess and use the asset for a defined period in exchange for agreed periodic lease payments."
    points = [
        "Contract between lessor (owner) and lessee (user/tenant).",
        "Grants right of asset use over a specified period in exchange for periodic rental fees.",
    ]
    return make_avenue_question(
        "40_leasing_definition_and_asset_rental_concept",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_leasing_with_mergers_strikes_or_stolen_property",
        diagram_spec=diag,
    )


def q41_lessor_vs_lessee(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_leasing_vs_buying_cashflow_svg(seed)
    
    prompt = (
        "In a commercial lease agreement for an industrial warehouse or fleet of delivery vans, how are the roles of 'lessor' and 'lessee' distinguished?"
    )
    options = [
        "The lessor is the legal owner of the asset who grants use of it, while the lessee is the tenant or user who pays regular rent and adheres to usage terms.",
        "The lessor is a customer who buys groceries, while the lessee is the bank loan teller.",
        "The lessor is a trade union shop steward, while the lessee is the Department of Employment and Labour inspector.",
        "There is zero distinction; both terms refer to equal co-owners of the physical asset.",
    ]
    correct_idx = 0
    expl = "The lessor is the asset owner/landlord who leases out the property/equipment. The lessee is the user/tenant who occupies or operates the asset and commits to periodic payments."
    points = [
        "Lessor: The legal owner who grants the lease.",
        "Lessee: The tenant/user who pays regular rental and must keep the asset in good order.",
    ]
    return make_avenue_question(
        "41_lessor_vs_lessee_rights_and_responsibilities",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_lessor_and_lessee_with_shoppers_or_labour_inspectors",
        diagram_spec=diag,
    )


def q42_leasing_no_capital_outlay(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_leasing_vs_buying_cashflow_svg(seed, highlight="Capital Outlay")
    
    prompt = (
        f"{sc['venture']} needs an R800 000 specialized printing press but holds only R150 000 in working capital. "
        "What major financial advantage does leasing provide to a capital-constrained enterprise?"
    )
    options = [
        "It eliminates the need for a massive upfront capital outlay, spreading the acquisition cost into affordable, predictable monthly operating payments.",
        "It forces the lessor to pay all employee wages for the client business.",
        "It exempts the business from paying municipal electricity bills.",
        "It automatically doubles the company's annual audited sales figures.",
    ]
    correct_idx = 0
    expl = "Leasing avoids tying up precious working capital or taking on heavy bank debt to purchase expensive assets. Cash is conserved for daily trading while the asset is deployed immediately."
    points = [
        "Avoids large upfront capital expenditure, preserving working capital.",
        "Spreads equipment costs over months/years into manageable, predictable cash outflows.",
    ]
    return make_avenue_question(
        "42_leasing_advantages_no_large_capital_outlay",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_leasing_forces_lessor_to_pay_lessee_staff_wages",
        diagram_spec=diag,
    )


def q43_leasing_tax_deductible(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_leasing_vs_buying_cashflow_svg(seed, highlight="Tax Advantage")
    
    prompt = (
        "How are monthly lease rental payments treated for corporate tax purposes under South African revenue guidelines?"
    )
    options = [
        "Lease payments are classified as operating expenses and are therefore 100% tax-deductible against gross business revenue.",
        "Lease payments are subject to a punitive 50% surtax penalty paid to the municipality.",
        "Lease payments are completely non-deductible and increase company income tax liabilities.",
        "Lease payments can only be deducted if the business operates as a registered non-profit organization.",
    ]
    correct_idx = 0
    expl = "Operating lease payments are treated as fully deductible business operating expenses in the income statement, reducing taxable net income and generating tax savings for the enterprise."
    points = [
        "Rental payments are treated as deductible operating costs for income tax.",
        "Lowers taxable net profit, providing legitimate corporate tax relief.",
    ]
    return make_avenue_question(
        "43_leasing_advantages_tax_deductible_operating_expenses",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_lease_payments_carry_punitive_50_percent_surtax_penalties",
        diagram_spec=diag,
    )


def q44_leasing_upgraded_tech(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_leasing_vs_buying_cashflow_svg(seed)
    
    prompt = (
        f"In the fast-evolving tech sector in {sc['city']}, computer servers become obsolete within 36 months. "
        "How does leasing protect an enterprise from technological obsolescence?"
    )
    options = [
        "At the end of the lease term, the obsolete asset is returned to the lessor and upgraded to newer, superior technology without capital loss.",
        "The lessor is legally forced to buy back obsolete computers at quadruple their original price.",
        "It prevents competitor businesses from purchasing updated software.",
        "The lessee is granted free ownership of all newly invented international computer patents.",
    ]
    correct_idx = 0
    expl = "Leasing enables businesses to cycle into updated equipment at the end of each lease period, shifting the risk of asset depreciation and technological obsolescence to the lessor."
    points = [
        "Protects the enterprise from technological obsolescence and asset depreciation.",
        "Enables seamless upgrading to modern models upon expiry of the lease agreement.",
    ]
    return make_avenue_question(
        "44_leasing_advantages_access_to_upgraded_technology",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_lessor_buys_back_obsolete_equipment_at_quadruple_price",
        diagram_spec=diag,
    )


def q45_leasing_maintenance_technicians(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_leasing_vs_buying_cashflow_svg(seed, highlight="Maintenance")
    
    prompt = (
        f"A delivery vehicle leased by {sc['venture']} breaks down with engine trouble on the highway. "
        "What maintenance and technical support is typically provided under a full-maintenance lease agreement?"
    )
    options = [
        "The lessor is responsible for routine servicing, replacement of worn parts, roadside breakdown support, and providing substitute machinery.",
        "The driver is personally responsible for purchasing a brand-new replacement vehicle.",
        "The South African Police Service dispatches mechanical engineers to rebuild the engine for free.",
        "The customer who was awaiting delivery must pay for the engine overhaul.",
    ]
    correct_idx = 0
    expl = "Under a standard maintenance lease agreement, the lessor provides routine maintenance, repairs, replacement parts, and standby technical support, relieving the lessee of repair worries."
    points = [
        "Lessor normally covers routine servicing, repairs, and component replacements.",
        "Access to standby technicians ensures minimal operational downtime.",
    ]
    return make_avenue_question(
        "45_leasing_advantages_lessor_maintenance_and_technicians",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_police_or_customers_are_liable_for_vehicle_breakdowns",
        diagram_spec=diag,
    )


# ---------------------------------------------------------------------------
# Registry Export for Archetypes 26-50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_franchise_disadvantages_lack_of_operational_creativity": q26_franchise_lack_creativity,
    "27_franchise_disadvantages_reputational_damage_from_outlets": q27_franchise_reputation_damage,
    "28_franchise_contractual_implications_and_termination": q28_franchise_contractual_implications,
    "29_outsourcing_definition_and_non_core_functions": q29_outsourcing_definition,
    "30_outsourcing_cost_reduction_and_overhead_savings": q30_outsourcing_cost_reduction,
    "31_outsourcing_focus_on_core_vision_and_competencies": q31_outsourcing_core_vision,
    "32_outsourcing_access_to_specialized_expert_skills": q32_outsourcing_expert_skills,
    "33_outsourcing_staffing_flexibility_and_cyclical_demand": q33_outsourcing_cyclical_demand,
    "34_outsourcing_continuity_during_high_staff_turnover": q34_outsourcing_staff_turnover,
    "35_outsourcing_disadvantages_loss_of_management_control": q35_outsourcing_loss_control,
    "36_outsourcing_disadvantages_confidentiality_and_data_risk": q36_outsourcing_confidentiality_risk,
    "37_outsourcing_disadvantages_dependence_and_supplier_failure": q37_outsourcing_supplier_failure,
    "38_outsourcing_disadvantages_hidden_costs_and_staff_morale": q38_outsourcing_hidden_costs_morale,
    "39_outsourcing_contractual_implications_sla_clauses": q39_outsourcing_contractual_sla,
    "40_leasing_definition_and_asset_rental_concept": q40_leasing_definition,
    "41_lessor_vs_lessee_rights_and_responsibilities": q41_lessor_vs_lessee,
    "42_leasing_advantages_no_large_capital_outlay": q42_leasing_no_capital_outlay,
    "43_leasing_advantages_tax_deductible_operating_expenses": q43_leasing_tax_deductible,
    "44_leasing_advantages_access_to_upgraded_technology": q44_leasing_upgraded_tech,
    "45_leasing_advantages_lessor_maintenance_and_technicians": q45_leasing_maintenance_technicians,
    "46_leasing_disadvantages_no_asset_ownership_or_equity": lambda seed: make_avenue_question(
        "46_leasing_disadvantages_no_asset_ownership_or_equity", seed,
        "After paying R25 000 monthly for five years under an operating lease, a tenant factory owner realizes they hold zero equity in the property. What is a key disadvantage of leasing?",
        ["The lessee never gains legal ownership of the asset, and cannot build balance sheet equity or capture property appreciation.", "The tenant is automatically evicted by the High Court.", "The business is prohibited from banking in South Africa.", "The property must be surrendered to the national government."],
        0, "Leasing payments are pure operating expenses. The lessee does not own the asset and gains no benefit from asset appreciation or resale value.",
        ["Lessee builds zero asset equity or legal ownership.", "Cannot benefit from capital appreciation of leased property."],
        "assumes_leasing_leads_to_equity_ownership", build_leasing_vs_buying_cashflow_svg(seed, highlight="Ownership")
    ),
    "47_leasing_disadvantages_long_term_cost_reduces_net_profit": lambda seed: make_avenue_question(
        "47_leasing_disadvantages_long_term_cost_reduces_net_profit", seed,
        "Over an eight-year period, a bakery paid R640 000 in lease rentals for an oven that could have been purchased outright for R280 000. How can long-term leasing become financially disadvantageous?",
        ["Cumulative lease payments over extended periods often exceed the cash purchase price, permanently reducing net enterprise profit.", "The lessor can seize the bakery's flour stock without a warrant.", "The bakery is forced to convert into a public company.", "The oven is repossessed by SARS."],
        0, "While leasing spreads cash flow, total payments over many years often far exceed the asset's purchase price, acting as an ongoing drain on net earnings.",
        ["Cumulative long-term rental costs can substantially exceed outright purchase price.", "Ongoing monthly payments depress long-term net profit margins."],
        "believes_leasing_is_always_cheaper_over_entire_lifespan", build_leasing_vs_buying_cashflow_svg(seed, highlight="Capital Outlay")
    ),
    "48_leasing_disadvantages_treated_as_debt_by_lenders": lambda seed: make_avenue_question(
        "48_leasing_disadvantages_treated_as_debt_by_lenders", seed,
        "When evaluating a company's loan application, a commercial bank includes long-term lease liabilities in its gearing calculation. Why can heavy leasing commitments hinder future borrowing?",
        ["Lenders treat ongoing lease commitments as debt obligations, increasing the firm's gearing ratio and restricting access to further loans.", "Lease contracts legally prohibit businesses from borrowing from registered commercial banks.", "Banks confiscate all leased assets when a loan is reviewed.", "The business is classified as an insolvent debtor under the NCA."],
        0, "Because long-term lease payments represent fixed financial obligations, banks treat them as debt liabilities, which increases the debt-to-equity ratio and tightens credit borrowing limits.",
        ["Lease obligations are accounted for as debt liabilities by lenders.", "Increases financial gearing and restricts access to further commercial credit."],
        "assumes_leasing_does_not_affect_borrowing_capacity", build_leasing_vs_buying_cashflow_svg(seed)
    ),
    "49_leasing_contractual_implications_terms_and_insurance": lambda seed: make_avenue_question(
        "49_leasing_contractual_implications_terms_and_insurance", seed,
        "In standard South African practice, which rights and obligations are fundamental to a commercial lease agreement?",
        ["Right to occupy and use the asset, duty to pay rent on time, responsibility to maintain the asset, prohibition of unauthorized alterations, and insurance stipulations.", "The lessee's right to sell the leased asset to third parties without permission.", "A clause exempting the tenant from paying electricity or water bills.", "An agreement that the lessor must pay the lessee's personal medical aid."],
        0, "Lease agreements detail occupancy rights, on-time rental payments, maintenance duties, prohibitions against structural modifications without consent, and asset insurance requirements.",
        ["Lessee has right of use and duty of on-time rental payment.", "Prohibits alterations without lessor consent and stipulates asset maintenance/insurance."],
        "assumes_lessee_can_sell_leased_assets_without_consent", build_leasing_vs_buying_cashflow_svg(seed)
    ),
    "50_comparative_avenues_decision_matrix_evaluation": lambda seed: make_avenue_question(
        "50_comparative_avenues_decision_matrix_evaluation", seed,
        "An entrepreneur with moderate capital wants to enter the retail food industry with low failure risk, while focusing management time on core operations and avoiding heavy machinery purchase debt. Which combination of avenues should they select?",
        ["Acquiring a franchise for proven brand power, leasing kitchen equipment to conserve capital, and outsourcing night cleaning/security.", "Starting an unregistered partnership, buying used machinery on high-interest credit, and doing all cleaning in-house.", "Purchasing an insolvent competitor without due diligence, ignoring trademarks, and refusing to sign written contracts.", "Liquidating personal assets to buy property in a high-crime area without market research."],
        0, "An integrated commercial strategy utilizes franchising for proven market appeal, leasing to preserve liquid capital, and outsourcing non-core cleaning/security to specialists.",
        ["Integrates franchising for proven brand recognition and lower risk.", "Deploys leasing and outsourcing to preserve working capital and focus on core service."],
        "fails_to_integrate_synergistic_business_avenues", build_avenues_decision_tree_svg(seed)
    ),
}

SUBSKILLS_26_50 = list(BUILDERS_26_50.keys())

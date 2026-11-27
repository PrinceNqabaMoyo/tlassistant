"""Grade 11 Business Studies - Term 1 - Topic 7: Avenues of acquiring businesses.
Archetypes 01 to 25: Reasons for Purchasing an Existing Business (Advantages & Disadvantages)
and Franchising Core Principles & Advantages.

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
# Archetype Builders 01 to 25
# ---------------------------------------------------------------------------

def q01_reasons_overview(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed, highlight="franchise")
    
    prompt = (
        f"Entrepreneur {sc['founder']} in {sc['city']} is considering buying an established business rather than launching a brand-new start-up. "
        "Which statement summarizes the main strategic advantage of purchasing an existing business under standard South African principles?"
    )
    options = [
        "It provides established infrastructure, existing customers, immediate cash flow, and trained staff, significantly reducing start-up failure risk.",
        "It guarantees that the enterprise is permanently exempt from paying Value Added Tax (VAT) to SARS.",
        "It eliminates all operating overheads and allows the owner to work zero hours per week.",
        "It grants the new owner automatic ownership of municipal roads surrounding the business premises.",
    ]
    correct_idx = 0
    expl = "Buying an existing business offers an established customer base, proven operating procedures, immediate cash flow, trained personnel, and supplier relationships, avoiding the high failure rates of start-ups."
    points = [
        "Provides immediate operational infrastructure and customer goodwill.",
        "Generates immediate cash flow and reduces initial start-up failure risk.",
    ]
    return make_avenue_question(
        "01_reasons_for_buying_existing_business_overview",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_buying_a_business_grants_statutory_tax_immunity",
        diagram_spec=diag,
    )


def q02_fast_setup(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"{sc['founder']} evaluates an established workshop in {sc['city']}. "
        "How does purchasing an existing enterprise save significant time and setup effort for an incoming entrepreneur?"
    )
    options = [
        "All operational requirements—such as equipment, fitted premises, municipal permits, and supply chains—are already operational.",
        "The incoming owner does not need to register a business banking account.",
        "It legally permits the business to sell goods without issuing invoices or receipts.",
        "The business is exempt from complying with the Occupational Health and Safety Act.",
    ]
    correct_idx = 0
    expl = "Setting up from scratch involves lengthy site procurement, council zoning, fitting out equipment, and licensing. An existing business has these components already operational, enabling immediate revenue generation."
    points = [
        "Operational requirements and machinery are already in place.",
        "Avoids setup delays and allows trading to commence immediately.",
    ]
    return make_avenue_question(
        "02_established_infrastructure_and_fast_setup",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_fast_setup_with_exemption_from_safety_laws",
        diagram_spec=diag,
    )


def q03_existing_customer_base(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"A local retail outlet in {sc['city']} has been trading for nine years. "
        "Why is an existing customer base a major advantage when buying an existing business?"
    )
    options = [
        "Consumers are creatures of habit and will generally continue patronizing a familiar establishment, generating immediate sales.",
        "Existing customers can be legally forced to sign compulsory monthly debit orders.",
        "The new owner can double prices overnight without losing any customers.",
        "The customer base automatically pays off the entrepreneur's personal residential mortgage.",
    ]
    correct_idx = 0
    expl = "Customers develop long-standing habits and brand loyalty. When an existing business changes hands, the established clientele continues to patronize the store, providing reliable revenue from day one."
    points = [
        "Established customer habits ensure continuous foot traffic and repeat sales.",
        "Avoids the long, expensive marketing lag required to build a client base from scratch.",
    ]
    return make_avenue_question(
        "03_existing_customer_base_and_brand_loyalty",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_customers_are_legally_obligated_to_patronize_new_owners",
        diagram_spec=diag,
    )


def q04_goodwill_reputation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"When negotiating the purchase price of an engineering firm in {sc['city']}, the seller includes R450 000 for 'goodwill'. "
        "What does 'goodwill' represent when purchasing an existing business in Business Studies?"
    )
    options = [
        "The monetary value of the business's established reputation, customer loyalty, brand recognition, and favorable commercial location.",
        "The physical scrap metal value of broken manufacturing machinery stored in the warehouse.",
        "An interest-free donation made by the seller to the South African Revenue Service.",
        "A mandatory commission paid directly to municipal trade inspectors.",
    ]
    correct_idx = 0
    expl = "Goodwill is an intangible asset reflecting the commercial reputation, customer loyalty, brand prestige, and trading relationships of a business, which allows it to generate higher earnings than a new firm."
    points = [
        "Represents the intangible value of good reputation and customer loyalty.",
        "Encompasses established trading name, customer relationships, and market goodwill.",
    ]
    return make_avenue_question(
        "04_business_goodwill_reputation_and_trading_name",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_goodwill_with_physical_scrap_machinery_valuation",
        diagram_spec=diag,
    )


def q05_known_market(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"The previous owner of {sc['venture']} maintained five years of detailed client sales records in {sc['city']}. "
        "How does a 'known market' reduce uncertainty for an entrepreneur acquiring an existing business?"
    )
    options = [
        "Historical market data, customer demographics, and demand cycles are already known, removing guesswork from future planning.",
        "It guarantees that competitor businesses will never be permitted to open in the same province.",
        "It legally prohibits consumer preferences from changing in the future.",
        "It exempts the new owner from keeping accounting journals.",
    ]
    correct_idx = 0
    expl = "Market research has already been conducted by virtue of past operations. Historical sales data reveals seasonal demand patterns and target market preferences, enabling accurate sales forecasts."
    points = [
        "Market research and consumer demand trends are already proven.",
        "Reduces market forecasting errors and eliminates startup market testing costs.",
    ]
    return make_avenue_question(
        "05_known_market_and_historical_market_research",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_market_data_creates_a_state_enforced_monopoly",
        diagram_spec=diag,
    )


def q06_owner_mentorship(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"As part of the purchase contract for {sc['venture']}, the seller agrees to stay on for three months. "
        "Why is seller mentorship during the handover period an invaluable asset for an incoming buyer?"
    )
    options = [
        "The outgoing owner transfers institutional know-how, introduces key clients and suppliers, and guides the buyer through daily operations.",
        "The seller assumes all personal legal responsibility for the buyer's future income taxes.",
        "The seller guarantees that company profits will be paid out of their personal savings.",
        "The seller is legally required to work as an unpaid delivery driver for the next ten years.",
    ]
    correct_idx = 0
    expl = "Starting a business can be daunting. Having the previous owner stay on to mentor the buyer ensures smooth knowledge transfer, introduces key contacts, and prevents costly operational blunders."
    points = [
        "Facilitates smooth transfer of proprietary operating knowledge and trade secrets.",
        "Introduces the buyer to critical client networks and key supplier contacts.",
    ]
    return make_avenue_question(
        "06_previous_owner_mentorship_and_handover",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_seller_assumes_future_tax_liabilities_of_buyer",
        diagram_spec=diag,
    )


def q07_immediate_cash_flow(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"Unlike a start-up that may trade at a loss for months, an existing business in {sc['city']} generates cash from day one. "
        "What cash flow advantage does an established business offer an incoming entrepreneur?"
    )
    options = [
        "Ongoing customer sales generate immediate working capital, covering overhead expenses and reducing liquidity risk.",
        "The South African Reserve Bank provides free monthly cash injections into the business account.",
        "Suppliers agree to provide all inventory permanently for free.",
        "Employees work without receiving salaries during the first twelve months of trading.",
    ]
    correct_idx = 0
    expl = "Existing businesses have ongoing sales pipelines that generate immediate cash inflow, providing essential working capital to settle wages and utility bills without draining the owner's capital reserves."
    points = [
        "Generates immediate cash flow from existing client transactions.",
        "Protects working capital and eliminates the dangerous negative cash-flow gestation period of start-ups.",
    ]
    return make_avenue_question(
        "07_immediate_positive_cash_flow_vs_startup_lag",
        seed, prompt, options, correct_idx, expl, points,
        "believes_reserve_bank_funds_private_enterprise_cash_flows",
        diagram_spec=diag,
    )


def q08_bank_financing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"{sc['founder']} applies for commercial loan finance to acquire an established enterprise in {sc['city']}. "
        "Why do commercial banks and lenders view established businesses far more favorably than brand-new start-ups?"
    )
    options = [
        "The business has three or more years of audited financial statements showing proven profitability and cash flow history.",
        "Banks are legally prohibited under the National Credit Act from lending money to start-up entrepreneurs.",
        "The previous owner's personal credit score automatically transfers to the buyer permanently.",
        "The business is exempt from repaying bank loan interest under South African corporate law.",
    ]
    correct_idx = 0
    expl = "Commercial banks assess risk based on verifiable track records. A business with 3+ years of profitable financial statements provides lenders with proof of debt-service capacity, unlocking loans easily."
    points = [
        "Verified track record of 3+ years of profitable financial statements.",
        "Demonstrated ability to generate revenue and service loan interest reliably.",
    ]
    return make_avenue_question(
        "08_financial_track_record_and_bank_loan_approval",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_banks_are_legally_forbidden_from_lending_to_startups",
        diagram_spec=diag,
    )


def q09_trained_workforce(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"When {sc['founder']} takes over the operation in {sc['city']}, eight skilled technicians remain in their jobs. "
        "What operational advantage does retaining the existing trained staff provide to the incoming entrepreneur?"
    )
    options = [
        "Experienced staff understand machinery, daily workflows, and customer expectations, preventing costly recruitment and training disruption.",
        "The new owner can legally reduce staff salaries below the National Minimum Wage without consultation.",
        "Retained staff cannot join trade unions or participate in CCMA dispute resolutions.",
        "The staff are personally liable for paying the business's commercial municipal rates.",
    ]
    correct_idx = 0
    expl = "Hiring and training new employees is expensive and time-consuming. Having experienced staff in place ensures uninterrupted production, preserves institutional skills, and maintains customer service standards."
    points = [
        "Experienced staff maintain continuity of production and customer service.",
        "Avoids the high cost, time, and errors associated with recruiting and training new workers.",
    ]
    return make_avenue_question(
        "09_existing_trained_workforce_continuity",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_workforce_retention_with_minimum_wage_violations",
        diagram_spec=diag,
    )


def q10_market_share(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"By purchasing an established competitor in {sc['city']}, {sc['venture']} expanded its presence. "
        "How does buying an existing enterprise immediately enhance an entrepreneur's competitive market position?"
    )
    options = [
        "It provides immediate market share and established industry standing, eliminating a direct competitor and securing economies of scale.",
        "It grants the business legal authority to close down all municipal retail markets.",
        "It allows the firm to sell uncertified products that do not comply with SABS standards.",
        "It requires all other local businesses to pay a 10% tribute fee to the new owner.",
    ]
    correct_idx = 0
    expl = "Purchasing an operating business immediately captures its market share, absorbs its customer volume, eliminates a marketplace rival, and strengthens bargaining power with suppliers."
    points = [
        "Captures established market share and secures competitive market positioning.",
        "Eliminates a rival and builds scale advantages in procurement and marketing.",
    ]
    return make_avenue_question(
        "10_instant_market_share_and_industry_position",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_market_share_gives_right_to_impose_tribute_fees",
        diagram_spec=diag,
    )


def q11_supplier_terms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"The established business in {sc['city']} holds a 30-day credit facility and 8% bulk trade discounts with major distributors. "
        "Why is an existing supplier network a critical asset when purchasing an operating business?"
    )
    options = [
        "Suppliers already trust the business, granting credit terms and volume discounts that are rarely extended to untested start-ups.",
        "Suppliers are contractually required to repurchase all unsold inventory at double the original price.",
        "Suppliers take on 100% of the financial risk if the retail business experiences a loss.",
        "Suppliers provide free accounting audits for the new owner.",
    ]
    correct_idx = 0
    expl = "Start-ups often struggle to obtain credit and must pay cash on delivery (COD). An existing business with an established credit rating enjoys 30-to-60 day trade credit and established bulk discounts."
    points = [
        "Established credit facilities and favorable 30-day payment terms.",
        "Access to volume discounts and reliable, proven supply chain channels.",
    ]
    return make_avenue_question(
        "11_supplier_relationships_and_credit_terms",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_suppliers_absorb_retailer_operating_losses",
        diagram_spec=diag,
    )


def q12_hidden_liabilities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"After acquiring an existing store in {sc['city']}, the new buyer discovered unrecorded supplier debts and pending customer lawsuits. "
        "Which serious disadvantage of buying an existing business does this highlight?"
    )
    options = [
        "The previous seller may conceal vital problems, such as unrecorded debts, pending litigation, or obsolete inventory.",
        "The business is automatically audited by the International Monetary Fund.",
        "The new owner is forced to forfeit all company shares to the local municipality.",
        "The customer base is legally liquidated under the Insolvency Act.",
    ]
    correct_idx = 0
    expl = "A major risk when buying an existing business is information asymmetry: the seller may conceal hidden liabilities, unresolved legal claims, bad debts, unserviceable machinery, or decaying customer trust."
    points = [
        "Risk of seller concealing hidden debts, legal disputes, or obsolete stock.",
        "Past reputational damage or bad customer service may alienate the local market.",
    ]
    return make_avenue_question(
        "12_disadvantages_hidden_liabilities_bad_debts",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_hidden_liabilities_with_imf_auditing",
        diagram_spec=diag,
    )


def q13_poor_location_crime(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"An entrepreneur buys a restaurant in {sc['city']} only to discover that escalating crime has caused customers to avoid the area after dark. "
        "What external disadvantage must prospective buyers scrutinize when purchasing an existing business?"
    )
    options = [
        "Declining neighborhood safety, infrastructural decay, or changes in traffic patterns that permanently erode customer foot traffic.",
        "The statutory requirement to register employees with the Unemployment Insurance Fund (UIF).",
        "The legal obligation to display clear pricing on retail shelf merchandise.",
        "The necessity of maintaining a clean and sanitized kitchen facility.",
    ]
    correct_idx = 0
    expl = "An existing location may have become compromised due to rising local crime, road diversions, or urban decay. Sellers often conceal that deteriorating environmental factors are the real reason for selling."
    points = [
        "Location may suffer from rising crime rates or urban decay.",
        "Changing traffic flows or suburban shifts can permanently depress customer foot traffic.",
    ]
    return make_avenue_question(
        "13_disadvantages_poor_location_and_crime_factors",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_location_risks_with_routine_uif_compliance",
        diagram_spec=diag,
    )


def q14_due_diligence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_avenues_decision_tree_svg(seed)
    
    prompt = (
        f"Before signing the purchase agreement for {sc['venture']}, {sc['founder']} hires an auditor and attorney to inspect all financial and legal records. "
        "What is this vital pre-purchase investigation called, and what is its purpose?"
    )
    options = [
        "Due diligence, a comprehensive investigation to verify financial statements, physical assets, liabilities, contracts, and legal standing before finalizing the purchase.",
        "Industrial arbitration, conducted exclusively by the CCMA to resolve wage strikes.",
        "Force field analysis, used to allocate scores from 1 to 5 for corporate changes.",
        "An informal networking session held at an annual chamber of commerce dinner.",
    ]
    correct_idx = 0
    expl = "Due diligence is the rigorous audit of financial records, tax compliance, asset condition, employee contracts, and customer agreements undertaken by a buyer before purchasing an existing business."
    points = [
        "Due diligence involves systematic legal and financial audit of the target business.",
        "Uncovers hidden liabilities and verifies true asset valuation before committing capital.",
    ]
    return make_avenue_question(
        "14_due_diligence_investigation_and_asset_valuation",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_due_diligence_with_ccma_arbitration_or_force_field_analysis",
        diagram_spec=diag,
    )


def q15_franchising_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="franchisor")
    
    prompt = (
        "An entrepreneur purchases a licence to operate an outlet under a well-known fast-food brand name using its exact recipes, systems, and decor. "
        "What is the definition of 'franchising' in CAPS Business Studies?"
    )
    options = [
        "A business agreement where a franchisor grants a franchisee a licence to use its business model, brand, know-how, and trademarks in exchange for fees and royalties.",
        "The illegal replication of copyrighted music onto compact discs for sale at taxi ranks.",
        "A commercial contract where an employer prevents workers from entering the factory premises.",
        "An application submitted to the government to secure a 20-year exclusive invention patent.",
    ]
    correct_idx = 0
    expl = "Franchising is a legal and commercial arrangement where the franchisor licenses its business model, trademarks, operational know-how, and marketing to a franchisee in exchange for upfront fees and ongoing royalties."
    points = [
        "Agreement between franchisor (owner) and franchisee (operator).",
        "Grants right to use business model, brand name, trademarks, and operating know-how.",
    ]
    return make_avenue_question(
        "15_franchising_definition_and_business_model_licence",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_franchising_with_piracy_lockouts_or_patents",
        diagram_spec=diag,
    )


def q16_franchisor_vs_franchisee(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="franchisee")
    
    prompt = (
        "What is the essential distinction between the 'franchisor' and the 'franchisee' in a franchise agreement?"
    )
    options = [
        "The franchisor owns the overall business model and trademarks, while the franchisee buys the right to operate an individual outlet and pays royalties.",
        "The franchisor is a striking worker, while the franchisee is a registered labour judge.",
        "The franchisor owns the customer's personal property, while the franchisee pays municipal taxes.",
        "There is zero distinction; both terms refer to general sole proprietors.",
    ]
    correct_idx = 0
    expl = "The franchisor is the parent company or founder that owns the proprietary brand and system. The franchisee is the independent business operator who purchases the licence to run an outlet under that brand."
    points = [
        "Franchisor: Creator/owner of the business concept, brand, and trademarks.",
        "Franchisee: Entrepreneur who purchases the right to operate an outlet under the brand.",
    ]
    return make_avenue_question(
        "16_franchisor_vs_franchisee_roles_and_relationships",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_franchisor_and_franchisee_with_striking_workers_or_judges",
        diagram_spec=diag,
    )


def q17_franchising_distribution_system(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_franchisor_franchisee_ecosystem_svg(seed)
    
    prompt = (
        "From the perspective of a national franchisor, how does franchising serve as an effective distribution and marketing strategy?"
    )
    options = [
        "It enables rapid geographic expansion and market penetration using the franchisee's capital and local management, spreading brand reach.",
        "It forces local municipalities to fund 100% of the franchisor's head office operational expenses.",
        "It eliminates all need for product quality control across retail outlets.",
        "It permits the franchisor to dissolve its corporate charter with the CIPC.",
    ]
    correct_idx = 0
    expl = "For the franchisor, franchising is a powerful distribution mechanism: it accelerates nationwide expansion without requiring massive corporate debt, as franchisees invest their own capital to open new stores."
    points = [
        "Enables rapid national and international brand expansion.",
        "Leverages franchisee capital and local entrepreneurial energy to scale distribution.",
    ]
    return make_avenue_question(
        "17_franchising_as_distribution_and_marketing_system",
        seed, prompt, options, correct_idx, expl, points,
        "believes_franchisors_require_municipalities_to_fund_head_office",
        diagram_spec=diag,
    )


def q18_proven_tested_concept(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="franchisee")
    
    prompt = (
        f"When acquiring an outlet under {sc['partner']}, the buyer receives an established operations manual and tested recipes. "
        "Why is operating a 'proven idea' a paramount advantage for a franchisee?"
    )
    options = [
        "The business model, product recipes, service standards, and pricing have already been tried and tested, drastically reducing business failure risk.",
        "It guarantees that the business will never face competition from other food outlets.",
        "It exempts the franchisee from paying wages to cashier and kitchen staff.",
        "It allows the franchisee to alter the brand logo whenever they desire.",
    ]
    correct_idx = 0
    expl = "Unlike a start-up where products and pricing are untested, a franchise operates on a proven formula. The products are refined and known to succeed, ensuring significantly higher survival rates."
    points = [
        "Based on a tried, tested, and commercially proven business concept.",
        "Significantly higher success rate compared to independent startup businesses.",
    ]
    return make_avenue_question(
        "18_franchise_advantages_proven_tested_concept",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_proven_concepts_eliminate_all_external_competition",
        diagram_spec=diag,
    )


def q19_brand_recognition_trademarks(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="franchisee")
    
    prompt = (
        "Well-known South African fast-food franchises like Steers, Wimpy, KFC, Debonairs, and The Fish & Chips Co. enjoy instant customer patronage. "
        "What advantage does trading under a recognized brand name and registered trademark offer a franchisee?"
    )
    options = [
        "Immediate brand recognition, customer trust, and market demand from the day the doors open, eliminating customer acquisition lag.",
        "Automatic legal immunity from health and safety hygiene inspections.",
        "The right to register the national trademark under the franchisee's personal name.",
        "An exemption from paying monthly commercial rental to shopping mall landlords.",
    ]
    correct_idx = 0
    expl = "Customers instantly recognize trusted franchise brands. Operating under a famous registered trademark attracts foot traffic immediately, giving the outlet instant credibility and reliable sales."
    points = [
        "Immediate customer trust and brand recognition from day one.",
        "Draws upon established goodwill and nationwide customer loyalty.",
    ]
    return make_avenue_question(
        "19_franchise_advantages_brand_recognition_and_trademarks",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_franchisees_gain_personal_ownership_of_national_trademarks",
        diagram_spec=diag,
    )


def q20_bulk_buying_discounts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="franchisor")
    
    prompt = (
        "A national franchise head office negotiates annual flour, meat, and packaging contracts for 250 store outlets. "
        "How does centralized bulk buying by the franchisor benefit individual franchisees?"
    )
    options = [
        "Franchisees receive substantial volume discounts from suppliers, lowering input costs and boosting profit margins beyond what an independent store could negotiate.",
        "Franchisees receive free raw materials funded entirely by national tax grants.",
        "Suppliers are legally required to deliver ingredients without charging transport costs.",
        "It eliminates the need for franchisees to monitor store inventory levels.",
    ]
    correct_idx = 0
    expl = "By pooling purchasing power across hundreds of stores, the franchisor secures massive volume discounts from suppliers, passing cost savings to franchisees and enhancing their competitive margins."
    points = [
        "Centralized group buying secures substantial bulk purchase discounts.",
        "Lowers unit cost of raw materials compared to independent sole traders.",
    ]
    return make_avenue_question(
        "20_franchise_advantages_bulk_buying_discounts",
        seed, prompt, options, correct_idx, expl, points,
        "believes_bulk_buying_is_funded_by_government_tax_grants",
        diagram_spec=diag,
    )


def q21_training_management_support(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_AVENUES_SCENARIOS)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="franchisor")
    
    prompt = (
        f"A first-time entrepreneur with no retail experience acquires a franchise in {sc['city']}. "
        "Why is it not necessary to be an experienced business expert when buying a franchise?"
    )
    options = [
        "Franchisors provide comprehensive initial training, operational manuals, and ongoing management mentorship to the franchisee and staff.",
        "Franchise outlets run themselves fully automatically without human supervision.",
        "The franchisee is legally exempt from making any operational decisions.",
        "The franchisor works full-time behind the counter as an unpaid manager.",
    ]
    correct_idx = 0
    expl = "Franchisors provide intensive training on customer service, food prep, financial systems, and staff management, backed by detailed operating manuals, enabling novices to operate successfully."
    points = [
        "Franchisor delivers comprehensive initial and ongoing staff training.",
        "Provides structured operational guidance, systems, and field consultant support.",
    ]
    return make_avenue_question(
        "21_franchise_advantages_training_and_management_support",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_franchise_outlets_operate_without_human_management",
        diagram_spec=diag,
    )


def q22_easier_financing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="franchisee")
    
    prompt = (
        "Why do major commercial banks in South Africa (e.g. Standard Bank, FNB, Nedbank, Absa) have dedicated franchise financing divisions?"
    )
    options = [
        "Accredited franchises have tested business models, lower default rates, and franchisor backing, making them far less risky for bank lending.",
        "Commercial banks own 100% of all fast-food franchise brands in South Africa.",
        "Franchisees are legally exempt from repaying bank loans if their store closes.",
        "The South African government covers all unpaid franchise loan debts automatically.",
    ]
    correct_idx = 0
    expl = "Banks know that reputable franchises have established operating systems and low failure rates. Specialized bank franchise desks evaluate applications quickly and offer pre-approved funding lines."
    points = [
        "Banks perceive franchises as lower-risk investments due to tested models.",
        "Commercial banks provide specialized funding lines for accredited franchise brands.",
    ]
    return make_avenue_question(
        "22_franchise_advantages_easier_commercial_financing",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_banks_own_all_franchises_or_government_covers_defaults",
        diagram_spec=diag,
    )


def q23_shared_national_advertising(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="franchisor")
    
    prompt = (
        "Prime-time television commercials and national billboard campaigns are run across South Africa for major restaurant franchises. "
        "How does shared national marketing and advertising benefit an individual franchise store owner?"
    )
    options = [
        "Each franchisee contributes a modest marketing levy, gaining access to multi-million-rand national media campaigns that no single store could afford.",
        "It eliminates all local operational electricity and rent expenses for the store.",
        "It forces competing brands to broadcast commercials promoting the franchise store.",
        "It guarantees that every citizen in the province will visit the store each month.",
    ]
    correct_idx = 0
    expl = "By pooling small marketing contributions into a national advertising fund, the franchise group launches high-budget TV, digital, and radio campaigns, driving foot traffic to all local outlets."
    points = [
        "Access to high-impact national media campaigns through shared marketing funds.",
        "Lowers advertising cost per store while maximizing brand exposure and customer foot traffic.",
    ]
    return make_avenue_question(
        "23_franchise_advantages_shared_national_advertising",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_national_advertising_eliminates_store_utility_expenses",
        diagram_spec=diag,
    )


def q24_high_initial_setup_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="flow")
    
    prompt = (
        "An aspiring entrepreneur wishes to open a leading fuel station or fast-food franchise but is deterred by financial barriers. "
        "What is a major financial disadvantage when entering into a premier franchise agreement?"
    )
    options = [
        "High initial franchise purchase fees, specialized equipment specifications, shop-fitting costs, and working capital requirements create a steep capital barrier.",
        "The franchisor requires the buyer to surrender their personal South African citizenship.",
        "The franchisee is legally forbidden from earning any salary for the first five years.",
        "Franchisees must pay income tax at a punitive flat rate of 90% to SARS.",
    ]
    correct_idx = 0
    expl = "Premier franchises demand substantial upfront franchise joining fees, mandatory bespoke equipment, architectural shop fittings, and large cash reserves, placing them beyond the reach of undercapitalized entrepreneurs."
    points = [
        "High upfront joining fees and capital expenditure requirements.",
        "Costly mandatory shop fittings, specialized equipment, and working capital reserves.",
    ]
    return make_avenue_question(
        "24_franchise_disadvantages_high_initial_setup_costs",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_franchise_setup_costs_with_loss_of_citizenship_or_90_percent_tax",
        diagram_spec=diag,
    )


def q25_royalties_burden(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_franchisor_franchisee_ecosystem_svg(seed, highlight="flow")
    
    prompt = (
        "Each month, a franchisee must pay 5% to 8% of gross store turnover to head office regardless of whether the store generated a net profit. "
        "What are these ongoing contractual payments called, and how can they become a disadvantage?"
    )
    options = [
        "Royalties; they reduce net take-home profits and must be paid consistently even during slow trading months or economic downturns.",
        "Dividends; they are only paid out when the franchisee decides to close the store.",
        "Debentures; they represent long-term public loans issued by the Johannesburg Stock Exchange.",
        "Bribes; they represent unauthorized illicit payments made to municipal officials.",
    ]
    correct_idx = 0
    expl = "Royalties are continuous contractual payments made to the franchisor (usually a percentage of turnover) for using the brand and systems. This ongoing deduction reduces profitability, especially during lean periods."
    points = [
        "Royalties are ongoing payments made to the franchisor based on turnover or profits.",
        "Reduces net profit margins and remains payable even during unprofitable trading months.",
    ]
    return make_avenue_question(
        "25_franchise_disadvantages_ongoing_royalties_burden",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_royalties_with_dividends_debentures_or_bribes",
        diagram_spec=diag,
    )


# ---------------------------------------------------------------------------
# Registry Export for Archetypes 01-25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_reasons_for_buying_existing_business_overview": q01_reasons_overview,
    "02_established_infrastructure_and_fast_setup": q02_fast_setup,
    "03_existing_customer_base_and_brand_loyalty": q03_existing_customer_base,
    "04_business_goodwill_reputation_and_trading_name": q04_goodwill_reputation,
    "05_known_market_and_historical_market_research": q05_known_market,
    "06_previous_owner_mentorship_and_handover": q06_owner_mentorship,
    "07_immediate_positive_cash_flow_vs_startup_lag": q07_immediate_cash_flow,
    "08_financial_track_record_and_bank_loan_approval": q08_bank_financing,
    "09_existing_trained_workforce_continuity": q09_trained_workforce,
    "10_instant_market_share_and_industry_position": q10_market_share,
    "11_supplier_relationships_and_credit_terms": q11_supplier_terms,
    "12_disadvantages_hidden_liabilities_bad_debts": q12_hidden_liabilities,
    "13_disadvantages_poor_location_and_crime_factors": q13_poor_location_crime,
    "14_due_diligence_investigation_and_asset_valuation": q14_due_diligence,
    "15_franchising_definition_and_business_model_licence": q15_franchising_definition,
    "16_franchisor_vs_franchisee_roles_and_relationships": q16_franchisor_vs_franchisee,
    "17_franchising_as_distribution_and_marketing_system": q17_franchising_distribution_system,
    "18_franchise_advantages_proven_tested_concept": q18_proven_tested_concept,
    "19_franchise_advantages_brand_recognition_and_trademarks": q19_brand_recognition_trademarks,
    "20_franchise_advantages_bulk_buying_discounts": q20_bulk_buying_discounts,
    "21_franchise_advantages_training_and_management_support": q21_training_management_support,
    "22_franchise_advantages_easier_commercial_financing": q22_easier_financing,
    "23_franchise_advantages_shared_national_advertising": q23_shared_national_advertising,
    "24_franchise_disadvantages_high_initial_setup_costs": q24_high_initial_setup_costs,
    "25_franchise_disadvantages_ongoing_royalties_burden": q25_royalties_burden,
}

SUBSKILLS_01_25 = list(BUILDERS_01_25.keys())

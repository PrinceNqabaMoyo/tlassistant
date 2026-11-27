"""Grade 10 Business Studies - Term 4 - Topic 15: Understanding business plans & implications.
Archetypes 26 to 50.

Grounding:
- curriculum_docs_auto/BusinessStudies_Gr10/Term 4/02. Understanding business plans & implications.md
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

from .business_plans_common import (
    build_break_even_chart_svg,
    build_business_plan_roadmap_svg,
    build_financial_plan_structure_svg,
    make_plan_question,
    pick_venture_proposal,
)


def generate_archetype_26(seed: int) -> Dict[str, Any]:
    """26_marketing_mix_promotion_and_brand_awareness: 7Ps Marketing Mix - Promotion policy & methods."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "26_marketing_mix_promotion_and_brand_awareness"

    methods = [
        ("social media marketing and micro-influencer partnerships", "digital promotional mix", "engaging tech-savvy youth demographics at relatively low promotional expenditure"),
        ("in-store product tasting stands and free introductory samples", "sales promotion trial method", "allowing prospective consumers to experience product taste and overcome purchase hesitation"),
        ("community radio advertisements and press releases in regional newspapers", "public relations and broadcast advertising", "generating broad geographic brand awareness across diverse language communities"),
    ]
    meth_title, meth_class, meth_benefit = rng.choice(methods)

    prompt = (
        f"In '{venture['name']}'s business plan, the promotion policy outlines {meth_title}. "
        f"What is the primary commercial objective of adopting this specific promotional strategy?"
    )
    options = [
        f"To achieve {meth_benefit} and stimulate customer demand.",
        "To conceal price increases from existing loyal customers.",
        "To avoid registering the business with the Companies and Intellectual Property Commission.",
        "To ensure that competitors are barred from using social media platforms.",
    ]
    expl = f"Deploying {meth_title} forms part of the {meth_class}, designed specifically for {meth_benefit}."
    schema = [
        "Explain commercial role of chosen promotional technique in marketing plan",
        "Link promotion policy to consumer trial and brand visibility",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_promotional_mix_objectives", diag, "medium", "Understanding")


def generate_archetype_27(seed: int) -> Dict[str, Any]:
    """27_marketing_mix_people_and_human_service: 7Ps Marketing Mix - People element."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "27_marketing_mix_people_and_human_service"

    prompt = (
        f"Under the extended 7Ps marketing mix for '{venture['name']}', why is the 'People' element "
        "considered crucial to the success of customer service and sales delivery?"
    )
    options = [
        "Because front-line employees represent the brand personality, and their knowledge, attitude, and helpfulness directly shape customer satisfaction and loyalty.",
        "Because employees are legally obligated to purchase 25% of all goods produced by the factory.",
        "Because having more employees automatically reduces municipal electricity bills.",
        "Because the 'People' element only refers to government tax inspectors auditing company books.",
    ]
    expl = "The 'People' element encompasses all staff interacting with buyers. Well-trained, empathetic, and competent personnel create positive customer experiences that build loyalty."
    schema = [
        "Define role of front-line staff within the 7Ps marketing framework",
        "Connect staff attitudes and competence to customer retention",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_people_element_in_7ps", diag, "medium", "Understanding")


def generate_archetype_28(seed: int) -> Dict[str, Any]:
    """28_marketing_mix_process_and_queue_systems: 7Ps Marketing Mix - Process efficiency."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "28_marketing_mix_process_and_queue_systems"

    prompt = (
        f"In '{venture['name']}'s business plan, the 'Process' section details an automated mobile order-tracking system "
        "and promises that customer deliveries will arrive within 48 hours of payment. How does this 'Process' design benefit the business?"
    )
    options = [
        "It eliminates customer frustration caused by lengthy waiting times, minimizes order fulfillment errors, and ensures a seamless purchasing experience.",
        "It forces competitors to lower their retail prices across all provincial wholesale markets.",
        "It exempts the business from complying with the Consumer Protection Act.",
        "It replaces the need for keeping financial accounting ledgers or issuing receipts.",
    ]
    expl = "The 'Process' element governs how goods/services are delivered. Efficient workflows eliminate bottlenecks and queues, fostering customer confidence and repeat business."
    schema = [
        "Explain importance of streamlined delivery and ordering systems in marketing plan",
        "Demonstrate how efficient processes enhance customer purchasing experiences",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_process_element_in_7ps", diag, "medium", "Applying")


def generate_archetype_29(seed: int) -> Dict[str, Any]:
    """29_marketing_mix_physical_environment_and_ambience: 7Ps Marketing Mix - Physical environment / evidence."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "29_marketing_mix_physical_environment_and_ambience"

    prompt = (
        f"The business plan for '{venture['name']}' allocates R45,000 to renovate the customer reception area, "
        "install branded lighting, and provide clean, modern tasting counters with staff in branded hygienic uniforms. "
        "Which of the 7Ps is being addressed by these capital expenditures?"
    )
    options = [
        "Physical Environment (Physical Evidence)",
        "Pricing Policy",
        "Product Packaging",
        "Public Relations",
    ]
    expl = "Physical Environment (physical evidence) relates to the tangible surroundings, aesthetic decor, cleanliness, and staff uniforms that create consumer trust."
    schema = [
        "Identify Physical Environment as one of the 7Ps in the marketing mix",
        "Relate tangible facilities and aesthetic presentation to consumer trust",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_physical_environment_element", diag, "easy", "Remembering")


def generate_archetype_30(seed: int) -> Dict[str, Any]:
    """30_identifying_rivals_through_market_research: Competitor identification and market benchmarking."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "30_identifying_rivals_through_market_research"

    prompt = (
        f"During market research for '{venture['name']}', the team identifies three existing commercial rivals operating in {venture['city']}. "
        "Why is it essential to include a thorough Competitor Analysis in the business plan rather than ignoring rivals?"
    )
    options = [
        "To assess rivals' strengths, weaknesses, pricing tactics, and market share, enabling the business to exploit gaps and formulate competitive advantages.",
        "To obtain court injunctions that shut down competing businesses before launch.",
        "To agree on fixed prices with rivals so that customers have no alternative cheaper choices.",
        "To purchase all competitor machinery at half price through municipal auctions.",
    ]
    expl = "Competitor analysis identifies rival capabilities, market vulnerabilities, and pricing points, allowing the entrepreneur to differentiate offerings effectively."
    schema = [
        "Explain purpose of competitor analysis in strategic planning",
        "Identify competitive gaps and differentiation opportunities",
    ]
    diag = build_business_plan_roadmap_svg(seed, "OVERVIEW")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_competitor_analysis_purpose", diag, "medium", "Understanding")


def generate_archetype_31(seed: int) -> Dict[str, Any]:
    """31_competitor_strategy_quality_differentiation: Strategies to overcome competition - Quality differentiation."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "31_competitor_strategy_quality_differentiation"

    prompt = (
        f"'{venture['name']}' faces competition from large commercial beverage manufacturers with massive marketing budgets. "
        "Which strategy outlined in CAPS will best allow this startup to overcome market competition and command premium shelf space?"
    )
    options = [
        "Produce certified organic, higher-grade botanical beverages with superior natural ingredients that clearly outperform mass-produced synthetic alternatives.",
        "Sell counterfeit replicas of the rival's brand name using cheap artificial colourings.",
        "Spread unsubstantiated defamatory rumours about the health standards of competing producers on radio.",
        "Bribe supermarket store managers to hide competitors' stock behind storeroom doors.",
    ]
    expl = "Offering superior, certified quality and unique product differentiation allows smaller enterprises to attract discerning consumers without engaging in ruinous price wars."
    schema = [
        "Identify quality differentiation as a primary competitive strategy under CAPS",
        "Distinguish ethical product differentiation from unlawful market conduct",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_overcoming_competition_methods", diag, "medium", "Applying")


def generate_archetype_32(seed: int) -> Dict[str, Any]:
    """32_competitor_strategy_after_sales_service: Strategies to overcome competition - After-sales service."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "32_competitor_strategy_after_sales_service"

    prompt = (
        f"To outcompete established suppliers, '{venture['name']}' includes an 'After-Sales Service Guarantee' in its business plan, "
        "promising free replacement of damaged stock within 24 hours and direct technical advice on product display. "
        "How does offering outstanding after-sales service help overcome competition?"
    )
    options = [
        "It builds long-term customer trust, increases client retention, and differentiates the business from rivals who abandon clients after payment.",
        "It eliminates all company variable production costs permanently.",
        "It allows the business to legally refuse refunds mandated by the Consumer Protection Act.",
        "It guarantees that the company will never need to pay corporate income tax.",
    ]
    expl = "Reliable after-sales service fosters customer loyalty, generates positive word-of-mouth recommendations, and creates a competitive moat against rivals."
    schema = [
        "Explain how after-sales service acts as an effective competitive differentiator",
        "Link customer service guarantees to repeat purchases and brand reputation",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_after_sales_service_value", diag, "easy", "Understanding")


def generate_archetype_33(seed: int) -> Dict[str, Any]:
    """33_competitor_strategy_reasonable_pricing: Strategies to overcome competition - Reasonable pricing."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "33_competitor_strategy_reasonable_pricing"

    prompt = (
        f"In evaluating competitor pricing, {venture['founder']} notes that imported brands charge R55 per unit while budget cordials sell for R15. "
        f"'{venture['name']}' plans to charge a reasonable price of R{venture['selling_price']} per unit for its premium natural beverage. "
        "What is the strategic rationale behind setting a 'reasonable price' in the business plan?"
    )
    options = [
        "It offers fair value for money that reflects superior quality while remaining accessible to the target demographic, capturing market share from overpriced incumbents.",
        "It ensures that the company sells at a deliberate loss for five consecutive years to bankrupt local retailers.",
        "It eliminates the need to calculate break-even volume or keep financial ledgers.",
        "It satisfies a municipal bylaw requiring all soft drinks in the province to cost exactly R35.",
    ]
    expl = "Reasonable pricing delivers value for money: it covers production costs with an adequate margin while remaining affordable relative to competitor value propositions."
    schema = [
        "Explain competitive rationale of reasonable pricing strategy",
        "Balance product value perception with target market affordability",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_reasonable_pricing_logic", diag, "medium", "Applying")


def generate_archetype_34(seed: int) -> Dict[str, Any]:
    """34_competitor_strategy_creative_advertising_slogans: Creative advertising slogans and unique product displays."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "34_competitor_strategy_creative_advertising_slogans"

    prompt = (
        f"'{venture['name']}' adopts the memorable slogan 'Pure African Botanicals - Naturally Refreshing Every Soul' "
        "and installs distinctive timber-and-glass display barrels in retail stores. "
        "Which competitive strategy from the South African National Curriculum Standards is being applied here?"
    )
    options = [
        "Making use of creative advertising slogans and attractive product displays.",
        "Forming an illegal price-fixing cartel with local supermarket managers.",
        "Applying for national government export subsidies under the BCEA.",
        "Leasing heavy industrial bulldozers to clear competing street vendors.",
    ]
    expl = "Using creative advertising slogans and attractive point-of-sale displays captures consumer attention, improves product recall, and stimulates impulse purchases."
    schema = [
        "Identify creative slogans and visual merchandising as competitive tools",
        'Demonstrate application of creative marketing techniques per National Curriculum syllabus',
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_advertising_slogan_strategy", diag, "easy", "Remembering")


def generate_archetype_35(seed: int) -> Dict[str, Any]:
    """35_operational_plan_location_and_layout: Operational plan - Location and manufacturing layout."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "35_operational_plan_location_and_layout"

    prompt = (
        f"In the Operational Plan for '{venture['name']}', the team chooses an industrial park site in {venture['city']} "
        "with dedicated three-phase electrical power, immediate highway access, and a linear workflow layout from raw storage to shipping. "
        "What is the primary objective of detailing location and plant layout in the operational plan?"
    )
    options = [
        "To demonstrate operational efficiency, uninterrupted workflow, and logistical feasibility to lenders and management.",
        "To impress friends and family with architectural blueprints of the office boardroom.",
        "To avoid registering employees with the Unemployment Insurance Fund (UIF).",
        "To eliminate the need for inventory stocktaking and fire extinguishers.",
    ]
    expl = "The operational plan proves that production facilities, infrastructure, workflow layout, and logistics have been designed for maximum efficiency and throughput."
    schema = [
        "Explain purpose of operational plant layout and location logistics in business plan",
        "Connect physical layout design to operational efficiency and cost minimization",
    ]
    diag = build_business_plan_roadmap_svg(seed, "OPERATIONAL")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_operational_plan_purpose", diag, "medium", "Understanding")


def generate_archetype_36(seed: int) -> Dict[str, Any]:
    """36_operational_plan_production_and_manufacturing: Manufacturing process and quality controls."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "36_operational_plan_production_and_manufacturing"

    prompt = (
        f"The operational plan of '{venture['name']}' outlines the exact step-by-step manufacturing process: "
        "raw ingredient inspection -> cold steeping -> micro-filtration -> automated carbonation -> sterile bottling -> batch labeling. "
        "Why is it essential to document the manufacturing process in this level of detail?"
    )
    options = [
        "To establish standardized quality control at each production gate, prevent batch contamination, and enable accurate calculation of unit costs.",
        "To make the business plan document as long as possible so bank managers take longer to read it.",
        "To ensure that factory workers do not receive hourly wages when machinery is operating.",
        "To allow competitors to copy the exact manufacturing formulas without conducting research.",
    ]
    expl = "Documenting the manufacturing process standardizes production, enforces quality control checks, prevents waste, and establishes baseline input requirements."
    schema = [
        "Explain why standardized manufacturing processes are documented in operational plan",
        "Link process mapping to quality assurance and cost determination",
    ]
    diag = build_business_plan_roadmap_svg(seed, "OPERATIONAL")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_production_process_documentation", diag, "medium", "Applying")


def generate_archetype_37(seed: int) -> Dict[str, Any]:
    """37_operational_plan_machinery_equipment_sourcing: Equipment specifications and maintenance schedules."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "37_operational_plan_machinery_equipment_sourcing"

    prompt = (
        f"In compiling the operational plan, {venture['founder']} specifies acquiring a semi-automated 8-head bottling machine at R280,000, "
        "including warranty terms and a quarterly preventative maintenance schedule. Why must equipment sourcing and maintenance be specified in the plan?"
    )
    options = [
        "To justify capital expenditure figures in the financial budget and ensure machine downtime does not disrupt fulfillment schedules.",
        "To prove that the entrepreneur has personal expertise in welding and electrical engineering.",
        "To enable the business to claim 100% personal income tax refunds for all factory workers.",
        "To prevent factory staff from taking statutory annual leave under the BCEA.",
    ]
    expl = "Specifying machinery costs, capacity, and maintenance schedules supports capital budget requests and ensures operational continuity without crippling bottlenecks."
    schema = [
        "Justify inclusion of equipment specifications and maintenance schedules in operational plan",
        "Connect machinery investment to operational capacity and financial budgeting",
    ]
    diag = build_business_plan_roadmap_svg(seed, "OPERATIONAL")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_equipment_sourcing_rationale", diag, "medium", "Understanding")


def generate_archetype_38(seed: int) -> Dict[str, Any]:
    """38_operational_plan_supplier_management: Supplier reliability, credit terms, and backup suppliers."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "38_operational_plan_supplier_management"

    prompt = (
        f"'{venture['name']}' relies on organic rooibos tea farmers in the Cederberg region for raw ingredients. "
        "In the operational plan, the business identifies primary suppliers and establishes contracts with two secondary backup suppliers. "
        "What operational risk does this multi-supplier strategy mitigate?"
    )
    options = [
        "Supply chain disruption risk caused by regional droughts, crop failures, or transport strikes that could halt factory production.",
        "The risk that commercial banks might lower their lending interest rates unexpectedly.",
        "The risk of consumers purchasing too many units of the finished beverage.",
        "The risk of CIPC revoking the company's certificate of incorporation.",
    ]
    expl = "Securing secondary backup suppliers protects against supply disruptions, stockouts, and price gouging, ensuring that manufacturing can continue uninterrupted."
    schema = [
        "Identify supply chain risk mitigation through multi-supplier sourcing",
        "Demonstrate operational resilience planning in business proposals",
    ]
    diag = build_business_plan_roadmap_svg(seed, "OPERATIONAL")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_supplier_management_strategy", diag, "easy", "Applying")


def generate_archetype_39(seed: int) -> Dict[str, Any]:
    """39_management_plan_organogram_and_hierarchy: Management structure, hierarchy, and organogram."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "39_management_plan_organogram_and_hierarchy"

    prompt = (
        f"In the Management Plan section of '{venture['name']}', the founders include an organogram diagram showing the Managing Director, "
        "Operations Manager, Marketing Lead, and Quality Control Supervisor. What is the fundamental purpose of an organogram in a business plan?"
    )
    options = [
        "To clearly illustrate the lines of authority, reporting channels, accountability, and functional division of work within the enterprise.",
        "To display the personal home street addresses and cell phone numbers of all employees.",
        "To calculate the exact break-even sales volume required to pay factory electricity bills.",
        "To serve as a legally binding lease agreement between the landlord and tenants.",
    ]
    expl = "An organogram is an organizational chart displaying the hierarchy, reporting relationships, functional divisions, and lines of accountability."
    schema = [
        "Define structural purpose of an organogram in a management plan",
        "Identify lines of reporting and functional accountability",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MANAGEMENT")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_organogram_function", diag, "easy", "Remembering")


def generate_archetype_40(seed: int) -> Dict[str, Any]:
    """40_management_plan_roles_skills_remuneration: Staff roles, key competencies, and remuneration policy."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "40_management_plan_roles_skills_remuneration"

    prompt = (
        f"When investors review the Management Plan for '{venture['name']}', they examine the resumes, technical qualifications, "
        "and remuneration packages of the key executives. Why do investors place such heavy emphasis on management credentials?"
    )
    options = [
        "Because an experienced, skilled management team with proven competence is essential to execute the business strategy successfully and manage startup crises.",
        "Because company directors must personally pay all corporate taxes out of their personal savings accounts.",
        "Because investors want to ensure that all managers belong to the same sports club.",
        "Because South African company law requires all executives to possess doctorate degrees in commercial law.",
    ]
    expl = "Investors invest in people: competent managers with industry experience and execution skills significantly reduce venture risk and increase the likelihood of success."
    schema = [
        "Explain investor focus on management team competencies and track record",
        "Link human capital strength to strategic execution and risk reduction",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MANAGEMENT")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_management_evaluation_criteria", diag, "medium", "Understanding")


def generate_archetype_41(seed: int) -> Dict[str, Any]:
    """41_financial_plan_purposes_and_three_year_scope: Purposes and 3-year projection scope of the financial plan."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "41_financial_plan_purposes_and_three_year_scope"

    prompt = (
        f"The Financial Plan in '{venture['name']}'s proposal presents detailed financial projections over a three-year horizon. "
        "What are the TWO primary purposes of financial analysis and multi-year projections in a business plan?"
    )
    options = [
        "To project the financial viability and profitability of the proposed business, and to forecast how long it will take before the business starts generating a net profit.",
        "To calculate how much money the entrepreneur can withdraw immediately for personal luxury holidays.",
        "To avoid paying audit fees to the Auditor-General of South Africa.",
        "To eliminate all future competition by setting legal maximum prices.",
    ]
    expl = "Per CAPS, the primary purposes of financial analysis are to project future profitability and determine the timeline required to reach sustainable profitability."
    schema = [
        "State two CAPS purposes of financial analysis in a business plan",
        "Explain the importance of multi-year financial forecasting",
    ]
    diag = build_financial_plan_structure_svg(seed, "BUDGET")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_financial_plan_purposes", diag, "medium", "Understanding")


def generate_archetype_42(seed: int) -> Dict[str, Any]:
    """42_capital_requirements_and_sources_of_funding: Quantifying startup capital and evaluating funding sources."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "42_capital_requirements_and_sources_of_funding"

    cap_req = venture["capital_needed"]
    prompt = (
        f"'{venture['name']}' calculates total startup capital requirements of R{cap_req:,}, comprising R{int(cap_req * 0.6):,} "
        f"for fixed assets (machinery, building deposit) and R{int(cap_req * 0.4):,} for working capital. "
        "Which combination of funding sources is most appropriate for financing this capital structure?"
    )
    options = [
        "Owner's equity contribution supplemented by a long-term bank commercial mortgage and equipment asset finance.",
        "Financing 100% of all heavy machinery using high-interest 30-day informal microlenders.",
        "Relying entirely on expected daily cash sales from customers before the factory is built.",
        "Issuing unsecured personal credit cards to factory floor cleaners to buy commercial boilers.",
    ]
    expl = "Fixed capital should be matched with long-term funding (equity capital, term loans, asset lease finance), preserving liquidity and avoiding predatory short-term debt."
    schema = [
        "Match fixed vs working capital needs to appropriate debt and equity sources",
        "Demonstrate prudent capitalization principles in financial planning",
    ]
    diag = build_financial_plan_structure_svg(seed, "BUDGET")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_capital_financing_mix", diag, "hard", "Applying")


def generate_archetype_43(seed: int) -> Dict[str, Any]:
    """43_startup_budget_revenue_and_expenditure_control: Startup budget formulation and cost control."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "43_startup_budget_revenue_and_expenditure_control"

    prompt = (
        f"A startup budget is drawn up for '{venture['name']}'. How does a budget assist {venture['founder']} "
        "in controlling the spending of money once commercial operations commence?"
    )
    options = [
        "It establishes planned revenue and expenditure benchmarks, enabling management to compare actual spending against targets and curb variances immediately.",
        "It acts as a legal contract that forbids suppliers from raising ingredient prices.",
        "It guarantees that commercial banks will automatically forgive unpaid loan instalments.",
        "It ensures that company products are exempt from South African consumer safety inspections.",
    ]
    expl = "A budget provides an estimation of revenues and expenses, empowering the owner to control spending by continuously comparing actual outlays against budget allocations."
    schema = [
        "Explain expenditure control function of an operational startup budget",
        "Identify variance analysis between budgeted and actual figures",
    ]
    diag = build_financial_plan_structure_svg(seed, "BUDGET")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_budget_control_function", diag, "easy", "Understanding")


def generate_archetype_44(seed: int) -> Dict[str, Any]:
    """44_cash_flow_projection_inflows_and_outflows: Cash flow statement projections and liquidity risk."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "44_cash_flow_projection_inflows_and_outflows"

    prompt = (
        f"In Year 1 Month 4, '{venture['name']}' forecasts healthy paper sales of R150,000 on credit, but actual cash collections are only R20,000, "
        "while factory rent and staff wages require R60,000 in immediate cash outflows. "
        "What critical diagnostic insight does the cash flow projection provide in this scenario?"
    )
    options = [
        "It reveals a severe cash flow liquidity deficit, warning management that the business risks insolvency despite showing accounting profits on paper.",
        "It indicates that the business should immediately fire all marketing staff.",
        "It proves that the business made an actual net cash profit of R130,000 in physical banknotes.",
        "It demonstrates that the business is exempt from paying rent until credit customers settle their debts.",
    ]
    expl = "Cash flow projections track real cash inflows and outflows. A profitable business can still go insolvent if cash is tied up in uncollected debtors while cash expenses fall due."
    schema = [
        "Distinguish accounting profit from cash liquidity in cash flow forecasting",
        "Explain how cash flow projections warn of impending insolvency",
    ]
    diag = build_financial_plan_structure_svg(seed, "CASH FLOW")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_profit_vs_cash_flow", diag, "hard", "Analyzing")


def generate_archetype_45(seed: int) -> Dict[str, Any]:
    """45_projected_income_statement_profit_and_loss: Structure of the projected Income Statement."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "45_projected_income_statement_profit_and_loss"

    prompt = (
        f"In compiling the Projected Income Statement for '{venture['name']}', the accounting team calculates: "
        "Projected Sales Revenue: R600,000; Cost of Sales: R250,000; Operating Expenses (Rent, Salaries, Electricity): R180,000. "
        "What is the projected Net Profit before tax for this trading period?"
    )
    # Gross Profit = 600,000 - 250,000 = 350,000
    # Net Profit = 350,000 - 180,000 = 170,000
    correct_ans = "R170,000"
    wrong_1 = "R350,000"  # Gross profit only
    wrong_2 = "R420,000"  # 600,000 - 180,000
    wrong_3 = "R1,030,000"  # sum of all numbers

    options = [correct_ans, wrong_1, wrong_2, wrong_3]
    expl = "Gross Profit = Sales (R600,000) - Cost of Sales (R250,000) = R350,000. Net Profit = Gross Profit (R350,000) - Operating Expenses (R180,000) = R170,000."
    schema = [
        "Calculate Gross Profit from Sales minus Cost of Sales",
        "Deduct Operating Expenses from Gross Profit to arrive at Net Profit",
    ]
    diag = build_financial_plan_structure_svg(seed, "INCOME STATEMENT")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_gross_vs_net_profit", diag, "medium", "Applying")



def generate_archetype_46(seed: int) -> Dict[str, Any]:
    """46_projected_balance_sheet_accounting_equation: Balance Sheet structure and the accounting equation."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "46_projected_balance_sheet_accounting_equation"

    # Assets = Liabilities + Equity
    assets = venture["capital_needed"]
    liabilities = int(assets * 0.4)
    equity = assets - liabilities

    prompt = (
        f"In the projected Balance Sheet for '{venture['name']}', total assets are estimated at R{assets:,}, "
        f"consisting of non-current machinery and current bank balances. Total liabilities (bank loan and supplier debt) stand at R{liabilities:,}. "
        "According to the fundamental accounting equation (Assets = Liabilities + Equity), what is the projected Owner's Equity position?"
    )
    correct_ans = f"R{equity:,}"
    wrong_1 = f"R{assets + liabilities:,}"
    wrong_2 = f"R{assets:,}"
    wrong_3 = f"R{liabilities:,}"

    options = [correct_ans, wrong_1, wrong_2, wrong_3]
    expl = f"Accounting equation: Assets (R{assets:,}) = Liabilities (R{liabilities:,}) + Owner's Equity. Therefore, Owner's Equity = R{assets:,} - R{liabilities:,} = R{equity:,}."
    schema = [
        "Apply the accounting equation: Assets = Liabilities + Owner's Equity",
        "Calculate Owner's Equity by subtracting Total Liabilities from Total Assets",
    ]
    diag = build_financial_plan_structure_svg(seed, "BALANCE SHEET")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_accounting_equation_application", diag, "medium", "Applying")


def generate_archetype_47(seed: int) -> Dict[str, Any]:
    """47_break_even_analysis_definition_and_concepts: Conceptual definition of the break-even point."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "47_break_even_analysis_definition_and_concepts"

    sp = float(venture["selling_price"])
    fc = float(venture["fixed_cost"])
    vc = float(venture["variable_cost"])

    prompt = (
        f"In '{venture['name']}'s financial plan, {venture['founder']} conducts a break-even analysis. "
        "Which statement provides the most accurate business definition of the Break-Even Point (BEP)?"
    )
    options = [
        "The level of sales volume where total sales revenue exactly equals total operating costs, resulting in zero net profit and zero net loss.",
        "The date on which the business repays all bank loans in full and terminates its legal registration.",
        "The maximum production capacity that factory machinery can physically achieve in 24 hours.",
        "The point at which all competitors are forced to lower their prices below production cost.",
    ]
    expl = "The break-even point is the operating threshold where total revenue equals total costs (fixed + variable). Below this point is a loss, and above it is profit."
    schema = [
        "Define break-even point as zero profit and zero loss threshold",
        "Explain relationship between total revenue and total costs at BEP",
    ]
    diag = build_break_even_chart_svg(seed, sp, fc, vc, hide_bep_value=True)
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_break_even_definition", diag, "easy", "Understanding")


def generate_archetype_48(seed: int) -> Dict[str, Any]:
    """48_break_even_calculation_units_and_revenue: Calculating break-even point in units and rands."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "48_break_even_calculation_units_and_revenue"

    sp = float(venture["selling_price"])
    fc = float(venture["fixed_cost"])
    vc = float(venture["variable_cost"])
    contrib = sp - vc
    bep_units = int(fc / contrib)
    bep_revenue = int(bep_units * sp)

    prompt = (
        f"'{venture['name']}' calculates the following startup production figures: "
        f"Fixed Costs: R{int(fc):,}; Selling Price per unit: R{int(sp):,}; Variable Cost per unit: R{int(vc):,}. "
        "Using the CAPS break-even formula [Fixed Costs / (Selling Price - Variable Cost)], "
        "how many units must the business produce and sell to reach break-even?"
    )
    correct_ans = f"{bep_units:,} units"
    wrong_1 = f"{int(fc / sp):,} units"  # ignoring variable cost
    wrong_2 = f"{int(fc / vc):,} units"  # dividing by variable cost
    wrong_3 = f"{int((fc + vc) / sp):,} units"

    options = [correct_ans, wrong_1, wrong_2, wrong_3]
    expl = f"Unit Contribution = Selling Price (R{int(sp)}) - Variable Cost (R{int(vc)}) = R{int(contrib)}. BEP Units = Fixed Costs (R{int(fc):,}) / R{int(contrib)} = {bep_units:,} units. Break-Even Revenue = {bep_units:,} x R{int(sp)} = R{bep_revenue:,}."
    schema = [
        "Calculate unit contribution: Selling Price minus Variable Cost",
        "Divide Fixed Costs by unit contribution to find BEP units",
        "Calculate Break-Even Revenue by multiplying BEP units by Selling Price",
    ]
    diag = build_break_even_chart_svg(seed, sp, fc, vc, hide_bep_value=True)
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_bep_formula_error", diag, "hard", "Applying")


def generate_archetype_49(seed: int) -> Dict[str, Any]:
    """49_margin_of_safety_and_time_to_profit: Margin of safety and forecasting time to profit."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "49_margin_of_safety_and_time_to_profit"

    sp = float(venture["selling_price"])
    fc = float(venture["fixed_cost"])
    vc = float(venture["variable_cost"])
    contrib = sp - vc
    bep_units = int(fc / contrib)
    expected_sales = int(bep_units * 1.35)
    margin_safety = expected_sales - bep_units

    prompt = (
        f"'{venture['name']}' has a calculated break-even point of {bep_units:,} units. "
        f"The sales team forecasts expected demand of {expected_sales:,} units per year. "
        "What is the Margin of Safety for this business, and what does it tell investors?"
    )
    correct_ans = f"Margin of safety is {margin_safety:,} units; it represents the cushion of sales that can be lost before the business incurs an operating loss."
    wrong_1 = f"Margin of safety is {expected_sales + bep_units:,} units; it is the total units that must be exported."
    wrong_2 = f"Margin of safety is {bep_units:,} units; it represents the guaranteed cash dividends for the founder."
    wrong_3 = "Margin of safety is zero because private companies are not permitted to earn profits under CAPS."

    options = [correct_ans, wrong_1, wrong_2, wrong_3]
    expl = f"Margin of Safety = Expected Sales ({expected_sales:,}) - BEP Units ({bep_units:,}) = {margin_safety:,} units. It provides a risk buffer indicating how much sales can drop before entering a loss."
    schema = [
        "Calculate margin of safety as Expected Sales minus Break-Even Point",
        "Interpret margin of safety as a risk buffer against operational loss",
    ]
    diag = build_break_even_chart_svg(seed, sp, fc, vc, hide_bep_value=True)
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_margin_of_safety_concept", diag, "medium", "Analyzing")


def generate_archetype_50(seed: int) -> Dict[str, Any]:
    """50_master_business_plan_viability_synthesis: Comprehensive evaluation of commercial viability and investor pitch."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "50_master_business_plan_viability_synthesis"

    prompt = (
        f"An investment committee at the Industrial Development Corporation (IDC) evaluates the complete business plan of '{venture['name']}' "
        f"for {venture['activity']} in {venture['city']}. The plan includes: a verified market research study proving demand, "
        "a distinct 7Ps strategy, experienced management team, statutory municipal permits, positive 3-year cash flow projections, and a solid margin of safety. "
        "Which recommendation should the committee make based on sound commercial analysis?"
    )
    options = [
        "Approve the investment funding because the business plan demonstrates thorough market grounding, operational feasibility, and strong financial viability.",
        "Reject the business plan immediately because private companies are not allowed to employ more than three workers.",
        "Demand that the founder change the business activity to gold mining before receiving funding.",
        "Instruct the entrepreneur to eliminate the executive summary and marketing plan to cut administrative costs.",
    ]
    expl = "A complete, professionally aligned business plan exhibiting market demand, operational competence, statutory compliance, and viable financial returns justifies investment approval."
    schema = [
        "Synthesize all pillars of the business plan to evaluate commercial viability",
        "Make justified investment financing recommendations based on holistic criteria",
    ]
    diag = build_business_plan_roadmap_svg(seed, "EXECUTIVE")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_holistic_plan_viability", diag, "hard", "Evaluating")


# ---------------------------------------------------------------------------
# Mapping of Subskills 26 to 50
# ---------------------------------------------------------------------------
BUILDERS_26_50 = {
    "26_marketing_mix_promotion_and_brand_awareness": generate_archetype_26,
    "27_marketing_mix_people_and_human_service": generate_archetype_27,
    "28_marketing_mix_process_and_queue_systems": generate_archetype_28,
    "29_marketing_mix_physical_environment_and_ambience": generate_archetype_29,
    "30_identifying_rivals_through_market_research": generate_archetype_30,
    "31_competitor_strategy_quality_differentiation": generate_archetype_31,
    "32_competitor_strategy_after_sales_service": generate_archetype_32,
    "33_competitor_strategy_reasonable_pricing": generate_archetype_33,
    "34_competitor_strategy_creative_advertising_slogans": generate_archetype_34,
    "35_operational_plan_location_and_layout": generate_archetype_35,
    "36_operational_plan_production_and_manufacturing": generate_archetype_36,
    "37_operational_plan_machinery_equipment_sourcing": generate_archetype_37,
    "38_operational_plan_supplier_management": generate_archetype_38,
    "39_management_plan_organogram_and_hierarchy": generate_archetype_39,
    "40_management_plan_roles_skills_remuneration": generate_archetype_40,
    "41_financial_plan_purposes_and_three_year_scope": generate_archetype_41,
    "42_capital_requirements_and_sources_of_funding": generate_archetype_42,
    "43_startup_budget_revenue_and_expenditure_control": generate_archetype_43,
    "44_cash_flow_projection_inflows_and_outflows": generate_archetype_44,
    "45_projected_income_statement_profit_and_loss": generate_archetype_45,
    "46_projected_balance_sheet_accounting_equation": generate_archetype_46,
    "47_break_even_analysis_definition_and_concepts": generate_archetype_47,
    "48_break_even_calculation_units_and_revenue": generate_archetype_48,
    "49_margin_of_safety_and_time_to_profit": generate_archetype_49,
    "50_master_business_plan_viability_synthesis": generate_archetype_50,
}

SUBSKILLS_26_50 = list(BUILDERS_26_50.keys())

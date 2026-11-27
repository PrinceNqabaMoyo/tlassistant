"""Grade 10 Business Studies - Term 4 - Topic 15: Understanding business plans & implications.
Archetypes 01 to 25.

Grounding:
- curriculum_docs_auto/BusinessStudies_Gr10/Term 4/02. Understanding business plans & implications.md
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

from .business_plans_common import (
    build_business_plan_roadmap_svg,
    make_plan_question,
    pick_venture_proposal,
)


def generate_archetype_01(seed: int) -> Dict[str, Any]:
    """01_importance_of_business_plan: Core importance and purpose of a business plan."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "01_importance_of_business_plan"

    scenarios = [
        (
            f"{venture['founder']} is preparing to launch '{venture['name']}' in {venture['city']} to offer {venture['activity']}. "
            "Before approaching commercial banks or investors, an advisor insists that a formal business plan is indispensable. "
            "Which statement best explains the primary strategic importance of a business plan for this startup?",
            [
                "It serves as a comprehensive roadmap setting out goals, assessing feasibility, and guiding operations while securing financial backing.",
                "It guarantees immediate tax exemption from the South African Revenue Service (SARS) upon registration.",
                "It eliminates all business risk and ensures that the enterprise will never face competition or economic downturns.",
                "It replaces the need for municipal trading licences, zoning permits, and employment contracts.",
            ],
            0,
            "A business plan provides direction, sets measurable goals, assesses commercial viability, and is vital for securing investment or bank finance.",
            [
                "Identify strategic function of business plan in guiding operations and feasibility",
                "Explain necessity of business plan when seeking commercial finance or equity investors",
            ],
            "misconception_business_plan_guarantees_success",
            "medium",
            "Understanding",
        ),
        (
            f"An entrepreneur at '{venture['name']}' asserts that writing a business plan is unnecessary paperwork because 'the business idea is already clear in the founder's mind'. "
            "What critical operational danger does the business face by operating without a formal business plan?",
            [
                "The business lacks strategic direction, cannot objectively measure performance, and will struggle to secure outside capital or credit facilities.",
                "The business will automatically be shut down by the Competition Commission within 30 days.",
                "The business cannot register with CIPC as a private company without a certified patent.",
                "The business will be prohibited from employing more than one worker under the BCEA.",
            ],
            0,
            "Operating without a business plan leads to lack of direction, inability to foresee cash shortfalls, and refusal by banks or investors to extend credit.",
            [
                "Identify hazards of operating without a formal strategic roadmap",
                "Connect business planning to financial credibility and risk mitigation",
            ],
            "misconception_planning_is_optional_paperwork",
            "medium",
            "Understanding",
        ),
    ]

    prompt, options, correct_idx, expl, schema, tag, diff, bloom = rng.choice(scenarios)
    diag = build_business_plan_roadmap_svg(seed, "EXECUTIVE")
    return make_plan_question(subskill_id, seed, prompt, options, correct_idx, expl, schema, tag, diag, diff, bloom)


def generate_archetype_02(seed: int) -> Dict[str, Any]:
    """02_purposes_of_securing_funding: Role of business plan in attracting investors and lenders."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "02_purposes_of_securing_funding"

    capital_str = f"R{venture['capital_needed']:,}"
    prompt = (
        f"'{venture['name']}' requires {capital_str} in startup funding to acquire industrial equipment and lease operating premises in {venture['city']}. "
        f"{venture['founder']} approaches a commercial bank for a medium-term business loan. "
        "Why will the bank credit committee insist on examining the financial and operational sections of the business plan before approving the loan?"
    )
    options = [
        "To verify that the enterprise generates sufficient cash flow to service debt interest and repay the principal loan amount.",
        "To transfer direct ownership of the founder's personal residential property into the bank's name permanently.",
        "To determine whether the founder has paid personal income tax returns continuously for the past 25 years.",
        "To dictate the daily retail prices of the goods and manage the hiring of factory floor personnel.",
    ]
    expl = "Commercial lenders analyze projected cash flows and break-even points in a business plan to ensure the business can comfortably service and repay its debt."
    schema = [
        "Explain lender evaluation criteria regarding cash flow and debt serviceability",
        "Distinguish commercial viability assessment from administrative interference",
    ]
    diag = build_business_plan_roadmap_svg(seed, "FINANCIAL")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_bank_lending_criteria", diag, "medium", "Applying")


def generate_archetype_03(seed: int) -> Dict[str, Any]:
    """03_operational_roadmap_and_direction: Business plan as an ongoing operational compass."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "03_operational_roadmap_and_direction"

    prompt = (
        f"Six months after launching '{venture['name']}', sales are growing rapidly, but {venture['founder']} notes rising inventory costs and bottlenecks in {venture['activity']}. "
        "How should management utilize their original business plan during this operational growth phase?"
    )
    options = [
        "Use the plan as a benchmarking tool to compare actual operating performance against projections and implement corrective adjustments.",
        "Discard the document entirely because a business plan is only valid during the initial bank loan application.",
        "Submit the document to the Department of Labour to request government subsidies for rising supplier costs.",
        "Change the core business activity every week to match fluctuating customer comments on social media.",
    ]
    expl = "A business plan is an active management control tool used to compare actual progress against targets and guide tactical course corrections."
    schema = [
        "Identify business plan as an ongoing benchmark and monitoring instrument",
        "Describe corrective feedback loops in business operations",
    ]
    diag = build_business_plan_roadmap_svg(seed, "OPERATIONAL")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_business_plan_is_static", diag, "medium", "Analyzing")


def generate_archetype_04(seed: int) -> Dict[str, Any]:
    """04_pestle_macro_environmental_scanning: Incorporating PESTLE macro scan in the plan."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "04_pestle_macro_environmental_scanning"

    factors = [
        ("Political", "changes in government municipal bylaws or foreign trade tariffs affecting input costs"),
        ("Economic", "rising interest rates and inflation curbing consumer disposable income"),
        ("Social", "urbanization and growing health-consciousness shifting customer purchasing habits"),
        ("Technological", "automation of production lines and mobile payment adoption"),
        ("Legal", "compliance with the National Credit Act and Consumer Protection Act"),
        ("Environmental", "stringent waste management regulations under NEMA and water conservation mandates"),
    ]
    pestle_elem, pestle_desc = rng.choice(factors)

    prompt = (
        f"In the external environment section of the business plan for '{venture['name']}', the team analyzes {pestle_desc}. "
        f"Under which element of the PESTLE macro-environmental analysis does this specific factor belong?"
    )
    all_elems = ["Political", "Economic", "Social", "Technological", "Legal", "Environmental"]
    all_elems.remove(pestle_elem)
    rng.shuffle(all_elems)
    options = [pestle_elem] + all_elems[:3]
    rng.shuffle(options)
    correct_idx = options.index(pestle_elem)

    expl = f"Analyzing {pestle_desc} represents the '{pestle_elem}' component of the PESTLE framework in macro-environmental scanning."
    schema = [
        f"Correctly classify macro challenge under {pestle_elem} dimension",
        "Demonstrate application of PESTLE framework to business plan risk evaluation",
    ]
    diag = build_business_plan_roadmap_svg(seed, "RISK")
    return make_plan_question(subskill_id, seed, prompt, options, correct_idx, expl, schema, "misconception_pestle_dimension_confusion", diag, "medium", "Applying")


def generate_archetype_05(seed: int) -> Dict[str, Any]:
    """05_components_overview_of_plan: Identifying the standard components of a complete business plan."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "05_components_overview_of_plan"

    prompt = (
        f"A consultant reviews the draft business plan for '{venture['name']}' and states that several mandatory components are missing. "
        "Which of the following sets contains ONLY recognized, formal components of a comprehensive CAPS business plan?"
    )
    options = [
        "Executive summary, business description, marketing plan, operational plan, management organogram, and financial plan.",
        "Personal diary of the owner, list of competitor trade secrets, bank teller receipts, and social media passwords.",
        "Memorandum of Incorporation, employee tax certificates, customer home telephone numbers, and political party manifesto.",
        "Advertising radio script, municipal electricity meter reading, personal family tree, and vehicle logbook.",
    ]
    expl = "A complete business plan consists of the executive summary, business overview, SWOT analysis, marketing plan, operational plan, management plan, and financial projections."
    schema = [
        'Recall standard structural components of a South African National Curriculum-aligned business plan',
        "Distinguish formal business plan sections from irrelevant administrative documents",
    ]
    diag = build_business_plan_roadmap_svg(seed, "OVERVIEW")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_business_plan_structure", diag, "easy", "Remembering")


def generate_archetype_06(seed: int) -> Dict[str, Any]:
    """06_cover_page_essential_elements: Information required on the cover page."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "06_cover_page_essential_elements"

    prompt = (
        f"When designing the front cover page for the business plan of '{venture['name']}', {venture['founder']} wants to make a professional first impression. "
        "Which group of details must appear on the cover page of a formal business plan?"
    )
    options = [
        "The official name of the business, registered logo, business address, contact details of the owners, and copyright notice.",
        "The detailed 3-year cash flow projections and list of individual employee salary deductions.",
        "The complete curriculum vitae of all factory workers and recipes of the products.",
        "A list of confidential customer bank account details and personal tax reference numbers.",
    ]
    expl = "The cover page must display the enterprise name, enterprise logo, physical/postal address, contact information of the promoters, and a copyright disclaimer."
    schema = [
        "Identify core professional items required on a business plan cover page",
        "Differentiate cover presentation from internal detailed financial schedules",
    ]
    diag = build_business_plan_roadmap_svg(seed, "OVERVIEW")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_cover_page_contents", diag, "easy", "Remembering")


def generate_archetype_07(seed: int) -> Dict[str, Any]:
    """07_contents_page_and_indexing: Purpose of the table of contents / index."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "07_contents_page_and_indexing"

    prompt = (
        f"A venture capitalist opens the business plan of '{venture['name']}' to review only the break-even calculations and the organogram. "
        "What is the functional purpose of including a detailed Contents Page / Index in the business plan?"
    )
    options = [
        "It provides a clear listing of all headings, sub-headings, and accurate page references so readers can navigate quickly to specific sections.",
        "It summarizes the entire financial history of the company over the last two decades.",
        "It acts as a legally binding guarantee that the business will achieve all listed profit targets.",
        "It prevents unauthorized readers from photocopying or downloading the business plan.",
    ]
    expl = "The contents page (index) lists section titles and corresponding page numbers, allowing stakeholders, investors, and bankers to find specific information rapidly."
    schema = [
        "Explain purpose of table of contents in facilitating reader navigation",
        "Identify role of indexing in professional document architecture",
    ]
    diag = build_business_plan_roadmap_svg(seed, "OVERVIEW")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_contents_page_purpose", diag, "easy", "Understanding")


def generate_archetype_08(seed: int) -> Dict[str, Any]:
    """08_executive_summary_purpose: Purpose and timing of writing the executive summary."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "08_executive_summary_purpose"

    prompt = (
        f"Although the executive summary appears right after the contents page in '{venture['name']}'s business plan, "
        "business advisors recommend that it should be written last. What is the fundamental reason for this convention?"
    )
    options = [
        "Because it is a concise synthesis of all major sections, which can only be accurately summarized once all operational, marketing, and financial details are finalized.",
        "Because commercial banks discard the rest of the business plan and only file the executive summary with SARS.",
        "Because company law requires that the executive summary be drafted by an external chartered accountant after 12 months of trading.",
        "Because the executive summary must contain the signatures of all prospective retail customers.",
    ]
    expl = "The executive summary summarizes the entire plan into an executive overview. It is drafted last because it synthesizes completed findings from all other sections."
    schema = [
        "Explain why executive summary is written last in the drafting sequence",
        "Define executive summary as a high-level executive synthesis of the complete plan",
    ]
    diag = build_business_plan_roadmap_svg(seed, "EXECUTIVE")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_executive_summary_sequence", diag, "medium", "Understanding")


def generate_archetype_09(seed: int) -> Dict[str, Any]:
    """09_executive_summary_statutory_elements: Mandatory aspects included in the executive summary."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "09_executive_summary_statutory_elements"

    prompt = (
        f"In drafting the executive summary for '{venture['name']}', {venture['founder']} must ensure all CAPS-mandated core aspects are highlighted. "
        "Which of the following represents the FOUR mandatory aspects that must be featured in an executive summary?"
    )
    options = [
        "Form of business enterprise, main business activity, information about the owners, and how capital will be obtained.",
        "Names of competitor directors, personal home mortgage numbers, daily staff attendance records, and fuel slips.",
        "Municipal electricity tariff rates, list of rejected job applicants, vehicle registration papers, and logo trademark fee.",
        "Historical exchange rate charts, factory floor cleaning schedule, petty cash vouchers, and employee disciplinary warnings.",
    ]
    expl = "Per South African National Curriculum Standards, the executive summary must clearly specify: (1) form of business enterprise, (2) main business activity, (3) information about the owners, and (4) how capital will be obtained."
    schema = [
        "State four statutory aspects required in an executive summary under CAPS",
        "Distinguish executive summary core elements from operational minutiae",
    ]
    diag = build_business_plan_roadmap_svg(seed, "EXECUTIVE")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_executive_summary_core_elements", diag, "medium", "Remembering")


def generate_archetype_10(seed: int) -> Dict[str, Any]:
    """10_vision_statement_formulation: Formulating a long-term vision statement."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "10_vision_statement_formulation"

    prompt = (
        f"{venture['founder']} is writing the business description section for '{venture['name']}' in {venture['city']}. "
        "Which of the following formulations represents an authentic, future-oriented VISION statement for this enterprise?"
    )
    options = [
        f"To become the leading and most trusted provider of sustainable {venture['activity']} across Southern Africa by 2035, championing community empowerment and environmental stewardship.",
        f"We will sell exactly 250 units of product next Tuesday by offering a 10% discount to all walk-in customers.",
        f"Our monthly factory rent of R18,000 will be paid via electronic funds transfer on the first day of every month.",
        f"We will ensure that all production machinery is lubricated daily by the shop floor supervisor.",
    ]
    expl = "A vision statement outlines the long-term inspirational goal of where the business wants to be in the future, addressing purpose, growth, and societal impact."
    schema = [
        "Distinguish long-term vision statements from operational routine tasks or short-term targets",
        "Identify aspirational scope and strategic direction in a vision statement",
    ]
    diag = build_business_plan_roadmap_svg(seed, "EXECUTIVE")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_vision_vs_operational_task", diag, "medium", "Applying")


def generate_archetype_11(seed: int) -> Dict[str, Any]:
    """11_mission_statement_formulation: Formulating a mission statement reflecting purpose and operations."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "11_mission_statement_formulation"

    prompt = (
        f"In defining the mission statement for '{venture['name']}', the management team must clearly describe why the enterprise exists and how it operates. "
        "Which of the following best exemplifies a sound MISSION statement?"
    )
    options = [
        f"To deliver premium quality {venture['activity']} to our customers through ethical sourcing, innovative production, and exceptional customer service while creating sustainable value for our stakeholders.",
        "To achieve a 100% monopoly in the province so that no competing businesses can operate legally.",
        "To borrow R5,000,000 from commercial banks and distribute all proceeds immediately as owner dividends.",
        "To operate without paying municipal rates and taxes by registering under multiple informal trading names.",
    ]
    expl = "A mission statement articulates the present purpose of the business, its core activities, target market, and operational ethos to achieve its vision."
    schema = [
        "Define the operational purpose and stakeholder value in a mission statement",
        "Differentiate a business mission from unethical or speculative aims",
    ]
    diag = build_business_plan_roadmap_svg(seed, "EXECUTIVE")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_mission_statement_purpose", diag, "medium", "Applying")


def generate_archetype_12(seed: int) -> Dict[str, Any]:
    """12_smart_goals_and_long_term_objectives: Designing SMART strategic objectives."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "12_smart_goals_and_long_term_objectives"

    prompt = (
        f"In the business plan of '{venture['name']}', the advisor stresses that strategic objectives must satisfy the SMART criteria "
        "(Specific, Measurable, Achievable, Relevant, Time-bound). Which of the following statements represents a correctly formulated SMART objective?"
    )
    options = [
        "Increase regional market share of cold-brewed beverages by 15% across Gauteng over the next 18 months through targeted retail partnerships.",
        "Try our very best to make lots of money whenever market conditions are favourable.",
        "Become the most famous business in the entire world within two weeks without spending any money on marketing.",
        "Improve general customer happiness as much as possible whenever customers visit the factory.",
    ]
    expl = "A SMART objective has specific metrics (15% market share), defined scope (Gauteng retail), achievable focus, and a clear deadline (18 months)."
    schema = [
        "Apply SMART criteria to strategic business plan objective formulation",
        "Distinguish quantifiable objectives from vague aspirations",
    ]
    diag = build_business_plan_roadmap_svg(seed, "EXECUTIVE")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_smart_criteria_application", diag, "medium", "Applying")


def generate_archetype_13(seed: int) -> Dict[str, Any]:
    """13_short_term_operational_milestones: Short-term steppingstones to long-term goals."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "13_short_term_operational_milestones"

    prompt = (
        f"To achieve its 3-year revenue goal of R5,000,000, '{venture['name']}' establishes tactical short-term operational milestones for Quarter 1. "
        "Which of the following is an example of an operational short-term steppingstone?"
    )
    options = [
        "Complete installation of the bottling conveyor unit and secure health department hygiene certification by the end of Month 2.",
        "Dominate international export markets across Europe and North America within the next 20 years.",
        "Merge with a multinational conglomerate listed on the New York Stock Exchange in 2045.",
        "Liquidate the enterprise and distribute residual assets to creditors.",
    ]
    expl = "Short-term objectives act as tactical steppingstones that focus on immediate operational readiness (e.g. equipment installation, certification) to enable long-term targets."
    schema = [
        "Identify operational short-term milestones necessary for long-term goal realization",
        "Distinguish tactical startup actions from distant long-term horizons",
    ]
    diag = build_business_plan_roadmap_svg(seed, "OPERATIONAL")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_short_vs_long_term_goals", diag, "easy", "Understanding")


def generate_archetype_14(seed: int) -> Dict[str, Any]:
    """14_relationship_structure_and_ownership: Relationship between business structure and form of ownership."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "14_relationship_structure_and_ownership"

    prompt = (
        f"In the business plan for '{venture['name']}', the founder chooses to register as a Private Company (Pty) Ltd rather than operate as a Sole Trader. "
        "How does this choice of legal form of ownership directly influence the organizational structure described in the business plan?"
    )
    options = [
        "It establishes a separate legal entity with limited liability for shareholders, requiring a formal board of directors and clear separation between ownership and management.",
        "It eliminates all administrative record-keeping and allows the owner to use company bank accounts for personal household expenses.",
        "It obligates the business to sell shares publicly on the Johannesburg Stock Exchange (JSE) immediately upon registration.",
        "It prevents the enterprise from ever hiring more than five permanent employees.",
    ]
    expl = "A Private Company provides limited liability and independent legal personality, necessitating a formal governance hierarchy (directors, executive officers) distinct from shareholders."
    schema = [
        "Explain how legal form of ownership shapes governance structure and liability exposure",
        "Identify key organizational implications of a Private Company structure",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MANAGEMENT")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_form_of_ownership_implications", diag, "hard", "Analyzing")


def generate_archetype_15(seed: int) -> Dict[str, Any]:
    """15_statutory_compliance_and_trading_licences: Legal requirements and trading licenses."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "15_statutory_compliance_and_trading_licences"

    prompt = (
        f"In the legal requirements chapter of '{venture['name']}'s business plan, the promoter outlines municipal and statutory compliance. "
        "Why must a food and beverage manufacturing business obtain a municipal Trading Licence / Certificate of Acceptability before commencing commercial sales?"
    )
    options = [
        "To certify that operating premises comply with statutory environmental health, hygiene, and fire safety standards under municipal bylaws.",
        "To allow the business to fix retail prices across all grocery stores in the province without antitrust oversight.",
        "To exempt the business from paying Value Added Tax (VAT) to the South African Revenue Service.",
        "To guarantee that all customer claims for defective goods are paid directly by the municipality.",
    ]
    expl = "Municipal trading licences and health certificates certify that the business premises meet public health, hygiene, zoning, and safety bylaws before trading starts."
    schema = [
        "State purpose of municipal trading licence and health certification",
        "Link statutory compliance to consumer safety and legal operation",
    ]
    diag = build_business_plan_roadmap_svg(seed, "RISK")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_trading_licence_purpose", diag, "medium", "Understanding")


def generate_archetype_16(seed: int) -> Dict[str, Any]:
    """16_labour_legislation_bcea_and_lra: Compliance with South African labour statutes (BCEA & LRA)."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "16_labour_legislation_bcea_and_lra"

    prompt = (
        f"'{venture['name']}' plans to employ 15 full-time production and delivery workers. "
        "Which clause in their business plan's human resources section demonstrates compliance with the Basic Conditions of Employment Act (BCEA)?"
    )
    options = [
        "Stipulating maximum ordinary working hours of 45 hours per week, mandatory meal intervals after 5 hours, and paid annual leave of at least 21 consecutive days.",
        "Requiring employees to work 65 hours per week without overtime compensation during high-demand harvest seasons.",
        "Deducting 40% of worker salaries without consent to fund company marketing campaigns on social media.",
        "Denying female employees maternity leave rights unless they have completed 10 years of unbroken service.",
    ]
    expl = "The BCEA mandates minimum standards: maximum 45 hours per week ordinary work, mandatory meal intervals after 5 continuous hours, overtime pay, and 21 consecutive days annual leave."
    schema = [
        "Identify minimum statutory employment conditions under the BCEA",
        "Demonstrate HR compliance in business plan staffing policy",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MANAGEMENT")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_bcea_statutory_limits", diag, "medium", "Applying")


def generate_archetype_17(seed: int) -> Dict[str, Any]:
    """17_credit_and_environmental_legislation_nca_nema: Compliance with NCA and NEMA."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "17_credit_and_environmental_legislation_nca_nema"

    prompt = (
        f"If '{venture['name']}' decides to offer customer credit terms (allowing buyers 60 days to pay for wholesale shipments), "
        "which statutory act governs responsible lending practices, credit assessment, and protection against reckless credit in South Africa?"
    )
    options = [
        "National Credit Act (NCA) (No. 34 of 2005)",
        "National Environmental Management Act (NEMA) (No. 107 of 1998)",
        "Broad-Based Black Economic Empowerment Act (BBBEE) (No. 53 of 2003)",
        "Occupational Health and Safety Act (OHSA) (No. 85 of 1993)",
    ]
    expl = "The National Credit Act (NCA) regulates all consumer and commercial credit arrangements, promoting fair lending, full disclosure, and prevention of reckless credit."
    schema = [
        "Identify National Credit Act (NCA) as governing statute for credit facilities",
        "Differentiate credit regulation from environmental and labour acts",
    ]
    diag = build_business_plan_roadmap_svg(seed, "RISK")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_statutory_acts_identification", diag, "easy", "Remembering")


def generate_archetype_18(seed: int) -> Dict[str, Any]:
    """18_intellectual_property_patents_and_copyrights: Protecting patents and copyrights."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "18_intellectual_property_patents_and_copyrights"

    prompt = (
        f"{venture['founder']} has engineered a novel, proprietary cold-filtration extraction valve that reduces botanical spoilage by 60%. "
        "Which legal intellectual property instrument should be secured and documented in the business plan to prevent competitors from copying this technical invention?"
    )
    options = [
        "A registered patent granted by CIPC, giving the business exclusive rights to exploit the technological invention for a statutory period.",
        "A copyright registered with the local municipal library.",
        "A standard wholesale trading licence issued by the South African Police Service.",
        "A personal testimonial letter signed by a local grocery store manager.",
    ]
    expl = "A patent grants exclusive statutory rights to the inventor for a novel process or product invention, preventing rivals from manufacturing or selling the patented mechanism."
    schema = [
        "Identify patent as legal instrument protecting novel technical inventions",
        "Distinguish patents from copyrights and general trading licences",
    ]
    diag = build_business_plan_roadmap_svg(seed, "RISK")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_patent_vs_copyright", diag, "medium", "Understanding")


def generate_archetype_19(seed: int) -> Dict[str, Any]:
    """19_swot_internal_strengths_and_weaknesses: Analyzing internal organizational attributes."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "19_swot_internal_strengths_and_weaknesses"

    prompt = (
        f"In the SWOT analysis section of '{venture['name']}'s business plan, the team lists four factors. "
        "Which of the following represents an INTERNAL STRENGTH belonging to the business's micro-environment?"
    )
    options = [
        "Proprietary production recipe, highly skilled master brewer, and modern automated bottling line.",
        "A sudden reduction in fuel prices announced by the national government.",
        "An unexpected municipal water pipe burst in the surrounding industrial district.",
        "A competitor in the next suburb declaring bankruptcy.",
    ]
    expl = "Internal strengths are controllable assets, proprietary capabilities, or skilled personnel residing within the micro-environment of the enterprise."
    schema = [
        "Classify internal strength within micro-environment of SWOT matrix",
        "Differentiate controllable internal strengths from external macro opportunities",
    ]
    diag = build_business_plan_roadmap_svg(seed, "SWOT")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_swot_internal_vs_external", diag, "medium", "Analyzing")


def generate_archetype_20(seed: int) -> Dict[str, Any]:
    """20_swot_external_opportunities_and_threats: Analyzing external market opportunities and threats."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "20_swot_external_opportunities_and_threats"

    prompt = (
        f"During SWOT formulation for '{venture['name']}', the team identifies that a major international supermarket chain is opening five new hypermarkets across {venture['city']}. "
        "How should this market development be categorized in the business plan's SWOT matrix?"
    )
    options = [
        "An external OPPORTUNITY to negotiate bulk shelf-space contracts, or an external THREAT if supermarket house-brands undercut prices.",
        "An internal weakness resulting from poor employee timekeeping.",
        "An internal strength because the entrepreneur owns the supermarket corporation.",
        "A non-business environmental factor that must be excluded from the business plan.",
    ]
    expl = "Developments in the market environment (like new retail hypermarkets) represent external opportunities for distribution expansion or external threats from retail price competition."
    schema = [
        "Categorize external market dynamics under SWOT opportunities or threats",
        "Demonstrate dual nature of external market developments",
    ]
    diag = build_business_plan_roadmap_svg(seed, "SWOT")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_swot_classification", diag, "medium", "Analyzing")


def generate_archetype_21(seed: int) -> Dict[str, Any]:
    """21_market_research_purpose_and_demographics: Gathering consumer demographic data."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "21_market_research_purpose_and_demographics"

    prompt = (
        f"Before finalizing the marketing plan, '{venture['name']}' conducts systematic market research among 500 consumers in {venture['city']}. "
        "Which demographic factors are most critical to investigate to define the target consumer profile accurately?"
    )
    options = [
        "Age group, household income level, gender, lifestyle preferences, and educational background.",
        "Personal political affiliation, blood group, religious beliefs, and home mortgage bond account numbers.",
        "Names of immediate grandparents, primary school grades, and personal vehicle license plate numbers.",
        "Shoe size, preferred television channel, and distance from the municipal cemetery.",
    ]
    expl = "Market research gathers actionable demographic data: age, disposable income, gender, education, and lifestyle habits to identify target consumer purchasing power."
    schema = [
        "Identify core demographic variables collected during commercial market research",
        "Link demographic profiles to customer purchasing power and product demand",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_market_research_variables", diag, "easy", "Understanding")


def generate_archetype_22(seed: int) -> Dict[str, Any]:
    """22_target_market_segmentation_criteria: Defining the target customer profile."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "22_target_market_segmentation_criteria"

    prompt = (
        f"In the marketing section of the business plan, {venture['founder']} states: 'Our target market is literally every single person living in South Africa.' "
        "Why is this broad definition considered a flawed approach by commercial marketing analysts?"
    )
    options = [
        "Because an unfocused target market prevents tailored marketing messages, wastes promotional budgets, and ignores varying customer needs and income levels.",
        "Because South African consumer protection law makes it illegal to sell products to more than 10,000 customers per year.",
        "Because private companies are restricted by the Companies Act to selling goods exclusively to registered shareholders.",
        "Because commercial banks only grant startup loans to businesses serving children under 12 years of age.",
    ]
    expl = "Attempting to appeal to everyone dilutes brand messaging and wastes capital. Successful market segmentation targets specific groups whose needs match the product."
    schema = [
        "Explain risks of vague or over-generalized target market definitions",
        "Emphasize importance of precise customer segmentation in marketing strategy",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_target_market_segmentation", diag, "medium", "Evaluating")


def generate_archetype_23(seed: int) -> Dict[str, Any]:
    """23_marketing_mix_product_and_packaging: 7Ps Marketing Mix - Product specification & packaging."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "23_marketing_mix_product_and_packaging"

    prompt = (
        f"When detailing the 'Product' P in '{venture['name']}'s 7Ps marketing plan, the business specifies amber glass bottles with tamper-proof seals. "
        "What are the TWO primary functions of product packaging highlighted in this business plan specification?"
    )
    options = [
        "To protect and preserve product quality from UV light degradation, and to project premium brand identity while communicating statutory nutritional information.",
        "To conceal inferior ingredients and prevent consumers from reading expiration dates.",
        "To inflate the physical weight of the product so retailers can charge higher transport tariffs.",
        "To avoid paying municipal waste disposal levies by using non-recyclable plastic resins.",
    ]
    expl = "Packaging must protect and preserve the contents, prevent tampering, differentiate the brand on retail shelves, and display mandatory product info."
    schema = [
        "Identify dual functions of packaging: physical protection and commercial promotion",
        "Connect product design to brand perception and statutory compliance",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_product_packaging_functions", diag, "medium", "Understanding")


def generate_archetype_24(seed: int) -> Dict[str, Any]:
    """24_marketing_mix_pricing_policy_and_elasticity: 7Ps Marketing Mix - Pricing policy."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "24_marketing_mix_pricing_policy_and_elasticity"

    prompt = (
        f"In the marketing plan of '{venture['name']}', the retail price is set at R{venture['selling_price']} per unit, compared to variable costs of R{venture['variable_cost']}. "
        "Which essential consideration must be reflected in the pricing policy of the business plan?"
    )
    options = [
        "The price must cover all variable and fixed operating overheads while remaining competitive and acceptable to the target market's purchasing power.",
        "The price must be set at 500% above production cost regardless of what competitors charge.",
        "The price must match the exact price of imported luxury European goods to project an elite image.",
        "The price must remain permanently fixed for 20 years without adjusting for inflation or ingredient costs.",
    ]
    expl = "A sound pricing strategy covers all direct and indirect expenses, provides a sustainable profit margin, and aligns with target consumer willingness and ability to pay."
    schema = [
        "Explain principles of sustainable pricing policy in a business plan",
        "Balance cost recovery, profit margins, and consumer price elasticity",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_pricing_policy_balance", diag, "medium", "Understanding")


def generate_archetype_25(seed: int) -> Dict[str, Any]:
    """25_marketing_mix_place_and_distribution_channels: 7Ps Marketing Mix - Place and distribution channels."""
    rng = random.Random(seed)
    venture = pick_venture_proposal(rng)
    subskill_id = "25_marketing_mix_place_and_distribution_channels"

    channels = [
        (
            "direct selling from factory outlet and company e-commerce website",
            "Manufacturer to Consumer (Zero-level channel)",
            "eliminating intermediary wholesaler margins to offer lower prices directly to end users",
        ),
        (
            "contracting regional food and beverage distributors who supply local supermarkets",
            "Indirect wholesale distribution (Two-level channel)",
            "achieving widespread market penetration across multiple retail supermarket chains",
        ),
    ]
    chan_desc, chan_type, chan_benefit = rng.choice(channels)

    prompt = (
        f"Under the 'Place / Distribution' section of the business plan for '{venture['name']}', management adopts {chan_desc}. "
        f"What strategic distribution advantage does this choice offer the business?"
    )
    options = [
        chan_benefit.capitalize() + ".",
        "Guaranteeing that competitors are legally prohibited from advertising on radio.",
        "Eliminating the need to hold any inventory or package products safely.",
        "Allowing the business to operate without paying commercial delivery drivers.",
    ]
    expl = f"Choosing {chan_type} allows the enterprise to achieve {chan_benefit}."
    schema = [
        "Identify strategic trade-offs of chosen distribution channel in business plan",
        "Link distribution logistics to market reach and cost control",
    ]
    diag = build_business_plan_roadmap_svg(seed, "MARKETING")
    return make_plan_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_distribution_channel_strategy", diag, "medium", "Applying")


# ---------------------------------------------------------------------------
# Mapping of Subskills 01 to 25
# ---------------------------------------------------------------------------
BUILDERS_01_25 = {
    "01_importance_of_business_plan": generate_archetype_01,
    "02_purposes_of_securing_funding": generate_archetype_02,
    "03_operational_roadmap_and_direction": generate_archetype_03,
    "04_pestle_macro_environmental_scanning": generate_archetype_04,
    "05_components_overview_of_plan": generate_archetype_05,
    "06_cover_page_essential_elements": generate_archetype_06,
    "07_contents_page_and_indexing": generate_archetype_07,
    "08_executive_summary_purpose": generate_archetype_08,
    "09_executive_summary_statutory_elements": generate_archetype_09,
    "10_vision_statement_formulation": generate_archetype_10,
    "11_mission_statement_formulation": generate_archetype_11,
    "12_smart_goals_and_long_term_objectives": generate_archetype_12,
    "13_short_term_operational_milestones": generate_archetype_13,
    "14_relationship_structure_and_ownership": generate_archetype_14,
    "15_statutory_compliance_and_trading_licences": generate_archetype_15,
    "16_labour_legislation_bcea_and_lra": generate_archetype_16,
    "17_credit_and_environmental_legislation_nca_nema": generate_archetype_17,
    "18_intellectual_property_patents_and_copyrights": generate_archetype_18,
    "19_swot_internal_strengths_and_weaknesses": generate_archetype_19,
    "20_swot_external_opportunities_and_threats": generate_archetype_20,
    "21_market_research_purpose_and_demographics": generate_archetype_21,
    "22_target_market_segmentation_criteria": generate_archetype_22,
    "23_marketing_mix_product_and_packaging": generate_archetype_23,
    "24_marketing_mix_pricing_policy_and_elasticity": generate_archetype_24,
    "25_marketing_mix_place_and_distribution_channels": generate_archetype_25,
}

SUBSKILLS_01_25 = list(BUILDERS_01_25.keys())

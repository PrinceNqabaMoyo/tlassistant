"""Grade 11 Business Studies - Term 3 - Topic 12: A business venture based on a business plan.
Archetypes 26–50: Business funding (reasons for funding, sources of funding, factors influencing choice of funding,
funding scenarios, and master venture synthesis).

Strictly compliant with:
- 6-Pillar Generator Contract
- 25 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
- 100% Deterministic execution via random.Random(seed)
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_business_studies.term_3.start_business_venture_common import (
    SA_VENTURE_SCENARIOS,
    build_funding_sources_matrix_svg,
    build_startup_operational_readiness_radar_svg,
    build_working_capital_cash_flow_cycle_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 26–50
# ---------------------------------------------------------------------------

def build_26_reasons_for_funding_startup_capital(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    need = sc["need"]

    prompt = (
        f"{company} requires {need} prior to opening its doors. "
        "Which statement describes why new businesses require capital funding for start-up costs?"
    )
    correct = "To purchase non-current capital assets (such as premises, production machinery, vehicles, and initial setup fixtures) essential to begin trading."
    distractors = [
        "To distribute immediate luxury cash bonuses to company directors before any customer transactions take place.",
        "To purchase speculative lottery tickets on behalf of the local municipal chamber of commerce.",
        "To pay personal traffic fines incurred by factory delivery drivers during weekend personal trips.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="debt_low")
    return make_6pillar_question(
        title="Reasons for Funding: Start-up Capital",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "New ventures incur heavy upfront capital expenditure to acquire essential operating infrastructure—such as purchasing or leasing factory space, "
            "installing specialized machinery, and securing foundational assets. Without start-up capital, commercial operations cannot launch."
        ),
        subskill_id="26_reasons_for_funding_startup_capital",
        hints=[
            "Consider what physical assets a business must acquire before it can produce its very first product.",
            "Start-up capital covers land, premises, heavy equipment, and initial production setup.",
            "It does not fund director luxury bonuses or personal non-business expenses.",
        ],
        misconception_tags=["confuses_startup_capital_with_personal_spending", "underestimates_capital_asset_requirements"],
        svg_diagram=svg,
    )


def build_27_reasons_for_funding_working_capital(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Even after acquiring its premises and machinery, {company} requires an active working capital facility. "
        "Why is working capital funding vital for the ongoing daily operations of a startup?"
    )
    correct = "To bridge the operational cash flow gap between paying for wages, utilities, and raw materials, and receiving payment from credit debtors."
    distractors = [
        "To permanently eliminate the necessity of paying commercial suppliers for delivered inventory.",
        "To allow company shareholders to withdraw all business cash reserves without recording transactions in accounting journals.",
        "To guarantee that the South African Reserve Bank exempts the firm from national inflation trends.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_working_capital_cash_flow_cycle_svg(seed=seed)
    return make_6pillar_question(
        title="Reasons for Funding: Working Capital & Operational Liquidity",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Working capital is the operational lifeblood of an enterprise. Because customer receivables often take 30 to 60 days to convert into cash, "
            "the business must have liquid funds to cover immediate short-term obligations like weekly payroll, utility bills, and supplier invoices."
        ),
        subskill_id="27_reasons_for_funding_working_capital",
        hints=[
            "Recall the working capital cycle: Cash → Inventory → Debtors → Cash.",
            "What happens if workers need weekly wages but credit customers haven't settled their accounts yet?",
            "Working capital bridges the timing gap between cash outflows and cash inflows.",
        ],
        misconception_tags=["confuses_working_capital_with_fixed_assets", "assumes_cash_inflows_occur_instantaneously"],
        svg_diagram=svg,
    )


def build_28_reasons_for_funding_business_expansion(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    plan = sc["growth_plan"]

    prompt = (
        f"As customer orders surge, {company} aims to {plan}. "
        "Why does enterprise growth and expansion require substantial additional funding?"
    )
    correct = "To finance larger production facilities, procure additional high-capacity machinery, bulk inventory, and recruit extra specialist staff."
    distractors = [
        "To allow company directors to retire permanently and shut down all customer service departments.",
        "Because expanding businesses are legally required to give away 50% of their stock for free.",
        "To pay municipal fines for exceeding the maximum allowable national sales turnover limit.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="equity_high")
    return make_6pillar_question(
        title="Reasons for Funding: Business Growth & Expansion",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Scaling an enterprise requires heavy reinvestment: securing larger commercial premises, acquiring additional manufacturing lines, "
            "expanding the inventory pipeline, and funding marketing across new geographic territories."
        ),
        subskill_id="28_reasons_for_funding_business_expansion",
        hints=[
            "Consider what is required when expanding from 1 store to 5 regional branches.",
            "Expansion requires major capital for infrastructure, stock, and personnel.",
            "Look for the option that supports capacity expansion and larger operations.",
        ],
        misconception_tags=["believes_expansion_requires_zero_additional_capital", "confuses_expansion_with_business_closure"],
        svg_diagram=svg,
    )


def build_29_reasons_for_funding_debt_restructuring(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"A financial advisor recommends that {company} secure a structured long-term commercial loan to refinance multiple expensive short-term micro-loans. "
        "What is the business purpose of seeking funding for debt restructuring?"
    )
    correct = "Consolidating high-interest short-term debt into lower-interest, extended-tenure finance to reduce monthly cash repayments and restore liquidity."
    distractors = [
        "Concealing company liabilities from external auditors by transferring bank debts to private family members.",
        "Legally cancelling all contractual loan repayment obligations without repaying the principal amounts.",
        "Forcing commercial credit providers to convert all debt into free government grants with zero documentation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="debt_low")
    return make_6pillar_question(
        title="Reasons for Funding: Debt Restructuring & Consolidation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Debt restructuring consolidates scattered, high-interest short-term borrowings into a single, manageable long-term loan facility. "
            "This lowers the monthly debt service burden, prevents imminent cash default, and frees up operating cash for core trading."
        ),
        subskill_id="29_reasons_for_funding_debt_restructuring",
        hints=[
            "What happens when a business owes several expensive short-term loans with high monthly interest?",
            "Consolidating them into a long-term loan reduces the monthly cash outflow.",
            "Debt restructuring preserves liquidity and restores financial stability.",
        ],
        misconception_tags=["assumes_restructuring_erases_debt_without_repayment", "confuses_restructuring_with_fraudulent_concealment"],
        svg_diagram=svg,
    )


def build_30_sources_of_funding_bank_loans(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"{company} applies for a medium-term bank loan from a South African commercial bank. "
        "Which features characterize a formal commercial bank loan as a funding source?"
    )
    correct = "The bank conducts rigorous creditworthiness checks, advances a specific capital sum for a fixed duration, and charges fixed or variable interest."
    distractors = [
        "The bank takes 90% voting equity in the enterprise and permanently takes over daily factory management.",
        "The loan is non-repayable and acts as an unconditional financial gift from the commercial banking sector.",
        "The loan requires zero interest and allows the borrower to repay whenever they feel like it over the next 100 years.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="debt_low")
    return make_6pillar_question(
        title="Sources of Funding: Commercial Bank Loans",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A bank loan is a formal debt instrument. The lender evaluates the borrower's credit score and collateral, "
            "sets a defined repayment tenure, and charges interest (fixed or tied to prime). The borrower retains 100% equity ownership."
        ),
        subskill_id="30_sources_of_funding_bank_loans",
        hints=[
            "Consider how commercial bank loans operate in South Africa.",
            "Banks assess creditworthiness, set a repayment term, and charge interest.",
            "Bank loans are debt, not free grants or equity takeovers.",
        ],
        misconception_tags=["confuses_bank_loans_with_non_repayable_grants", "assumes_banks_seize_operational_voting_control"],
        svg_diagram=svg,
    )


def build_31_sources_of_funding_bank_overdraft(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"{company} negotiates a bank overdraft facility linked to its commercial checking account. "
        "How does a bank overdraft function as a short-term source of finance?"
    )
    correct = "The bank allows the business to withdraw funds exceeding its account balance up to an agreed limit, charging daily interest only on overdrawn amounts."
    distractors = [
        "The bank deposits R10 million of free state funding into the account with zero repayment obligations.",
        "The overdraft permanently replaces employee salaries by paying workers directly from central bank reserves.",
        "The bank purchases a 50% equity stake in the company and appoints its chief risk officer as the CEO.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_working_capital_cash_flow_cycle_svg(seed=seed)
    return make_6pillar_question(
        title="Sources of Funding: Bank Overdraft",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A bank overdraft provides flexible short-term liquidity. Linked to a current account, it permits negative balances up to a pre-agreed ceiling. "
            "Interest is calculated daily only on the actual amount overdrawn, making it ideal for managing temporary working capital fluctuations."
        ),
        subskill_id="31_sources_of_funding_bank_overdraft",
        hints=[
            "Recall what an overdraft allows on a checking account: withdrawing more than the balance up to a limit.",
            "You only pay interest on the specific funds you use, for the exact days you use them.",
            "It is designed for short-term cash flow dips, not long-term asset purchases.",
        ],
        misconception_tags=["assumes_overdrafts_are_unconditional_grants", "confuses_overdrafts_with_equity_dilution"],
        svg_diagram=svg,
    )


def build_32_sources_of_funding_trade_credit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"{company} secures 30 to 60-day trade credit terms from its primary packaging and raw material suppliers. "
        "What is the strategic operational advantage of trade credit for a new startup?"
    )
    correct = "Enables the business to procure inventory and manufacture finished goods, selling them to generate cash before supplier invoices fall due."
    distractors = [
        "Legally cancels all payment obligations if the manufactured goods are not completely sold within 24 hours.",
        "Allows the company to take legal ownership of the supplier's manufacturing plant and delivery fleet.",
        "Ensures that suppliers pay a monthly cash retainer to the startup for using their raw materials.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_working_capital_cash_flow_cycle_svg(seed=seed)
    return make_6pillar_question(
        title="Sources of Funding: Trade Credit",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Trade credit is spontaneous, interest-free short-term financing provided by suppliers. "
            "By offering 30 to 90 days to settle bills, suppliers allow startups to convert inputs into sales revenue before parting with liquid cash."
        ),
        subskill_id="32_sources_of_funding_trade_credit",
        hints=[
            "What does a supplier do when they give you 30 or 60 days to pay for raw materials?",
            "You receive the goods today and pay next month.",
            "This allows you to sell the goods and use customer receipts to pay the supplier.",
        ],
        misconception_tags=["believes_trade_credit_eliminates_payment_duties", "confuses_trade_credit_with_supplier_acquisition"],
        svg_diagram=svg,
    )


def build_33_sources_of_funding_equity_capital(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"{founder} finances the launch of {company} by contributing R500,000 of personal savings as equity capital. "
        "What are the core characteristics and operational benefits of funding a venture through owner's equity?"
    )
    correct = "It carries zero mandatory monthly interest repayments, does not create debt liabilities, and signals strong personal commitment to outside lenders."
    distractors = [
        "It legally forces commercial banks to provide an matching unconditional grant of R10 million.",
        "It permits the founder to avoid paying wages to employees under the South African Labour Relations Act.",
        "It guarantees that the company will generate at least R100 million in net profit during its first quarter.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="grants")
    return make_6pillar_question(
        title="Sources of Funding: Owner's Equity Capital",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Equity capital represents the owner's permanent stake. Unlike debt, it does not require fixed interest or capital repayments, "
            "protecting the startup from cash default during lean launch months and demonstrating 'skin in the game' to credit providers."
        ),
        subskill_id="33_sources_of_funding_equity_capital",
        hints=[
            "What is owner's equity? Capital contributed by the entrepreneur or shareholders.",
            "Does owner's equity incur fixed monthly interest payments like a bank loan?",
            "No debt liability and no mandatory interest makes equity safe for early-stage survival.",
        ],
        misconception_tags=["assumes_equity_triggers_mandatory_bank_matching_grants", "ignores_absence_of_debt_liabilities"],
        svg_diagram=svg,
    )


def build_34_sources_of_funding_debt_capital_gearing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In compiling the funding plan for {company}, the financial manager calculates the debt-to-equity ratio (financial gearing). "
        "Why must a startup maintain a balanced ratio between equity capital and debt capital?"
    )
    correct = "Because excessive debt capital incurs fixed interest commitments that threaten enterprise solvency during unexpected revenue dips."
    distractors = [
        "Because South African company law requires private companies to maintain exactly 99% debt capital at all times.",
        "Because having equity capital disqualifies the business from opening a commercial checking account.",
        "Because commercial banks only lend to companies that have zero equity and zero assets.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="debt_low")
    return make_6pillar_question(
        title="Sources of Funding: Debt Capital & Solvency Gearing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Gearing measures the proportion of borrowed funds (debt) relative to owner funds (equity). "
            "High debt gearing creates rigid interest obligations regardless of sales performance; if cash dips, the firm cannot service its debt and faces liquidation."
        ),
        subskill_id="34_sources_of_funding_debt_capital_gearing",
        hints=[
            "What happens if a company borrows 90% of its capital and sales suddenly fall by half?",
            "Fixed interest payments must still be met, risking liquidation.",
            "A balanced equity buffer protects enterprise solvency and stability.",
        ],
        misconception_tags=["underestimates_insolvency_risks_of_high_debt", "believes_banks_prefer_zero_equity_borrowers"],
        svg_diagram=svg,
    )


def build_35_sources_of_funding_leasing_and_hire_purchase(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Rather than spending R1.8 million in cash to purchase industrial equipment outright, {company} acquires it via an asset lease agreement. "
        "Why is leasing or hire purchase an attractive funding alternative for new business ventures?"
    )
    correct = "Avoids heavy initial capital outlay, spreads costs through predictable operating rentals, and often shifts maintenance duties to the lessor."
    distractors = [
        "Guarantees that the equipment will never experience mechanical breakdown or require electricity.",
        "Permits the business to sell the leased equipment to foreign buyers after paying one monthly premium.",
        "Legally exempts the company from adhering to municipal environmental and zoning bylaws.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="hybrid")
    return make_6pillar_question(
        title="Sources of Funding: Asset Leasing & Hire Purchase",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Leasing preserves liquid startup capital by replacing a massive cash purchase with fixed, tax-deductible monthly operating payments. "
            "It is easier to secure than large capital loans and protects the enterprise against equipment obsolescence."
        ),
        subskill_id="35_sources_of_funding_leasing_and_hire_purchase",
        hints=[
            "Why lease an expensive machine instead of spending all your startup cash buying it?",
            "Spreads cost into predictable monthly rentals and preserves liquidity.",
            "Leasing makes expensive modern technology accessible to cash-constrained startups.",
        ],
        misconception_tags=["assumes_lessees_can_unlawfully_sell_leased_assets", "believes_leasing_exempts_firms_from_zoning"],
        svg_diagram=svg,
    )


def build_36_sources_of_funding_government_grants(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"{company} applies for development funding through the Small Enterprise Development Agency (SEDA) and the National Youth Development Agency (NYDA). "
        "Which feature defines government grants as a source of enterprise funding?"
    )
    correct = "Subsidized or non-repayable capital provided by state agencies to stimulate entrepreneurship, subject to strict qualifying criteria and audits."
    distractors = [
        "Unrestricted cash handouts deposited into founder personal accounts with zero reporting or business performance expectations.",
        "Loans with 50% compounding monthly interest designed to maximize municipal government revenues.",
        "Compulsory equity takeovers where state officials take complete ownership of the private enterprise.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="grants")
    return make_6pillar_question(
        title="Sources of Funding: Government Development Grants",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Government development grants (e.g. SEDA, NEF, NYDA, DTIC) provide non-dilutive, subsidized funding to foster youth employment, "
            "local manufacturing, and industrial transformation. While non-repayable, they demand rigorous application dossiers and strict post-award audit compliance."
        ),
        subskill_id="36_sources_of_funding_government_grants",
        hints=[
            "Recall the role of South African development agencies like SEDA, NYDA, and NEF.",
            "Grants are non-repayable or highly subsidized state financial assistance.",
            "They require strict compliance, progress reporting, and adherence to development mandates.",
        ],
        misconception_tags=["assumes_grants_are_unconditional_personal_handouts", "confuses_grants_with_predatory_loans"],
        svg_diagram=svg,
    )


def build_37_sources_of_funding_venture_capital(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"A technology-driven startup like {company} secures venture capital funding from a specialized investment fund. "
        "What does a venture capitalist typically demand in exchange for providing significant growth capital?"
    )
    correct = "An equity shareholding in the company and active participation in management or a seat on the board of directors."
    distractors = [
        "A daily delivery of freshly baked pastries to the investor's private residential estate.",
        "Zero shares, zero interest, zero documentation, and zero oversight of how funds are expended.",
        "An agreement that the company will immediately cease all research and development operations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="equity_high")
    return make_6pillar_question(
        title="Sources of Funding: Venture Capital",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Venture capitalists invest substantial capital into high-growth potential startups in exchange for significant equity stakes. "
            "To safeguard their high-risk investment, they usually require board representation and strategic veto rights to guide commercial expansion."
        ),
        subskill_id="37_sources_of_funding_venture_capital",
        hints=[
            "What do venture capitalists ask for in exchange for millions of Rands in seed capital?",
            "They demand an equity stake (shares) and a seat on the board of directors.",
            "They take high risks for high potential returns and active governance involvement.",
        ],
        misconception_tags=["assumes_venture_capital_demands_zero_equity", "confuses_venture_capital_with_pure_philanthropy"],
        svg_diagram=svg,
    )


def build_38_sources_of_funding_angel_investors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"During early ideation at {company}, a wealthy retired entrepreneur provides angel funding. "
        "Which statement describes the nature and operational role of an angel investor?"
    )
    correct = "An affluent individual who invests personal seed capital and provides executive mentorship in exchange for equity in an early-stage startup."
    distractors = [
        "A statutory official from the Department of Labour who enforces minimum wage compliance.",
        "An anonymous commercial bank clerk who issues unauthorized overdrafts to family members.",
        "A supplier who provides free office electricity during municipal load shedding schedules.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="equity_high")
    return make_6pillar_question(
        title="Sources of Funding: Angel Investors",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Angel investors are high-net-worth individuals who invest their own personal wealth into early-stage ventures. "
            "Beyond seed funding, they frequently provide valuable industry connections, commercial mentorship, and strategic coaching in return for equity."
        ),
        subskill_id="38_sources_of_funding_angel_investors",
        hints=[
            "Recall who an angel investor is: an affluent individual using personal funds to back early startups.",
            "They offer personal seed capital, industry wisdom, and mentorship for equity.",
            "They are private individuals, not commercial banks or labour department officials.",
        ],
        misconception_tags=["confuses_angel_investors_with_state_regulators", "confuses_angel_funding_with_bank_overdrafts"],
        svg_diagram=svg,
    )


def build_39_funding_sources_comparative_classification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In structuring the financial balance sheet for {company}, the accountant categorizes funding sources by duration. "
        "Which pair correctly pairs a short-term funding source with a long-term funding source?"
    )
    correct = "Short-term: Bank Overdraft (liquidity buffer); Long-term: Mortgage Loan or Equity Share Capital (asset financing)."
    distractors = [
        "Short-term: 20-year commercial property mortgage; Long-term: 30-day supplier trade credit.",
        "Short-term: Venture capital equity fund; Long-term: Daily petty cash voucher.",
        "Short-term: 10-year municipal infrastructure bond; Long-term: Weekend fuel petrol slip.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="hybrid")
    return make_6pillar_question(
        title="Funding Classification: Short-Term vs Long-Term",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Financial instruments must match operational horizons: short-term sources (overdrafts, trade credit, working capital) "
            "are repayable within 12 months; long-term sources (mortgages, 10-year term loans, owner equity) fund permanent infrastructure over multi-year horizons."
        ),
        subskill_id="39_funding_sources_comparative_classification",
        hints=[
            "Identify which financing tool is designed for daily/monthly needs (< 1 year).",
            "Identify which financing tool is designed for permanent buildings and major equipment (> 5 years).",
            "An overdraft is short-term; a mortgage or equity is long-term.",
        ],
        misconception_tags=["inverts_short_term_and_long_term_funding_sources", "confuses_petty_cash_with_long_term_capital"],
        svg_diagram=svg,
    )


def build_40_factors_influencing_funding_nature_of_finance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"The founders of {company} are deciding on their form of ownership while seeking funding. "
        "How does the 'Nature of Finance' factor influence funding choices based on legal ownership structure?"
    )
    correct = "Certain instruments (such as issuing public shares or debentures) are legally restricted to companies and unavailable to sole traders and partnerships."
    distractors = [
        "Sole traders are legally permitted to issue shares on the New York Stock Exchange without registering with CIPC.",
        "Public companies are prohibited by law from borrowing money from commercial registered banks.",
        "The form of ownership has zero impact on the legal ability to issue debt or equity securities.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="grants")
    return make_6pillar_question(
        title="Funding Factors: Nature of Finance & Ownership Restrictions",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Under South African company law, sole proprietorships and partnerships cannot issue shares or debentures to raise capital; "
            "they are limited to personal savings, loans, and supplier credit. Only incorporated companies can raise capital by issuing equity shares."
        ),
        subskill_id="40_factors_influencing_funding_nature_of_finance",
        hints=[
            "Recall who can legally issue shares to the public or to private shareholders.",
            "Sole traders and partnerships do not have share capital.",
            "The legal form of ownership directly dictates which funding mechanisms are permitted.",
        ],
        misconception_tags=["assumes_sole_traders_can_issue_public_shares", "believes_legal_structure_does_not_affect_finance"],
        svg_diagram=svg,
    )


def build_41_factors_influencing_funding_amount_needed(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    need = sc["need"]

    prompt = (
        f"When seeking {need}, {company} evaluates the 'Amount of Capital Needed' factor. "
        "How does the magnitude of funding required dictate the entrepreneur's choice of credit provider?"
    )
    correct = "Large capital sums restrict options to major commercial banks, institutional lenders, or venture funds, as small micro-grants cannot cover multi-million Rand investments."
    distractors = [
        "Large capital amounts can easily be borrowed from neighborhood corner spaza shops with zero interest.",
        "Small businesses requiring modest seed funds must always sell 95% of their equity to international sovereign wealth funds.",
        "The amount of capital needed has zero bearing on which institutional lenders are eligible to review the application.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="debt_low")
    return make_6pillar_question(
        title="Funding Factors: Amount of Capital Needed",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Capital scale dictates the institutional provider. Modest needs (under R100,000) are suited to personal savings, micro-loans, or NYDA grants. "
            "Substantial investments (millions of Rands) necessitate commercial bank consortiums, development finance institutions (IDC), or institutional venture capital."
        ),
        subskill_id="41_factors_influencing_funding_amount_needed",
        hints=[
            "Consider where you would go if you needed R50,000 versus R50,000,000.",
            "Smaller amounts come from savings, micro-loans, or local grants.",
            "Large multi-million Rand investments require major commercial banks or venture funds.",
        ],
        misconception_tags=["assumes_micro_grant_agencies_fund_massive_factories", "ignores_institutional_scale_limits"],
        svg_diagram=svg,
    )


def build_42_factors_influencing_funding_risk_and_collateral(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Commercial credit committees evaluate the 'Risk' factor when reviewing {company}'s loan application. "
        "Why is it generally more difficult and expensive for a new startup to secure debt financing than an established enterprise?"
    )
    correct = "Because startups lack historical trading records and audited credit histories, presenting a higher risk of debt default to lenders."
    distractors = [
        "Because commercial banks are prohibited by the South African Constitution from supporting new entrepreneurs.",
        "Because established businesses are required to pay triple the normal prime lending rate to subsidize startups.",
        "Because new startups always have more liquid cash reserves than established multinational corporations.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="debt_low")
    return make_6pillar_question(
        title="Funding Factors: Lender Risk & Collateral Evaluation",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Credit providers evaluate repayment certainty. Established firms have years of audited cash flow statements and tangible collateral. "
            "Startups lack an operating track record, creating perceived default risk, which prompts banks to demand heavy collateral or charge higher risk-premium interest."
        ),
        subskill_id="42_factors_influencing_funding_risk_and_collateral",
        hints=[
            "Why is lending to a brand new business riskier than lending to an established firm with 20 years of profits?",
            "Startups have no audited financial track record to prove they can generate cash to service debt.",
            "Higher risk leads lenders to demand collateral security or charge higher interest rates.",
        ],
        misconception_tags=["assumes_banks_discriminate_unlawfully_against_startups", "ignores_credit_history_requirements"],
        svg_diagram=svg,
    )


def build_43_factors_influencing_funding_cost_of_finance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"The financial director of {company} compares loan offers by assessing the 'Cost of Finance'. "
        "What does the cost of finance encompass when choosing between alternative funding sources?"
    )
    correct = "The total financial expense incurred to obtain and service capital, including interest rates, origination fees, and equity dividend expectations."
    distractors = [
        "The retail price paid by end-consumer shoppers for finished products sold in retail supermarkets.",
        "The statutory personal income tax rate paid by junior factory machine operators to SARS.",
        "The monetary value of traffic fines issued to delivery vehicles during peak morning rush hours.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="hybrid")
    return make_6pillar_question(
        title="Funding Factors: Total Cost of Finance",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Cost of finance is the total price tag of acquiring capital. For debt, it comprises interest payments, loan initiation fees, "
            "and legal administration costs. For equity, it reflects expected dividend yields and shared capital gains."
        ),
        subskill_id="43_factors_influencing_funding_cost_of_finance",
        hints=[
            "Recall that money is not free to borrow: it has a 'cost of finance'.",
            "This cost is primarily the interest rate plus administration and arrangement fees.",
            "Entrepreneurs compare costs across lenders to minimize interest expenditure.",
        ],
        misconception_tags=["confuses_cost_of_finance_with_product_retail_prices", "confuses_cost_of_finance_with_personal_income_tax"],
        svg_diagram=svg,
    )


def build_44_factors_influencing_funding_period_of_finance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"{company} must purchase heavy manufacturing machinery with a 15-year operational lifespan. "
        "Applying the 'Period of Finance' principle (financial matching / hedging), how should this asset be funded?"
    )
    correct = "Fund it using long-term finance (such as an asset loan, lease, or mortgage) matching the asset's productive multi-year lifespan."
    distractors = [
        "Fund it entirely using an emergency 7-day bank overdraft with punitive daily interest charges.",
        "Finance it by selling all existing customer orders to illegal loan sharks at a 90% discount.",
        "Use short-term 30-day supplier trade credit and default on payment when the 30 days expire.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="hybrid")
    return make_6pillar_question(
        title="Funding Factors: Period of Finance & Matching Principle",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The financial matching principle dictates matching the tenure of finance to the economic life of the asset. "
            "Long-term fixed assets (machinery, property) should be funded by long-term debt or equity, while temporary current assets (inventory) are funded by short-term trade credit or overdrafts."
        ),
        subskill_id="44_factors_influencing_funding_period_of_finance",
        hints=[
            "Remember the matching principle: long-term assets need long-term finance.",
            "Using a short-term 30-day overdraft to buy a 15-year machine creates an immediate liquidity crisis.",
            "Match the loan repayment period to the income-generating life of the asset.",
        ],
        misconception_tags=["violates_the_financial_matching_principle", "uses_short_term_debt_to_finance_long_term_fixed_assets"],
        svg_diagram=svg,
    )


def build_45_factors_influencing_funding_control_and_dilution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"{founder} is evaluating whether to take on an equity partner or borrow from a bank for {company}. "
        "How does the issue of 'Control and Dilution' impact this strategic funding decision?"
    )
    correct = "Debt allows the founder to retain 100% voting ownership and management control, whereas selling equity dilutes control and shares decision-making."
    distractors = [
        "Selling equity guarantees that the founder becomes the sole permanent dictator of the business forever.",
        "Taking a bank loan legally transfers 100% of the company's voting shares to the bank's security guard.",
        "Equity partners are legally forbidden from attending shareholder meetings or expressing opinions.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="equity_high")
    return make_6pillar_question(
        title="Funding Factors: Control, Dilution & Voting Rights",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Taking on equity investors brings capital without interest obligations, but dilutes ownership and gives outside shareholders voting rights "
            "and board seats. Debt preserves complete founder control, but imposes rigid monthly repayment burdens."
        ),
        subskill_id="45_factors_influencing_funding_control_and_dilution",
        hints=[
            "What happens to your ownership percentage when you bring in outside equity partners?",
            "Your ownership stake is diluted, meaning you share votes and decisions.",
            "Debt maintains 100% owner control because lenders do not get shares.",
        ],
        misconception_tags=["believes_equity_partners_have_no_voting_rights", "assumes_lenders_automatically_seize_voting_equity"],
        svg_diagram=svg,
    )


def build_46_factors_influencing_funding_repayment_terms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"In reviewing a commercial term loan agreement for {company}, why must management examine the repayment amortization schedule?"
    )
    correct = "To ensure required monthly capital and interest repayments synchronize with projected operating cash inflows, avoiding cash defaults."
    distractors = [
        "To verify that the bank has agreed to forgive all loan repayments if the South African national rugby team loses a match.",
        "To allow company directors to pay repayments using unverified cryptocurrency tokens created by employees.",
        "Because repayment schedules have no legal validity under South African contract law.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_working_capital_cash_flow_cycle_svg(seed=seed)
    return make_6pillar_question(
        title="Funding Factors: Repayment Terms & Amortization Alignment",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Loan repayments represent non-negotiable cash outflows. If monthly debt service obligations exceed net operational cash flows, "
            "the startup will default, damaging its credit rating and triggering asset repossession by the lender."
        ),
        subskill_id="46_factors_influencing_funding_repayment_terms",
        hints=[
            "Why must loan repayment dates align with customer payment cycles?",
            "If loan debits hit the account before customer payments arrive, the business will bounce checks.",
            "Amortization schedules must be affordable within projected cash flows.",
        ],
        misconception_tags=["assumes_repayment_terms_can_be_ignored_without_penalty", "ignores_cash_flow_timing_in_debt_service"],
        svg_diagram=svg,
    )


def build_47_funding_selection_scenario_small_retail(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"Scenario: {founder} is opening a modest neighborhood retail boutique under {company}. "
        "She requires R120,000 to purchase initial shop stock and cover 2 months of shop rent. She wants to retain 100% ownership and keep debt low. "
        "What funding mix should she select?"
    )
    correct = "Use personal owner savings combined with 30-day supplier trade credit for inventory, backed by a modest bank overdraft for cash flow buffers."
    distractors = [
        "Issue public ordinary shares on the Johannesburg Stock Exchange and raise R500 million from pension funds.",
        "Sell 80% of company voting equity to an aggressive international venture capital syndicate in Silicon Valley.",
        "Take out a 30-year industrial mortgage and purchase an entire commercial shopping mall complex.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="hybrid")
    return make_6pillar_question(
        title="Funding Selection: Small Retail Boutique Scenario",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "For a small retail startup needing modest capital (R120,000) while retaining complete control, "
            "the optimal financing strategy combines owner equity with 30-day supplier trade credit and a flexible overdraft facility, avoiding heavy debt or equity dilution."
        ),
        subskill_id="47_funding_selection_scenario_small_retail",
        hints=[
            "Identify the scenario constraints: modest amount (R120k), retail inventory, desire to keep 100% control.",
            "Public stock listings or massive venture capital deals are completely disproportionate for a small retail shop.",
            "Combine owner savings with supplier trade credit and an overdraft.",
        ],
        misconception_tags=["recommends_disproportionate_public_stock_issuance", "surrenders_equity_unnecessarily_for_modest_sums"],
        svg_diagram=svg,
    )


def build_48_funding_selection_scenario_tech_manufacturing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"Scenario: {founder} is initiating {company}, a high-growth AgTech venture requiring R4.5 million for patent development, "
        "industrial tooling, and specialized international sensor imports. Revenue will only commence after 14 months of testing. "
        "Which funding structure is most appropriate?"
    )
    correct = "A venture capital investment or development agency grant (e.g. IDC/NEF) providing patient equity capital without immediate monthly interest burdens."
    distractors = [
        "A 30-day high-interest commercial bank overdraft requiring immediate daily interest payments from month 1.",
        "Relying solely on informal petty cash donations from passing pedestrians on local streets.",
        "Taking out a personal payday micro-loan with 40% monthly interest charges.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_funding_sources_matrix_svg(seed=seed, highlight="equity_high")
    return make_6pillar_question(
        title="Funding Selection: High-Growth Tech Venture Scenario",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A high-tech venture with a 14-month pre-revenue development window cannot service debt loans that demand immediate monthly interest payments. "
            "It requires patient equity capital from venture capitalists or state development agencies (IDC/NEF) who accept high risk in return for long-term equity growth."
        ),
        subskill_id="48_funding_selection_scenario_tech_manufacturing",
        hints=[
            "Notice the critical constraint: no revenue for 14 months during product development.",
            "A bank loan or overdraft requires immediate monthly interest payments that would bankrupt a pre-revenue firm.",
            "Patient equity capital (venture capital or development grants) matches long R&D gestation periods.",
        ],
        misconception_tags=["uses_short_term_debt_for_pre_revenue_rd", "fails_to_recognize_cash_flow_gestation_lags"],
        svg_diagram=svg,
    )


def build_49_startup_viability_and_action_plan_audit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]

    prompt = (
        f"Before signing supplier contracts, the management of {company} audits the action plan against secured funding tranches. "
        "Why is verifying funding availability against action plan milestones essential before initiating business operations?"
    )
    correct = "To ensure committed capital will actually be disbursed in time to settle scheduled milestone expenses, preventing supplier breach of contract."
    distractors = [
        "To allow the entrepreneur to celebrate by permanently closing the business before opening.",
        "Because commercial banks require all startups to spend 100% of their money before hiring any employees.",
        "To eliminate the need for the enterprise to obtain safety certifications from municipal building inspectors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_working_capital_cash_flow_cycle_svg(seed=seed)
    return make_6pillar_question(
        title="Venture Viability: Aligning Action Milestones with Funding",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Action plan milestones (e.g. paying for imported machinery on arrival) require liquid cash. "
            "Auditing funding tranches against milestone dates ensures that funds are cleared before contractual commitments fall due, preventing insolvency or legal breach."
        ),
        subskill_id="49_startup_viability_and_action_plan_audit",
        hints=[
            "Think about the timing of grant or loan disbursements versus supplier invoice due dates.",
            "If machinery arrives at the port but the loan tranche hasn't been disbursed, the venture faces demurrage penalties.",
            "Synchronizing funding disbursements with action milestones guarantees operational liquidity.",
        ],
        misconception_tags=["assumes_approved_loans_are_disbursed_instantly_without_conditions", "ignores_cash_phasing_risk"],
        svg_diagram=svg,
    )


def build_50_master_startup_venture_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_VENTURE_SCENARIOS)
    company = sc["company"]
    founder = sc["founder"]

    prompt = (
        f"In an executive synthesis, {founder} reviews the comprehensive journey of launching {company} based on an action plan. "
        "Which holistic conclusion captures the key prerequisites for establishing a resilient, sustainable commercial business venture?"
    )
    correct = "Aligning strong organisational culture and customer focus with disciplined action-plan execution, appropriate scale, and balanced funding structures."
    distractors = [
        "Focusing exclusively on short-term cash withdrawals while ignoring employee safety, product quality, and loan repayment obligations.",
        "Relying entirely on informal luck and verbal promises while avoiding written business plans, action plans, or financial records.",
        "Operating as a purely speculative shell company that borrows unlimited capital without intending to produce any goods or services.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_startup_operational_readiness_radar_svg(seed=seed)
    return make_6pillar_question(
        title="Master Startup Venture Synthesis & Sustainable Governance",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Sustainable enterprise launch requires an integrated system: an inspiring vision grounded in an action plan, "
            "a values-driven company culture, customer-centric operations, realistic operational scale, lean cost control, and a disciplined, balanced funding structure."
        ),
        subskill_id="50_master_startup_venture_synthesis",
        hints=[
            "Consider the synthesis of all curriculum aspects of starting a venture.",
            "Culture, environmental agility, customer care, lean costs, operations, and sound funding work together.",
            "Look for the comprehensive answer that unifies disciplined execution with sustainable governance.",
        ],
        misconception_tags=["believes_startups_succeed_by_luck_alone", "prioritizes_cash_extraction_over_enterprise_sustainability"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Registry Mapping 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_reasons_for_funding_startup_capital": build_26_reasons_for_funding_startup_capital,
    "27_reasons_for_funding_working_capital": build_27_reasons_for_funding_working_capital,
    "28_reasons_for_funding_business_expansion": build_28_reasons_for_funding_business_expansion,
    "29_reasons_for_funding_debt_restructuring": build_29_reasons_for_funding_debt_restructuring,
    "30_sources_of_funding_bank_loans": build_30_sources_of_funding_bank_loans,
    "31_sources_of_funding_bank_overdraft": build_31_sources_of_funding_bank_overdraft,
    "32_sources_of_funding_trade_credit": build_32_sources_of_funding_trade_credit,
    "33_sources_of_funding_equity_capital": build_33_sources_of_funding_equity_capital,
    "34_sources_of_funding_debt_capital_gearing": build_34_sources_of_funding_debt_capital_gearing,
    "35_sources_of_funding_leasing_and_hire_purchase": build_35_sources_of_funding_leasing_and_hire_purchase,
    "36_sources_of_funding_government_grants": build_36_sources_of_funding_government_grants,
    "37_sources_of_funding_venture_capital": build_37_sources_of_funding_venture_capital,
    "38_sources_of_funding_angel_investors": build_38_sources_of_funding_angel_investors,
    "39_funding_sources_comparative_classification": build_39_funding_sources_comparative_classification,
    "40_factors_influencing_funding_nature_of_finance": build_40_factors_influencing_funding_nature_of_finance,
    "41_factors_influencing_funding_amount_needed": build_41_factors_influencing_funding_amount_needed,
    "42_factors_influencing_funding_risk_and_collateral": build_42_factors_influencing_funding_risk_and_collateral,
    "43_factors_influencing_funding_cost_of_finance": build_43_factors_influencing_funding_cost_of_finance,
    "44_factors_influencing_funding_period_of_finance": build_44_factors_influencing_funding_period_of_finance,
    "45_factors_influencing_funding_control_and_dilution": build_45_factors_influencing_funding_control_and_dilution,
    "46_factors_influencing_funding_repayment_terms": build_46_factors_influencing_funding_repayment_terms,
    "47_funding_selection_scenario_small_retail": build_47_funding_selection_scenario_small_retail,
    "48_funding_selection_scenario_tech_manufacturing": build_48_funding_selection_scenario_tech_manufacturing,
    "49_startup_viability_and_action_plan_audit": build_49_startup_viability_and_action_plan_audit,
    "50_master_startup_venture_synthesis": build_50_master_startup_venture_synthesis,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())
